"""Yanıttaki değerleri modelin gördüğü kaynaklarda arayan denetim."""

import json
from datetime import date

from posagent.evals.grounding import check_reply

TODAY = date(2026, 12, 3)
SETTLEMENT = json.dumps(
    {
        "settlements": [
            {
                "transaction_date": "2026-12-02",
                "payout_date": "2026-12-03",
                "gross_tl": 55092.0,
                "single_payment_commission_tl": 883.1,
                "installment_commission_tl": 1070.84,
                "net_tl": 53138.06,
                "note": "Kart sahibi itirazı (chargeback): TX00010257 numaralı işlem, 450,00 TL",
            }
        ]
    },
    ensure_ascii=False,
)
SALE = json.dumps({"id": "TX00008010", "time": "15:18:22", "amount_tl": 612.0, "date": "2026-11-27"})
OVERVIEW = json.dumps({"commission_rate_percent": 2.99, "settlement_delay_days": 3, "battery_pct": 6})
GUIDE = json.dumps({"content": "İade karta 1-3 iş günü içinde yansır. Cihazı 10 saniye kapalı tutun."}, ensure_ascii=False)


def found(reply: str, *sources: str) -> list[str]:
    return [finding.describe() for finding in check_reply(reply, list(sources), today=TODAY)]


def test_values_from_tool_results_and_user_messages_are_supported():
    reply = (
        "2 Aralık satışlarınızın brütü 55.092,00 TL; tek çekim komisyonu 883,10 TL, taksitli 1.070,84 TL. "
        "TX00010257 için 450,00 TL itiraz kesintisi var. Oranınız %2,99, valör 3 gün. "
        "27 Kasım'da 15:18'de 612 liralık satış görünüyor; iade 1-3 iş günü içinde yansır. "
        "Yazdığınız 1.953,94 TL bu ikisinin toplamı."
    )
    user = "55.092 liralık satıştan 1.953,94 lira kesilmiş."
    assert found(reply, user, SETTLEMENT, SALE, OVERVIEW, GUIDE) == []


def test_miscalculated_amount_is_reported():
    reply = "Tek çekim payı: 29.535,00 TL x %2,99 = 883,07 TL"
    assert found(reply, SETTLEMENT, OVERVIEW, '{"amount_tl": 29535.0}') == ["tutar: 883,07 tl"]


def test_sum_or_difference_of_two_source_amounts_is_marked_as_computed():
    reply = "Brüt ile net arasındaki fark 1.953,94 TL."
    (finding,) = check_reply(reply, [SETTLEMENT], today=TODAY)
    assert finding.kind == "amount" and finding.computed
    assert finding.describe() == "tutar: 1.953,94 tl (iki kaynak tutarın toplamına ya da farkına eşit)"


def test_invented_duration_time_date_percent_and_record_number_are_reported():
    reply = (
        "İade 4-5 iş günü içinde yansır. İşlem 16:40'ta, 29 Kasım'da yapılmış. "
        "Oranınız yüzde 3,49. Kaydınız TK000123 numarasıyla açıldı."
    )
    assert found(reply, SALE, OVERVIEW, GUIDE) == [
        "oran: yüzde 3,49",
        "saat: 16:40",
        "tarih: 29 kasım",
        "süre: 4-5 iş günü",
        "kayıt numarası: TK000123",
    ]


def test_today_yesterday_and_tomorrow_need_no_source():
    assert found("Bugün 3 Aralık; dün 2 Aralık'tı, ödeme yarın 4 Aralık'ta.") == []
    assert found("Ödeme 7 Aralık'ta.") == ["tarih: 7 aralık"]


def test_seconds_are_not_read_as_a_time_and_values_are_reported_once():
    # Kaynaktaki "15:18:22" içinden "18:22" diye bir saat çıkmaz.
    assert found("İşlem 18:22'de yapılmış. Evet, 18:22.", SALE) == ["saat: 18:22"]


def test_tool_messages_with_dotted_amounts_count_as_sources():
    rejected = json.dumps({"error": "İade edilebilir tutar: 1776.50 TL."}, ensure_ascii=False)
    assert found("Kalan 1.776,50 TL için talep açabilirim.", rejected) == []


def test_device_models_and_card_digits_are_not_record_numbers():
    assert found("T200 ve A8 modellerinde, kartın son 4 hanesi 4471 olan işlem.") == []


def test_record_number_followed_by_a_time_label_is_not_a_duration():
    # "TX00008010" ile alt satırdaki "Saat:" birlikte "00008010 saat" diye okunuyordu.
    assert found("İşlem numarası: TX00008010\nSaat: 15:18\nTutar: 612,00 TL", SALE) == []
    # Yıl ile alt satırdaki "Saat:" etiketi de "2026 saat" diye okunuyordu.
    assert found("Tarih: 27 Kasım 2026\nSaat: 15:18", SALE) == []
    # Tarihin yılı da "2026 gün" diye okunuyordu.
    assert found("Satış 27 Kasım 2026 günü 15:18'de yapılmış.", SALE) == []
    assert found("Satış 27 Kasım 2026 günü yapılmış, 3 gün içinde yansır.", SALE) == ["süre: 3 gün"]
    assert found("Kayıt 48 saat içinde yanıtlanır.") == ["süre: 48 saat"]
