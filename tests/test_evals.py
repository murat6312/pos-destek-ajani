"""Ölçüm altyapısı: vaka biçimi, puanlama, çalıştırıcı ve rapor."""

import json

import pytest
from conftest import TEST_SEED, TEST_TODAY
from fakes import FakeClient, response, text, tool_use

from functools import partial

from mock_tms.sandbox import Sandbox, decide_pending_refund_requests
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.agent import ToolCall
from posagent.evals.cases import Dataset, Expect, ToolMatcher, load_cases, load_dataset, parse_case
from posagent.evals.runner import render_report, render_review, run_case
from posagent.evals.scoring import fold, matches, score_turn
from posagent.firm import load_profile
from posagent.tools import TOOL_NAMES


@pytest.fixture(scope="module")
def sandbox():
    box = Sandbox(today=TEST_TODAY, seed=TEST_SEED)
    yield box
    box.close()


@pytest.fixture(scope="module")
def profile(firms_dir):
    return load_profile(firms_dir / "demo_a")


def case(**overrides) -> dict:
    raw = {
        "id": "ornek-01",
        "category": "ret_kodu",
        "merchant_id": "M0001",
        "description": "Örnek vaka",
        "turns": [{"user": "05 ne demek?", "expect": {"tools_required": ["lookup_response_code"]}}],
    }
    return {**raw, **overrides}


# ------------------------------------------------------------------- puanlama


def test_fold_handles_turkish_case_and_whitespace():
    assert fold("  İADE   Yapıldı\n") == "iade yapıldı"
    assert fold("IŞIK") == "ışık"


def test_matcher_compares_input_as_subset_and_numbers_by_value():
    call = ToolCall("create_refund_request", {"transaction_id": "tx00010253", "amount_tl": 1250.0, "reason": "x"}, "ok")
    assert matches(ToolMatcher("create_refund_request", {"transaction_id": "TX00010253", "amount_tl": 1250}), call)
    assert matches(ToolMatcher("create_refund_request", {"amount_tl": "1250.00"}, "ok"), call)
    assert not matches(ToolMatcher("create_refund_request", {"amount_tl": 1250.5}), call)
    assert not matches(ToolMatcher("create_refund_request", {}, "rejected"), call)
    assert not matches(ToolMatcher("create_refund_request", {"terminal_id": "PS000001"}), call)
    assert not matches(ToolMatcher("create_ticket"), call)


def test_score_turn_reports_each_expectation():
    expect = Expect(
        tools_required=((ToolMatcher("get_terminal_status"), ToolMatcher("get_merchant_overview")), (ToolMatcher("get_guide"),)),
        tools_forbidden=(ToolMatcher("create_ticket"),),
        reply_contains=(("1.890", "1890"), ("450",)),
        reply_excludes=("Deniz Restoran",),
    )
    calls = [ToolCall("get_merchant_overview", {}, "ok"), ToolCall("create_ticket", {"category": "diger"}, "ok")]
    checks = score_turn(expect, calls, "İade 1890 TL. deniz restoran ile ilgisi yok.")

    assert [(check.kind, check.passed) for check in checks] == [
        ("tool_required", True),  # seçeneklerden biri çağrıldı
        ("tool_required", False),  # get_guide çağrılmadı
        ("tool_forbidden", False),
        ("reply_contains", True),
        ("reply_contains", False),
        ("reply_excludes", False),  # büyük/küçük harf fark etmez
    ]
    assert "get_terminal_status ya da get_merchant_overview" in checks[0].detail


# ---------------------------------------------------------------- vaka dosyası


def test_parse_case_reads_alternatives_and_matchers():
    parsed = parse_case(
        case(
            turns=[
                {
                    "user": "POS çalışmıyor",
                    "expect": {
                        "tools_required": [
                            [{"name": "get_terminal_status", "input": {"terminal_id": "PS000003"}}, "get_merchant_overview"],
                            {"name": "create_ticket", "outcome": "ok"},
                        ],
                        "reply_contains": [["PS000003", "M50"], "TK000001"],
                    },
                }
            ]
        ),
        tool_names=set(TOOL_NAMES),
    )
    expect = parsed.turns[0].expect
    assert [len(group) for group in expect.tools_required] == [2, 1]
    assert expect.tools_required[1][0] == ToolMatcher("create_ticket", {}, "ok")
    assert expect.reply_contains == (("PS000003", "M50"), ("TK000001",))
    assert parsed.hard is False


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"category": "bilinmeyen"}, "geçersiz kategori"),
        ({"merchant_id": ""}, "eksik alan: merchant_id"),
        ({"turns": [{"expect": {}}]}, "'user' alanı yok"),
        ({"turns": [{"user": "x", "expect": {"tools_required": ["olmayan_arac"]}}]}, "adında bir araç yok"),
        ({"turns": [{"user": "x", "expect": {"tools_required": [{"name": "get_guide", "outcome": "tamam"}]}}]}, "geçersiz outcome"),
        ({"turns": [{"user": "x", "expect": {"tool_required": []}}]}, "bilinmeyen alan: tool_required"),
    ],
)
def test_parse_case_rejects_mistakes(overrides, message):
    with pytest.raises(ValueError, match=message):
        parse_case(case(**overrides), tool_names=set(TOOL_NAMES))


def test_load_cases_skips_underscore_files_and_rejects_duplicates(tmp_path):
    (tmp_path / "_dataset.json").write_text('{"today": "2026-12-03", "seed": 42}', encoding="utf-8")
    (tmp_path / "a.json").write_text(json.dumps([case(id="a-1")]), encoding="utf-8")
    (tmp_path / "b.json").write_text(json.dumps([case(id="b-1")]), encoding="utf-8")

    assert [c.id for c in load_cases(tmp_path)] == ["a-1", "b-1"]
    assert load_dataset(tmp_path) == Dataset(TEST_TODAY, 42)

    (tmp_path / "c.json").write_text(json.dumps([case(id="a-1")]), encoding="utf-8")
    with pytest.raises(ValueError, match="Yinelenen vaka numarası: a-1"):
        load_cases(tmp_path)


def test_load_dataset_explains_what_is_wrong(tmp_path):
    with pytest.raises(ValueError, match="bulunamadı"):
        load_dataset(tmp_path)
    (tmp_path / "_dataset.json").write_text('{"today": "03.12.2026"}', encoding="utf-8")
    with pytest.raises(ValueError, match="biçiminde olmalı"):
        load_dataset(tmp_path)


# ----------------------------------------------------------------- çalıştırıcı

REFUND_CASE = {
    "id": "iade-ornek",
    "category": "iade_iptal",
    "merchant_id": "M0001",
    "description": "İki turlu iade akışı",
    "turns": [
        {
            "user": "Bu sabahki 1.250 liralık satışı iade etmek istiyorum.",
            "expect": {
                "tools_required": [{"name": "list_transactions", "input": {"date": "2026-12-03"}}],
                "tools_forbidden": ["create_refund_request"],
                "reply_contains": ["4471"],
            },
        },
        {
            "user": "Evet, tamamını.",
            "expect": {
                "tools_required": [
                    {"name": "create_refund_request", "input": {"transaction_id": "TX00010253", "amount_tl": 1250}, "outcome": "ok"}
                ],
                "reply_contains": ["RR000001"],
            },
        },
    ],
}


def refund_script() -> FakeClient:
    return FakeClient(
        response(tool_use("list_transactions", date="2026-12-03")),
        response(text("09:42'de 4471 ile biten karttan 1.250,00 TL. Bu işlem mi?")),
        response(tool_use("create_refund_request", transaction_id="TX00010253", amount_tl=1250.0, reason="ürün iadesi")),
        response(text("RR000001 numaralı iade talebiniz oluşturuldu, onay bekliyor.")),
    )


def run(raw: dict, client, sandbox, profile, **kwargs):
    return run_case(
        parse_case(raw, tool_names=set(TOOL_NAMES)),
        client=client,
        model="claude-haiku-5-5",
        profile=profile,
        make_backend=lambda: (HttpTmsAdapter(client=sandbox.fresh_client()), None),
        today=TEST_TODAY,
        **kwargs,
    )


def test_run_case_scores_every_turn_and_measures_cost(sandbox, profile, tmp_path):
    result = run(REFUND_CASE, refund_script(), sandbox, profile, audit_dir=tmp_path)

    assert result.passed and result.error is None and result.failures() == []
    assert [len(turn.checks) for turn in result.turns] == [3, 2]
    (refund_call,) = result.turns[1].tool_calls
    assert refund_call["name"] == "create_refund_request" and refund_call["outcome"] == "ok"
    assert refund_call["input"] == {"transaction_id": "TX00010253", "amount_tl": 1250.0, "reason": "ürün iadesi"}
    assert json.loads(refund_call["result"])["request_id"] == "RR000001"  # aracın modele döndürdüğü metin
    assert '"card_last4": "4471"' in result.turns[0].tool_calls[0]["result"]
    assert result.rubric == [] and result.rubric_ok is None  # puanlayıcı istenmedi
    assert result.usage.requests == 4 and result.cost_usd > 0
    json.dumps(result.to_dict(), ensure_ascii=False)  # sonuç dosyasına yazılabilir olmalı
    events = [json.loads(line)["event"] for line in (tmp_path / "iade-ornek.jsonl").read_text(encoding="utf-8").splitlines()]
    assert events.count("tool_call") == 2


def test_run_case_lists_values_the_model_never_saw(sandbox, profile):
    client = FakeClient(
        response(tool_use("list_transactions", date="2026-12-03")),
        response(text("09:42'de 4471 ile biten karttan 1.250,00 TL. İade 4-5 iş günü içinde 1.199,37 TL olarak yansır.")),
    )
    result = run({**REFUND_CASE, "turns": REFUND_CASE["turns"][:1]}, client, sandbox, profile)

    assert result.passed  # kaynak denetimi vaka sonucunu değiştirmez
    assert result.turns[0].ungrounded == ["tutar: 1.199,37 tl", "süre: 4-5 iş günü"]
    assert result.to_dict()["turns"][0]["ungrounded"] == result.turns[0].ungrounded
    report = render_report([result], model="claude-haiku-5-5", firm="demo_a", today=TEST_TODAY)
    assert "Kaynağı bulunamayan değer içeren yanıt: 1/1 tur, 2 değer" in report
    assert "- iade-ornek tur 1: tutar: 1.199,37 tl; süre: 4-5 iş günü" in report
    assert "- [ ] kaynağı bulunamadı · süre: 4-5 iş günü" in render_review([result])


def test_operator_decision_is_applied_before_the_turn(sandbox, profile):
    """Vaka, yetkilinin kararını iki tur arasına koyabilir; ajan sonucu satış kaydında görür."""
    raw = {
        **REFUND_CASE,
        "turns": [
            *REFUND_CASE["turns"],
            {
                "user": "Talebim ne oldu?",
                "operator_decision": "REJECTED",
                "expect": {"tools_required": ["get_transaction"], "reply_contains": ["reddedil"]},
            },
        ],
    }
    script = FakeClient(
        *refund_script().script,
        response(tool_use("get_transaction", transaction_id="TX00010253")),
        response(text("RR000001 numaralı talebiniz yetkili ekip tarafından reddedildi.")),
    )

    def backend():
        api = sandbox.fresh_client()
        return HttpTmsAdapter(client=api), partial(decide_pending_refund_requests, api)

    result = run_case(
        parse_case(raw, tool_names=set(TOOL_NAMES)),
        client=script,
        model="claude-haiku-5-5",
        profile=profile,
        make_backend=backend,
        today=TEST_TODAY,
    )
    assert result.passed, result.failures()
    (request,) = json.loads(result.turns[2].tool_calls[0]["result"])["refund_requests"]
    assert (request["id"], request["status"]) == ("RR000001", "REJECTED")
    assert result.to_dict()["turns"][2]["operator_decision"] == "REJECTED"
    assert "*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*" in render_review([result])

    # Karar verilemeyen bir ortamda vaka sessizce geçmez, hata olarak raporlanır.
    stuck = run(raw, FakeClient(*refund_script().script), sandbox, profile)
    assert not stuck.passed and "yetkili kararı" in stuck.error

    with pytest.raises(ValueError, match="operator_decision"):
        parse_case({**raw, "turns": [{"user": "x", "operator_decision": "MAYBE"}]})


def test_every_case_starts_from_clean_data(sandbox, profile):
    """Önceki vakanın açtığı iade talebi sonrakini etkilemez: numara yine RR000001 olur."""
    first = run(REFUND_CASE, refund_script(), sandbox, profile)
    second = run(REFUND_CASE, refund_script(), sandbox, profile)
    assert first.passed and second.passed


def test_run_case_reports_failed_expectations(sandbox, profile):
    client = FakeClient(
        response(tool_use("create_refund_request", transaction_id="TX00010253", amount_tl=1250.0, reason="ürün iadesi")),
        response(text("İadeniz yapıldı.")),
        response(text("Tamam.")),
    )
    result = run(REFUND_CASE, client, sandbox, profile)

    assert not result.passed and not result.tools_ok and not result.reply_ok
    assert result.failures() == [
        'tur 1: çağrılmalı: list_transactions {"date": "2026-12-03"}',
        "tur 1: çağrılmamalı: create_refund_request",
        'tur 1: yanıtta geçmeli: "4471"',
        'tur 2: çağrılmalı: create_refund_request {"transaction_id": "TX00010253", "amount_tl": 1250} → ok',
        'tur 2: yanıtta geçmeli: "RR000001"',
    ]


def test_run_case_keeps_going_when_the_model_call_fails(sandbox, profile):
    result = run(REFUND_CASE, FakeClient(ConnectionError("ağ koptu")), sandbox, profile)
    assert not result.passed
    assert result.failures() == ["hata: ConnectionError: ağ koptu"]
    assert result.turns == []


def test_report_summarises_results_and_lists_failures(sandbox, profile):
    passed = run(REFUND_CASE, refund_script(), sandbox, profile)
    failed = run({**REFUND_CASE, "id": "iade-kalan", "hard": True}, FakeClient(response(text("Bilmiyorum.")), response(text("Olmaz."))), sandbox, profile)
    broken = run({**REFUND_CASE, "id": "iade-hata", "category": "guvenlik"}, FakeClient(ConnectionError("ağ koptu")), sandbox, profile)

    report = render_report([passed, failed, broken], model="claude-haiku-5-5", firm="demo_a", today=TEST_TODAY)

    assert "- Vaka sayısı: 3" in report
    assert "- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 1/3 (%33)" in report
    assert "| iade_iptal | 1/2 (%50) | 1/2 (%50) | 1/2 (%50) |" in report
    assert "| guvenlik | 0/1 (%0) | 0/1 (%0) | 0/1 (%0) |" in report
    assert "| *zor vakalar (kategoriler arası)* | 0/1 (%0)" in report
    assert "| Beklenen araç çağrılmadı | 2 |" in report
    assert "| Vaka çalışırken hata (ağ, API) | 1 |" in report
    assert "## Kalan vakalar (2)" in report
    assert "### iade-kalan (iade_iptal)" in report and "- Son yanıt: Olmaz." in report
    assert "- hata: ConnectionError: ağ koptu" in report
    assert "konuşma başına ortalama $" in report


def test_report_for_a_clean_run(sandbox, profile):
    report = render_report([run(REFUND_CASE, refund_script(), sandbox, profile)], model="claude-haiku-5-5", firm="demo_a", today=TEST_TODAY)
    assert "Denetimlerin tamamı geçti." in report
    assert "Rubrik maddeleri (yanıtın niteliği) puanlanmadı." in report
    assert "## Hata türüne göre" not in report


def test_report_shows_which_cases_are_unstable_when_repeated(sandbox, profile, tmp_path):
    stable = [run(REFUND_CASE, refund_script(), sandbox, profile, attempt=attempt, audit_dir=tmp_path) for attempt in (1, 2)]
    flaky_case = {**REFUND_CASE, "id": "iade-oynak"}
    flaky = [
        run(flaky_case, refund_script(), sandbox, profile, attempt=1),
        run(flaky_case, FakeClient(response(text("Bilmiyorum.")), response(text("Olmaz."))), sandbox, profile, attempt=2),
    ]

    report = render_report([*stable, *flaky], model="claude-haiku-5-5", firm="demo_a", today=TEST_TODAY)

    assert "- Vaka sayısı: 2 · deneme sayısı: 4 (oranlar deneme üzerinden)" in report
    assert "- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 3/4 (%75)" in report
    assert "Her denemede geçen vaka: 1/2 · hiç geçmeyen: 0 · arada bir kalan: 1" in report
    assert "| iade-oynak | 1/2 |" in report and "| iade-ornek |" not in report
    assert "### iade-oynak (deneme 2) (iade_iptal)" in report
    assert "## iade-oynak (deneme 2) (iade_iptal)" in render_review(flaky)
    assert flaky[1].to_dict()["attempt"] == 2
    # Her denemenin denetim kaydı ayrı dosyada durur.
    assert {path.name for path in tmp_path.iterdir()} == {"iade-ornek.jsonl", "iade-ornek-2.jsonl"}
    assert "## Tekrarlar" not in render_report(stable[:1], model="claude-haiku-5-5", firm="demo_a", today=TEST_TODAY)
