"""Kart numarası (PAN) tespiti ve maskeleme.

Kullanıcı mesajı modele, konuşma geçmişine ve denetim kaydına gitmeden önce bu
süzgeçten geçer. Kural bilerek temkinlidir: şüpheli durumda fazladan maskelemek,
bir kart numarasını kaçırmaktan iyidir.

Bir sayı öbeği şu durumlarda kart numarası sayılır:
- 13-19 haneli ve Luhn sağlamasından geçiyorsa (test kartları dahil), ya da
- 15 veya 16 haneliyse (Luhn'dan geçmese bile; yanlış yazılmış kart numarası
  hâlâ neredeyse gerçek bir kart numarasıdır).

Haneler boşluk ya da tire ile ayrılmış olabilir. Kart numarasının hemen yanına
yazılmış başka sayılar (telefon, tutar) aynı öbeğe karışabildiği için, olası tüm
pencerelerin birleşimi maskelenir; böylece numaranın bir parçası açıkta kalmaz.
Bedeli: karta bitişik yazılan tutar da gizlenebilir, ajan tutarı yeniden sorar.
"""

import re

PLACEHOLDER = "[KART NUMARASI GİZLENDİ]"

_RUN = re.compile(r"\d(?:[ -]?\d)*")  # boşluk/tire ile ayrılmış kesintisiz sayı öbeği
_TOKEN = re.compile(r"\d+")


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
    spans: list[tuple[int, int]] = []
    for run in _RUN.finditer(text):
        if text[max(0, run.start() - 2) : run.start()].upper() == "TR":
            continue  # IBAN
        tokens = [(run.start() + t.start(), run.start() + t.end(), t.group()) for t in _TOKEN.finditer(run.group())]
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
