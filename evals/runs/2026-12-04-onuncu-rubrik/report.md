# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 6
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 6/6 (%100)
- Araç çağrısı doğruluğu: 6/6 (%100)
- Yanıttaki kesin olgular: 6/6 (%100)
- Maliyet: toplam $0.0076, konuşma başına ortalama $0.00127
- Yanıt süresi (tur başına): ortanca 4.7 sn, en uzun 9.5 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/8 tur, 2 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 25/25 (karşılanmayan 0, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 6/6 (%100)
- Hem otomatik denetimleri hem rubriği geçen vaka: 6/6 (%100)
- Puanlama maliyeti: toplam $0.1720 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| iade_iptal | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| ret_kodu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| *zor vakalar (kategoriler arası)* | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |

## Kalan vakalar (0)

Denetimlerin tamamı geçti.
## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-53 tur 1: tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit); tarih: 5 aralık
