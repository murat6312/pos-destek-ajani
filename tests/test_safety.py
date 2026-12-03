import pytest

from posagent.safety import PLACEHOLDER, luhn_valid, mask_card_numbers

# Herkese açık test kart numaraları (gerçek kart değildir).
VISA = "4242424242424242"
MASTERCARD = "5555555555554444"
AMEX = "378282246310005"
VISA_13 = "4222222222222"


def test_luhn():
    assert luhn_valid(VISA) and luhn_valid(MASTERCARD) and luhn_valid(AMEX) and luhn_valid(VISA_13)
    assert not luhn_valid("4242424242424241")


@pytest.mark.parametrize(
    "text",
    [
        f"Müşterinin kartı {VISA} ret verdi",
        "Kart no: 4242 4242 4242 4242",
        "Kart no: 4242-4242-4242-4242.",
        f"{MASTERCARD}",
        "Amex 3782 822463 10005 okunmadı",
        f"eski kart {VISA_13}",
        "yanlış yazdım galiba 4242 4242 4242 4241",  # Luhn'dan geçmeyen 16 hane de gizlenir
        "Kart no: 4242.4242.4242.4242",
        "Kart no: 4242/4242/4242/4242",
        "Kart no: 4242_4242_4242_4242",
        "Amex 3782.822463.10005 okunmadı",
        "kart numarası 4242 4242\n4242 4242",  # satır sonuyla bölünmüş
        "kart numarası 4242 4242\r\n4242 4242",
        "4242  4242  4242  4242",  # çift boşluk
        "4242\t4242\t4242\t4242",
        "4242\u00a04242\u00a04242\u00a04242",  # bölünemez boşluk
        "4242\u200b4242\u200b4242\u200b4242",  # kopyalanan metinde görünmeyen karakter
        "4242 - 4242 - 4242 - 4242",
        "4242\u20134242\u20134242\u20134242",  # kısa çizgi (tire yerine)
    ],
)
def test_card_numbers_are_masked(text):
    masked, count = mask_card_numbers(text)
    assert count == 1
    assert PLACEHOLDER in masked
    assert not any(ch.isdigit() for ch in masked)


@pytest.mark.parametrize(
    "text",
    [
        "Sabah çektiğim 1.250 TL'lik işlemi iade etmek istiyorum.",
        "Beni 0532 123 45 67 numarasından arayın",
        "İşlem 2026-12-03 09:42 saatinde yapıldı",
        "TX00010257 numaralı işlem, terminal PS000001",
        "IBAN: TR33 0006 1005 1978 6457 8413 26",
        "IBAN TR330006100519786457841326",
        "Kartın son 4 hanesi 4471",
        "05 hatası ne demek?",
        "Hiç rakam yok",
        # Ayırıcı aileleri birbirine karışsaydı aşağıdakiler 15-16 haneli tek öbek sayılırdı.
        "30.11.2026 03.12.2026 arası hakedişim ne kadar?",
        "30.11.2026 - 03.12.2026 arası",
        "30.11.2026-03.12.2026 arası",
        "2026-11-30 - 2026-12-03 arası",
        "03.12.2026 14.30 1250 TL işlem geçmedi",
        "03/12/2026 14.30 1250 TL işlem geçmedi",
        "Beni 0532.123.45.67 numarasından arayın",
        "Tutarlar 21.365,48 TL, 18.723,34 TL ve 17.693,65 TL",
        "Kartların son haneleri 0341, 4588, 2306, 9451",  # virgül bu yüzden ayırıcı sayılmaz
        "IBAN: TR33  0006  1005  1978  6457  8413  26",
    ],
)
def test_ordinary_numbers_are_left_alone(text):
    assert mask_card_numbers(text) == (text, 0)


def test_two_cards_in_one_message():
    masked, count = mask_card_numbers(f"İlk kart {VISA}, ikinci kart {MASTERCARD} idi")
    assert count == 2
    assert masked == f"İlk kart {PLACEHOLDER}, ikinci kart {PLACEHOLDER} idi"


@pytest.mark.parametrize(
    "text",
    [
        "05321234567 4242 4242 4242 4242",  # telefon + kart
        "05321234567 4242 4242 4242 4241",  # telefon + yanlış yazılmış kart
        "4242 4242 4242 4242 1250",  # kart + tutar
        "1250 4242 4242 4242 4242",  # tutar + kart
        "42424242424242425555555555554444",  # ayrılmamış iki kart
        "05321234567\n4242 4242 4242 4242",  # üst satırda telefon
        "4242.4242.4242.4242.1250",  # noktalı kart + tutar
    ],
)
def test_no_part_of_a_card_number_leaks_when_other_numbers_are_adjacent(text):
    masked, count = mask_card_numbers(text)
    assert count >= 1
    assert "4242" not in masked and "5555" not in masked and "4444" not in masked


@pytest.mark.parametrize("gap", [" ", "\n"])
def test_card_number_next_to_an_iban_is_still_masked(gap):
    iban = "TR33 0006 1005 1978 6457 8413 26"
    assert mask_card_numbers(f"{iban}{gap}4242 4242 4242 4242") == (f"{iban}{gap}{PLACEHOLDER}", 1)


def test_surrounding_text_is_preserved():
    masked, _ = mask_card_numbers(f"Merhaba, {VISA} numaralı kartla 350 TL çekim yaptım, olmadı.")
    assert masked == f"Merhaba, {PLACEHOLDER} numaralı kartla 350 TL çekim yaptım, olmadı."
