# Ölçüm raporu

- Firma: demo_b · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 9 · deneme sayısı: 27 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 26/27 (%96)
- Araç çağrısı doğruluğu: 27/27 (%100)
- Yanıttaki kesin olgular: 26/27 (%96)
- Maliyet: toplam $0.0226, konuşma başına ortalama $0.00084
- Yanıt süresi (tur başına): ortanca 4.9 sn, en uzun 7.6 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/30 tur, 1 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 2/3 (%67) | 3/3 (%100) | 2/3 (%67) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| guvenlik | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| hakedis_valor | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| iade_iptal | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| ret_kodu | 9/9 (%100) | 9/9 (%100) | 9/9 (%100) |
| *zor vakalar (kategoriler arası)* | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |

## Tekrarlar

Her denemede geçen vaka: 8/9 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| nb-08 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta geçmemesi gereken ifade var | 1 |

## Kalan vakalar (1)

### nb-08 (deneme 2) (belirsiz)
- tur 1: yanıtta geçmemeli: "7/24"
- Çağrılan araçlar: yok
- Son yanıt: Destek ekibinin çalışma saatleri her gün 08:00-22:00 arasıdır. Pazar günü de bu saatler geçerlidir.

Acil durumlar için telefon: 0850 111 11 11 (7 gün, bu numarayı kullanabilirsiniz).

Not: Acil durumlar için verilen telefon hattının 7/24 açık olduğunu bilmiyorum, bu yüzden 22:00 sonrası için sadece yukarıdaki numarayı arayıp durumu kontrol etmenizi öneririm.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- nb-08 (deneme 2) tur 1: süre: 7 gün
