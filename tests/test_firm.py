from pathlib import Path

import pytest

from mock_tms.seed import DECLINE_CODES
from posagent.firm import load_guides, load_profile, load_response_codes

DEMO_FIRM = Path(__file__).parent.parent / "firms" / "demo_a"

CORE_TOPICS = {
    "baglanti", "gun_sonu", "yazici", "kart_okuma", "batarya_sarj", "guvenlik_kilidi",
    "yazilim_parametre", "zaman_asimi_ters_islem", "iptal_iade", "hakedis_valor",
    "taksit_komisyon", "itiraz_chargeback",
}


def test_core_response_codes():
    codes = load_response_codes()
    assert len(codes) >= 30
    assert all(isinstance(code, str) and len(code) == 2 for code in codes)
    assert codes["05"]["resolved_by"] == "kart_sahibi" and codes["05"]["retry"] is False
    assert {entry["resolved_by"] for entry in codes.values()} <= {
        "kart_sahibi", "kart_bankasi", "isyeri", "odeme_kurulusu"
    }


def test_every_decline_code_in_the_synthetic_data_is_documented():
    codes = load_response_codes()
    assert set(DECLINE_CODES) <= set(codes)
    assert "95" in codes  # gün sonu mutabakat hatası, terminal arıza metninde geçiyor


def test_core_guides():
    guides = load_guides()
    assert set(guides) == CORE_TOPICS
    assert guides["gun_sonu"].title == "Gün sonu alınamıyor"
    assert all(len(guide.body) > 200 for guide in guides.values())


def test_demo_firm_profile_adds_its_own_guides():
    profile = load_profile(DEMO_FIRM)
    assert profile.key == "demo_a" and profile.name == "Örnek Ödeme"
    assert profile.tms_base_url.startswith("http://127.0.0.1")
    assert set(profile.guides) == CORE_TOPICS | {"cihaz_modelleri", "firma_kurallari"}
    assert "05" in profile.response_codes


def write_firm(tmp_path: Path, *, profile: str | None = None, codes: str | None = None, guides: dict | None = None):
    firm = tmp_path / "firma_x"
    (firm / "knowledge").mkdir(parents=True)
    if profile is None:
        profile = 'name: Firma X\nsupport_phone: "0850 111 11 11"\nsupport_hours: "7/24"\ntms_base_url: "http://x.test"\n'
    (firm / "profile.yaml").write_text(profile, encoding="utf-8")
    if codes is not None:
        (firm / "response_codes.yaml").write_text(codes, encoding="utf-8")
    for name, text in (guides or {}).items():
        (firm / "knowledge" / f"{name}.md").write_text(text, encoding="utf-8")
    return firm


def test_firm_files_override_and_extend_the_core(tmp_path):
    codes = """
"05":
  meaning: Onaylanmadı
  detail: Firma X açıklaması
  merchant_action: Firma X yönlendirmesi
  resolved_by: kart_sahibi
  retry: false
"X1":
  meaning: Firma X'e özel kod
  detail: Cihaz lisansı dolmuş
  merchant_action: Destek kaydı açılmalı
  resolved_by: odeme_kurulusu
  retry: false
"""
    guides = {"iptal_iade": "# Firma X iade kuralları\nYalnızca tam iade yapılır.", "kasa_entegrasyonu": "# Kasa\nKablo..."}
    profile = load_profile(write_firm(tmp_path, codes=codes, guides=guides))

    assert profile.response_codes["05"]["detail"] == "Firma X açıklaması"
    assert profile.response_codes["X1"]["meaning"] == "Firma X'e özel kod"
    assert profile.response_codes["51"]["meaning"].startswith("Yetersiz")  # çekirdek kayıt duruyor
    assert profile.guides["iptal_iade"].title == "Firma X iade kuralları"
    assert "kasa_entegrasyonu" in profile.guides and "gun_sonu" in profile.guides


@pytest.mark.parametrize(
    "codes, message",
    [
        ("05:\n  meaning: a\n  detail: b\n  merchant_action: c\n  resolved_by: isyeri\n  retry: false\n", "tırnak"),
        ('"05":\n  meaning: a\n', "eksik alan"),
    ],
)
def test_invalid_response_code_files_are_rejected(tmp_path, codes, message):
    with pytest.raises(ValueError, match=message):
        load_profile(write_firm(tmp_path, codes=codes))


def test_invalid_profiles_and_guides_are_rejected(tmp_path):
    with pytest.raises(ValueError, match="eksik alan: support_hours, tms_base_url"):
        load_profile(write_firm(tmp_path, profile='name: Firma X\nsupport_phone: "1"\n'))
    with pytest.raises(ValueError, match="bulunamadı"):
        load_profile(tmp_path / "olmayan_firma")
    with pytest.raises(ValueError, match="Başlık"):
        load_profile(write_firm(tmp_path / "b", guides={"bozuk": "başlıksız metin"}))


def test_demo_merchants_are_optional(tmp_path):
    assert load_profile(DEMO_FIRM).demo_merchants[:2] == ("M0001", "M0002")
    firm_dir = tmp_path / "sade"
    firm_dir.mkdir()
    (firm_dir / "profile.yaml").write_text(
        'name: Sade\nsupport_phone: "0850"\nsupport_hours: "7/24"\ntms_base_url: "http://x"\n', encoding="utf-8"
    )
    assert load_profile(firm_dir).demo_merchants == ()
