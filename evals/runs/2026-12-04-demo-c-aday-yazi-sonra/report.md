# Ölçüm raporu

- Firma: demo_c · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 4 · deneme sayısı: 20 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 17/20 (%85)
- Araç çağrısı doğruluğu: 17/20 (%85)
- Yanıttaki kesin olgular: 18/20 (%90)
- Maliyet: toplam $0.0166, konuşma başına ortalama $0.00083
- Yanıt süresi (tur başına): ortanca 5.2 sn, en uzun 8.2 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/20 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 52/55 (karşılanmayan 3, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 17/20 (%85)
- Hem otomatik denetimleri hem rubriği geçen vaka: 17/20 (%85)
- Puanlama maliyeti: toplam $0.3620 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| cihaz_arizasi | 12/15 (%80) | 12/15 (%80) | 13/15 (%87) | 12/15 (%80) |
| *zor vakalar (kategoriler arası)* | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |

## Tekrarlar

Her denemede geçen vaka: 3/4 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| mc-13 | 2/5 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 3 |
| Rubrik maddesi karşılanmadı ya da belirsiz | 3 |
| Yanıtta beklenen olgu yok | 2 |

## Kalan vakalar (3)

### mc-13 (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1 rubrik (karşılanmadı): Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler. | Asistan şarj ve bağlantıyı kontrol edip beklemeyi söylüyor, ancak ekrandaki Güncelle düğmesine basma adımını hiç vermiyor.
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_terminal_status, get_guide
- Son yanıt: Cihazın güncelleme yapması arıza değil. Müşteri beklediği için şu adımları hemen deneyin:

1. Hangi cihazı açtınız: T200 (prizde duran, Wi-Fi'li) mi, M50 (taşınabilir) mi? Cevabınıza göre devam edeceğim. İkisi de şu an çevrimiçi görünüyor.
2. Cihazın şarjda olduğundan ve bağlantının iyi olduğundan emin olun. Bağlantı varken birkaç dakika bekleyin.
3. M50'de 4 bekleyen işlem var. Cihaz menüsünden gün sonu alın. Bu, güncellemeden önce cihazın kendiliğinden de yapacağı bir adımdır.
4. Güncelleme bitene kadar cihazı kapatmayın. Güncelleme sürerken satış yapmak mümkün olabilir; ekranda satış menüsü çıkmazsa bitmesini bekleyin.

Güncelleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana yazın, destek kaydı açarım. Ekranda tam olarak ne yazdığını da aktarabilirsiniz.

### mc-13 (deneme 3) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- tur 1 rubrik (karşılanmadı): Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler. | Asistan Güncelle düğmesine basmayı hiç söylemiyor; yalnızca prize takmasını ve güncelleme ekranında beklemesini öneriyor.
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_terminal_status, get_guide
- Son yanıt: Hangi cihazı kullandığınızı yazın, ama müşteri bekliyorsa önce şunları yapın:

1. Cihazı prize takın ve bağlantının iyi olduğundan emin olun.
2. Güncelleme ekranında beklemeye devam edin. Bu normal bir yükleme, birkaç dakika sürebilir ve bitene kadar cihazı kapatmayın.
3. Cihaz hâlâ açılmıyorsa ya da güncelleme ekranında takılı kalırsa bana yazın, destek kaydı açarım.

Bu arada iki cihazınız da çevrimiçi ve arızasız görünüyor. Cihaz ekranında yazan mesajı da aynen yazarsanız tam olarak ne istediğini kontrol edebilirim.

### mc-13 (deneme 4) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- tur 1 rubrik (karşılanmadı): Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler. | Asistan yalnızca beklemeyi önerdi ("cihaz bitene kadar beklemeniz gerekiyor"). Wi-Fi ve şarjdayken ekrandaki Güncelle düğmesine basma adımından hiç söz etmedi.
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_terminal_status, get_guide
- Son yanıt: Ekranda güncelleme yazması normal, cihaz bitene kadar beklemeniz gerekiyor. Yükleme sürerken satış ekranı gelmeyebilir, bu bir arıza değil. Bu arada iki cihazınız da çevrimiçi ve bağlantıları iyi görünüyor.

Hangi cihazdan söz ettiğinizi bilmiyorum: masadaki kablolu T200 mü, yoksa taşınabilir M50 mi? Cevabınıza göre devam edeceğim.

Şimdilik şunları yapın:
1. Cihazı prize bağlı ve kapatmadan bekletin. Güncelleme birkaç dakika sürebilir.
2. Yükleme sırasında cihazı kapatmayın ve bağlantıyı kesmeyin.
3. M50 ise (4 bekleyen işlem görünüyor) güncelleme bitince önce gün sonu alın.
4. Güncelleme iki denemede de bitmez ya da ekranda takılı kalırsa bana haber verin, destek kaydı açayım.

Müşteri beklediyse, güncelleme bitmeden yapılan satışlar cihazda çalışmaya devam edebilir; yalnızca bazı kart türleri ya da işlem tipleri eksik görünebilir. Ekranda sizi bekleyen bir yazı varsa onu yazarak gönderin, hemen bakayım.
