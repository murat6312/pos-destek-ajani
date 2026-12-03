"""Firma kurulum seti: firma klasörünü üretir ve denetler.

    uv run posagent firm init yeni_firma --name "Yeni Firma"
    uv run posagent firm check yeni_firma

`init` şablon klasörünü kopyalar; doldurulacak yerler DOLDURUN ile işaretlidir.
`check` klasörün yüklenebildiğini, doldurulmamış yer kalmadığını ve firmanın
çekirdek bilgiye ne eklediğini, neyi değiştirdiğini gösterir.
"""

import re
import shutil
from dataclasses import dataclass, field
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
    return report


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
        "",
    ]
    if report.unfilled:
        lines.append(f"Doldurulmamış yer: {len(report.unfilled)}")
        lines += [f"  {place}" for place in report.unfilled]
        lines.append("Sonuç: hazır değil. Yukarıdaki satırları doldurun.")
    else:
        lines.append("Sonuç: kullanıma hazır.")
    return "\n".join(lines)
