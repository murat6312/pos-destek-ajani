"""Firma profili ve bilgi dosyaları.

Bilgi iki katmandan okunur:
1. Çekirdek (bu paketin knowledge/ klasörü): her firmada geçerli genel bilgi.
2. Firma klasörü (firms/<ad>/): firmaya özel ekler. Aynı adlı kayıt çekirdektekini ezer.

Bir firmayı özelleştirmek kod değişikliği gerektirmez; firma klasörüne dosya eklenir.
"""

from dataclasses import dataclass
from pathlib import Path

import yaml

CORE_KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"

_CODE_FIELDS = ("meaning", "detail", "merchant_action", "resolved_by", "retry")
_PROFILE_FIELDS = ("name", "support_phone", "support_hours", "tms_base_url")


@dataclass(frozen=True)
class Guide:
    topic: str  # dosya adı (uzantısız); araç çağrısında kullanılan anahtar
    title: str
    body: str


@dataclass(frozen=True)
class FirmProfile:
    key: str  # firma klasörünün adı
    name: str
    support_phone: str
    support_hours: str
    tms_base_url: str
    response_codes: dict[str, dict]
    guides: dict[str, Guide]
    # Yalnızca demo: oturum açma ekranı yerine istemcide listelenen örnek işyerleri.
    demo_merchants: tuple[str, ...] = ()


def _read_response_codes(path: Path) -> dict[str, dict]:
    codes = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    for code, entry in codes.items():
        if not isinstance(code, str):
            raise ValueError(f'{path}: {code!r} kodu tırnak içinde yazılmalı (örn. "05")')
        missing = [field for field in _CODE_FIELDS if field not in (entry or {})]
        if missing:
            raise ValueError(f"{path}: {code} kodunda eksik alan: {', '.join(missing)}")
    return codes


def load_response_codes(firm_dir: Path | None = None) -> dict[str, dict]:
    codes = _read_response_codes(CORE_KNOWLEDGE_DIR / "response_codes.yaml")
    if firm_dir is not None and (firm_dir / "response_codes.yaml").exists():
        codes.update(_read_response_codes(firm_dir / "response_codes.yaml"))
    return codes


def _read_guides(directory: Path) -> dict[str, Guide]:
    guides = {}
    for path in sorted(directory.glob("*.md")):
        text = path.read_text(encoding="utf-8").strip()
        first_line, _, body = text.partition("\n")
        if not first_line.startswith("# "):
            raise ValueError(f"{path}: ilk satır '# Başlık' biçiminde olmalı")
        guides[path.stem] = Guide(topic=path.stem, title=first_line[2:].strip(), body=body.strip())
    return guides


def load_guides(firm_dir: Path | None = None) -> dict[str, Guide]:
    guides = _read_guides(CORE_KNOWLEDGE_DIR / "guides")
    if firm_dir is not None and (firm_dir / "knowledge").is_dir():
        guides.update(_read_guides(firm_dir / "knowledge"))
    return guides


def load_profile(firm_dir: Path) -> FirmProfile:
    profile_path = firm_dir / "profile.yaml"
    if not profile_path.exists():
        raise ValueError(f"{profile_path} bulunamadı")
    data = yaml.safe_load(profile_path.read_text(encoding="utf-8")) or {}
    missing = [field for field in _PROFILE_FIELDS if not data.get(field)]
    if missing:
        raise ValueError(f"{profile_path}: eksik alan: {', '.join(missing)}")
    return FirmProfile(
        key=firm_dir.name,
        name=data["name"],
        support_phone=data["support_phone"],
        support_hours=data["support_hours"],
        tms_base_url=data["tms_base_url"],
        response_codes=load_response_codes(firm_dir),
        guides=load_guides(firm_dir),
        demo_merchants=tuple(data.get("demo_merchants") or ()),
    )
