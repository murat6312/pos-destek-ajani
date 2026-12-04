"""Firma kurulum seti: klasör üretme ve denetleme."""

import pytest

from posagent.cli import main
from posagent.firm import load_profile
from posagent.setup_kit import PLACEHOLDER, check_firm, init_firm, render_report


def fill(firm_dir) -> None:
    """Şablondaki bütün DOLDURUN işaretlerini bir değerle değiştirir."""
    for path in [firm_dir / "profile.yaml", *(firm_dir / "knowledge").glob("*.md")]:
        path.write_text(path.read_text(encoding="utf-8").replace(PLACEHOLDER, "4 saat"), encoding="utf-8")


def test_init_creates_a_loadable_firm_folder(tmp_path):
    firm_dir = init_firm(tmp_path, "yeni_firma", "Yeni Firma")

    assert firm_dir == tmp_path / "yeni_firma"
    assert {p.relative_to(firm_dir).as_posix() for p in firm_dir.rglob("*") if p.is_file()} == {
        "KURULUM.md", "profile.yaml", "response_codes.yaml", "knowledge/cihaz_modelleri.md", "knowledge/firma_kurallari.md",
        "scenarios.yaml", "evals/_dataset.json", "evals/ornek.json", "screen_messages.yaml", "adapter.py.ornek",
    }  # fmt: skip
    assert "posagent firm check yeni_firma" in (firm_dir / "KURULUM.md").read_text(encoding="utf-8")
    assert "{{" not in "".join(p.read_text(encoding="utf-8") for p in firm_dir.rglob("*") if p.is_file())

    profile = load_profile(firm_dir)
    assert profile.name == "Yeni Firma"
    assert profile.guides["cihaz_modelleri"].title == "Yeni Firma cihaz modelleri ve menü yolları"
    assert "05" in profile.response_codes  # çekirdek kodlar gelir; şablon kod dosyası boştur
    # İsteğe bağlı parçalar açıklama satırı olarak durur; doldurulana kadar hiçbiri etkin değildir.
    assert profile.screen_messages == () and profile.disabled_tools == () and profile.adapter_path is None
    assert profile.phone_hours == profile.support_hours and profile.branding.quick_replies == ()


def test_adapter_skeleton_becomes_a_working_adapter_file_when_renamed(tmp_path):
    from posagent.adapters.loader import build_adapter

    firm_dir = init_firm(tmp_path, "yeni_firma", "Yeni Firma")
    fill(firm_dir)
    (firm_dir / "adapter.py.ornek").rename(firm_dir / "adapter.py")

    report = check_firm(firm_dir)
    assert report.ready and report.adapter_error is None
    assert "Firma adaptörü (adapter.py): var, kurulabiliyor" in render_report(report, "yeni_firma")
    adapter = build_adapter(report.profile)
    with pytest.raises(NotImplementedError):  # iskelet: işlevler firmaya göre doldurulacak
        adapter.get_merchant("M0001")


def test_template_optional_settings_load_once_uncommented(tmp_path):
    firm_dir = init_firm(tmp_path, "yeni_firma", "Yeni Firma")
    fill(firm_dir)
    path = firm_dir / "profile.yaml"
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("# support_phone_hours:"))
    optional = [line[2:] for line in lines[start:] if line.startswith(("# support_phone_hours:", "# disabled_tools:", "# commercial_terms:", "# branding:", "#   "))]
    path.write_text(chr(10).join(lines[:start] + optional), encoding="utf-8")

    profile = load_profile(firm_dir)
    assert profile.phone_hours == "Hafta içi 09:00-18:00"
    assert profile.disabled_tools == ("list_settlements",) and profile.commercial_terms is False
    assert profile.branding.primary_color == "#00695C" and len(profile.branding.quick_replies) == 2


@pytest.mark.parametrize("key", ["Yeni", "1firma", "yeni-firma", "_private", "a/b", ""])
def test_init_rejects_bad_folder_names(tmp_path, key):
    with pytest.raises(ValueError, match="Klasör adı"):
        init_firm(tmp_path, key, "Yeni Firma")


def test_init_never_overwrites_an_existing_folder(tmp_path):
    init_firm(tmp_path, "yeni_firma", "Yeni Firma")
    (tmp_path / "yeni_firma" / "profile.yaml").write_text("name: Emek verilmiş profil", encoding="utf-8")
    with pytest.raises(ValueError, match="zaten var"):
        init_firm(tmp_path, "yeni_firma", "Başka Ad")
    assert (tmp_path / "yeni_firma" / "profile.yaml").read_text(encoding="utf-8") == "name: Emek verilmiş profil"


def test_fresh_folder_is_not_ready_until_placeholders_are_filled(tmp_path):
    firm_dir = init_firm(tmp_path, "yeni_firma", "Yeni Firma")

    report = check_firm(firm_dir)
    assert not report.ready and report.error is None
    assert "profile.yaml:6" in report.unfilled and "knowledge/firma_kurallari.md:3" in report.unfilled
    # Açıklama satırları ve kurulum listesi sayılmaz: yalnızca ajanın okuduğu içerik.
    assert not any(place.startswith(("KURULUM.md", "response_codes.yaml", "profile.yaml:2")) for place in report.unfilled)
    assert "Sonuç: hazır değil" in render_report(report, "yeni_firma")

    fill(firm_dir)
    report = check_firm(firm_dir)
    assert report.ready and report.unfilled == []
    assert "Sonuç: kullanıma hazır." in render_report(report, "yeni_firma")


def test_check_shows_what_the_firm_adds_and_overrides(tmp_path):
    firm_dir = init_firm(tmp_path, "yeni_firma", "Yeni Firma")
    fill(firm_dir)
    (firm_dir / "knowledge" / "baglanti.md").write_text("# Bağlantı (çift SIM)\n\nÖnce ikinci SIM hattına geçin.", encoding="utf-8")
    (firm_dir / "knowledge" / "z_raporu.md").write_text("# Z raporu alınamıyor\n\nAdımlar.", encoding="utf-8")
    (firm_dir / "response_codes.yaml").write_text(
        '"N7":\n  meaning: Firma kodu\n  detail: Açıklama.\n  merchant_action: Destek hattını arayın.\n'
        "  resolved_by: odeme_kurulusu\n  retry: false\n"
        '"58":\n  meaning: Terminal tanımı eksik\n  detail: Açıklama.\n  merchant_action: Parametre yükleyin.\n'
        "  resolved_by: isyeri\n  retry: true\n",
        encoding="utf-8",
    )

    report = check_firm(firm_dir)

    assert report.ready
    assert report.added_guides == ["cihaz_modelleri", "firma_kurallari", "z_raporu"]
    assert report.overridden_guides == ["baglanti"]
    assert report.added_codes == ["N7"] and report.overridden_codes == ["58"]
    assert len(report.core_guides) == 12 and report.core_code_count == 54
    text = render_report(report, "yeni_firma")
    assert "Kılavuzlar: 15 (çekirdek 12)" in text and "çekirdektekini değiştiren: baglanti" in text
    assert "Yanıt kodları: 55 (çekirdek 54)" in text and "firmanın eklediği: N7" in text
    # Denetimin gösterdiği, ajanın gerçekten yükleyeceği içeriktir.
    profile = load_profile(firm_dir)
    assert profile.guides["baglanti"].title == "Bağlantı (çift SIM)"
    assert profile.response_codes["58"]["retry"] is True


@pytest.mark.parametrize(
    ("damage", "message"),
    [
        (lambda d: (d / "profile.yaml").unlink(), "bulunamadı"),
        (lambda d: (d / "profile.yaml").write_text("name: Yeni Firma", encoding="utf-8"), "eksik alan: support_phone"),
        (lambda d: (d / "knowledge" / "not.md").write_text("Başlıksız kılavuz", encoding="utf-8"), "ilk satır"),
        (lambda d: (d / "response_codes.yaml").write_text('"N7":\n  meaning: Eksik kayıt\n', encoding="utf-8"), "N7 kodunda eksik alan"),
        (lambda d: (d / "response_codes.yaml").write_text("5:\n  meaning: Tırnaksız\n", encoding="utf-8"), "tırnak içinde"),
    ],
)
def test_check_explains_a_broken_folder(tmp_path, damage, message):
    firm_dir = init_firm(tmp_path, "yeni_firma", "Yeni Firma")
    fill(firm_dir)
    damage(firm_dir)

    report = check_firm(firm_dir)

    assert not report.ready and message in report.error
    assert render_report(report, "yeni_firma").startswith("Firma klasörü yüklenemedi:")


def test_the_example_firm_in_the_repo_is_ready(firms_dir):
    report = check_firm(firms_dir / "demo_a")
    assert report.ready, report.unfilled or report.error
    assert report.added_guides == ["cihaz_modelleri", "firma_kurallari"]


def test_firm_commands(tmp_path, capsys):
    firms = ["--firms-dir", str(tmp_path)]

    assert main(["firm", "init", "yeni_firma", "--name", "Yeni Firma", *firms]) == 0
    assert "KURULUM.md" in capsys.readouterr().out

    assert main(["firm", "check", "yeni_firma", *firms]) == 1
    out = capsys.readouterr().out
    assert "Firma: Yeni Firma (yeni_firma)" in out and "Doldurulmamış yer: 18" in out

    fill(tmp_path / "yeni_firma")
    assert main(["firm", "check", "yeni_firma", *firms]) == 0
    assert "Sonuç: kullanıma hazır." in capsys.readouterr().out

    assert main(["firm", "init", "yeni_firma", "--name", "Yeni Firma", *firms]) == 1
    assert "zaten var" in capsys.readouterr().err
    assert main(["firm", "check", "olmayan", *firms]) == 1
    assert "Firma klasörü yüklenemedi" in capsys.readouterr().err
