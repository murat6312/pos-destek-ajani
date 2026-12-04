"""Firma profili ve bilgi dosyaları.

Bilgi iki katmandan okunur:
1. Çekirdek (bu paketin knowledge/ klasörü): her firmada geçerli genel bilgi.
2. Firma klasörü (firms/<ad>/): firmaya özel ekler. Aynı adlı kayıt çekirdektekini ezer.

Bir firmayı özelleştirmek çekirdekte kod değişikliği gerektirmez; firma klasörüne dosya eklenir:

    profile.yaml           ad, destek bilgileri, sistem adresi, isteğe bağlı ayarlar
    knowledge/*.md         kılavuzlar
    response_codes.yaml    yanıt kodları
    screen_messages.yaml   cihazın ve uygulamanın ekran yazıları (bkz. screen.py)
    adapter.py             firmanın sistemini ajanın beklediği arayüze çeviren sınıf (bkz. adapters/loader.py)
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from .screen import ScreenMessage, load_screen_messages

CORE_KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"
ADAPTER_FILE = "adapter.py"

_CODE_FIELDS = ("meaning", "detail", "merchant_action", "resolved_by", "retry")
_PROFILE_FIELDS = ("name", "support_phone", "support_hours", "tms_base_url")
# Firmanın sisteminde karşılığı olmayabilecek araçlar. Diğerleri (işyeri bilgisi, bilgi tabanı,
# destek kaydı) olmadan ajan birinci seviye desteği veremez; kapatılamaz.
OPTIONAL_TOOLS = ("get_terminal_status", "list_transactions", "get_transaction", "list_settlements", "create_refund_request")
_COLOR = re.compile(r"#[0-9a-fA-F]{6}")
MAX_QUICK_REPLIES = 6
MAX_QUICK_REPLY_CHARS = 60
MAX_WELCOME_CHARS = 300


@dataclass(frozen=True)
class Guide:
    topic: str  # dosya adı (uzantısız); araç çağrısında kullanılan anahtar
    title: str
    body: str


@dataclass(frozen=True)
class Branding:
    """İstemcinin (mobil uygulama) firmaya göre değişen görünümü. Boş alanlar istemcinin varsayılanıdır."""

    primary_color: str = ""  # "#RRGGBB"
    welcome: str = ""  # sohbet açılınca gösterilen karşılama metni
    quick_replies: tuple[str, ...] = ()  # tek dokunuşla gönderilen hazır sorular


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
    # Telefon hattının yanıt verdiği saatler; boşsa destek ekibinin çalışma saatleriyle aynıdır.
    support_phone_hours: str = ""
    disabled_tools: tuple[str, ...] = ()
    # Firma işyerinin komisyon oranını, valörünü ve cihaz bedelini tutuyor mu? Tutmuyorsa (oranı banka
    # belirliyorsa) işyeri bilgisinde bu alanlar hiç gösterilmez ve adaptörden istenmez.
    commercial_terms: bool = True
    screen_messages: tuple[ScreenMessage, ...] = ()
    branding: Branding = field(default_factory=Branding)
    adapter_path: Path | None = None  # firma klasöründe adapter.py varsa yolu

    @property
    def phone_hours(self) -> str:
        return self.support_phone_hours or self.support_hours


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


def _read_branding(data, where: Path) -> Branding:
    if data is None:
        return Branding()
    if not isinstance(data, dict):
        raise ValueError(f"{where}: 'branding' altında primary_color, welcome, quick_replies alanları olmalı")
    unknown = set(data) - {"primary_color", "welcome", "quick_replies"}
    if unknown:
        raise ValueError(f"{where}: 'branding' altında bilinmeyen alan: {', '.join(sorted(unknown))}")
    color = str(data.get("primary_color") or "")
    if color and not _COLOR.fullmatch(color):
        raise ValueError(f"{where}: 'primary_color' \"#RRGGBB\" biçiminde ve tırnak içinde olmalı")
    welcome = str(data.get("welcome") or "").strip()
    if len(welcome) > MAX_WELCOME_CHARS:
        raise ValueError(f"{where}: 'welcome' en fazla {MAX_WELCOME_CHARS} karakter olabilir")
    replies = data.get("quick_replies") or []
    if not isinstance(replies, list) or not all(isinstance(reply, str) and reply.strip() for reply in replies):
        raise ValueError(f"{where}: 'quick_replies' boş olmayan metinlerden oluşan bir liste olmalı")
    if len(replies) > MAX_QUICK_REPLIES or any(len(reply) > MAX_QUICK_REPLY_CHARS for reply in replies):
        raise ValueError(
            f"{where}: 'quick_replies' en fazla {MAX_QUICK_REPLIES} soru içerebilir; her biri en fazla "
            f"{MAX_QUICK_REPLY_CHARS} karakter"
        )
    return Branding(primary_color=color, welcome=welcome, quick_replies=tuple(reply.strip() for reply in replies))


def load_profile(firm_dir: Path) -> FirmProfile:
    profile_path = firm_dir / "profile.yaml"
    if not profile_path.exists():
        raise ValueError(f"{profile_path} bulunamadı")
    data = yaml.safe_load(profile_path.read_text(encoding="utf-8")) or {}
    missing = [field for field in _PROFILE_FIELDS if not data.get(field)]
    if missing:
        raise ValueError(f"{profile_path}: eksik alan: {', '.join(missing)}")
    disabled = data.get("disabled_tools") or []
    if not isinstance(disabled, list) or set(disabled) - set(OPTIONAL_TOOLS):
        raise ValueError(f"{profile_path}: 'disabled_tools' yalnızca şunları içerebilir: {', '.join(OPTIONAL_TOOLS)}")
    commercial_terms = data.get("commercial_terms", True)
    if not isinstance(commercial_terms, bool):
        raise ValueError(f"{profile_path}: 'commercial_terms' true ya da false olmalı")
    if not commercial_terms and "list_settlements" not in disabled:
        raise ValueError(
            f"{profile_path}: 'commercial_terms: false' ise list_settlements de kapatılmalı "
            "(hakediş, işyerinin valörü olmadan açıklanamaz)"
        )
    adapter_path = firm_dir / ADAPTER_FILE
    return FirmProfile(
        key=firm_dir.name,
        name=data["name"],
        support_phone=data["support_phone"],
        support_hours=data["support_hours"],
        tms_base_url=data["tms_base_url"],
        response_codes=load_response_codes(firm_dir),
        guides=load_guides(firm_dir),
        demo_merchants=tuple(data.get("demo_merchants") or ()),
        support_phone_hours=str(data.get("support_phone_hours") or ""),
        disabled_tools=tuple(disabled),
        commercial_terms=commercial_terms,
        screen_messages=load_screen_messages(firm_dir),
        branding=_read_branding(data.get("branding"), profile_path),
        adapter_path=adapter_path if adapter_path.exists() else None,
    )
