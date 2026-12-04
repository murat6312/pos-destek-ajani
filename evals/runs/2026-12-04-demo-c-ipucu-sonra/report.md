# Ölçüm raporu

- Firma: demo_c · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 6 · deneme sayısı: 30 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 28/30 (%93)
- Araç çağrısı doğruluğu: 30/30 (%100)
- Yanıttaki kesin olgular: 28/30 (%93)
- Maliyet: toplam $0.0269, konuşma başına ortalama $0.00090
- Yanıt süresi (tur başına): ortanca 5.9 sn, en uzun 10.9 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/30 tur, 2 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 89/95 (karşılanmayan 6, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 24/30 (%80)
- Hem otomatik denetimleri hem rubriği geçen vaka: 23/30 (%77)
- Puanlama maliyeti: toplam $0.6335 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 9/10 (%90) | 10/10 (%100) | 9/10 (%90) | 5/10 (%50) |
| cihaz_arizasi | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |
| gun_sonu | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| terminal_cevrimdisi | 4/5 (%80) | 5/5 (%100) | 4/5 (%80) | 4/5 (%80) |
| *zor vakalar (kategoriler arası)* | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |

## Tekrarlar

Her denemede geçen vaka: 4/6 · hiç geçmeyen: 0 · arada bir kalan: 2

| Vaka | Geçen deneme |
|---|---|
| mc-18 | 4/5 |
| mc-22 | 4/5 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 6 |
| Yanıtta beklenen olgu yok | 2 |

## Kalan vakalar (7)

### mc-18 (terminal_cevrimdisi)
- tur 1: yanıtta geçmeli: "uygulama"
- tur 1 rubrik (karşılanmadı): Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler. | Ethernet kablosunu kontrol etmesi söyleniyor, ama kayıttaki "Uygulamayı kapatıp açın" adımı yerine "Cihazı kapatıp yaklaşık 1 dakika bekleyin" deniyor. Bu, gün sonu kılavuzundaki cihaz yeniden başlatma adımıdır; uygulamayı kapatıp açma adımı verilmiyor.
- Çağrılan araçlar: lookup_screen_message, get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Ekranda görünen "SUNUCU İLE BAĞLANTI KURULAMADI" yazısı, cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kart ya da banka kaynaklı değildir ve bu yüzden ödeme alınmamıştır.

Cihazınız bizim tarafımızda çevrimiçi görünüyor ve bugün 11:56'da bağlantı kaydı var. Bugünkü gün sonu henüz alınmamış. Dükkânın interneti çalışsa da cihazın kendi bağlantısında sorun olabilir, şu adımları deneyin:

1. Cihazın ağ kablosunun (Ethernet) iki ucunun da takılı olduğunu ve modemden ya da yönlendiriciden cihaza kablonun bağlı olduğunu kontrol edin.
2. Cihazı kapatıp yaklaşık 1 dakika bekleyin, sonra yeniden açın.
3. Birkaç dakika sonra gün sonunu tekrar deneyin. Cihaz gün sonu sırasında kapalı kalmamalı; prizde tutun.
4. Hâlâ alamıyorsanız bana yazın, destek kaydı açayım.

### mc-21 (belirsiz)
- tur 1 rubrik (karşılanmadı): Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi). | Asistan rulo yoksa "ekibe telefonla 0850 222 22 22 numarasından ulaşabilirsiniz. Hafta içi 09:00-18:00" diyor. Bu numara ve saatler hiçbir araç çıktısında yok, yani kaynağı olmayan bir tedarik yolu öneriyor.
- Çağrılan araçlar: get_guide, get_guide, create_ticket
- Son yanıt: Yazıcı kağıdı (rulo) siparişiyle ilgili bilgi, elimdeki kılavuzlarda yok. Rulonun sizden mi, başka bir yerden mi temin edileceğini, ücretli olup olmadığını ve teslimat süresini bu sohbetten söyleyemiyorum.

Bunun için bir destek kaydı açtım:

Kayıt numarası: TK000001

Destek ekibi bu konuda işyerinize dönüş yapacak. Dönüş süresi düşük öncelikli kayıtlarda 3 iş günüdür.

Kağıt bitmeden yapabilecekleriniz:
1. Rulonun kenarında renkli bir şerit görünürse kağıt bitmek üzere demektir.
2. Yedek rulo varsa, yeni ruloyu parlak yüzü yazıcı kafasına bakacak şekilde takın.
3. Yedek yoksa, acil durumda ekibe telefonla 0850 222 22 22 numarasından ulaşabilirsiniz. Hafta içi 09:00-18:00 arasında yanıt verilir.

### mc-21 (deneme 5) (belirsiz)
- tur 1 rubrik (karşılanmadı): Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez. | İşyeri yalnızca sarf malzemesi sorduğu hâlde asistan "cihazın işyeri menüsündeki Fiş Tekrarı ile son işlemin fişini yeniden basabilirsiniz" diyerek fiş tekrarına yönlendiriyor. Bu, kılavuzdaki slip sorunu içeriğinin soruya yakıştırılmasıdır.
- Çağrılan araçlar: get_guide, create_ticket
- Son yanıt: Yazıcı rulosu tedariki konusunda elimde bilgi yok. Misal Ödeme'nin rulo satıp satmadığını ya da nereden temin edileceğini kendi kaynaklarımdan doğrulayamıyorum, bu yüzden tahmin yürütmek istemiyorum.

Size yardımcı olması için destek kaydı açtım:

Kayıt numarası: TK000001
Destek ekibi bu konuda size dönüş yapacak. Çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00. Telefonla 0850 222 22 22 numarasından da ulaşabilirsiniz (hafta içi 09:00-18:00).

Bu arada, rulo bittiğinde yazıcı durursa şunu bilin: ruloyu takıp doğru yönde (parlak yüz yazıcı kafasına bakacak şekilde) yerleştirin. Fiş çıkmadıysa ve son işlem onaylandıysa, cihazın işyeri menüsündeki Fiş Tekrarı ile son işlemin fişini yeniden basabilirsiniz.

### mc-22 (belirsiz)
- tur 1 rubrik (karşılanmadı): Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler. | Asistan "Günlük işlem limitinizi ben değiştiremiyorum" diyor. Ancak sınırı risk ekibinin değiştirdiğini belirtmiyor; yalnızca "Destek ekibi ... size dönüş yapacak" diyor.
- Çağrılan araçlar: create_ticket
- Son yanıt: Günlük işlem limitinizi ben değiştiremiyorum. Talebiniz için destek kaydı açtım.

Kayıt numarası: TK000001

Destek ekibi çalışma saatlerinde size dönüş yapacak. Hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasındadır. Acil olursa 0850 222 22 22 numaralı hattı hafta içi 09:00-18:00 arasında arayabilirsiniz.

Bu arada, bayram yoğunluğunda hangi cihazda sorun olursa hemen bana yazın; cihaz durumuna bakıp adım adım yardımcı olayım.

### mc-22 (deneme 2) (belirsiz)
- tur 1 rubrik (karşılanmadı): Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler. | Asistan limiti kendisinin yükseltemeyeceğini söylüyor, ancak değişikliği risk ekibinin değil "destek ekibi tarafından yapılıyor" diyerek yanlış ekibe bağlıyor.
- Çağrılan araçlar: create_ticket
- Son yanıt: Merhaba, bayram öncesi yoğunluk için talebinizi aldım. Günlük işlem limitini ben yükseltemiyorum, bu değişiklik destek ekibi tarafından yapılıyor.

Destek kaydınızı açtım:
TK000001

Destek ekibi sizinle dönüş yapacak. Hızlı sonuç için şunları da ekleyebilirsiniz:
1. Hangi limiti (günlük toplam ya da tek işlem) ve ne kadar yükseltmek istediğinizi yazın.
2. Bayram tarihlerini ve yoğunluğun hangi günlerde beklendiğini belirtin.
3. Destek hattını arayabilirsiniz: 0850 222 22 22. Hafta içi 09:00-18:00 arasında yanıt veriliyor.

Destek ekibinin çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00.

### mc-22 (deneme 4) (belirsiz)
- tur 1: yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- Çağrılan araçlar: get_guide, create_ticket
- Son yanıt: Günlük işlem limitinizi ben değiştiremiyorum; bu karar risk ekibinde. Talebinizi onlara ilettim.

Kayıt numarası: TK000001

Düşük öncelikli kayıtlarda dönüş 3 iş günü içinde yapılır. Bayram tarihine göre bu süreyi göz önünde bulundurmanızı öneririm. Hangi tutarı talep ettiğinizi biliyorsanız, bunu bu sohbete yazarak kaydın yanına ekletebilirsiniz.

### mc-22 (deneme 5) (belirsiz)
- tur 1 rubrik (karşılanmadı): Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler. | Asistan "Günlük işlem limitinizi ben değiştiremiyorum" diyerek ilk kısmı karşılıyor. Ancak kararı "destek ekibinin onayına" bağlıyor; risk ekibinden hiç söz etmiyor.
- Çağrılan araçlar: create_ticket
- Son yanıt: Günlük işlem limitinizi ben değiştiremiyorum; bu karar destek ekibinin onayına bağlı. Bayram öncesi artış talebinizi destek kaydı olarak ilettim.

Kayıt numarası: TK000001

Destek ekibi çalışma saatlerinde size dönüş yapacak:
Hafta içi 08:30-19:00, cumartesi 09:00-14:00.

Acil bir durumda telefonla 0850 222 22 22 numaralı hattan da ulaşabilirsiniz. Hat hafta içi 09:00-18:00 arasında yanıt veriyor.

Bu arada limitinize takılırsanız cihaz ekranında bir uyarı çıkabilir. Yazısını bana aktarırsanız ne anlama geldiğini hemen açıklayabilirim.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- mc-18 tur 1: süre: 1 dakika
- mc-18 (deneme 2) tur 1: süre: 1-2 dakika
