"""Ekran mesajı kataloğu: firmanın cihazında ve uygulamasında çıkan yazılar.

Yanıt kodları iki hanelidir ve standarttır; ekrandaki yazılar firmadan firmaya, cihaz
yazılımından yazılıma değişir. İşyeri çoğu zaman kodu değil yazıyı aktarır ("ekranda
bağlantı kurulamadı yazıyor"), üstelik yaklaşık hatırlar. Katalog, firmanın kendi
ekran yazılarını anlamı ve yapılacak şeyle eşler; arama yazım farklarına dayanıklıdır.

Dosya: firms/<firma>/screen_messages.yaml (liste). Her kayıt:

    - text: "BAĞLANTI KURULAMADI"        # ekranda çıkan yazı
      aliases: ["E-102"]                  # isteğe bağlı: aynı durumun başka yazılışları
      where: "Satış sırasında"            # isteğe bağlı: hangi ekranda / akışta çıkar
      meaning: ...                        # ne demek
      merchant_action: ...                # işyeri ne yapar
      resolved_by: isyeri                 # isyeri | kart_sahibi | kart_bankasi | odeme_kurulusu
"""

from dataclasses import dataclass
from pathlib import Path

import yaml

SCREEN_MESSAGES_FILE = "screen_messages.yaml"
RESOLVERS = ("isyeri", "kart_sahibi", "kart_bankasi", "odeme_kurulusu")
_REQUIRED = ("text", "meaning", "merchant_action", "resolved_by")
_FOLD = str.maketrans("ıİşŞğĞüÜöÖçÇâÂîÎûÛ", "iisSgGuUoOcCaAiIuU")
MATCH_THRESHOLD = 0.6
_PREFIX = 5  # ek almış sözcükler (bilgisi / bilgileri) ilk harfleriyle eşleşir
# Pek çok ekran yazısında geçen sözcükler: tek başlarına bir yazıyı ötekinden ayırmaz.
_COMMON = frozenset(
    "hata hatasi islem islemi islemler kart karti cihaz cihazi ekran ekrani uyari uyarisi mesaj mesaji "
    "lutfen tekrar yeniden deneyin deneyiniz gerekli hazir degil yapilamadi yapilamiyor".split()
)


@dataclass(frozen=True)
class ScreenMessage:
    text: str
    meaning: str
    merchant_action: str
    resolved_by: str
    where: str = ""
    aliases: tuple[str, ...] = ()


def normalize(text: str) -> str:
    """Karşılaştırma için sadeleştirir: küçük harf, Türkçe harfler katlanmış, noktalama boşluk olmuş."""
    folded = text.translate(_FOLD).lower()
    return " ".join("".join(char if char.isalnum() else " " for char in folded).split())


def load_screen_messages(firm_dir: Path) -> tuple[ScreenMessage, ...]:
    path = firm_dir / SCREEN_MESSAGES_FILE
    if not path.exists():
        return ()
    entries = yaml.safe_load(path.read_text(encoding="utf-8")) or []
    if not isinstance(entries, list):
        raise ValueError(f"{path}: kayıtlar liste halinde yazılmalı (her biri '- text: ...' ile başlar)")
    messages, seen = [], set()
    for number, entry in enumerate(entries, 1):
        if not isinstance(entry, dict):
            raise ValueError(f"{path}: {number}. kayıt 'text', 'meaning' gibi alanları olan bir kayıt olmalı")
        missing = [name for name in _REQUIRED if not entry.get(name)]
        if missing:
            raise ValueError(f"{path}: {number}. kayıtta eksik alan: {', '.join(missing)}")
        aliases = entry.get("aliases") or []
        if not isinstance(aliases, list):
            raise ValueError(f"{path}: {number}. kayıtta 'aliases' liste olmalı")
        key = normalize(str(entry["text"]))
        if not key:
            raise ValueError(f"{path}: {number}. kayıtta 'text' harf ya da rakam içermeli")
        if key in seen:
            raise ValueError(f"{path}: '{entry['text']}' birden çok kez yazılmış")
        seen.add(key)
        messages.append(
            ScreenMessage(
                text=str(entry["text"]),
                meaning=str(entry["meaning"]),
                merchant_action=str(entry["merchant_action"]),
                resolved_by=str(entry["resolved_by"]),
                where=str(entry.get("where") or ""),
                aliases=tuple(str(alias) for alias in aliases),
            )
        )
    return tuple(messages)


def _score(phrase: str, query: str, query_tokens: list[str]) -> float:
    """İfadenin sözcüklerinden ne kadarı sorguda geçiyor (0-1). Bire bir içerme tam puandır."""
    if not phrase:
        return 0.0
    # Sözcük sınırında aranır: "HATA 12" yazısı "HATA 123" ya da "1.250" içinde geçmiş sayılmaz.
    if f" {phrase} " in f" {query} ":
        return 1.0
    tokens = phrase.split()
    hits = sum(any(_same_word(token, other) for other in query_tokens) for token in tokens)
    # Bir iki sözcüklük ifadede ("HATA 12") kısmi eşleşme yanıltır: hepsi geçmeli.
    return hits / len(tokens) if len(tokens) > 2 or hits == len(tokens) else 0.0


def _same_word(token: str, other: str) -> bool:
    return token == other or (len(token) >= _PREFIX and other.startswith(token[:_PREFIX]))


def similar_screen_messages(catalog: tuple[ScreenMessage, ...], query: str, *, limit: int = 3) -> list[ScreenMessage]:
    """Eşleşme sayılmayacak kadar az benzeyen, ama ayırt edici bir sözcüğü paylaşan kayıtlar.

    İşyeri yazının bir parçasını aktardığında ("limit aşıldı", "güncelleme lazım") anlamı vermek için
    yeterli değildir; yalnızca "ekrandaki yazı bu mu?" diye sormak için kullanılır.
    """
    tokens = normalize(query).split()
    scored = []
    for position, message in enumerate(catalog):
        hits = max(
            sum(
                len(token) >= _PREFIX and token not in _COMMON and any(_same_word(token, other) for other in tokens)
                for token in normalize(phrase).split()
            )
            for phrase in (message.text, *message.aliases)
        )
        if hits:
            scored.append((-hits, position, message))
    return [message for _, _, message in sorted(scored)[:limit]]


def find_screen_messages(catalog: tuple[ScreenMessage, ...], query: str, *, limit: int = 3) -> list[ScreenMessage]:
    """İşyerinin aktardığı yazıya en çok benzeyen kayıtlar, en iyiden başlayarak. Benzeyen yoksa boş liste."""
    wanted = normalize(query)
    if not wanted:
        return []
    tokens = wanted.split()
    scored = []
    for position, message in enumerate(catalog):
        best = max(_score(normalize(phrase), wanted, tokens) for phrase in (message.text, *message.aliases))
        if best >= MATCH_THRESHOLD:
            scored.append((-best, position, message))
    return [message for _, _, message in sorted(scored)[:limit]]
