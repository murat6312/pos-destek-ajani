"""Kart numarası (PAN) tespiti ve maskeleme.

Kullanıcı mesajı modele, konuşma geçmişine ve denetim kaydına gitmeden önce bu
süzgeçten geçer. Kural bilerek temkinlidir: şüpheli durumda fazladan maskelemek,
bir kart numarasını kaçırmaktan iyidir.

Bir sayı öbeği şu durumlarda kart numarası sayılır:
- 13-19 haneli ve Luhn sağlamasından geçiyorsa (test kartları dahil), ya da
- 15 veya 16 haneliyse (Luhn'dan geçmese bile; yanlış yazılmış kart numarası
  hâlâ neredeyse gerçek bir kart numarasıdır).

Hane grupları boşluk, tire, nokta, eğik çizgi ya da alt çizgi ile ayrılmış
olabilir (ayırıcı aileleri aşağıda). Kart numarasının hemen yanına yazılmış
başka sayılar (telefon, tutar) aynı öbeğe karışabildiği için, olası tüm
pencerelerin birleşimi maskelenir; böylece numaranın bir parçası açıkta kalmaz.
Bedeli: karta bitişik yazılan tutar da gizlenebilir, ajan tutarı yeniden sorar.
"""

import re

PLACEHOLDER = "[KART NUMARASI GİZLENDİ]"

# Boşluk sayılanlar: her tür boşluk (sekme, satır sonu, bölünemez boşluk) ve kopyalanan
# metinle gelen görünmeyen biçim karakterleri.
_BLANK = r"[\s\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff]+"
_DASH = r"[-\u2010-\u2015\u2212]"

# Hane grupları arasındaki ayırıcı aileleri. Bir numara tek aileden ayırıcı kullanır; aileler
# birbirine karışmaz. Karışsaydı "30.11.2026 03.12.2026" (iki tarih, 16 hane) ya da
# "03.12.2026 14.30 1250" (tarih, saat, tutar) kart numarası sayılırdı. Virgül ayırıcı değildir:
# "0341, 4588, 2306, 9451" gibi son dört hane listeleri kart numarasından ayırt edilemez.
_SEPARATORS = (
    rf"{_BLANK}|{_DASH}",  # boşluk ya da tire; ikisi aynı numarada karışık olabilir
    rf"[ \t\u00a0]+{_DASH}[ \t\u00a0]+",  # " - ", yalnızca aynı satırda: madde imli liste kart sayılmasın
    r"\.",
    "/",
    "_",
)
_RUNS = tuple(re.compile(rf"\d(?:(?:{separator})?\d)*") for separator in _SEPARATORS)
_TOKEN = re.compile(r"\d+")

# IBAN: TR ve ardından aynı satırda 24 hane. Yalnızca bu 24 hane kart aramasının dışında kalır;
# IBAN'ın yanına ya da alt satırına yazılmış kart numarası yine gizlenir.
_IBAN = re.compile(r"TR\d(?:[ \t\u00a0-]*\d){23}", re.IGNORECASE)


def luhn_valid(digits: str) -> bool:
    total = 0
    for position, char in enumerate(reversed(digits)):
        n = int(char)
        if position % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


def _card_like(digits: str) -> bool:
    return 13 <= len(digits) <= 19 and (luhn_valid(digits) or len(digits) in (15, 16))


def mask_card_numbers(text: str) -> tuple[str, int]:
    """Metindeki kart numaralarını gizler. Dönüş: (maskelenmiş metin, gizlenen öbek sayısı)."""
    ibans = [match.span() for match in _IBAN.finditer(text)]
    spans: list[tuple[int, int]] = []
    for run in (run for pattern in _RUNS for run in pattern.finditer(text)):
        tokens = [(run.start() + t.start(), run.start() + t.end(), t.group()) for t in _TOKEN.finditer(run.group())]
        tokens = [t for t in tokens if not any(start <= t[0] and t[1] <= end for start, end in ibans)]
        for i, (start, end, digits) in enumerate(tokens):
            if len(digits) > 19:
                spans.append((start, end))  # ayrılmamış çok uzun sayı: neyi içerdiği belirsiz, gizle
                continue
            window = ""
            for _, window_end, part in tokens[i:]:
                window += part
                if len(window) > 19:
                    break
                if _card_like(window):
                    spans.append((start, window_end))

    merged: list[tuple[int, int]] = []
    for start, end in sorted(spans):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))

    for start, end in reversed(merged):
        text = text[:start] + PLACEHOLDER + text[end:]
    return text, len(merged)
