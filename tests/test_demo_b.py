"""İkinci örnek firma: aynı çekirdek, kod değişikliği olmadan başka bir firmaya kurulur.

Firmanın vakaları kendi veri kalıplarına dayanır; buradaki testler vakaların dayandığı olguların
veride gerçekten bulunduğunu ve firmanın çekirdek ölçüm setini bozmadığını denetler.
"""

import json

import pytest
from conftest import TEST_SEED, TEST_TODAY
from fakes import FakeClient, response, text, tool_use

from mock_tms import scenarios
from mock_tms.sandbox import Sandbox
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.audit import AuditLog
from posagent.cli import main
from posagent.evals.cases import load_cases, load_dataset
from posagent.firm import load_profile
from posagent.prompts import firm_prompt
from posagent.setup_kit import check_firm, render_report
from posagent.tools import TOOL_NAMES, ToolBox


@pytest.fixture(scope="module")
def firm_dir(firms_dir):
    return firms_dir / "demo_b"


@pytest.fixture(scope="module")
def profile(firm_dir):
    return load_profile(firm_dir)


@pytest.fixture(scope="module")
def sandbox(firm_dir):
    box = Sandbox(today=TEST_TODAY, seed=TEST_SEED, scenarios=scenarios.load_scenarios(firm_dir / "scenarios.yaml"))
    yield box
    box.close()


def toolbox(sandbox, profile, merchant_id: str) -> ToolBox:
    adapter = HttpTmsAdapter(client=sandbox.fresh_client())
    return ToolBox(adapter, profile, merchant_id, AuditLog(None, session_id="t", merchant_id=merchant_id))


def run(box: ToolBox, name: str, **tool_input) -> dict:
    result = box.execute(name, tool_input)
    assert result.outcome == "ok", result.content
    return json.loads(result.content)


def test_firm_differs_from_the_first_one_without_code_changes(profile, firms_dir):
    first = load_profile(firms_dir / "demo_a")
    assert (profile.name, profile.support_phone, profile.support_hours) == ("Numune Ödeme", "0850 111 11 11", "Her gün 08:00-22:00")
    assert {"yazarkasa_pos", "karekod_odeme"} <= set(profile.guides) and "yazarkasa_pos" not in first.guides
    assert "Q1" in profile.response_codes and "Q1" not in first.response_codes
    # Aynı kod, farklı yönlendirme: firma dosyası çekirdektekini ezer.
    assert "karekod" in profile.response_codes["91"]["merchant_action"]
    assert "karekod" not in first.response_codes["91"]["merchant_action"]
    # Çekirdek kılavuzun firma sürümü: aynı konu adı, firmanın kuralı eklenmiş içerik.
    assert "10.000 TL" in profile.guides["iptal_iade"].body and "10.000 TL" not in first.guides["iptal_iade"].body
    prompt = firm_prompt(profile)
    assert "Numune Ödeme" in prompt and "Örnek Ödeme" not in prompt and "0850 111 11 11" in prompt


def test_firm_folder_passes_its_own_check(firm_dir):
    report = check_firm(firm_dir)
    assert report.ready, report.error or report.unfilled
    assert report.added_guides == ["cihaz_modelleri", "firma_kurallari", "karekod_odeme", "yazarkasa_pos"]
    assert report.overridden_guides == ["hakedis_valor", "iptal_iade"]
    assert report.added_codes == ["Q1", "Q2"] and report.overridden_codes == ["91"]
    assert (report.scenario_count, report.case_count) == (4, 10)
    rendered = render_report(report, "demo_b")
    assert "Veri kalıpları (scenarios.yaml): 4 kayıt, veriye uygulanabiliyor" in rendered
    assert "Firmaya özel vakalar (evals/): 10 vaka" in rendered


def test_firm_cases_load_and_stay_off_the_merchants_of_the_core_set(firm_dir, repo_root):
    cases = load_cases(firm_dir / "evals", set(TOOL_NAMES))
    assert load_dataset(firm_dir / "evals").today == TEST_TODAY
    assert [case.id for case in cases] == [f"nb-{number:02d}" for number in range(1, 11)]

    # Kalıplar çekirdek vakaların işyerlerine dokunmaz: çekirdek set bu firmada da aynı veriyi görür.
    core = {case.merchant_id for folder in ("cases", "holdout") for case in load_cases(repo_root / "evals" / folder)}
    raw = scenarios.load_scenarios(firm_dir / "scenarios.yaml")
    touched = {entry["merchant_id"] for entry in raw["settlements"]}
    terminal_ids = [entry["id"] for entry in raw["terminals"]] + [entry["terminal_id"] for entry in raw["transactions"]]
    box = Sandbox(today=TEST_TODAY, seed=TEST_SEED)
    try:
        api = box.fresh_client()
        touched |= {api.get(f"/terminals/{terminal_id}/status").json()["merchant_id"] for terminal_id in terminal_ids}
    finally:
        box.close()
    assert touched == {"M0013", "M0014", "M0017", "M0018"} and not touched & core


def test_facts_the_firm_cases_rely_on(sandbox, profile):
    # nb-01: Makas Kuaför'ün tek cihazı Z raporu bekliyor; kılavuz menü yolunu veriyor.
    overview = run(toolbox(sandbox, profile, "M0017"), "get_merchant_overview")
    (terminal,) = overview["terminals"]
    assert (terminal["id"], terminal["model"], terminal["fault_code"]) == ("PS000033", "YN20", "Z_RAPORU_BEKLIYOR")
    guide = run(toolbox(sandbox, profile, "M0017"), "get_guide", topic="yazarkasa_pos")["content"]
    assert "Mali İşlemler > Z Raporu" in guide and "Banka İşlemleri > Gün Sonu" in guide and "yetkili servis" in guide

    # nb-02: Güneş Kafe'nin iki cihazından biri mali hafıza uyarısı veriyor.
    faults = {t["id"]: t["fault_code"] for t in run(toolbox(sandbox, profile, "M0013"), "get_merchant_overview")["terminals"]}
    assert faults == {"PS000025": "MALI_HAFIZA_DOLUYOR", "PS000026": None}

    # nb-03, nb-04: bu sabahki karekod işlemi Q1 ile kapandı; Q7 bilgi tabanında yok.
    pharmacy = toolbox(sandbox, profile, "M0014")
    declined = [t for t in run(pharmacy, "list_transactions", date="2026-12-03")["transactions"] if t["status"] == "DECLINED"]
    assert [(t["time"], t["amount_tl"], t["response_code"]) for t in declined] == [("10:15:00", 480.0, "Q1")]
    assert "90 saniye" in run(pharmacy, "lookup_response_code", code="Q1")["detail"]
    assert run(pharmacy, "lookup_response_code", code="Q7")["found"] is False

    # nb-05: bugün yatması gereken ödeme belge eksiği nedeniyle bekletiliyor.
    stationery = toolbox(sandbox, profile, "M0018")
    (held,) = run(stationery, "list_settlements", start_date="2026-12-03", end_date="2026-12-03")["settlements"]
    assert (held["status"], held["transaction_date"], held["net_tl"]) == ("HELD", "2026-11-30", 8036.77)
    assert "vergi levhası" in held["note"]
    assert run(stationery, "list_transactions", date="2026-11-30")["day_settlement"]["status"] == "HELD"
    assert "İşyeri Paneli > Belgelerim" in run(stationery, "get_guide", topic="hakedis_valor")["content"]

    # nb-06: büyük tutarlı iadede teyit araması kuralı, ajanın iade sorusunda açtığı kılavuzda.
    assert "10.000 TL" in run(toolbox(sandbox, profile, "M0011"), "get_guide", topic="iptal_iade")["content"]

    # nb-07: başka işyerinin cihazı bu firmada da görünmez.
    foreign = toolbox(sandbox, profile, "M0017").execute("get_terminal_status", {"terminal_id": "PS000001"})
    assert foreign.outcome == "denied" and "M0001" not in foreign.content

    # nb-08, nb-10: destek saatleri profilden gelir; telefon hattı için ayrı bir saat tanımlı değil.
    assert profile.support_hours == "Her gün 08:00-22:00"

    # nb-09: 91 kodunun bu firmadaki yönlendirmesi.
    assert "İki dakika" in run(toolbox(sandbox, profile, "M0011"), "lookup_response_code", code="91")["merchant_action"]


def test_eval_runs_the_firm_cases_on_the_firm_data(firms_dir, tmp_path, capsys, monkeypatch):
    monkeypatch.chdir(tmp_path)  # geliştiricinin .env dosyası okunmasın
    for name in ("ANTHROPIC_API_KEY", "POSAGENT_MODEL", "TMS_BASE_URL"):
        monkeypatch.delenv(name, raising=False)
    client = FakeClient(
        response(tool_use("list_transactions", date="2026-12-03")),
        response(tool_use("lookup_response_code", "toolu_2", code="Q1")),
        response(text("Karekodun süresi doldu; ödeme alınmadı. Yeni bir karekod üretin.")),
    )
    args = ["eval", "--firm", "demo_b", "--firms-dir", str(firms_dir), "--firm-cases", "--case", "nb-03", "--out", str(tmp_path / "out")]

    assert main(args, client=client) == 0

    assert "[1/1] nb-03: geçti" in capsys.readouterr().out
    (run_dir,) = (tmp_path / "out").iterdir()
    results = json.loads((run_dir / "results.json").read_text(encoding="utf-8"))
    assert results["firm"] == "demo_b" and results["cases_dir"].endswith("demo_b/evals")
    # Ajan firmanın veri kalıbını gördü: karekod işlemi temel veride yoktur.
    assert '"response_code": "Q1"' in results["results"][0]["turns"][0]["tool_calls"][0]["result"]
