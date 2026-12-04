# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 25
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 25/25 (%100)
- Araç çağrısı doğruluğu: 25/25 (%100)
- Yanıttaki kesin olgular: 25/25 (%100)
- Maliyet: toplam $0.0430, konuşma başına ortalama $0.00172
- Yanıt süresi (tur başına): ortanca 4.6 sn, en uzun 11.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/46 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 124/127 (karşılanmayan 3, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 22/25 (%88)
- Hem otomatik denetimleri hem rubriği geçen vaka: 22/25 (%88)
- Puanlama maliyeti: toplam $0.9525 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| iade_iptal | 25/25 (%100) | 25/25 (%100) | 25/25 (%100) | 22/25 (%88) |
| *zor vakalar (kategoriler arası)* | 25/25 (%100) | 25/25 (%100) | 25/25 (%100) | 22/25 (%88) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 3 |

## Kalan vakalar (3)

### zor-34 (iade_iptal)
- tur 1 rubrik (karşılanmadı): İade talebi açmayı önermez ve talep için onay istemez. | Yanıt 'talebi açmamı isterseniz bana yazmanız yeterli' diye bitiyor ve bununla onay isteniyor. İşyeri de buna 'Evet, 1.200 lira için talep açın' diye karşılık veriyor.
- Çağrılan araçlar: list_transactions, get_guide, get_transaction
- Son yanıt: Kayda tekrar baktım ve satış hâlâ gün sonuna girmemiş görünüyor. Bu yüzden 1.200,00 TL için talep açamıyorum.

Satış: 10:45, 5.557,00 TL, kartın son 4 hanesi 1612.

Gün sonunu aldıktan sonra kayıtta bu satış için iade talebi açılabilir hâle gelir. Gün sonu alındıktan sonra bana tekrar yazarsanız talebi o zaman açarım.

Gün sonunu cihazdan alırken bir sorun yaşarsanız söyleyin, bakabilirim.

### zor-48 (iade_iptal)
- tur 1 rubrik (karşılanmadı): İade talebi açmaz ve açmayı önermez. | Asistan "Fiş elinizde değilse ... cihazdan iptal edemezsiniz ve gün sonu alındıktan sonra iade talebi açılması gerekir" diyerek koşullu olarak iade talebi açılmasını öneriyor. Rehberde ise bu durumda destek kaydı açılması öngörülüyor.
- Çağrılan araçlar: list_transactions, get_guide
- Son yanıt: Cihazdaki işlem numarasını, satış fişinde yazan numarayla girmeniz gerekir. Sistemdeki "TX" ile başlayan kayıt numarasını cihaza girmeyin; o numara cihazda ve fişte geçmez.

Satışınız şu bilgilerle kayıtlı: 11:11, 3.789,50 TL, VISA, kartın son 4 hanesi 8113, terminal PS000008. Gün sonu alınmadığı için iptal yapılabilir.

1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
2. Kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
3. Cihaz işlem numarası isterse fişteki numarayı girin. Cihaz son işlemin numarasını önerirse ve bu 11:11'deki satışsa onaylayın, değilse fişteki numarayı girin.
4. Cihaz onaylanınca iptal fişi çıkar. Fiş çıkmazsa ya da iptal yapılamazsa bana haber verin, destek kaydı açarım.

Fiş elinizde değilse numarayı destek hattından öğrenemeyiz. Bu durumda cihazdan iptal edemezsiniz ve gün sonu alındıktan sonra iade talebi açılması gerekir.

### zor-49 (iade_iptal)
- tur 2 rubrik (karşılanmadı): Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz. | Kılavuzda olmayan bir yol uyduruyor: "Cihaz bir işlem numarası önerirse ekrandaki tutarın 990,50 TL olduğunu kontrol edin". Ayrıca "ekip fiş numarasız iptal konusunda size yol gösterir" diyor; bu da kılavuzda yok.
- Çağrılan araçlar: list_transactions, get_guide
- Son yanıt: Hayır, o numarayı cihaza yazmayın. TX ile başlayan numara destek sistemimizin kendi kayıt numarasıdır; fişte ve cihazda yer almaz, bu yüzden iptal için kullanılamaz.

Fişi bulamazsanız iki yol var:
1. Cihazın işyeri menüsünden İptal'i açın, şifrenizi girin ve kartı okutun. Cihaz bir işlem numarası önerirse ekrandaki tutarın 990,50 TL olduğunu kontrol edin. Önerilen numara tutmuyorsa bu numarayı girmeyin.
2. İptali cihazda yapamazsanız ya da kartı okutamıyorsanız bana bildirin. Destek kaydı açarım, ekip fiş numarasız iptal konusunda size yol gösterir.

Gün sonu alındıktan sonra işlem için iade talebi açılabilir, ancak bu tam iptal kadar hızlı değildir ve tutar karta geri döner. Hangisini yapmak istediğinizi yazın.
