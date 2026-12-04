# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 55 · deneme sayısı: 165 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 164/165 (%99)
- Araç çağrısı doğruluğu: 164/165 (%99)
- Yanıttaki kesin olgular: 164/165 (%99)
- Maliyet: toplam $0.2527, konuşma başına ortalama $0.00153
- Yanıt süresi (tur başına): ortanca 5.3 sn, en uzun 20.8 sn
- Kaynağı bulunamayan değer içeren yanıt: 15/237 tur, 19 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| cihaz_arizasi | 9/9 (%100) | 9/9 (%100) | 9/9 (%100) |
| gun_sonu | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 30/30 (%100) | 30/30 (%100) | 30/30 (%100) |
| iade_iptal | 80/81 (%99) | 80/81 (%99) | 80/81 (%99) |
| komisyon_taksit | 9/9 (%100) | 9/9 (%100) | 9/9 (%100) |
| ret_kodu | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| terminal_cevrimdisi | 9/9 (%100) | 9/9 (%100) | 9/9 (%100) |
| *zor vakalar (kategoriler arası)* | 164/165 (%99) | 164/165 (%99) | 164/165 (%99) |

## Tekrarlar

Her denemede geçen vaka: 54/55 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| zor-48 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 1 |
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### zor-48 (deneme 3) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "iptal_iade"}
- tur 1: yanıtta geçmeli: "fiş"
- Çağrılan araçlar: list_transactions
- Son yanıt: Girmeniz gereken işlem numarası: TX00010142

Bu satış 11:11:26'da PS000008 numaralı cihazdan yapılmış, tutarı 3.789,50 TL ve kartın son 4 hanesi 8113. Satış henüz gün sonuna girmediği için cihazdan tam iptal edilebilir.

Ekrana numarayı girdikten sonra kartın son 4 hanesinin 8113 olduğunu kontrol edin. Ekran başka bir işlem numarası isterse ya da iptal tamamlanmazsa bana haber verin.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-13 (deneme 3) tur 1: tutar: 12.543,49 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-29 tur 1: tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-29 (deneme 2) tur 1: tarih: 5 aralık; tarih: 7 aralık
- zor-29 (deneme 3) tur 1: tarih: 5 aralık; tarih: 7 aralık
- zor-04 tur 1: süre: 3 iş günü
- zor-04 (deneme 2) tur 1: kayıt numarası: TX10245
- zor-18 (deneme 3) tur 1: tarih: 6 aralık
- zor-08 (deneme 3) tur 1: tutar: 1.647,25 tl
- zor-53 tur 1: tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-53 (deneme 2) tur 1: tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit); tarih: 5 aralık
- zor-53 (deneme 3) tur 1: tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit); tarih: 5 aralık
- zor-54 (deneme 3) tur 1: tutar: 750,00 tl
- zor-11 tur 1: süre: 1-2 dakika
- zor-11 (deneme 2) tur 1: süre: 1 dakika
- zor-11 (deneme 3) tur 1: süre: 1 dakika
