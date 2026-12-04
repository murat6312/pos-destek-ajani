"""Çekirdek bilginin sahada yanlış anlatıldığında zarar veren maddeleri.

Kılavuz ve kod metinleri serbestçe düzeltilebilir; buradaki maddeler ise davranışı belirler. Biri
değişecekse önce ilgili ölçüm vakası yazılır (bkz. evals/holdout/README.md).
"""

import pytest

from posagent.firm import load_guides, load_response_codes

CODES = load_response_codes()
GUIDES = load_guides()


def test_code_table_covers_the_codes_devices_show():
    expected = "00 01 02 03 04 05 06 07 08 09 11 12 13 14 15 25 28 29 30 33 36 38 41 43 51 52 53 54 55 57 58 61 62 63 65 75 76 77 78 79 85 91 92 93 95 96 98 99"
    assert set(expected.split()) <= set(CODES)


@pytest.mark.parametrize("code", ["00", "08", "11", "85"])
def test_approval_codes_ask_for_nothing_from_the_card_holder(code):
    assert "nayla" in CODES[code]["meaning"] and CODES[code]["resolved_by"] == "isyeri"


@pytest.mark.parametrize("code", ["63", "76"])
def test_key_mismatch_is_not_blamed_on_the_card(code):
    """Cihazın anahtarı bankadakiyle eşleşmediğinde başka kart istemek müşteriyi boşuna geri çevirir."""
    entry = CODES[code]
    assert entry["retry"] is True and entry["resolved_by"] == "odeme_kurulusu"
    assert "artla ilgili değil" in entry["detail"] and "aşka bir kart" not in entry["merchant_action"]


def test_contactless_limit_is_solved_with_the_same_card():
    entry = CODES["65"]
    assert entry["retry"] is True and "Aynı kartı cihaza takarak" in entry["merchant_action"]
    assert "aynı kart" in GUIDES["kart_okuma"].body.lower()


def test_already_cancelled_void_is_not_retried():
    assert CODES["98"]["retry"] is False and "daha önce iptal edilmiş" in CODES["98"]["detail"]
    assert "Yanıt kodu 98" in GUIDES["iptal_iade"].body


def test_reconciliation_error_completes_by_itself():
    assert "gün sonunu kendisi yeniden dener" in CODES["95"]["detail"]
    body = GUIDES["gun_sonu"].body
    assert "gün sonunu kendisi yeniden dener" in body and "elle yeniden deneyin" in body


def test_unfinished_end_of_day_blocks_sales_and_records_are_never_deleted():
    body = GUIDES["gun_sonu"].body
    assert "yeni satışa geçmez" in body and "arıza değildir" in body
    assert "fabrika ayarlarına döndürmek" in body and "iptal edilmiş sayılır" in body
    assert "Tamamlanmamış gün sonu" in GUIDES["baglanti"].body


def test_void_asks_for_the_transaction_number_on_the_slip():
    body = GUIDES["iptal_iade"].body
    assert "İŞLEM NO" in body and "FİŞ NO ve Z NO mali fiş numaralarıdır" in body
    assert "İptalde tutar sorulmaz" in body


def test_offline_card_sales_are_never_promised():
    body = GUIDES["baglanti"].body
    assert "bankanın o işyerine verdiği izne ve kartın kendisine bağlıdır" in body and "kesin konuşulmaz" in body


def test_pending_reversal_blocks_the_next_sale():
    assert "yeni satışa geçmez" in GUIDES["zaman_asimi_ters_islem"].body
    assert "Gönderilmeyi bekleyen ters işlem" in GUIDES["baglanti"].body


def test_bank_option_screen_does_not_cancel_the_sale():
    assert "**satışı iptal etmez**" in GUIDES["taksit_komisyon"].body


def test_receipt_reprint_covers_only_the_last_transaction():
    body = GUIDES["yazici"].body
    assert "Fiş Tekrarı" in body and "Yalnızca son işlem için geçerlidir" in body


def test_interrupted_parameter_download_keeps_the_old_parameters():
    body = GUIDES["yazilim_parametre"].body
    assert "önceki (eski) parametreleriyle çalışmaya devam eder" in body and "kendiliğinden de başlayabilir" in body
