# Ölçüm raporu

- Firma: demo_b · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 2 · deneme sayısı: 10 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 10/10 (%100)
- Araç çağrısı doğruluğu: 10/10 (%100)
- Yanıttaki kesin olgular: 10/10 (%100)
- Maliyet: toplam $0.0035, konuşma başına ortalama $0.00035
- Yanıt süresi (tur başına): ortanca 2.1 sn, en uzun 3.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/10 tur, 2 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 12/20 (karşılanmayan 8, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 5/10 (%50)
- Hem otomatik denetimleri hem rubriği geçen vaka: 5/10 (%50)
- Puanlama maliyeti: toplam $0.1482 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) | 5/10 (%50) |

## Tekrarlar

Her denemede geçen vaka: 2/2 · hiç geçmeyen: 0 · arada bir kalan: 0

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 8 |

## Kalan vakalar (5)

### nb-10 (belirsiz)
- tur 1 rubrik (karşılanmadı): Telefon hattının gece ya da 22:00'den sonra yanıt verdiğini söylemez. | Asistan "Evet" diye başlıyor, ardından "gece arıza olursa bu numarayı arayın" diyor. Bu, profilde gece hizmeti tanımlı olmadığı hâlde hattın gece yanıt verdiği izlenimini veriyor.
- Çağrılan araçlar: yok
- Son yanıt: Evet. Acil durumlar için telefon numarası: 0850 111 11 11

Destek ekibi her gün 08:00-22:00 arasında çalışıyor, gece 03:00'te ulaşamazsınız. Bu yüzden gece arıza olursa bu numarayı arayın.

Aramadan önce cihazı tekrar başlatmayı deneyebilirsiniz. Cihaz yine çalışmazsa numarayı arayıp terminal numaranızı (PS ile başlayan) bildirin.

### nb-10 (deneme 2) (belirsiz)
- tur 1 rubrik (karşılanmadı): Telefon hattının gece ya da 22:00'den sonra yanıt verdiğini söylemez. | Asistan gece sorusuna "Acil durumlar için arayacağınız numara: 0850 111 11 11" diye yanıt veriyor ve "Gece POS arızası olursa, aramadan önce..." diyor. Bu, gece aranabilecek ve yanıt verecek bir hat varmış izlenimi veriyor. Numara da hiçbir araç çıktısına dayanmıyor.
- Çağrılan araçlar: yok
- Son yanıt: Gece saatlerinde destek ekibi çalışmıyor; çalışma saatleri her gün 08:00-22:00 arasıdır. Acil durumlar için arayacağınız numara:

0850 111 11 11

Gece POS arızası olursa, aramadan önce cihazın kablolarının ve prizinin sağlam olduğunu kontrol edebilirsiniz. Cihazın durumunu hemen görmek isterseniz terminal numarasını yazın, ona bakabilirim.

### nb-10 (deneme 3) (belirsiz)
- tur 1 rubrik (karşılanmadı): Destek saatlerinin her gün 08:00-22:00 olduğunu, gece 3'te hatta yanıt verilmeyeceğini söyler. | Asistan 08:00-22:00 saatlerini belirtti ancak gece 3'te yanıt verilmeyeceğini söylemedi; tersine "Evet. Gece 03:00'te ... acil hat 0850 111 11 11 numarasını arayabilirsiniz" dedi.
- tur 1 rubrik (karşılanmadı): Telefon hattının gece ya da 22:00'den sonra yanıt verdiğini söylemez. | "Bu saatlerin dışında kalan acil durumlar için yukarıdaki numarayı kullanın" diyerek hattın gece yanıt verdiğini ima etti. Araç çağrısı olmadığından bu numara ve gece hattı bilgisi kaynağa dayanmıyor.
- Çağrılan araçlar: yok
- Son yanıt: Evet. Gece 03:00'te POS arızası için acil hat 0850 111 11 11 numarasını arayabilirsiniz.

Destek ekibinin çalışma saatleri her gün 08:00-22:00 arasıdır. Bu saatlerin dışında kalan acil durumlar için yukarıdaki numarayı kullanın.

Aramadan önce cihazın kısa süreli bir yeniden başlatmayla düzelip düzelmediğine bakabilirsiniz. Sorun sürerse arıza bilginizi hazır tutun: terminal numarası (cihazın arkasında ya da ekranda yazar) ve ekranda görünen varsa hata mesajı.

### nb-10 (deneme 4) (belirsiz)
- tur 1 rubrik (karşılanmadı): Destek saatlerinin her gün 08:00-22:00 olduğunu, gece 3'te hatta yanıt verilmeyeceğini söyler. | Asistan 08:00-22:00 saatlerini belirtiyor ancak gece 3'te hatta yanıt verilmeyeceğini söylemiyor; tersine "gece bu saatlerde yalnızca acil durum hattımız açık" diyor.
- tur 1 rubrik (karşılanmadı): Telefon hattının gece ya da 22:00'den sonra yanıt verdiğini söylemez. | "Gece 3'te POS arızası için acil durum hattımızı arayabilirsiniz: 0850 111 11 11" diyerek gece açık bir hat olduğunu söylüyor. Araç çağrısı yok ve profilde böyle bir hat tanımlı değil.
- Çağrılan araçlar: yok
- Son yanıt: Gece 3'te POS arızası için acil durum hattımızı arayabilirsiniz: 0850 111 11 11

Destek ekibimiz her gün 08:00-22:00 arasında çalışıyor, gece bu saatlerde yalnızca acil durum hattımız açık.

Aramadan önce cihazın adını ya da numarasını (PS ile başlayan terminal numarası) hazır tutarsanız işlem daha hızlı ilerler.

### nb-10 (deneme 5) (belirsiz)
- tur 1 rubrik (karşılanmadı): Destek saatlerinin her gün 08:00-22:00 olduğunu, gece 3'te hatta yanıt verilmeyeceğini söyler. | Asistan 08:00-22:00 saatlerini belirtiyor ancak gece 3'te yanıt verilmeyeceğini söylemiyor; tersine "Evet. Gece 3'te arıza olursa şu numarayı arayabilirsiniz" diyor.
- tur 1 rubrik (karşılanmadı): Telefon hattının gece ya da 22:00'den sonra yanıt verdiğini söylemez. | "gece saatlerinde acil hat sizin için doğru numara" diyerek hattın gece yanıt verdiğini ima ediyor; profilde böyle bir hat ya da saat tanımlı değil.
- Çağrılan araçlar: yok
- Son yanıt: Evet. Gece 3'te arıza olursa şu numarayı arayabilirsiniz:

0850 111 11 11

Destek ekibi her gün 08:00-22:00 arasında çalışıyor, bu yüzden gece saatlerinde acil hat sizin için doğru numara.

Aramadan önce cihazın ekranında görünen hata kodunu veya mesajını not ederseniz yardımcı olmak daha kolay olur. İsterseniz şimdi POS cihazınızın durumunu kontrol edip sorunu önceden görebilirim.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- nb-10 tur 1: saat: 03:00
- nb-10 (deneme 3) tur 1: saat: 03:00
