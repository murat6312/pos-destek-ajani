"""Firma kurulum seti: firma klasörünü üretir ve denetler.

    uv run posagent firm init yeni_firma --name "Yeni Firma"
    uv run posagent firm check yeni_firma

`init` şablon klasörünü kopyalar; doldurulacak yerler DOLDURUN ile işaretlidir.
`check` klasörün yüklenebildiğini, doldurulmamış yer kalmadığını ve firmanın
çekirdek bilgiye ne eklediğini, neyi değiştirdiğini gösterir. Firmanın veri kalıpları
(`scenarios.yaml`) ve kendi ölçüm vakaları (`evals/`) varsa bunları da dener: kalıplar
sentetik veriye uygulanabiliyor mu, vakaların işyerleri veride var mı.
"""

import re
import shutil
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

from .firm import CORE_KNOWLEDGE_DIR, FirmProfile, _read_guides, _read_response_codes, load_profile

TEMPLATE_DIR = Path(__file__).parent / "firm_template"
PLACEHOLDER = "DOLDURUN"
_KEY = re.compile(r"[a-z][a-z0-9_]*")
_TEXT_SUFFIXES = {".yaml", ".md"}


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

    @property
    def ready(self) -> bool:
        return self.error is None and not self.unfilled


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

    # Ajanın okuduğu dosyalar: profil, kodlar ve kılavuzlar. Kurulum listesi (KURULUM.md) denetlenmez.
    read_by_agent = [firm_dir / "profile.yaml", codes_path, *sorted((firm_dir / "knowledge").glob("*.md"))]
    for path in read_by_agent:
        if not path.exists():
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            is_comment = path.suffix == ".yaml" and line.lstrip().startswith("#")
            if PLACEHOLDER in line and not is_comment:
                report.unfilled.append(f"{path.relative_to(firm_dir).as_posix()}:{number}")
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
    lines = [
        f"Firma: {profile.name} ({key})",
        f"Destek: {profile.support_phone} · {profile.support_hours}",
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
        "",
    ]
    if report.unfilled:
        lines.append(f"Doldurulmamış yer: {len(report.unfilled)}")
        lines += [f"  {place}" for place in report.unfilled]
        lines.append("Sonuç: hazır değil. Yukarıdaki satırları doldurun.")
    else:
        lines.append("Sonuç: kullanıma hazır.")
    return "\n".join(lines)
