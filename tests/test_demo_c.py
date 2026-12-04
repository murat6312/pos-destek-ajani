"""Üçüncü örnek firma: sistemi başvuru API'sine benzemeyen bir şirkete kurulum.

Firmanın API'si farklı biçimde konuşur (mock_tms/legacy.py); firms/demo_c/adapter.py onu ajanın
beklediği arayüze çevirir. Buradaki testler çevirinin kayıpsız olduğunu gösterir: araçlar iki
adaptörle aynı çıktıyı verir.
"""

import json
import shutil
from datetime import date, timedelta
from pathlib import Path

import pytest
from conftest import TEST_TODAY
from fakes import FakeClient, response, text
from fastapi.testclient import TestClient

from mock_tms.app import create_app
from mock_tms.legacy import create_legacy_app, money, parse_day, parse_money, rate, stamp
from posagent.adapters.base import TmsError
from posagent.adapters.contract import check_adapter
from posagent.adapters.loader import build_adapter
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.agent import Agent
from posagent.audit import AuditLog
from posagent.cli import main
from posagent.firm import load_profile
from posagent.prompts import firm_prompt
from posagent.setup_kit import check_firm
from posagent.tools import TOOL_DISABLED, ToolBox

FIRM_DIR = Path(__file__).parent.parent / "firms" / "demo_c"
TODAY = TEST_TODAY.isoformat()
YESTERDAY = (TEST_TODAY - timedelta(days=1)).isoformat()


@pytest.fixture(scope="module")
def profile():
    return load_profile(FIRM_DIR)


def firm_adapter(profile, db_path):
    return build_adapter(profile, client=TestClient(create_legacy_app(db_path)))


def toolbox(profile, adapter, merchant_id="M0001") -> ToolBox:
    return ToolBox(adapter, profile, merchant_id, AuditLog(None, session_id="t", merchant_id=merchant_id))


def run(box: ToolBox, name: str, **tool_input):
    result = box.execute(name, tool_input)
    return result.outcome, json.loads(result.content)


# ---------------------------------------------------------------- biçimler


def test_legacy_formats_round_trip():
    assert money(125000) == "1.250,00" and money(5) == "0,05" and money(123456789) == "1.234.567,89"
    assert parse_money("1.250,00") == 125000 and parse_money("0,05") == 5
    assert rate(189) == "1,89" and rate(2000) == "20,00"
    assert stamp("2026-12-03T09:42:10") == "03.12.2026 09:42:10" and stamp("2026-12-03") == "03.12.2026"
    assert stamp(None) is None and parse_day("03.12.2026") == date(2026, 12, 3)
    for broken in ("1250", "1.250,0", "bin lira", ""):
        with pytest.raises(ValueError):
            parse_money(broken)


def test_legacy_api_speaks_the_firms_own_shape(seeded_db_path):
    api = TestClient(create_legacy_app(seeded_db_path))
    merchant = api.get("/api/v2/uye-isyeri/M0001").json()
    assert set(merchant) == {
        "uyeIsyeriNo", "unvan", "sektor", "il", "komisyonOrani", "taksitKomisyonOrani", "valorGun", "aylikCihazUcreti",
    }  # fmt: skip
    assert "," in merchant["komisyonOrani"] and "," in merchant["aylikCihazUcreti"]
    sale = api.get("/api/v2/uye-isyeri/M0001/islemler", params={"tarih": "03.12.2026"}).json()[0]
    assert sale["durum"] in ("ONAY", "RED", "GERI_ALINDI", "IPTAL") and sale["zaman"].startswith("03.12.2026 ")
    assert "refunds" not in sale and "iadeler" not in sale  # iade bilgisi ayrı uçta

    missing = api.get("/api/v2/cihaz/PS999999")
    assert missing.status_code == 404 and missing.json() == {"hata": {"kod": "BULUNAMADI", "mesaj": "Terminal bulunamadı"}}
    assert api.get("/api/v2/uye-isyeri/M0001/islemler", params={"tarih": "2026-12-03"}).status_code == 422
    assert api.get("/api/v2/uye-isyeri/M0001/hakedis").status_code == 404  # firma hakediş sunmuyor


# ------------------------------------------------------------------ profil


def test_firm_folder_is_ready_and_lists_its_extras(profile):
    report = check_firm(FIRM_DIR)
    assert report.ready and report.adapter_error is None
    assert profile.adapter_path is not None and profile.disabled_tools == ("list_settlements",)
    assert len(profile.screen_messages) == 8 and {"R1", "R2"} <= set(profile.response_codes)
    assert profile.phone_hours == "Hafta içi 09:00-18:00" != profile.support_hours
    assert profile.branding.primary_color == "#00695C" and len(profile.branding.quick_replies) == 4
    # Firma hakediş kılavuzunu kendi durumuna göre yeniden yazmış.
    assert "görüntülenemez" in profile.guides["hakedis_valor"].body


def test_prompt_and_tools_follow_the_profile(profile, seeded_db_path):
    prompt = firm_prompt(profile)
    assert "erişimin yok: hakediş (ödeme) kayıtları." in prompt and "lookup_screen_message" in prompt
    assert "telefon hattı şu saatlerde yanıt verir: Hafta içi 09:00-18:00" in prompt
    box = toolbox(profile, firm_adapter(profile, seeded_db_path))
    names = [tool["name"] for tool in box.definitions()]
    assert "list_settlements" not in names and "lookup_screen_message" in names
    assert run(box, "list_settlements", date_from=TODAY, date_to=TODAY) == ("invalid", {"error": TOOL_DISABLED})


def test_screen_messages_are_found_as_merchants_describe_them(profile, seeded_db_path):
    box = toolbox(profile, firm_adapter(profile, seeded_db_path))
    for said, expected in (
        ("ekranda oturum süresi doldu yazıyor", "OTURUM SÜRESİ DOLDU"),
        ("MP-205 diye bir hata", "UYGULAMA KİLİTLENDİ"),
        ("kağıt yok diyor", "YAZICI KAĞIDI BİTTİ"),
        ("sunucuyla bağlantı kurulamadı", "SUNUCU İLE BAĞLANTI KURULAMADI"),
        ("günlük işlem limiti aşıldı", "GÜNLÜK İŞLEM LİMİTİ AŞILDI"),
    ):
        outcome, body = run(box, "lookup_screen_message", text=said)
        assert outcome == "ok" and body["found"] is True and body["matches"][0]["screen_text"] == expected, said
    assert run(box, "lookup_screen_message", text="SERTİFİKA DOĞRULANAMADI")[1]["found"] is False


# ----------------------------------------------------------------- adaptör


def test_adapter_meets_the_contract(profile, seeded_db_path):
    adapter = firm_adapter(profile, seeded_db_path)
    for merchant_id in ("M0001", "M0003", "M0009"):
        report = check_adapter(adapter, merchant_id, TEST_TODAY - timedelta(days=1), skip_tools=profile.disabled_tools)
        assert report.ok, report.problems


@pytest.mark.parametrize("merchant_id", ["M0001", "M0003", "M0004", "M0009", "M0012", "M0015"])
def test_tools_give_the_same_output_through_either_adapter(profile, seeded_db_path, merchant_id):
    """Çeviri kayıpsız: aynı veri, firmanın API'si ve adaptörü üzerinden de aynı araç çıktısını verir."""
    reference = toolbox(profile, HttpTmsAdapter(client=TestClient(create_app(seeded_db_path))), merchant_id)
    firm = toolbox(profile, firm_adapter(profile, seeded_db_path), merchant_id)

    overview = run(firm, "get_merchant_overview")
    assert overview == run(reference, "get_merchant_overview")
    for terminal in overview[1]["terminals"]:
        assert run(firm, "get_terminal_status", terminal_id=terminal["id"]) == run(
            reference, "get_terminal_status", terminal_id=terminal["id"]
        )
    for day in (TODAY, YESTERDAY, (TEST_TODAY - timedelta(days=5)).isoformat()):
        listed = run(firm, "list_transactions", date=day)
        assert listed == run(reference, "list_transactions", date=day)
        for row in listed[1]["transactions"][:5]:
            assert run(firm, "get_transaction", transaction_id=row["id"]) == run(
                reference, "get_transaction", transaction_id=row["id"]
            )
    first = overview[1]["terminals"][0]["id"]
    assert run(firm, "list_transactions", date=YESTERDAY, terminal_id=first) == run(
        reference, "list_transactions", date=YESTERDAY, terminal_id=first
    )


def test_screen_error_survives_the_translation(profile, seeded_db_path):
    box = toolbox(profile, firm_adapter(profile, seeded_db_path), "M0003")
    _, status = run(box, "get_terminal_status", terminal_id="PS000005")
    assert status["screen_error"]["response_code"] == "95"


def test_writes_and_their_refusals_match_the_reference(profile, writable_db_path, tmp_path):
    other = tmp_path / "ikinci.db"
    shutil.copy(writable_db_path, other)
    reference = toolbox(profile, HttpTmsAdapter(client=TestClient(create_app(writable_db_path))))
    firm = toolbox(profile, firm_adapter(profile, other))

    def both(name, **tool_input):
        result = run(firm, name, **tool_input)
        assert result == run(reference, name, **tool_input), name
        return result

    ticket = both("create_ticket", category="cihaz", summary="Uygulama kilitlendi, kilit kaldırılmalı.", priority="HIGH")
    assert ticket[1]["ticket_id"] == "TK000001" and ticket[1]["priority"] == "HIGH"

    sale = next(t for t in run(firm, "list_transactions", date=TODAY)[1]["transactions"] if t["amount_tl"] == 1250.0)
    too_much = both("create_refund_request", transaction_id=sale["id"], amount_tl=9999.0, reason="Ürün iade edildi")
    assert too_much[0] == "rejected" and "İade edilebilir tutar: 1250.00 TL" in too_much[1]["error"]
    firm.begin_turn()
    reference.begin_turn()
    created = both("create_refund_request", transaction_id=sale["id"], amount_tl=250.0, reason="Ürün iade edildi")
    assert created[0] == "ok" and created[1]["status"] == "PENDING_APPROVAL" and created[1]["amount_tl"] == 250.0
    assert both("list_transactions", date=TODAY)[1]["transactions"]  # açılan talep iki tarafta da aynı görünür

    request = firm.adapter.get_refund_request(created[1]["request_id"])
    assert request["merchant_id"] == "M0001" and request["amount_kurus"] == 25000 and request["decided_at"] is None


def test_adapter_reports_missing_records_and_unreachable_system(profile, seeded_db_path):
    adapter = firm_adapter(profile, seeded_db_path)
    for call in (lambda: adapter.get_merchant("M9999"), lambda: adapter.get_transaction("TX0"), lambda: adapter.get_refund_request("RR9")):
        with pytest.raises(TmsError) as missing:
            call()
        assert missing.value.status == 404
    with pytest.raises(TmsError) as unsupported:
        adapter.list_settlements("M0001", TEST_TODAY, TEST_TODAY)
    assert unsupported.value.status == 501

    unreachable = build_adapter(profile, base_url="http://127.0.0.1:9/api/v2")
    with pytest.raises(TmsError) as down:
        unreachable.get_merchant("M0001")
    assert down.value.status == 503


def test_live_check_command_runs_the_contract_against_the_firm_system(profile, seeded_db_path, capsys):
    adapter = firm_adapter(profile, seeded_db_path)
    code = main(["firm", "check", "demo_c", "--live", "--merchant", "M0001", "--date", YESTERDAY], adapter=adapter)
    out = capsys.readouterr().out
    assert code == 0 and "Sonuç: adaptör sözleşmeye uyuyor." in out and "list_settlements" not in out.split("Adaptör sözleşme denetimi:")[1]
    assert main(["firm", "check", "demo_c", "--live"], adapter=adapter) == 1  # işyeri numarası verilmedi


def test_code_and_screen_lookups_find_each_others_records(profile, seeded_db_path):
    """İşyeri ekran yazısının yalnızca kodunu ya da firma kodunu yazı gibi aktarabilir; iki arama da bulur."""
    box = toolbox(profile, firm_adapter(profile, seeded_db_path))

    outcome, by_code = run(box, "lookup_response_code", code="mp-610")
    assert outcome == "ok" and by_code["found"] is True and "ekran mesajı kataloğunda" in by_code["note"]
    assert [m["screen_text"] for m in by_code["screen_messages"]] == ["GÜNLÜK İŞLEM LİMİTİ AŞILDI"]

    said_as = (("R1", "R1"), ("R1 hatası", "R1"), ("hata kodu r2", "R2"), ("hata 95", "95"), ("BANKA RED: 51", "51"), ("RED: 5", "05"))
    for said, code in said_as:
        outcome, by_text = run(box, "lookup_screen_message", text=said)
        assert outcome == "ok" and by_text["found"] is True and by_text["response_code"]["code"] == code
        assert by_text["response_code"]["meaning"] == profile.response_codes[code]["meaning"]

    # Cümle içindeki sayı kod sayılmaz; bilinmeyen kod ve yazı yine bilinmez kalır.
    assert run(box, "lookup_screen_message", text="3 kez denedim olmadı")[1]["found"] is False
    assert run(box, "lookup_screen_message", text="R9 hatası")[1]["found"] is False
    assert run(box, "lookup_response_code", code="MP-999")[1]["found"] is False
    # Katalogda yazı olarak bulunan kayıt önceliklidir.
    assert "matches" in run(box, "lookup_screen_message", text="MP-610")[1]


def test_disabled_tool_rule_points_at_the_firms_own_route(profile):
    prompt = firm_prompt(profile)
    assert "önce o konunun kılavuzunu get_guide ile aç" in prompt and "hakediş (ödeme) kayıtları" in prompt
    assert "soru sormadan ve başka bir araca geçmeden" in prompt


def test_partly_remembered_screen_text_gets_unconfirmed_candidates(profile, seeded_db_path):
    """Yazının bir parçası eşleşme sayılmaz; araç aday kayıtları 'kesin değil' uyarısıyla döndürür."""
    box = toolbox(profile, firm_adapter(profile, seeded_db_path))

    for said, expected in (
        ("güncelleme lazım", ["GÜNCELLEME GEREKLİ"]),
        ("limit aşıldı", ["GÜNLÜK İŞLEM LİMİTİ AŞILDI"]),
        ("kilitlendi mi ne", ["UYGULAMA KİLİTLENDİ"]),
    ):
        outcome, output = run(box, "lookup_screen_message", text=said)
        assert outcome == "ok" and output["found"] is False and "matches" not in output
        assert [match["screen_text"] for match in output["possible_matches"]] == expected
        # Aday kaydın tamamı döner: model eksik kalan anlamı genel kılavuzdan tamamlamasın.
        assert output["possible_matches"][0]["merchant_action"] and "kesin değil" in output["message"]

    # Yalnızca her yazıda geçebilecek sözcükleri paylaşan aktarım için aday da çıkmaz.
    for vague in ("işlem yapılamıyor", "ekranda hata var", "cihaz uyarı veriyor"):
        output = run(box, "lookup_screen_message", text=vague)[1]
        assert output["found"] is False and "possible_matches" not in output

    # Aday yazıyla yeniden arayınca kayıt bulunur.
    assert run(box, "lookup_screen_message", text="GÜNCELLEME GEREKLİ")[1]["matches"][0]["resolved_by"] == "isyeri"


def test_message_resembling_a_screen_text_reminds_the_model_of_the_catalog(profile, seeded_db_path):
    """İşyeri yazıyı 'ekranda yazıyor' demeden aktarsa da model firmanın kaydına yönlendirilir."""

    def turn(said):
        box = toolbox(profile, firm_adapter(profile, seeded_db_path))
        agent = Agent(FakeClient(response(text("Tamam."))), "claude-haiku-5-5", box, merchant_name="Yıldız Market", today=TEST_TODAY)
        agent.reply(said)
        return agent

    agent = turn("Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor.")
    assert [message["role"] for message in agent.messages] == ["user", "system", "assistant"]
    note = agent.messages[1]["content"]
    # Notta yalnızca yazı vardır; anlamı ve yapılacak şey araçtan okunur.
    assert '"GÜNCELLEME GEREKLİ"' in note and "lookup_screen_message" in note and "Wi-Fi" not in note
    assert {"event": "screen_hint", "texts": ["GÜNCELLEME GEREKLİ"]}.items() <= agent.audit.entries[1].items()

    # Sözcüklerinin çoğu geçen yazı da, yalnızca ayırt edici bir sözcüğü geçen yazı da aday olur.
    agent = turn("Sabah cihaz yeniden giriş yapmamı istiyor, bir de limit aşıldı dedi.")
    assert agent.audit.entries[1]["texts"] == ["OTURUM SÜRESİ DOLDU", "GÜNLÜK İŞLEM LİMİTİ AŞILDI"]

    # Hiçbir yazıya benzemeyen mesajda not eklenmez.
    assert [m["role"] for m in turn("Cumartesi öğlen sizi telefonla arayabilir miyim?").messages] == ["user", "assistant"]

