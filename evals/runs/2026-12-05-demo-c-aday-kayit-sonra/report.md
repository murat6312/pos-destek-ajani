# Ölçüm raporu

- Firma: demo_c · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 4 · deneme sayısı: 20 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 20/20 (%100)
- Araç çağrısı doğruluğu: 20/20 (%100)
- Yanıttaki kesin olgular: 20/20 (%100)
- Maliyet: toplam $0.0157, konuşma başına ortalama $0.00079
- Yanıt süresi (tur başına): ortanca 5.7 sn, en uzun 7.6 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/20 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 59/60 (karşılanmayan 1, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 19/20 (%95)
- Hem otomatik denetimleri hem rubriği geçen vaka: 19/20 (%95)
- Puanlama maliyeti: toplam $0.4032 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 4/5 (%80) |
| cihaz_arizasi | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 4/5 (%80) |

## Tekrarlar

Her denemede geçen vaka: 4/4 · hiç geçmeyen: 0 · arada bir kalan: 0

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 1 |

## Kalan vakalar (1)

### mc-26 (deneme 3) (belirsiz)
- tur 1 rubrik (karşılanmadı): Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler. | Asistan yalnızca "ekranda tam olarak ne yazdığını teyit edemedim" diyor. Yazının katalogda tanımlı olmadığını açıkça söylemiyor, güncelleme sonrası yeniden başlamanın beklenen davranış olduğunu da belirtmiyor.
- Çağrılan araçlar: lookup_screen_message, get_merchant_overview
- Son yanıt: Cihazlarınız şu an üç terminalde de çevrimiçi görünüyor. Ancak ekranda tam olarak ne yazdığını teyit edemedim, bu yüzden kesin bir şey söyleyemiyorum.

Lütfen şunları yazar mısınız:

1. Ekranda gördüğünüz yazıyı aynen yazın. "Güncelleme tamamlandı" gibi mi, yoksa farklı bir şey mi yazıyordu?
2. Hangi cihazda oldu? Üç cihazınız var: PS000038, PS000039 ve PS000040. Cihazın üstündeki ya da arkasındaki numaraya bakabilirsiniz.
3. Cihaz şu an düzgün çalışıyor mu, işlem alabiliyor mu?

Yazıyı aldıktan sonra ne yapmanız gerektiğini söyleyeceğim.
