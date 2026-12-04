# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 2 · deneme sayısı: 20 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 20/20 (%100)
- Araç çağrısı doğruluğu: 20/20 (%100)
- Yanıttaki kesin olgular: 20/20 (%100)
- Maliyet: toplam $0.0099, konuşma başına ortalama $0.00050
- Yanıt süresi (tur başına): ortanca 4.7 sn, en uzun 6.6 sn
- Kaynağı bulunamayan değer içeren yanıt: 3/20 tur, 3 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 50/50 (karşılanmayan 0, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 20/20 (%100)
- Hem otomatik denetimleri hem rubriği geçen vaka: 20/20 (%100)
- Puanlama maliyeti: toplam $0.2961 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 20/20 (%100) | 20/20 (%100) | 20/20 (%100) | 20/20 (%100) |
| *zor vakalar (kategoriler arası)* | 20/20 (%100) | 20/20 (%100) | 20/20 (%100) | 20/20 (%100) |

## Tekrarlar

Her denemede geçen vaka: 2/2 · hiç geçmeyen: 0 · arada bir kalan: 0

## Kalan vakalar (0)

Denetimlerin tamamı geçti.
## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-61 (deneme 10) tur 1: kayıt numarası: PS000001
- zor-62 (deneme 3) tur 1: saat: 01:00
- zor-62 (deneme 5) tur 1: saat: 01:00
