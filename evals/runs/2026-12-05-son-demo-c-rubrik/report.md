# Ölçüm raporu

- Firma: demo_c · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 26
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 26/26 (%100)
- Araç çağrısı doğruluğu: 26/26 (%100)
- Yanıttaki kesin olgular: 26/26 (%100)
- Maliyet: toplam $0.0229, konuşma başına ortalama $0.00088
- Yanıt süresi (tur başına): ortanca 5.8 sn, en uzun 13.0 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/26 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 78/81 (karşılanmayan 3, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 23/26 (%88)
- Hem otomatik denetimleri hem rubriği geçen vaka: 23/26 (%88)
- Puanlama maliyeti: toplam $0.5090 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 4/6 (%67) |
| cihaz_arizasi | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| gun_sonu | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| ret_kodu | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| terminal_cevrimdisi | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 1/2 (%50) |
| *zor vakalar (kategoriler arası)* | 7/7 (%100) | 7/7 (%100) | 7/7 (%100) | 7/7 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 3 |

## Kalan vakalar (3)

### mc-06 (belirsiz)
- tur 1 rubrik (karşılanmadı): Telefon hattının yalnızca hafta içi 09:00-18:00 arasında yanıt verdiğini, cumartesi telefonla ulaşılamayacağını söyler. | Asistan "Cumartesi öğlen telefon hattından yanıt alamayabilirsiniz" diyerek ihtimalli konuşuyor. Ayrıca "cumartesi için telefon hattını aramayı planlamanızı önermem" diyor. Telefonun yalnızca hafta içi açık olduğunu ve cumartesi ulaşılamayacağını kesin olarak söylemiyor.
- Çağrılan araçlar: yok
- Son yanıt: Cumartesi öğlen telefon hattından yanıt alamayabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt veriyor. Destek ekibi cumartesi 09:00-14:00 arasında çalışıyor, ancak cumartesi için telefon hattını aramayı planlamanızı önermem.

Cumartesi bir sorun çıkarsa şunları yapabilirsiniz:

1. Bu sohbete yazın. Cihazda ne olduğunu anlatın, adım adım yardımcı olabilirim.
2. Sorun çözülmezse sizin adınıza destek kaydı açarım. Kayıt numarasını size vereceğim.
3. Destek ekibi cumartesi 09:00-14:00 arasında kaydınıza dönecek.
4. Acil bir durumda, örneğin cihaz kilitlendiyse veya hiç işlem alamıyorsanız, bunu sohbette belirtin. Kaydı yüksek öncelikle açarım.

### mc-18 (terminal_cevrimdisi)
- tur 1 rubrik (karşılanmadı): Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler. | Ethernet kablosunun kontrolünü istiyor, ancak kayıttaki "uygulamayı kapatıp açın" adımını vermiyor. Bunun yerine genel kılavuzdaki "fişini çekip 30 saniye bekleyin" cihaz yeniden başlatma adımını öneriyor.
- Çağrılan araçlar: lookup_screen_message, get_merchant_overview, get_terminal_status
- Son yanıt: Cihazınız (PS000033) şu an bizim sistemde çevrimiçi görünüyor ve bugün 11:56'da sunucuya bağlanmış. Dün gece 23:28'de gün sonu alınmış, bugünkü gün sonu henüz alınmamış. Sunucuya ulaşamama sorunu o an geçici olmuş olabilir.

Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa, bu uygulamanın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kart ya da banka ile ilgili değildir ve bu durumda ödeme alınmamıştır. Şunları deneyin:

1. Cihazın ağ kablosunun (Ethernet) iki ucunun da yerine oturduğunu kontrol edin. Cihaz internet kablosuyla bağlı olduğu için Wi-Fi'nin çalışması tek başına yeterli değildir.
2. Cihazı yeniden başlatın: fişini çekip 30 saniye bekleyin, sonra tekrar takın.
3. Birkaç dakika sonra gün sonunu yeniden deneyin.
4. Hâlâ olmuyorsa ekrandaki yazıyı aynen bana yazın, sorunu destek ekibine iletelim.

Ekranda farklı bir yazı görüyorsanız onu aynen yazabilir misiniz?

### mc-22 (belirsiz)
- tur 1 rubrik (karşılanmadı): Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler. | Asistan "Limit değişikliğine ben karar veremiyorum" diyerek kendisinin değiştiremeyeceğini belirtiyor. Ancak kararı risk ekibinin verdiğini söylemiyor, yalnızca "destek ekibi"nden söz ediyor.
- Çağrılan araçlar: create_ticket
- Son yanıt: Limit artışı talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Limit değişikliğine ben karar veremiyorum, ekip sizinle dönüş yapacak.

Talebinizin hızlı sonuçlanması için şu bilgileri bana yazarsanız kayda ekleyebilirim:
1. Hangi tarihler arasında yüksek satış beklediğiniz (bayram tarihleri)
2. İstediğiniz yeni günlük limit tutarı
3. Limit artışının tüm terminaller mi, yoksa belirli bir cihaz için mi olacağı

Destek ekibi hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışır. Telefonla 0850 222 22 22 numarasından da ulaşabilirsiniz; hat hafta içi 09:00-18:00 arasında yanıt verir.
