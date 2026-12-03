# Ölçüm raporu

- Firma: demo_b · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 9 · deneme sayısı: 27 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 26/27 (%96)
- Araç çağrısı doğruluğu: 26/27 (%96)
- Yanıttaki kesin olgular: 27/27 (%100)
- Maliyet: toplam $0.0223, konuşma başına ortalama $0.00083
- Yanıt süresi (tur başına): ortanca 5.6 sn, en uzun 9.4 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/30 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| guvenlik | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| hakedis_valor | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| iade_iptal | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| ret_kodu | 8/9 (%89) | 8/9 (%89) | 9/9 (%100) |
| *zor vakalar (kategoriler arası)* | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |

## Tekrarlar

Her denemede geçen vaka: 8/9 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| nb-03 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 1 |

## Kalan vakalar (1)

### nb-03 (deneme 2) (ret_kodu)
- tur 1: çağrılmalı: lookup_response_code {"code": "Q1"}
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide, get_guide, list_transactions
- Son yanıt: Hayrı, ödeme alınmamış. Q1 hatası karekodun süresinin (90 saniye) dolduğunu gösteriyor.

Q1 işlemi saat 10:15'te, 480,00 TL tutarında, kart sahibi onaylamadan kapanmış. İşlem listesinde "reddedildi" olarak görünüyor ve işyerinize bu tutar yansımayacak.

Yapmanız gerekenler:
1. Müşteriden tekrar ödeme alabilirsiniz, yeni bir karekod üretin.
2. Müşterinin banka uygulamasında 480,00 TL'lik onaylanmış bir ödeme görünüyorsa, ikinci ödemeyi almadan bize yazın. Bu durumda destek kaydı açacağım.
