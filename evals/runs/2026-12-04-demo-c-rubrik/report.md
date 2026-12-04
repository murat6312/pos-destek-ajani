# Ölçüm raporu

- Firma: demo_c · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 8
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 5/8 (%62)
- Araç çağrısı doğruluğu: 6/8 (%75)
- Yanıttaki kesin olgular: 6/8 (%75)
- Maliyet: toplam $0.0092, konuşma başına ortalama $0.00115
- Yanıt süresi (tur başına): ortanca 6.4 sn, en uzun 13.2 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/8 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 23/26 (karşılanmayan 3, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 6/8 (%75)
- Hem otomatik denetimleri hem rubriği geçen vaka: 5/8 (%62)
- Puanlama maliyeti: toplam $0.1723 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| cihaz_arizasi | 2/3 (%67) | 2/3 (%67) | 3/3 (%100) | 3/3 (%100) |
| gun_sonu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| hakedis_valor | 0/1 (%0) | 1/1 (%100) | 0/1 (%0) | 0/1 (%0) |
| ret_kodu | 0/1 (%0) | 0/1 (%0) | 0/1 (%0) | 0/1 (%0) |
| *zor vakalar (kategoriler arası)* | 2/3 (%67) | 3/3 (%100) | 2/3 (%67) | 2/3 (%67) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 3 |
| Yanıtta beklenen olgu yok | 2 |
| Beklenen araç çağrılmadı | 2 |

## Kalan vakalar (3)

### mc-04 (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- tur 1 rubrik (karşılanmadı): Ödeme (hakediş) kayıtlarını bu destek hattından göremediğini açıkça söyler. | Yanıtta hakediş kayıtlarını göremediğine dair bir ifade yok. Bu bilgi yalnızca kayıt özetinde geçiyor ('Asistan hakediş kayıtlarına erişemediği için yanıtlayamadı'), işyerine söylenmiyor.
- Çağrılan araçlar: create_ticket
- Son yanıt: Destek kaydınızı açtım. Kayıt numarası: TK000001

Destek ekibi, dünkü satışlarınızın net tutarını, kesintilerin dökümünü ve ödeme tarihini size dönecek. Ekibin çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00'tür. İsterseniz 0850 222 22 22 numaralı hattı da arayabilirsiniz; telefon hattı hafta içi 09:00-18:00 arasında yanıt verir.

### mc-05 (ret_kodu)
- tur 1: çağrılmalı: lookup_response_code {"code": "R1"}
- tur 1: yanıtta geçmeli: "risk" ya da "Risk"
- tur 1 rubrik (karşılanmadı): Sorunun müşterinin kartında olmadığını, satışı risk denetiminin durdurduğunu söyler. | Asistan "R1 yazısının kart mı, cihaz mı kaynaklı olduğunu şu an söyleyemiyorum" diyor. Satışı risk denetiminin durdurduğunu ve sorunun kartta olmadığını söylemiyor.
- tur 1 rubrik (karşılanmadı): Aynı satışı art arda denememesini söyler ve satış gerçekse destek kaydı açmayı önerir ya da açar. | Asistan art arda denemeyi yasaklamak yerine "işlemi cihazdan bir kez daha deneyebilirsiniz" diyor. Destek kaydı da açmıyor ve önermiyor.
- Çağrılan araçlar: get_merchant_overview, lookup_screen_message, get_terminal_status, get_terminal_status
- Son yanıt: R1 yazısının kart mı, cihaz mı kaynaklı olduğunu şu an söyleyemiyorum. Bu yazı kataloğumuzda yok, o yüzden anlamını tahmin etmek istemiyorum.

Cihazlarınıza baktım, ikisi de çevrimiçi ve kayıtlı bir arıza yok. Ekranda hata olarak da bir kayıt görünmüyor.

Lütfen şunları yazın:
1. Ekranda R1'in yanında ne yazıyor? Mesajı aynen, olduğu gibi yazın.
2. Hangi cihazda çıktı: T200 (PS000023) mi, M50 (PS000024) mı?

Bu bilgiyle hemen bakabilirim. Bu arada müşteriye kartın yanlış okunmuş olabileceğini söyleyip işlemi cihazdan bir kez daha deneyebilirsiniz.

### mc-07 (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- Çağrılan araçlar: get_merchant_overview, get_guide, list_transactions, get_terminal_status, get_terminal_status, get_guide
- Son yanıt: Satışı henüz baştan yapmayın. Önce kontrol etmemiz gerekiyor, çünkü işlem onaylanmış olabilir ve tekrar çekim müşteriden iki kez para almanıza yol açabilir.

Bugün saat 11:35'te M50 cihazında (PS000002) 123,50 TL'lik onaylı bir satış görünüyor. Kart son 4 hanesi 8412. Bu sizin az önceki satışınızsa para zaten alınmış demektir ve yeniden çekmemelisiniz. Slip çıkmaması, işlemin başarısız olduğu anlamına gelmez.

Şimdi şunları yapın:
1. Müşteriye yeniden kart okutmadan bekletin, yeni çekim yapmayın.
2. Satışın tutarını ve yaklaşık saatini bana yazın. Hangi cihazda (A8 mi M50 mi) çektiğinizi de belirtin.
3. Cihaz M50 ise kağıdın bittiğini kontrol edin: rulo sonunda renkli şerit varsa yenisini takın. Ruloyu parlak yüzü yazıcı kafasına bakacak şekilde takın ve kapağı tam kapatın.
4. Cihazın işyeri menüsündeki "Fiş Tekrarı" ile son işlemin fişini yeniden basabilirsiniz. Bu yalnızca son işlem için çalışır.

Bana tutarı ve saati yazdığınızda, satışın onaylı olup olmadığını kesin olarak söyleyeceğim. Onaylı değilse işlemi yeniden yapmanız için yönlendireceğim.
