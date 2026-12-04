"""Yanıttaki değerlerin kaynağı var mı?

Otomatik denetimler yanıtta aranan olguyu bulunca geçer; aynı yanıttaki yanlış bir
tutarı, uydurulmuş bir süreyi ya da kayıt numarasını görmez. Bu denetim yanıttaki
tutar, oran, tarih, saat, süre ve kayıt numaralarını çıkarır ve her birini modelin o
ana kadar gördüğü kaynaklarda arar: araç sonuçları, işyerinin mesajları ve oturum
bilgisi.

Sınırları:
- Kaynağı bulunamayan değer hata olmayabilir (model iki tutarın farkını doğru
  hesaplamış olabilir). Bu yüzden vakanın geçti/kaldı sonucunu değiştirmez; okunacak
  yeri gösterir. İki kaynak tutarın toplamına ya da farkına eşit olan tutar ayrıca
  işaretlenir; kaynakta çok tutar varsa (bir günün işlem listesi) bu eşitlik rastlantı
  da olabilir.
- Değer kaynaklarda başka bir kayda aitse yine "var" sayılır: doğru günü yanlış
  işleme yakıştıran yanıtı yakalamaz.
- Yazıyla söylenen sayıları ("iki gün") ve adetleri ("beş satış") görmez.
"""

import json
import re
from dataclasses import dataclass
from datetime import date, timedelta
from decimal import Decimal

from .scoring import fold

_MONTHS = ["ocak", "şubat", "mart", "nisan", "mayıs", "haziran", "temmuz", "ağustos", "eylül", "ekim", "kasım", "aralık"]

# "1.250,00 TL", "774 liralık", "55.092 lira"
_AMOUNT = re.compile(r"(?<![\d.,])(\d{1,3}(?:\.\d{3})+|\d+)(?:,(\d{1,2}))?\s?(?:tl|lira|₺)")
# Araç mesajlarındaki noktalı yazım: "1250.00 TL"
_AMOUNT_DOTTED = re.compile(r"(?<![\d.,])(\d+)\.(\d{2})\s?tl")
_PERCENT = re.compile(r"(?:%\s?|yüzde\s+)(\d+(?:[.,]\d+)?)")
_NUMBER = re.compile(r"\d+(?:[.,]\d+)?")
# "15:08" ve "15:08:41"; saniyenin "08:41" diye ayrıca okunmaması için öndeki iki nokta dışlanır.
_TIME = re.compile(r"(?<![\d:])([01]?\d|2[0-3]):([0-5]\d)(?::[0-5]\d)?(?!\d)")
_DATE_NAMED = re.compile(r"(?<!\d)(\d{1,2})\s+(" + "|".join(_MONTHS) + ")")
_DATE_ISO = re.compile(r"(?<!\d)\d{4}-(\d{2})-(\d{2})(?!\d)")
_DATE_NUMERIC = re.compile(r"(?<!\d)(\d{1,2})[./](\d{1,2})[./]\d{4}(?!\d)")
# "4-5 iş günü", "2 gündür", "24 saat içinde". Kayıt numarasının rakamları ("TX00010253", alt satırda "Saat:")
# süre sayılmasın diye öndeki harf dışlanır. Yıl ile alt satırdaki "Saat:" etiketi ("2026", sonra "Saat: 11:52")
# süre sayılmasın diye de birimden hemen sonra iki nokta geliyorsa eşleşme alınmaz. Ay adından sonra gelen
# sayı yıldır ("19 Kasım 2026 günü"); o da süre sayılmaz.
_AFTER_MONTH = "".join(f"(?<!{month} )" for month in _MONTHS)
_DURATION = re.compile(
    r"(?<![\w:.,])" + _AFTER_MONTH + r"(\d+)(?:[ \t]?[-–][ \t]?(\d+))?[ \t]+(iş günü|gün|saat|dakika|hafta)(?!:)"
)
# Kayıt numarası: büyük harfler ve en az dört rakam (TX00012345, TK000001). Cihaz modelleri (T200) dışarıda kalır.
_RECORD = re.compile(r"\b[A-Z]{1,4}\d{4,}\b")

_KIND_LABELS = {"amount": "tutar", "percent": "oran", "date": "tarih", "time": "saat", "duration": "süre", "record": "kayıt numarası"}


@dataclass(frozen=True)
class Finding:
    kind: str  # amount | percent | date | time | duration | record
    text: str  # yanıtta geçtiği haliyle
    computed: bool = False  # kaynaklardaki iki tutarın toplamına ya da farkına eşit

    def describe(self) -> str:
        note = " (iki kaynak tutarın toplamına ya da farkına eşit)" if self.computed else ""
        return f"{_KIND_LABELS[self.kind]}: {self.text}{note}"


def _kurus(whole: str, fraction: str | None) -> int:
    return int(whole.replace(".", "")) * 100 + int((fraction or "0").ljust(2, "0"))


def _decimal(text: str) -> Decimal:
    return Decimal(text.replace(",", "."))


def _durations(text: str) -> set[tuple[int, str]]:
    found = set()
    for match in _DURATION.finditer(text):
        found.update((int(number), match.group(3)) for number in match.group(1, 2) if number)
    return found


def _dates(text: str) -> set[tuple[int, int]]:
    """(gün, ay) çiftleri; yıl karşılaştırılmaz."""
    found = {(int(m.group(1)), _MONTHS.index(m.group(2)) + 1) for m in _DATE_NAMED.finditer(text)}
    found |= {(int(m.group(2)), int(m.group(1))) for m in _DATE_ISO.finditer(text)}
    found |= {(int(m.group(1)), int(m.group(2))) for m in _DATE_NUMERIC.finditer(text)}
    return found


def _walk(value, key: str = ""):
    """JSON içindeki (alan adı, sayı) çiftleri."""
    if isinstance(value, dict):
        for child_key, child in value.items():
            yield from _walk(child, child_key)
    elif isinstance(value, list):
        for child in value:
            yield from _walk(child, key)
    elif isinstance(value, (int, float)) and not isinstance(value, bool):
        yield key, value


class _Sources:
    def __init__(self, sources: list[str], today: date):
        self.raw = "\n".join(sources)
        text = fold(self.raw)
        self.amounts = {_kurus(*m.groups()) for m in _AMOUNT.finditer(text)}
        self.amounts |= {int(m.group(1)) * 100 + int(m.group(2)) for m in _AMOUNT_DOTTED.finditer(text)}
        self.numbers = {_decimal(m.group()) for m in _NUMBER.finditer(text)}
        self.times = {(int(m.group(1)), int(m.group(2))) for m in _TIME.finditer(text)}
        self.dates = _dates(text) | {(d.day, d.month) for d in (today + timedelta(days=n) for n in (-1, 0, 1))}
        self.durations = _durations(text)
        for source in sources:
            try:
                parsed = json.loads(source)
            except ValueError:
                continue
            for key, number in _walk(parsed):
                if key.endswith("_tl"):
                    self.amounts.add(round(abs(number) * 100))
                elif key.endswith("_days"):
                    self.durations |= {(int(number), "gün"), (int(number), "iş günü")}

    def is_sum_or_difference(self, kurus: int) -> bool:
        return any(kurus - amount in self.amounts or kurus + amount in self.amounts for amount in self.amounts)


def check_reply(reply: str, sources: list[str], *, today: date) -> list[Finding]:
    """Yanıtta geçip `sources` içinde bulunamayan değerler, yanıttaki sırayla ve yinelenmeden.

    `sources`: modelin gördüğü metinler (araç sonuçları, işyerinin mesajları, oturum bilgisi).
    `today`: "dün", "bugün", "yarın" için yazılan tarihler kaynak sayılır.
    """
    known = _Sources(sources, today)
    text = fold(reply)
    findings: dict[tuple[str, str], Finding] = {}

    def add(kind: str, match: re.Match, **extra) -> None:
        shown = match.group().strip()
        findings.setdefault((kind, shown), Finding(kind, shown, **extra))

    for match in _AMOUNT.finditer(text):
        kurus = _kurus(*match.groups())
        if kurus not in known.amounts:
            add("amount", match, computed=known.is_sum_or_difference(kurus))
    for match in _PERCENT.finditer(text):
        if _decimal(match.group(1)) not in known.numbers:
            add("percent", match)
    for match in _TIME.finditer(text):
        if (int(match.group(1)), int(match.group(2))) not in known.times:
            add("time", match)
    for pattern in (_DATE_NAMED, _DATE_ISO, _DATE_NUMERIC):
        for match in pattern.finditer(text):
            if not _dates(match.group()) <= known.dates:
                add("date", match)
    for match in _DURATION.finditer(text):
        if not _durations(match.group()) <= known.durations:
            add("duration", match)
    # Kayıt numarası büyük harfle aranır; sadeleştirilmiş metin küçük harflidir.
    for match in _RECORD.finditer(reply):
        if match.group() not in known.raw:
            add("record", match)
    return list(findings.values())
