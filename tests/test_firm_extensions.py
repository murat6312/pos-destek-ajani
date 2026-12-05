"""Firmaya göre değişen isteğe bağlı parçalar: ekran mesajı kataloğu, kapatılan araçlar, telefon saatleri,
görünüm ayarları, firma adaptörü ve adaptör sözleşme denetimi."""

import json
import shutil
from datetime import timedelta
from pathlib import Path

import pytest
from conftest import TEST_TODAY
from fastapi.testclient import TestClient

from mock_tms.app import create_app
from posagent.adapters.base import TmsError
from posagent.adapters.contract import (
    MISSING_ID,
    TERMINAL_ROW,
    TRANSACTION,
    Field,
    check_adapter,
    check_record,
    render_contract_report,
)
from posagent.adapters.loader import build_adapter
from posagent.adapters.tms_http import HttpTmsAdapter
from posagent.audit import AuditLog
from posagent.firm import OPTIONAL_TOOLS, load_profile
from posagent.prompts import firm_prompt
from posagent.screen import ScreenMessage, find_screen_messages, load_screen_messages, normalize
from posagent.tools import TOOL_DISABLED, TOOL_NAMES, UNKNOWN_SCREEN_MESSAGE, ToolBox

DEMO_FIRM = Path(__file__).parent.parent / "firms" / "demo_a"
TODAY = TEST_TODAY.isoformat()

CATALOG = """\
- text: "BAĞLANTI KURULAMADI"
  aliases: ["E-102", "Sunucuya ulaşılamıyor"]
  where: "Satış sırasında"
  meaning: Cihaz bankaya ulaşamadı.
  merchant_action: Cihazı kapatıp açın.
  resolved_by: isyeri
- text: "KART BİLGİLERİ OKUNAMADI"
  meaning: Kartın çipi okunamadı.
  merchant_action: Kartı çıkarıp yeniden takın.
  resolved_by: isyeri
- text: "HATA 12"
  meaning: Yazıcı kapağı açık.
  merchant_action: Kapağı kapatın.
  resolved_by: isyeri
"""


def make_firm(tmp_path, *, profile_extra: str = "", catalog: str | None = None, adapter: str | None = None) -> Path:
    firm_dir = tmp_path / "deneme"
    shutil.copytree(DEMO_FIRM, firm_dir)
    if profile_extra:
        with (firm_dir / "profile.yaml").open("a", encoding="utf-8") as f:
            f.write("\n" + profile_extra)
    if catalog is not None:
        (firm_dir / "screen_messages.yaml").write_text(catalog, encoding="utf-8")
    if adapter is not None:
        (firm_dir / "adapter.py").write_text(adapter, encoding="utf-8")
    return firm_dir


def make_toolbox(db_path, firm_dir, merchant_id="M0001") -> ToolBox:
    adapter = HttpTmsAdapter(client=TestClient(create_app(db_path)))
    audit = AuditLog(None, session_id="test", merchant_id=merchant_id)
    return ToolBox(adapter, load_profile(firm_dir), merchant_id, audit)


def run(toolbox: ToolBox, name: str, **tool_input):
    result = toolbox.execute(name, tool_input)
    return result, json.loads(result.content)


# ------------------------------------------------------------ ekran mesajları


def test_normalize_folds_turkish_letters_case_and_punctuation():
    assert normalize("  BAĞLANTI   Kurulamadı!! ") == "baglanti kurulamadi"
    assert normalize("Şifre-İPTAL (E-102)") == "sifre iptal e 102"


def test_catalog_is_loaded_with_optional_fields(tmp_path):
    messages = load_screen_messages(make_firm(tmp_path, catalog=CATALOG))
    assert [message.text for message in messages] == ["BAĞLANTI KURULAMADI", "KART BİLGİLERİ OKUNAMADI", "HATA 12"]
    assert messages[0].aliases == ("E-102", "Sunucuya ulaşılamıyor") and messages[0].where == "Satış sırasında"
    assert messages[1].aliases == () and messages[1].where == ""


def test_firm_without_a_catalog_has_no_screen_messages(tmp_path):
    assert load_screen_messages(make_firm(tmp_path)) == ()


@pytest.mark.parametrize(
    ("catalog", "expected"),
    [
        ("text: tek kayıt\n", "liste halinde"),
        ("- yalnızca metin\n", "1. kayıt"),
        ("- text: A1\n  meaning: x\n  resolved_by: isyeri\n", "eksik alan: merchant_action"),
        ("- text: A1\n  meaning: x\n  merchant_action: y\n  resolved_by: isyeri\n  aliases: tek\n", "'aliases' liste"),
        ("- text: '!!!'\n  meaning: x\n  merchant_action: y\n  resolved_by: isyeri\n", "harf ya da rakam"),
        (
            "- text: Hata 12\n  meaning: x\n  merchant_action: y\n  resolved_by: isyeri\n"
            "- text: HATA-12\n  meaning: x\n  merchant_action: y\n  resolved_by: isyeri\n",
            "birden çok kez",
        ),
    ],
)
def test_broken_catalog_is_rejected_with_the_reason(tmp_path, catalog, expected):
    with pytest.raises(ValueError, match=expected):
        load_screen_messages(make_firm(tmp_path, catalog=catalog))


def _catalog(tmp_path) -> tuple[ScreenMessage, ...]:
    return load_screen_messages(make_firm(tmp_path, catalog=CATALOG))


def test_message_is_found_inside_a_sentence(tmp_path):
    found = find_screen_messages(_catalog(tmp_path), "Satış yaparken ekranda bağlantı kurulamadı yazıyor")
    assert [message.text for message in found] == ["BAĞLANTI KURULAMADI"]


def test_message_is_found_by_alias_and_by_approximate_wording(tmp_path):
    catalog = _catalog(tmp_path)
    assert find_screen_messages(catalog, "e-102 hatası veriyor")[0].text == "BAĞLANTI KURULAMADI"
    # İşyeri yazıyı yaklaşık hatırlar: "bilgisi okunamıyor".
    assert find_screen_messages(catalog, "kart bilgisi okunamıyor diyor")[0].text == "KART BİLGİLERİ OKUNAMADI"


def test_short_message_needs_every_word(tmp_path):
    catalog = _catalog(tmp_path)
    assert find_screen_messages(catalog, "ekranda hata var") == []  # "HATA 12" değil
    assert find_screen_messages(catalog, "hata 12 yazıyor")[0].text == "HATA 12"


def test_unrelated_text_matches_nothing(tmp_path):
    catalog = _catalog(tmp_path)
    assert find_screen_messages(catalog, "PARAMETRE YÜKLENİYOR") == []
    assert find_screen_messages(catalog, "  ") == []


def test_best_match_comes_first_and_the_list_is_limited():
    def message(text):
        return ScreenMessage(text=text, meaning="m", merchant_action="a", resolved_by="isyeri")

    catalog = (message("İŞLEM TAMAMLANAMADI TEKRAR DENEYİN"), message("İŞLEM TAMAMLANAMADI"), message("İŞLEM İPTAL EDİLDİ"))
    found = find_screen_messages(catalog, "işlem tamamlanamadı tekrar", limit=2)
    assert [item.text for item in found] == ["İŞLEM TAMAMLANAMADI", "İŞLEM TAMAMLANAMADI TEKRAR DENEYİN"]
    assert [item.text for item in find_screen_messages(catalog, "işlem tamamlanamadı tekrar", limit=1)] == ["İŞLEM TAMAMLANAMADI"]
    # Uzun yazının yarısı tutuyorsa eşleşme sayılmaz.
    assert [item.text for item in find_screen_messages(catalog, "işlem tamamlanamadı")] == ["İŞLEM TAMAMLANAMADI"]


def test_short_phrase_matches_whole_words_only(tmp_path):
    """Kısa bir yazı ("HATA 12") başka bir sayının ya da sözcüğün içinde geçti diye eşleşmez."""
    catalog = _catalog(tmp_path)
    assert [item.text for item in find_screen_messages(catalog, "ekranda hata 12 yazıyor")] == ["HATA 12"]
    assert find_screen_messages(catalog, "ekranda hata 123 yazıyor") == []
    assert find_screen_messages(catalog, "e-1020 diye bir şey çıktı") == []
    assert [item.text for item in find_screen_messages(catalog, "E-102 çıktı")] == ["BAĞLANTI KURULAMADI"]


# -------------------------------------------------------------------- profil


def test_phone_hours_default_to_support_hours(tmp_path):
    profile = load_profile(make_firm(tmp_path))
    assert profile.support_phone_hours == "" and profile.phone_hours == profile.support_hours


def test_profile_reads_the_optional_settings(tmp_path):
    extra = (
        'support_phone_hours: "Her gün 08:00-22:00"\n'
        "disabled_tools: [list_settlements]\n"
        "branding:\n"
        '  primary_color: "#1B5E20"\n'
        "  welcome: Merhaba, size nasıl yardımcı olabilirim?\n"
        "  quick_replies: [Cihazım işlem almıyor, Gün sonu alamıyorum]\n"
    )
    profile = load_profile(make_firm(tmp_path, profile_extra=extra, catalog=CATALOG, adapter="x = 1\n"))
    assert profile.phone_hours == "Her gün 08:00-22:00"
    assert profile.disabled_tools == ("list_settlements",)
    assert profile.branding.primary_color == "#1B5E20"
    assert profile.branding.welcome == "Merhaba, size nasıl yardımcı olabilirim?"
    assert profile.branding.quick_replies == ("Cihazım işlem almıyor", "Gün sonu alamıyorum")
    assert len(profile.screen_messages) == 3
    assert profile.adapter_path is not None and profile.adapter_path.name == "adapter.py"


def test_demo_firm_uses_the_defaults():
    profile = load_profile(DEMO_FIRM)
    assert profile.disabled_tools == () and profile.screen_messages == () and profile.adapter_path is None
    assert profile.branding.primary_color == "" and profile.branding.quick_replies == ()


@pytest.mark.parametrize(
    ("extra", "expected"),
    [
        ("disabled_tools: [create_ticket]\n", "disabled_tools"),  # destek kaydı kapatılamaz
        ("disabled_tools: list_settlements\n", "disabled_tools"),
        ("branding: yeşil\n", "branding"),
        ('branding:\n  primary_color: "yeşil"\n', "primary_color"),
        ("branding:\n  logo: a.png\n", "bilinmeyen alan: logo"),
        ("branding:\n  quick_replies: [a, b, c, d, e, f, g]\n", "quick_replies"),
        (f"branding:\n  quick_replies: ['{'x' * 61}']\n", "quick_replies"),
        (f"branding:\n  welcome: '{'x' * 301}'\n", "welcome"),
    ],
)
def test_broken_optional_settings_are_rejected(tmp_path, extra, expected):
    with pytest.raises(ValueError, match=expected):
        load_profile(make_firm(tmp_path, profile_extra=extra))


def test_only_data_tools_can_be_disabled():
    """İşyeri bilgisi, bilgi tabanı ve destek kaydı olmadan birinci seviye destek verilemez."""
    assert set(OPTIONAL_TOOLS) < set(TOOL_NAMES)
    for name in ("get_merchant_overview", "lookup_response_code", "get_guide", "create_ticket"):
        assert name not in OPTIONAL_TOOLS


# --------------------------------------------------------------------- istem


def test_prompt_says_the_phone_keeps_support_hours_by_default():
    prompt = firm_prompt(load_profile(DEMO_FIRM))
    assert "telefon hattı da aynı saatlerde yanıt verir" in prompt
    assert "Acil durumlar için" not in prompt  # eski cümle: gece aranabilecek bir hat varmış gibi okunuyordu
    assert "lookup_screen_message" not in prompt and "erişimin yok" not in prompt


def test_prompt_states_separate_phone_hours(tmp_path):
    profile = load_profile(make_firm(tmp_path, profile_extra='support_phone_hours: "Her gün 08:00-22:00"\n'))
    assert "telefon hattı şu saatlerde yanıt verir: Her gün 08:00-22:00" in firm_prompt(profile)


def test_prompt_gets_the_screen_rule_only_with_a_catalog(tmp_path):
    assert "lookup_screen_message" in firm_prompt(load_profile(make_firm(tmp_path, catalog=CATALOG)))


def test_prompt_names_what_the_agent_cannot_see(tmp_path):
    extra = "disabled_tools: [list_settlements, create_refund_request]\n"
    prompt = firm_prompt(load_profile(make_firm(tmp_path, profile_extra=extra)))
    assert "erişimin yok: hakediş (ödeme) kayıtları, iade talebi oluşturma." in prompt


# -------------------------------------------------------------------- araçlar


def test_screen_error_carries_the_code_the_device_shows(seeded_db_path):
    """Gün sonu alamayan cihaz ekranda 95 gösterir; kod serbest metinde kalınca model onu söylemiyordu."""
    toolbox = make_toolbox(seeded_db_path, DEMO_FIRM, "M0003")
    _, status = run(toolbox, "get_terminal_status", terminal_id="PS000005")
    assert status["screen_error"]["response_code"] == "95"
    assert status["screen_error"]["name"] == toolbox.profile.response_codes["95"]["meaning"]
    assert "fault_response_code" not in status


def test_healthy_terminal_has_no_screen_error(seeded_db_path):
    _, status = run(make_toolbox(seeded_db_path, DEMO_FIRM), "get_terminal_status", terminal_id="PS000001")
    assert "screen_error" not in status and "fault_response_code" not in status
    _, overview = run(make_toolbox(seeded_db_path, DEMO_FIRM), "get_merchant_overview")
    assert all("screen_error" not in terminal for terminal in overview["terminals"])


def test_screen_message_tool_exists_only_with_a_catalog(seeded_db_path, tmp_path):
    without = make_toolbox(seeded_db_path, DEMO_FIRM)
    assert "lookup_screen_message" not in [tool["name"] for tool in without.definitions()]
    result, body = run(without, "lookup_screen_message", text="bağlantı kurulamadı")
    assert result.outcome == "invalid" and "araç yok" in body["error"]

    with_catalog = make_toolbox(seeded_db_path, make_firm(tmp_path, catalog=CATALOG))
    assert [tool["name"] for tool in with_catalog.definitions()][-1] == "lookup_screen_message"
    assert {tool["name"] for tool in with_catalog.definitions()} == set(TOOL_NAMES)


def test_screen_message_lookup_returns_meaning_and_action(seeded_db_path, tmp_path):
    toolbox = make_toolbox(seeded_db_path, make_firm(tmp_path, catalog=CATALOG))
    result, body = run(toolbox, "lookup_screen_message", text="ekranda baglanti kurulamadi yaziyor")
    assert result.outcome == "ok" and body["found"] is True
    assert body["matches"] == [
        {
            "screen_text": "BAĞLANTI KURULAMADI",
            "where": "Satış sırasında",
            "meaning": "Cihaz bankaya ulaşamadı.",
            "merchant_action": "Cihazı kapatıp açın.",
            "resolved_by": "isyeri",
        }
    ]
    assert "missed" not in toolbox.audit.entries[-1]


def test_unknown_screen_message_is_reported_and_marked_in_the_audit_log(seeded_db_path, tmp_path):
    """Katalogda olmayan yazı firmanın bilgi eksiğidir; denetim kaydındaki işaret eksik raporunu besler."""
    toolbox = make_toolbox(seeded_db_path, make_firm(tmp_path, catalog=CATALOG))
    result, body = run(toolbox, "lookup_screen_message", text="PARAMETRE YÜKLENİYOR")
    assert result.outcome == "ok" and body == {"text": "PARAMETRE YÜKLENİYOR", "found": False, "message": UNKNOWN_SCREEN_MESSAGE}
    assert toolbox.audit.entries[-1]["missed"] is True

    run(toolbox, "lookup_response_code", code="ZZ")
    assert toolbox.audit.entries[-1]["missed"] is True
    run(toolbox, "lookup_response_code", code="05")
    assert "missed" not in toolbox.audit.entries[-1]


def test_disabled_tool_is_neither_offered_nor_run(seeded_db_path, tmp_path):
    firm_dir = make_firm(tmp_path, profile_extra="disabled_tools: [list_settlements, create_refund_request]\n")
    toolbox = make_toolbox(seeded_db_path, firm_dir)
    names = [tool["name"] for tool in toolbox.definitions()]
    assert "list_settlements" not in names and "create_refund_request" not in names
    assert "list_transactions" in names and "create_ticket" in names

    result, body = run(toolbox, "list_settlements", date_from=TODAY, date_to=TODAY)
    assert result.outcome == "invalid" and body["error"] == TOOL_DISABLED
    assert toolbox.audit.entries[-1]["outcome"] == "invalid"


def test_transactions_skip_the_payout_lookup_when_settlements_are_disabled(seeded_db_path, tmp_path):
    """Hakediş kayıtları kapalıyken işlem listesi ödeme gününü hakediş çağrısıyla aramaz."""
    yesterday = (TEST_TODAY - timedelta(days=1)).isoformat()
    _, with_settlements = run(make_toolbox(seeded_db_path, DEMO_FIRM), "list_transactions", date=yesterday)
    assert "day_settlement" in with_settlements

    firm_dir = make_firm(tmp_path, profile_extra="disabled_tools: [list_settlements]\n")
    _, without = run(make_toolbox(seeded_db_path, firm_dir), "list_transactions", date=yesterday)
    assert "day_settlement" not in without and without["count"] == with_settlements["count"]


# ------------------------------------------------------------ firma adaptörü

ADAPTER = """\
from posagent.adapters.tms_http import HttpTmsAdapter


class Wrapped(HttpTmsAdapter):
    marker = "firma adaptörü"


def create_adapter(base_url, *, client=None):
    return Wrapped(base_url, client=client)
"""


def test_reference_adapter_is_used_without_an_adapter_file(seeded_db_path):
    adapter = build_adapter(load_profile(DEMO_FIRM), client=TestClient(create_app(seeded_db_path)))
    assert type(adapter) is HttpTmsAdapter and adapter.get_merchant("M0001")["id"] == "M0001"


def test_firm_adapter_file_is_loaded(seeded_db_path, tmp_path):
    profile = load_profile(make_firm(tmp_path, adapter=ADAPTER))
    adapter = build_adapter(profile, client=TestClient(create_app(seeded_db_path)))
    assert adapter.marker == "firma adaptörü" and adapter.get_merchant("M0001")["id"] == "M0001"


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("x = 1\n", "create_adapter"),
        ("def create_adapter(:\n", "yüklenemedi"),
        ("def create_adapter(base_url, *, client=None):\n    raise RuntimeError('anahtar yok')\n", "anahtar yok"),
    ],
)
def test_broken_adapter_file_is_reported(tmp_path, source, expected):
    with pytest.raises(ValueError, match=expected):
        build_adapter(load_profile(make_firm(tmp_path, adapter=source)))


# ------------------------------------------------------- sözleşme denetimi


def reference_adapter(db_path) -> HttpTmsAdapter:
    return HttpTmsAdapter(client=TestClient(create_app(db_path)))


def test_reference_adapter_meets_the_contract(seeded_db_path):
    report = check_adapter(reference_adapter(seeded_db_path), "M0001", TEST_TODAY)
    assert report.ok, report.problems
    assert report.checked[0] == "get_merchant" and any(item.startswith("list_settlements") for item in report.checked)
    assert "Sonuç: adaptör sözleşmeye uyuyor." in render_contract_report(report)


def test_contract_check_writes_nothing_unless_asked(writable_db_path):
    adapter = reference_adapter(writable_db_path)
    assert not any(item.startswith("create_ticket") for item in check_adapter(adapter, "M0001", TEST_TODAY).checked)
    report = check_adapter(adapter, "M0001", TEST_TODAY, write_ticket=True)
    assert report.ok and report.checked[-1].startswith("create_ticket: ")


def test_record_problems_name_the_field():
    row = {"id": "T1", "model": 7, "connection_type": "GPRS", "status": "AÇIK", "battery_pct": True}
    problems = check_record(row, TERMINAL_ROW, "list_terminals[T1]")
    assert problems == [
        "list_terminals[T1]: 'model' str olmalı, int geldi (7)",
        "list_terminals[T1]: 'status' değeri 'AÇIK'; beklenen: ONLINE, OFFLINE, LOCKED",
        "list_terminals[T1]: 'battery_pct' int olmalı, bool geldi (True)",
        "list_terminals[T1]: 'fault_code' alanı yok",
    ]
    assert check_record("metin", TERMINAL_ROW, "x") == ["x: sözlük bekleniyordu, str geldi"]


def test_optional_field_may_be_missing_but_not_mistyped():
    spec = (Field("fault_response_code", nullable=True, optional=True),)
    assert check_record({}, spec, "t") == []
    assert check_record({"fault_response_code": None}, spec, "t") == []
    assert check_record({"fault_response_code": 95}, spec, "t") == ["t: 'fault_response_code' str olmalı, int geldi (95)"]


def test_dates_and_card_numbers_are_checked(seeded_db_path):
    adapter = reference_adapter(seeded_db_path)
    row = dict(adapter.list_transactions("M0001", TEST_TODAY)[0])
    assert check_record(row, TRANSACTION, "t") == []
    row["ts"] = "03.12.2026 09:42"
    row["business_date"] = "03.12.2026"
    row["card_scheme"] = "4111 1111 1111 1111"
    assert check_record(row, TRANSACTION, "t") == [
        "t: 'ts' YYYY-AA-GGTSS:DD:SS biçiminde olmalı ('03.12.2026 09:42')",
        "t: 'business_date' YYYY-AA-GG biçiminde olmalı ('03.12.2026')",
        "t: 'card_scheme' alanı kart numarasına benzeyen bir değer taşıyor; adaptör maskelemeli",
    ]


class _Broken:
    """Başvuru adaptörünü sarar; seçilen çağrıları bozar."""

    def __init__(self, inner, **overrides):
        self._inner = inner
        self._overrides = overrides

    def __getattr__(self, name):
        return self._overrides.get(name) or getattr(self._inner, name)


def test_contract_check_reports_what_an_adapter_gets_wrong(seeded_db_path):
    inner = reference_adapter(seeded_db_path)

    def list_transactions(merchant_id, on, terminal_id=None):
        rows = inner.list_transactions(merchant_id, on, terminal_id)
        return [{**row, "amount_kurus": row["amount_kurus"] / 100, "card_last4": "41"} for row in rows[:1]]

    def get_terminal_status(terminal_id):
        if terminal_id == MISSING_ID:
            return {}  # 404 yerine boş kayıt: yetki denetimi "bulunamadı"yı ayırt edemez
        return {**inner.get_terminal_status(terminal_id), "merchant_id": "M9999"}

    def list_settlements(merchant_id, date_from, date_to):
        raise KeyError("payout")

    broken = _Broken(
        inner, list_transactions=list_transactions, get_terminal_status=get_terminal_status, list_settlements=list_settlements
    )
    report = check_adapter(broken, "M0001", TEST_TODAY)
    text = "\n".join(report.problems)
    assert not report.ok
    assert "'amount_kurus' int olmalı, float geldi" in text
    assert "'card_last4' dört rakam olmalı ('41')" in text
    assert "get_terminal_status[PS000001]: 'merchant_id' 'M0001' olmalı ('M9999')" in text
    assert "get_terminal_status: var olmayan kayıt için TmsError(404) beklenir, hata fırlamadı" in text
    assert "list_settlements: adaptör TmsError dışında bir hata fırlattı (KeyError: 'payout')" in text
    assert "Sonuç: adaptör sözleşmeye uymuyor." in render_contract_report(report)


def test_contract_check_stops_when_the_merchant_cannot_be_read(seeded_db_path):
    report = check_adapter(reference_adapter(seeded_db_path), "M9999", TEST_TODAY)
    assert report.problems == ["get_merchant: istek başarısız (404: İşyeri bulunamadı)"] and report.checked == []


def test_contract_check_skips_disabled_tools_and_notes_empty_days(seeded_db_path):
    adapter = reference_adapter(seeded_db_path)
    report = check_adapter(adapter, "M0001", TEST_TODAY, skip_tools=("list_settlements", "get_transaction"))
    assert report.ok and not any("list_settlements" in item or "get_transaction" in item for item in report.checked)

    empty_day = check_adapter(adapter, "M0001", TEST_TODAY + timedelta(days=200))
    assert empty_day.ok and any("işlem yok" in note for note in empty_day.notes)


def test_wrong_status_for_a_missing_record_is_a_problem(seeded_db_path):
    inner = reference_adapter(seeded_db_path)

    def get_transaction(transaction_id):
        if transaction_id == MISSING_ID:
            raise TmsError(500, "beklenmeyen hata")
        return inner.get_transaction(transaction_id)

    report = check_adapter(_Broken(inner, get_transaction=get_transaction), "M0001", TEST_TODAY)
    assert report.problems == ["get_transaction: var olmayan kayıt için TmsError(404) beklenir, 500 geldi"]


# ------------------------------------------------- ticari koşulları tutmayan firma

NO_TERMS = "disabled_tools: [list_settlements]\ncommercial_terms: false\n"


def test_profile_reads_whether_the_firm_holds_commercial_terms(tmp_path):
    assert load_profile(DEMO_FIRM).commercial_terms is True
    assert load_profile(make_firm(tmp_path, profile_extra=NO_TERMS)).commercial_terms is False


@pytest.mark.parametrize(
    ("extra", "expected"),
    [
        ("commercial_terms: hayir\n", "commercial_terms"),
        ("commercial_terms: false\n", "list_settlements de kapatılmalı"),  # valör olmadan hakediş açıklanamaz
    ],
)
def test_profile_rejects_inconsistent_commercial_terms(tmp_path, extra, expected):
    with pytest.raises(ValueError, match=expected):
        load_profile(make_firm(tmp_path, profile_extra=extra))


def test_overview_leaves_out_terms_the_firm_does_not_hold(seeded_db_path, tmp_path):
    """Oranı banka belirliyorsa işyeri bilgisinde komisyon, valör ve cihaz bedeli hiç görünmez."""
    toolbox = make_toolbox(seeded_db_path, make_firm(tmp_path, profile_extra=NO_TERMS))
    _, overview = run(toolbox, "get_merchant_overview")
    assert set(overview["merchant"]) == {"id", "name", "sector", "city"} and overview["merchant"]["name"] == "Yıldız Market"
    assert len(overview["terminals"]) == 2

    described = next(tool["description"] for tool in toolbox.definitions() if tool["name"] == "get_merchant_overview")
    assert "bu kurulumda tutulmaz" in described and "komisyon/valör soruyorsa" not in described
    usual = make_toolbox(seeded_db_path, DEMO_FIRM).definitions()[0]["description"]
    assert "komisyon/valör soruyorsa bunu çağır" in usual


def test_prompt_says_the_terms_are_not_held(tmp_path):
    prompt = firm_prompt(load_profile(make_firm(tmp_path, profile_extra=NO_TERMS)))
    assert "erişimin yok: hakediş (ödeme) kayıtları, işyerinin komisyon oranı, valörü ve cihaz bedeli." in prompt
    assert "komisyon oranı, valörü ve cihaz bedeli" not in firm_prompt(load_profile(DEMO_FIRM))


def test_contract_check_does_not_ask_for_terms_the_firm_does_not_hold(seeded_db_path):
    inner = reference_adapter(seeded_db_path)

    def get_merchant(merchant_id):
        row = inner.get_merchant(merchant_id)
        return {key: row[key] for key in ("id", "name", "sector", "city")}

    bare = _Broken(inner, get_merchant=get_merchant)
    assert check_adapter(bare, "M0001", TEST_TODAY, skip_tools=("list_settlements",), commercial_terms=False).ok
    asked = check_adapter(bare, "M0001", TEST_TODAY, skip_tools=("list_settlements",))
    assert "get_merchant: 'commission_rate_bps' alanı yok" in asked.problems


# ------------------------------------------------- iade talebi aracı kapalı firma


def test_prompt_drops_the_refund_request_steps_when_the_tool_is_off(tmp_path):
    """Uzun iade kuralı istemde kalınca model, araç kapalıyken de iade talebi açmayı önerdi."""
    off = firm_prompt(load_profile(make_firm(tmp_path, profile_extra="disabled_tools: [create_refund_request]\n")))
    assert "iade talebi de oluşturamazsın" in off and "talep açabileceğini söyleme" in off
    assert "create_refund_request çağır" not in off and "void_possible" not in off

    usual = firm_prompt(load_profile(DEMO_FIRM))
    assert "yalnızca iade talebi oluşturabilirsin" in usual and "create_refund_request çağır" in usual
    assert "iade talebi de oluşturamazsın" not in usual


# ------------------------------------------------- aynı sayıyı taşıyan harfli kodlar

LETTERED_CODES = """\
"P05": {meaning: İstek hatalı, detail: Ödeme uygulamasına giden istek eksik., merchant_action: Yeniden deneyin., resolved_by: isyeri, retry: true}
"O105": {meaning: Oturum süresi doldu, detail: Yeniden giriş gerekir., merchant_action: Yeniden giriş yapın., resolved_by: isyeri, retry: true}
"105": {meaning: Bağlantı kurulamadı, detail: Bankaya ulaşılamadı., merchant_action: Bağlantıyı kontrol edin., resolved_by: isyeri, retry: true}
"""


def lettered_firm(tmp_path) -> Path:
    firm_dir = make_firm(tmp_path)
    (firm_dir / "response_codes.yaml").write_text(LETTERED_CODES, encoding="utf-8")
    return firm_dir


def test_bare_number_lists_lettered_codes_with_the_same_number(seeded_db_path, tmp_path):
    toolbox = make_toolbox(seeded_db_path, lettered_firm(tmp_path))

    _, bank = run(toolbox, "lookup_response_code", code="5")
    assert bank["code"] == "05" and bank["found"] is True
    assert bank["same_number_codes"] == [{"code": "P05", "meaning": "İstek hatalı"}]
    assert "tek bir anlamı kesin diye söyleme" in bank["same_number_note"]

    _, firm_code = run(toolbox, "lookup_response_code", code="105")
    assert [twin["code"] for twin in firm_code["same_number_codes"]] == ["O105"]

    # Harfiyle söylenen kod belirsiz değildir.
    _, lettered = run(toolbox, "lookup_response_code", code="p05")
    assert lettered["meaning"] == "İstek hatalı" and "same_number_codes" not in lettered

    # Benzeri olmayan sayı ve tabloda olmayan sayı.
    _, plain = run(toolbox, "lookup_response_code", code="51")
    assert "same_number_codes" not in plain


def test_screen_lookup_that_lands_on_a_code_carries_the_same_note(seeded_db_path, tmp_path):
    firm_dir = lettered_firm(tmp_path)
    (firm_dir / "screen_messages.yaml").write_text(
        "- {text: KAĞIT YOK, meaning: Rulo bitti., merchant_action: Ruloyu değiştirin., resolved_by: isyeri}\n",
        encoding="utf-8",
    )
    _, found = run(make_toolbox(seeded_db_path, firm_dir), "lookup_screen_message", text="5 hatası")
    assert found["response_code"]["code"] == "05"
    assert found["response_code"]["same_number_codes"] == [{"code": "P05", "meaning": "İstek hatalı"}]


def test_firms_without_lettered_codes_see_no_change(seeded_db_path):
    _, plain = run(make_toolbox(seeded_db_path, DEMO_FIRM), "lookup_response_code", code="05")
    assert set(plain) == {"code", "found", "meaning", "detail", "merchant_action", "resolved_by", "retry"}
