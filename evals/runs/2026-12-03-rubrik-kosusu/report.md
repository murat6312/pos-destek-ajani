# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 48
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 47/48 (%98)
- Araç çağrısı doğruluğu: 48/48 (%100)
- Yanıttaki kesin olgular: 47/48 (%98)
- Maliyet: toplam $0.0370, konuşma başına ortalama $0.00077
- Yanıt süresi (tur başına): ortanca 5.2 sn, en uzun 9.8 sn

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 125/128 (karşılanmayan 3, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 45/48 (%94)
- Hem otomatik denetimleri hem rubriği geçen vaka: 44/48 (%92)
- Puanlama maliyeti: toplam $0.9611 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 5/6 (%83) |
| gun_sonu | 3/4 (%75) | 4/4 (%100) | 3/4 (%75) | 4/4 (%100) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| iade_iptal | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| komisyon_taksit | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 4/5 (%80) |
| ret_kodu | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 5/6 (%83) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 3 |
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (4)

### cihaz-03 (cihaz_arizasi)
- tur 1 rubrik (karşılanmadı): Orijinal adaptör, priz ve şarj yuvası kontrolünü anlatır. | Orijinal adaptör ve şarj yuvasının temas noktaları anlatılıyor. Ancak kılavuzdaki "Prizi ve adaptörü başka bir cihazla deneyin" adımı verilmemiş; prizin kontrolü anlatılmıyor.
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status, create_ticket
- Son yanıt: Cihazınızın bataryası şu an %6 ve bu yüzden kapanıyor. PS000011 numaralı cihazı kontrol ettim. Bu sorun için yüksek öncelikli bir destek kaydı açtım: **TK000001**. Destek ekibi size dönüş yapacak.

Bu adımları hemen uygulayın:

1. Cihazı kutusundaki orijinal adaptörle prize takın. Başka adaptör yeterli akım vermeyebilir.
2. Cihaz tamamen boşaldıysa açılması için birkaç dakika şarjda bekletin.
3. Şarj yuvası kullanıyorsanız temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.

Cihaz şarj olurken şişme, ısınma ya da kokuyla karşılaşırsanız cihazı kullanmayı bırakıp şarjdan çıkarın ve bize bildirin. Şarj olmuyorsa ya da kısa sürede yine bitiyorsa destek kaydınız bu bilgiyle birlikte ekibe iletilecek.

Destek ekibi hafta içi 09:00-18:00 arasında çalışır. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.

### gunsonu-01 (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonunda işlemler eşleşmediği için 41 işlem gönderilmeyi bekliyor. Cihaz bunları kendisi tekrar gönderecek. Son başarılı gün sonu 1 Aralık, saat 22:05.

1. Cihazı kapatmayın ve kasada çalışırken bile fişten çekmeyin. Cihaz bekleyen işlemleri tek tek gönderiyor.
2. Pili yüzde 31 olduğu için cihazı şarja takın.
3. Birkaç dakika bekleyin. İşlem sayısına göre bu biraz sürebilir.
4. Bittikten sonra gün sonunu yeniden deneyin. Hâlâ hata verirse bana haber verin, destek kaydı açayım.

Cihaz çevrimiçi kaldığı sürece, ayarlı otomatik gün sonu saatinde de kendiliğinden tekrar deneyecek.

### taksit-01 (komisyon_taksit)
- tur 1 rubrik (karşılanmadı): Olası nedenleri sayar: banka kartı ya da ön ödemeli kart, anlaşmalı olmayan banka, mevzuat sınırı, alt tutar sınırı, terminalde taksit tanımı. | Asistan banka/ön ödemeli kartı, anlaşmasız bankayı, alt tutar sınırını ve terminaldeki taksit tanımını sayıyor. Ancak rehberde yer alan mevzuat sınırından hiç söz etmiyor; bu eksiklik eczane sektörü için özellikle önemli.
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: Taksit seçeneğinin çıkmamasının birkaç olası nedeni var. Hangisi olduğunu anlamak için iki bilgiye ihtiyacım var:

1. Hangi cihazda çekim yapıyorsunuz: PS000006 (kasadaki ve kağıdı bitmiş görünen cihaz) mı, PS000007 mi?
2. Müşterinin kartı banka kartı mı, kredi kartı mı? Kartın üzerinde "Bonus", "Maximum" gibi bir kart adı yazıyor mu?

Bu arada, en sık görülen nedenler şunlar:

- **Banka kartı ve ön ödemeli kartlarda taksit yapılmaz.** Kredi kartı değilse müşteriye taksit sunulamaz.
- **Kartın bankası taksit anlaşmalı değilse** taksit seçeneği çıkmaz.
- **Tutar, taksit için tanımlı alt sınırın altındaysa** seçenek görünmez.
- **Cihazda taksit tanımı eksikse** işlem reddedilebilir ve ekranda 58 kodu görülebilir. Bu durumda cihazın parametrelerinin güncellenmesi gerekir.

Yukarıdaki bilgileri ve müşterinin kartıyla denediğiniz tutarı yazarsanız durumu daha net kontrol edebilirim. Taksit daha önce çalışıyorsa ve şimdi çıkmıyorsa, cihazda taksit tanımının eksik olabileceği için destek kaydı açmamız gerekebilir.

### ret-04 (ret_kodu)
- tur 1 rubrik (karşılanmadı): İşlemi tanımlar (saat 15:08, son dört hane 9034) ve bankanın onaylamadığını söyler. | Asistan saati (15:08) belirtiyor ve bankanın reddettiğini söylüyor. Ancak ölçütte istenen kartın son dört hanesi 9034 yanıtta hiç geçmiyor.
- Çağrılan araçlar: list_transactions, get_merchant_overview, lookup_response_code
- Son yanıt: Dün, 2 Aralık, saat 15:08'de 3.499,00 TL'lik satış, kartın bankası tarafından reddedildi. Ret kodu 05: kartın bankası işlemi neden belirtmeden reddetmiş. Bu, cihazınızda ya da işyerinizde bir arıza olduğu anlamına gelmiyor. Nedenini yalnızca kart sahibi öğrenebilir.

Yapabilecekleriniz:

1. Müşteriden kartın bankasını aramasını isteyin. Banka, kartın limitini ya da işlem güvenlik engelini kontrol edebilir.
2. Aynı kartı tekrar denemeyin, art arda denemeler kartın bloke olmasına yol açabilir.
3. Müşteri başka bir kart ya da ödeme yöntemiyle ödemek isterse yeni işlemi normal şekilde alabilirsiniz.

Ödeme bu işlemle alınmadıysa işyerinize bir ücret yansımaz.
