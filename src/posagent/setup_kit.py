"""Firma kurulum seti: firma klasörünü üretir ve denetler.

    uv run posagent firm init yeni_firma --name "Yeni Firma"
    uv run posagent firm check yeni_firma

`init` şablon klasörünü kopyalar; doldurulacak yerler DOLDURUN ile işaretlidir.
`check` klasörün yüklenebildiğini, doldurulmamış yer kalmadığını ve firmanın
çekirdek bilgiye ne eklediğini, neyi değiştirdiğini gösterir. İsteğe bağlı parçaları da özetler:
ekran mesajı kataloğu, kapatılan araçlar, firma adaptörü, görünüm ayarları ve gözden geçirilmeyi
bekleyen öğrenme taslağı. Firmanın veri kalıpları
(`scenarios.yaml`) ve kendi ölçüm vakaları (`evals/`) varsa bunları da dener: kalıplar
sentetik veriye uygulanabiliyor mu, vakaların işyerleri veride var mı.
"""

import re
import shutil
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .adapters.loader import build_adapter
from .firm import CORE_KNOWLEDGE_DIR, FirmProfile, _read_guides, _read_response_codes, load_profile
from .screen import SCREEN_MESSAGES_FILE

TEMPLATE_DIR = Path(__file__).parent / "firm_template"
PLACEHOLDER = "DOLDURUN"
_KEY = re.compile(r"[a-z][a-z0-9_]*")
_TEXT_SUFFIXES = {".yaml", ".md", ".ornek"}
DRAFT_DIR = "taslak"  # `firm learn` çıktısı; ajan okumaz


def init_firm(firms_dir: Path, key: str, name: str) -> Path:
    """Şablondan `firms_dir/key` klasörünü üretir ve yolunu döndürür."""
    if not _KEY.fullmatch(key):
        raise ValueError("Klasör adı küçük harfle başlamalı; yalnızca küçük harf, rakam ve alt çizgi içerebilir.")
    target = firms_dir / key
    if target.exists():
        raise ValueError(f"{target} zaten var.")
    shutil.copytree(TEMPLATE_DIR, target)
    for path in target.rglob("*"):
        if path.suffix in _TEXT_SUFFIXES:
            text = path.read_text(encoding="utf-8")
            path.write_text(text.replace("{{FIRMA_ADI}}", name).replace("{{FIRMA_KLASORU}}", key), encoding="utf-8")
    return target


@dataclass
class FirmReport:
    profile: FirmProfile | None = None
    error: str | None = None  # klasör yüklenemediyse nedeni
    core_guides: list[str] = field(default_factory=list)
    added_guides: list[str] = field(default_factory=list)
    overridden_guides: list[str] = field(default_factory=list)
    core_code_count: int = 0
    added_codes: list[str] = field(default_factory=list)
    overridden_codes: list[str] = field(default_factory=list)
    unfilled: list[str] = field(default_factory=list)  # "dosya:satır" biçiminde
    scenario_count: int | None = None  # scenarios.yaml yoksa None
    case_count: int | None = None  # evals/ klasörü yoksa None
    adapter_error: str | None = None  # adapter.py var ama kurulamıyorsa nedeni
    draft_files: list[str] = field(default_factory=list)  # taslak/ altında bekleyen dosyalar

    @property
    def ready(self) -> bool:
        return self.error is None and not self.unfilled and self.adapter_error is None


def check_firm(firm_dir: Path) -> FirmReport:
    report = FirmReport()
    try:
        report.profile = load_profile(firm_dir)
    except ValueError as exc:
        report.error = str(exc)
        return report

    core_guides = _read_guides(CORE_KNOWLEDGE_DIR / "guides")
    firm_guides = _read_guides(firm_dir / "knowledge") if (firm_dir / "knowledge").is_dir() else {}
    report.core_guides = sorted(core_guides)
    report.added_guides = sorted(set(firm_guides) - set(core_guides))
    report.overridden_guides = sorted(set(firm_guides) & set(core_guides))

    core_codes = _read_response_codes(CORE_KNOWLEDGE_DIR / "response_codes.yaml")
    codes_path = firm_dir / "response_codes.yaml"
    firm_codes = _read_response_codes(codes_path) if codes_path.exists() else {}
    report.core_code_count = len(core_codes)
    report.added_codes = sorted(set(firm_codes) - set(core_codes))
    report.overridden_codes = sorted(set(firm_codes) & set(core_codes))

    # Ajanın okuduğu dosyalar: profil, kodlar, ekran mesajları ve kılavuzlar. Kurulum listesi (KURULUM.md)
    # ve öğrenme taslağı (taslak/) denetlenmez.
    read_by_agent = [
        firm_dir / "profile.yaml",
        codes_path,
        firm_dir / SCREEN_MESSAGES_FILE,
        *sorted((firm_dir / "knowledge").glob("*.md")),
    ]
    for path in read_by_agent:
        if not path.exists():
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            is_comment = path.suffix == ".yaml" and line.lstrip().startswith("#")
            if PLACEHOLDER in line and not is_comment:
                report.unfilled.append(f"{path.relative_to(firm_dir).as_posix()}:{number}")
    if report.profile.adapter_path is not None:
        try:
            build_adapter(report.profile)  # yalnızca kurar; firma sistemine istek atmaz
        except ValueError as exc:
            report.adapter_error = str(exc)
    draft_dir = firm_dir / DRAFT_DIR
    if draft_dir.is_dir():
        report.draft_files = sorted(p.relative_to(draft_dir).as_posix() for p in draft_dir.rglob("*") if p.is_file())
    try:
        _check_test_assets(firm_dir, report)
    except ValueError as exc:
        report.error = str(exc)
    return report


def _check_test_assets(firm_dir: Path, report: FirmReport) -> None:
    """Firmaya özel veri kalıplarını ve vakaları, ölçümün yapacağı gibi sentetik veriye karşı dener."""
    # Sahte sistem yalnızca burada ve ölçümde gerekir; ajan çalışırken yüklenmez.
    from mock_tms import scenarios as firm_scenarios
    from mock_tms.sandbox import Sandbox

    from .evals.cases import load_cases, load_dataset
    from .tools import TOOL_NAMES

    scenarios_path = firm_dir / firm_scenarios.SCENARIOS_FILE
    scenarios = firm_scenarios.load_scenarios(scenarios_path) if scenarios_path.exists() else None
    if scenarios is not None:
        report.scenario_count = firm_scenarios.count(scenarios)

    cases, today, seed = [], date.today(), 42
    cases_dir = firm_dir / "evals"
    if cases_dir.is_dir():
        dataset = load_dataset(cases_dir)
        today, seed = dataset.today, dataset.seed
        cases = load_cases(cases_dir, set(TOOL_NAMES))
        report.case_count = len(cases)
    if not scenarios and not cases:
        return

    sandbox = Sandbox(today=today, seed=seed, scenarios=scenarios)  # kalıplar burada uygulanır
    try:
        api = sandbox.fresh_client()
        merchant_ids = sorted({case.merchant_id for case in cases})
        unknown = [merchant_id for merchant_id in merchant_ids if api.get(f"/merchants/{merchant_id}").status_code == 404]
    finally:
        sandbox.close()
    if unknown:
        raise ValueError(f"evals: veride olmayan işyeri: {', '.join(unknown)}")


def render_report(report: FirmReport, key: str) -> str:
    if report.error:
        return f"Firma klasörü yüklenemedi: {report.error}"

    def listing(items: list[str]) -> str:
        return ", ".join(items) if items else "yok"

    profile = report.profile
    branding = profile.branding
    look = [
        f"renk {branding.primary_color}" if branding.primary_color else "",
        "karşılama metni" if branding.welcome else "",
        f"{len(branding.quick_replies)} hazır soru" if branding.quick_replies else "",
    ]
    if report.adapter_error:
        adapter = f"HATA: {report.adapter_error}"
    elif profile.adapter_path is not None:
        adapter = "var, kurulabiliyor (alanları denetlemek için: firm check --live)"
    else:
        adapter = "yok (firmanın sistemi başvuru API'siyle aynı biçimde sayılır)"
    lines = [
        f"Firma: {profile.name} ({key})",
        f"Destek: {profile.support_phone} · {profile.support_hours}"
        + (f" · telefon hattı: {profile.phone_hours}" if profile.phone_hours != profile.support_hours else ""),
        f"Terminal yönetim sistemi: {profile.tms_base_url}",
        "",
        f"Kılavuzlar: {len(profile.guides)} (çekirdek {len(report.core_guides)})",
        f"  çekirdek konular: {listing(report.core_guides)}",
        f"  firmanın eklediği: {listing(report.added_guides)}",
        f"  çekirdektekini değiştiren: {listing(report.overridden_guides)}",
        f"Yanıt kodları: {len(profile.response_codes)} (çekirdek {report.core_code_count})",
        f"  firmanın eklediği: {listing(report.added_codes)}",
        f"  çekirdektekini değiştiren: {listing(report.overridden_codes)}",
        "Veri kalıpları (scenarios.yaml): "
        + ("yok" if report.scenario_count is None else f"{report.scenario_count} kayıt, veriye uygulanabiliyor"),
        "Firmaya özel vakalar (evals/): " + ("yok" if report.case_count is None else f"{report.case_count} vaka"),
        f"Ekran mesajı kataloğu (screen_messages.yaml): {len(profile.screen_messages)} kayıt"
        if profile.screen_messages
        else "Ekran mesajı kataloğu (screen_messages.yaml): yok",
        f"Kapatılan araçlar: {listing(list(profile.disabled_tools))}",
        "Ticari koşullar (komisyon, valör, cihaz bedeli): "
        + ("işyeri bilgisinde gösterilir" if profile.commercial_terms else "firmada tutulmuyor, gösterilmez"),
        f"Firma adaptörü (adapter.py): {adapter}",
        f"Görünüm ayarları: {', '.join(filter(None, look)) or 'istemcinin varsayılanı'}",
    ]
    if report.draft_files:
        lines.append(f"Gözden geçirilmeyi bekleyen öğrenme taslağı (taslak/): {len(report.draft_files)} dosya; ajan bunları okumaz")
    lines.append("")
    if report.adapter_error:
        lines.append("Sonuç: hazır değil. adapter.py düzeltilmeli.")
        return "\n".join(lines)
    if report.unfilled:
        lines.append(f"Doldurulmamış yer: {len(report.unfilled)}")
        lines += [f"  {place}" for place in report.unfilled]
        lines.append("Sonuç: hazır değil. Yukarıdaki satırları doldurun.")
    else:
        lines.append("Sonuç: kullanıma hazır.")
    return "\n".join(lines)
