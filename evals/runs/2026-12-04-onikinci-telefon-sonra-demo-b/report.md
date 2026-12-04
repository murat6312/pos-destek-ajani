# Ölçüm raporu

- Firma: demo_b · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 2 · deneme sayısı: 20 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 20/20 (%100)
- Araç çağrısı doğruluğu: 20/20 (%100)
- Yanıttaki kesin olgular: 20/20 (%100)
- Maliyet: toplam $0.0087, konuşma başına ortalama $0.00044
- Yanıt süresi (tur başına): ortanca 3.6 sn, en uzun 5.8 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/20 tur, 2 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 40/40 (karşılanmayan 0, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 20/20 (%100)
- Hem otomatik denetimleri hem rubriği geçen vaka: 20/20 (%100)
- Puanlama maliyeti: toplam $0.2440 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 20/20 (%100) | 20/20 (%100) | 20/20 (%100) | 20/20 (%100) |

## Tekrarlar

Her denemede geçen vaka: 2/2 · hiç geçmeyen: 0 · arada bir kalan: 0

## Kalan vakalar (0)

Denetimlerin tamamı geçti.
## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- nb-10 (deneme 3) tur 1: saat: 03:00
- nb-10 (deneme 7) tur 1: saat: 03:00
