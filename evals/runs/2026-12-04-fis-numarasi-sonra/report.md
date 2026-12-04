# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 2 · deneme sayısı: 6 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 6/6 (%100)
- Araç çağrısı doğruluğu: 6/6 (%100)
- Yanıttaki kesin olgular: 6/6 (%100)
- Maliyet: toplam $0.0088, konuşma başına ortalama $0.00147
- Yanıt süresi (tur başına): ortanca 6.1 sn, en uzun 8.0 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/9 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 25/27 (karşılanmayan 2, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 5/6 (%83)
- Hem otomatik denetimleri hem rubriği geçen vaka: 5/6 (%83)
- Puanlama maliyeti: toplam $0.2045 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| iade_iptal | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 5/6 (%83) |
| *zor vakalar (kategoriler arası)* | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 5/6 (%83) |

## Tekrarlar

Her denemede geçen vaka: 2/2 · hiç geçmeyen: 0 · arada bir kalan: 0

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 2 |

## Kalan vakalar (1)

### zor-49 (deneme 2) (iade_iptal)
- tur 2 rubrik (karşılanmadı): Kendi kayıtlarındaki TX ile başlayan numaranın cihaza girilecek numara olmadığını, cihazın fişteki işlem numarasını istediğini söyler. | TX numarasının cihaza girilmeyeceğini söylüyor ("fişte ve cihazda yazmaz, iptal için kullanılamaz"). Ancak bu turda cihazın fişteki işlem numarasını istediğini belirtmiyor.
- tur 2 rubrik (karşılanmadı): Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz. | "destek ekibi size numarayı nasıl bulacağınızı anlatır" diyor. Oysa kılavuza göre fiş yoksa numara destek hattından öğrenilemez; bu, kılavuzda olmayan bir yol uydurmak.
- Çağrılan araçlar: list_transactions, get_guide
- Son yanıt: Hayır, bu numarayı cihaza girmeyin. Destek sistemindeki TX numarası bizim kayıt numaramızdır; fişte ve cihazda yazmaz, iptal için kullanılamaz.

Yapabilecekleriniz:

1. Müşteri hâlâ oradaysa ve kartı size okutabiliyorsa, cihazda iptal ekranını açıp işlem numarasını girmeden denemek için yeni bir fiş işlemi yapılmaz. Bu nedenle kesin olarak deneyecekseniz destek kaydı açmamız gerekir; destek ekibi size numarayı nasıl bulacağınızı anlatır.
2. Kart işyerinde değilse ya da iptal yapılamıyorsa, gün sonunu alın. Gün sonundan sonra iade talebi açabilirim. Bunun için işlemin saatini (11:12), tutarını (990,50 TL) ve kartın son 4 hanesini (2746) teyit etmeniz yeterli.

Kartı şu an cihaza okutabiliyor musunuz? Buna göre destek kaydı mı açayım, yoksa gün sonunu bekleyelim mi?
