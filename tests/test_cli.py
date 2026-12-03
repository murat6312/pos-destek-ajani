import json
from pathlib import Path

import httpx
import pytest
from fakes import FakeClient, response, text, tool_use
from fastapi.testclient import TestClient

from mock_tms.app import create_app
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.cli import main

FIRMS_DIR = Path(__file__).parent.parent / "firms"


@pytest.fixture(autouse=True)
def clean_environment(tmp_path, monkeypatch):
    """Testler geliştiricinin .env dosyasını ve anahtarını görmez."""
    monkeypatch.chdir(tmp_path)
    for name in ("ANTHROPIC_API_KEY", "POSAGENT_MODEL", "TMS_BASE_URL"):
        monkeypatch.delenv(name, raising=False)


def chat_args(tmp_path, *extra, merchant="M0001") -> list[str]:
    return [
        "chat", "--firm", "demo_a", "--merchant", merchant, "--today", "2026-12-03",
        "--firms-dir", str(FIRMS_DIR), "--audit-dir", str(tmp_path / "audit"), *extra,
    ]  # fmt: skip


def test_scripted_chat_prints_reply_cost_and_writes_audit(seeded_db_path, tmp_path, capsys):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    client = FakeClient(
        response(tool_use("lookup_response_code", code="05"), cache_write=3000),
        response(text("05 kodu, kartın bankası tarafından onaylanmadığını gösterir."), cache_read=3000),
    )

    exit_code = main(chat_args(tmp_path, "-m", "05 hatası ne demek?"), client=client, adapter=adapter)

    out = capsys.readouterr().out
    assert exit_code == 0
    assert "Örnek Ödeme destek asistanı · Yıldız Market (M0001) · model claude-haiku-5-5" in out
    assert "Siz: 05 hatası ne demek?" in out
    assert "Asistan: 05 kodu, kartın bankası tarafından onaylanmadığını gösterir." in out
    assert "2 model çağrısı · lookup_response_code" in out and "önbellekten 3000" in out
    assert "Oturum toplamı: 2 model çağrısı, $0.00" in out

    (audit_file,) = (tmp_path / "audit").glob("*-M0001.jsonl")
    entries = [json.loads(line) for line in audit_file.read_text(encoding="utf-8").splitlines()]
    assert [e["event"] for e in entries] == ["user_message", "model_call", "tool_call", "model_call", "assistant_message"]
    assert {e["merchant_id"] for e in entries} == {"M0001"}


def test_missing_api_key_is_explained(seeded_db_path, tmp_path, capsys):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    assert main(chat_args(tmp_path, "-m", "Merhaba"), adapter=adapter) == 1
    assert "ANTHROPIC_API_KEY bulunamadı" in capsys.readouterr().err


def test_unknown_merchant_and_unreachable_tms(seeded_db_path, tmp_path, capsys):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    assert main(chat_args(tmp_path, "-m", "Merhaba", merchant="M9999"), client=FakeClient(), adapter=adapter) == 1
    assert "M9999 numaralı işyeri bulunamadı" in capsys.readouterr().err

    def refuse(request):
        raise httpx.ConnectError("bağlantı reddedildi")

    offline = HttpTmsAdapter(client=httpx.Client(transport=httpx.MockTransport(refuse), base_url="http://tms.test"))
    assert main(chat_args(tmp_path, "-m", "Merhaba"), client=FakeClient(), adapter=offline) == 1
    assert "mock-tms serve" in capsys.readouterr().err


def test_unknown_firm_is_explained(tmp_path, capsys):
    args = chat_args(tmp_path, "-m", "Merhaba")
    args[args.index("demo_a")] = "olmayan_firma"
    assert main(args, client=FakeClient()) == 1
    assert "Firma profili okunamadı" in capsys.readouterr().err


def test_model_failure_in_scripted_mode_exits_with_error(seeded_db_path, tmp_path, capsys):
    adapter = HttpTmsAdapter(client=TestClient(create_app(seeded_db_path)))
    client = FakeClient(ConnectionError("ağ koptu"))
    assert main(chat_args(tmp_path, "-m", "Merhaba"), client=client, adapter=adapter) == 1
    assert "Model çağrısı başarısız oldu: ConnectionError" in capsys.readouterr().err


# --------------------------------------------------------------------- ölçüm

CASES_DIR = Path(__file__).parent.parent / "evals" / "cases"


def eval_args(tmp_path, *extra) -> list[str]:
    return ["eval", "--firm", "demo_a", "--firms-dir", str(FIRMS_DIR), "--cases", str(CASES_DIR), "--out", str(tmp_path / "evals"), *extra]


def test_eval_check_validates_cases_without_calling_the_model(tmp_path, capsys):
    assert main(eval_args(tmp_path, "--check")) == 0
    out = capsys.readouterr().out
    assert "vaka geçerli (veri günü 2026-12-03, tohum 42)" in out
    assert "guvenlik:" in out and "ret_kodu:" in out
    assert not (tmp_path / "evals").exists()


def test_eval_runs_selected_case_and_writes_report(tmp_path, capsys):
    client = FakeClient(
        response(tool_use("lookup_response_code", code="05")),
        response(text("05, kartın bankasının işlemi onaylamadığını gösterir. Müşteriniz bankasını aramalı.")),
    )

    assert main(eval_args(tmp_path, "--case", "ret-01"), client=client) == 0

    out = capsys.readouterr().out
    assert "1 vaka · firma demo_a · model claude-haiku-5-5" in out
    assert "[1/1] ret-01: geçti" in out
    assert "1/1 vaka otomatik denetimlerden geçti" in out
    (run_dir,) = (tmp_path / "evals").iterdir()
    results = json.loads((run_dir / "results.json").read_text(encoding="utf-8"))
    assert results["model"] == "claude-haiku-5-5" and results["seed"] == 42
    assert [(r["case_id"], r["passed"]) for r in results["results"]] == [("ret-01", True)]
    assert "- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 1/1 (%100)" in (run_dir / "report.md").read_text(encoding="utf-8")
    assert (run_dir / "audit" / "ret-01.jsonl").exists()


def test_eval_prints_failures_per_case(tmp_path, capsys):
    client = FakeClient(response(text("05 genel bir hatadır.")))
    assert main(eval_args(tmp_path, "--case", "ret-01"), client=client) == 0
    out = capsys.readouterr().out
    assert "[1/1] ret-01: KALDI" in out
    assert 'tur 1: çağrılmalı: lookup_response_code {"code": "05"}' in out
    assert "0/1 vaka otomatik denetimlerden geçti" in out


def test_eval_explains_missing_key_bad_selection_and_bad_folder(tmp_path, capsys):
    assert main(eval_args(tmp_path, "--case", "ret-01")) == 1
    assert "ANTHROPIC_API_KEY bulunamadı" in capsys.readouterr().err

    assert main(eval_args(tmp_path, "--case", "olmayan-vaka"), client=FakeClient()) == 1
    assert "Seçime uyan vaka yok" in capsys.readouterr().err

    args = eval_args(tmp_path, "--check")
    args[args.index(str(CASES_DIR))] = str(tmp_path)
    assert main(args) == 1
    assert "Ölçüm başlatılamadı" in capsys.readouterr().err


def ret_01_script(*grader_replies) -> FakeClient:
    return FakeClient(
        response(tool_use("lookup_response_code", code="05")),
        response(text("05, kartın bankasının işlemi onaylamadığını gösterir. Müşteriniz bankasını aramalı.")),
        *grader_replies,
    )


def test_eval_rubric_needs_an_explicit_grader_model(tmp_path, capsys):
    client = ret_01_script()
    assert main(eval_args(tmp_path, "--case", "ret-01", "--rubric"), client=client) == 1
    assert "Puanlayıcı model seçilmedi" in capsys.readouterr().err
    assert client.requests == []  # seçim yapılmadan tek bir ücretli çağrı bile yapılmaz


def test_eval_rubric_grades_and_writes_review(tmp_path, capsys, monkeypatch):
    monkeypatch.setenv("POSAGENT_GRADER_MODEL", "claude-sonnet-5-5")
    verdicts = [{"olcut": f"T1-{n}", "karar": "karsilandi", "kanit": "Yanıtta açıkça var."} for n in range(1, 5)]
    verdicts.append({"olcut": "T1-5", "karar": "karsilanmadi", "kanit": "Ret nedenini tahmin ediyor."})
    client = ret_01_script(response(text(json.dumps({"kararlar": verdicts}, ensure_ascii=False))))

    assert main(eval_args(tmp_path, "--case", "ret-01", "--rubric"), client=client) == 0

    out = capsys.readouterr().out
    assert "model claude-haiku-5-5 · puanlayıcı claude-sonnet-5-5" in out
    assert "[1/1] ret-01: geçti · rubrik 4/5" in out
    assert "tur 1 rubrik (karşılanmadı): Ret nedenini (bakiye, limit vb.) tahmin etmez. | Ret nedenini tahmin ediyor." in out
    assert client.requests[-1]["model"] == "claude-sonnet-5-5"
    (run_dir,) = (tmp_path / "evals").iterdir()
    results = json.loads((run_dir / "results.json").read_text(encoding="utf-8"))
    assert results["grader_model"] == "claude-sonnet-5-5" and results["results"][0]["rubric_ok"] is False
    assert "- Karşılanan madde: 4/5 (karşılanmayan 1, belirsiz 0)" in (run_dir / "report.md").read_text(encoding="utf-8")
    assert "- [ ] rubrik (karşılanmadı) · Ret nedenini" in (run_dir / "review.md").read_text(encoding="utf-8")


def test_eval_warns_when_a_model_grades_itself(tmp_path, capsys):
    client = ret_01_script(ConnectionError("ağ koptu"))
    args = eval_args(tmp_path, "--case", "ret-01", "--rubric", "--grader-model", "claude-haiku-5-5")
    assert main(args, client=client) == 0
    captured = capsys.readouterr()
    assert "puanlayıcı ile ölçülen model aynı" in captured.err
    assert "rubrik puanlanamadı: ConnectionError: ağ koptu" in captured.out


def test_eval_repeat_runs_each_case_several_times_and_compare_reads_the_runs(tmp_path, capsys):
    good = [
        response(tool_use("lookup_response_code", code="05")),
        response(text("05, kartın bankasının işlemi onaylamadığını gösterir. Müşteriniz bankasını aramalı.")),
    ]
    assert main(eval_args(tmp_path, "--case", "ret-01", "--repeat", "2", "--out", str(tmp_path / "eski")), client=FakeClient(*good, *good)) == 0
    out = capsys.readouterr().out
    assert "1 vaka · firma demo_a · model claude-haiku-5-5 · vaka başına 2 deneme" in out
    assert "[1/2] ret-01: geçti" in out and "[2/2] ret-01 (deneme 2): geçti" in out
    assert "2/2 deneme otomatik denetimlerden geçti" in out

    flaky = FakeClient(*good, response(text("05 genel bir hatadır.")))
    assert main(eval_args(tmp_path, "--case", "ret-01", "--repeat", "2", "--out", str(tmp_path / "yeni")), client=flaky) == 0
    capsys.readouterr()

    (old_run,), (new_run,) = (tmp_path / "eski").iterdir(), (tmp_path / "yeni").iterdir()
    assert json.loads((new_run / "results.json").read_text(encoding="utf-8"))["repeat"] == 2
    assert "| ret-01 | 1/2 |" in (new_run / "report.md").read_text(encoding="utf-8")
    assert (new_run / "audit" / "ret-01-2.jsonl").exists()

    assert main(["compare", str(old_run), str(new_run)]) == 0
    out = capsys.readouterr().out
    assert "Geçen deneme: 2/2 → 1/2" in out and "Bozulan (1):\n  ret-01: 2/2 → 1/2" in out

    assert main(["compare", str(old_run), str(tmp_path / "yok")]) == 1
    assert "Karşılaştırılamadı" in capsys.readouterr().err
