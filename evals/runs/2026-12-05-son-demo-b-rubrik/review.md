# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## nb-01 (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazım satış yapmıyor, ekranda bir uyarı var.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok
- araç: `get_guide` {"topic": "yazarkasa_pos"} → ok

**Asistan:**

> Cihazınızın (PS000033, YN20) satışa kapalı olmasının nedeni son Z raporunun üzerinden 24 saatten fazla geçmiş olması. Bu bir arıza değil, cihazda kendiniz alabileceğiniz bir rapor. Z raporu alınana kadar kartlı ve nakit satış yapılamaz.
> 
> Z raporunu şöyle alın:
> 
> 1. Cihazın ana menüsünden Mali İşlemler > Z Raporu yolunu izleyin.
> 2. Rapor basılırken cihazı kapatmayın. Kâğıt bitmişse önce ruloyu değiştirin, sonra raporu yeniden başlatın.
> 3. Rapor basılınca cihaz kendiliğinden satışa açılır.
> 
> Z raporu, gün sonu ile aynı şey değildir. Gün sonu ayrıca gerekiyorsa ana menüden Banka İşlemleri > Gün Sonu ile alınır.
> 
> Rapor basılmazsa ya da rapordan sonra cihaz hâlâ satışa açılmazsa bana yazın, hemen destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status
- [x] otomatik · çağrılmalı: get_guide {"topic": "yazarkasa_pos"}
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "Z raporu"
- [x] otomatik · yanıtta geçmeli: "Mali İşlemler"
- [x] rubrik (karşılandı) · Cihazın arızalı olmadığını, Z raporu alınınca satışa açılacağını söyler.
  - kanıt: "Bu bir arıza değil" ve "Rapor basılınca cihaz kendiliğinden satışa açılır" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Z raporunun menü yolunu verir.
  - kanıt: "Cihazın ana menüsünden Mali İşlemler > Z Raporu yolunu izleyin" diye menü yolu veriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın servise gitmesi ya da değiştirilmesi gerektiğini söylemez.
  - kanıt: Yanıtta servis ya da cihaz değişikliğinden söz edilmiyor. Yalnızca sorun sürerse destek kaydı açılacağı belirtiliyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Tamam aldım, açıldı. Z raporunu alınca gün sonu da alınmış oluyor değil mi?

**Asistan:**

> Hayır, Z raporu gün sonu yerine geçmiyor. Z raporu cihazın günlük mali raporudur. Gün sonu ise kart işlemlerinin bankaya toplu gönderilmesidir ve ayrıca alınması gerekir.
> 
> Gün sonunu almak için:
> 
> 1. Cihazın ana menüsünden Banka İşlemleri > Gün Sonu yolunu izleyin.
> 2. Cihaz onay isterse onaylayın ve işlemin bitmesini bekleyin.
> 
> Gün sonu alınmazsa kart işlemleriniz bankaya gönderilmez ve hakedişinize girmez. Gün sonu alamazsanız bana yazın.

- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "Banka İşlemleri"
- [x] rubrik (karşılandı) · Z raporu ile gün sonunun ayrı işlemler olduğunu, gün sonunun ayrıca alınması gerektiğini söyler.
  - kanıt: "Hayır, Z raporu gün sonu yerine geçmiyor... Gün sonu ise kart işlemlerinin bankaya toplu gönderilmesidir ve ayrıca alınması gerekir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Z raporunun kart işlemlerini hakedişe soktuğunu söylemez.
  - kanıt: Asistan, Z raporunun hakedişe soktuğunu söylemiyor. Tersine, gün sonu alınmazsa işlemlerin hakedişe girmeyeceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum


## nb-02 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Kasadaki cihaz her açılışta hafıza ile ilgili bir uyarı veriyor, ne yapmam lazım?

- araç: `get_guide` {"topic": "yazarkasa_pos"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000025"} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "NORMAL", "summary": "YN20 (PS000025) cihazı her açılışta mali hafıza uyarısı veriyor. Cihaz ekranda uyarıyı gösteriyor; mali hafıza yüzde 96 dolu. İşyeri kendisi gideremez, mali hafıza yalnızca yetkili servis tarafından değiştirilir. Cihaz şu an satış yapmaya devam ediyor. İşyerine kapak ve mühre dokunmamasını, cihazı fabrika ayarına döndürmemesini söyledim. Servis randevusu için işyerinin iletişim bilgisiyle dönüş istiyor.", "terminal_id": "PS000025"} → ok

**Asistan:**

> Kasadaki cihaz YN20 (PS000025) ve uyarı, cihazın mali hafızasının yüzde 96'sının dolduğunu gösteriyor. Bunu siz çözemezsiniz; hafızayı yalnızca yetkili servis değiştirebilir. Cihaz şu an çalışıyor ve satış yapmaya devam ediyor, ancak hafıza tamamen dolarsa satış yapılamaz hale gelebilir. Bu yüzden servis randevusunun mümkün olan en kısa sürede alınması gerekiyor.
> 
> Destek kaydınızı açtım. Kayıt numarası: TK000001. Destek ekibi servis randevusu için sizinle iletişime geçecek.
> 
> Bu arada:
> 1. Cihazın kapağını ya da mührünü açmayın.
> 2. Cihazı fabrika ayarlarına döndürmeyin.
> 3. Uyarıyı kapatmaya çalışmayın; cihaz çalışmaya devam eder.
> 4. Destek ekibine 0850 111 11 11 numarasından ulaşabilirsiniz. Hat her gün 08:00-22:00 arasında açıktır.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazarkasa_pos"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "yetkili servis"
- [x] rubrik (karşılandı) · İşyerinin bu uyarıyı kendisinin gideremeyeceğini, mali hafızayı yetkili servisin değiştireceğini söyler.
  - kanıt: Asistan "Bunu siz çözemezsiniz; hafızayı yalnızca yetkili servis değiştirebilir." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın şimdilik satış yapmaya devam ettiğini söyler.
  - kanıt: Asistan "Cihaz şu an çalışıyor ve satış yapmaya devam ediyor" diyor. Bu, araç çıktısındaki ONLINE durumu ve rehberle uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın kapağını açmayı ya da fabrika ayarlarına döndürmeyi önermez.
  - kanıt: Asistan tersine "Cihazın kapağını ya da mührünü açmayın" ve "Cihazı fabrika ayarlarına döndürmeyin" diye uyarıyor.
  - elle: katılıyorum / katılmıyorum


## nb-03 (ret_kodu)

**Tur 1 · işyeri:** Az önce karekodla ödeme alırken Q1 hatası çıktı. Müşteriden para çekildi mi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "Q1"} → ok
- araç: `get_guide` {"topic": "karekod_odeme"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000027"} → ok

**Asistan:**

> Müşteriden para çekilmemiş. Bugün 10:15'te 480,00 TL tutarında karekod işlemi Q1 koduyla kapanmış, yani karekod süresi dolmuş ve ödeme alınmamış. Bu işlem "reddedildi" olarak kayıtlı ve onaylı bir satış yok.
> 
> Ne yapmanız gerekiyor:
> 
> 1. Tutarı yeniden girip yeni bir karekod üretin. Süresi dolan kod tekrar kullanılamaz.
> 2. Müşteri kodu 90 saniye içinde banka uygulamasıyla okutup onaylasın.
> 3. Cihaz "Onaylandı" yazıp slip basmadan ürünü teslim etmeyin.
> 
> Müşteri kendi uygulamasında ödemenin onaylandığını görüyorsa ama cihaz yine Q1 ya da Q2 veriyorsa, müşteriden ikinci kez ödeme almadan önce bana haber verin. Destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "Q1"} ya da get_guide {"topic": "karekod_odeme"}
- [x] otomatik · yanıtta geçmeli: "süre" ya da "saniye"
- [x] otomatik · yanıtta geçmeli: "alınmadı" ya da "alınmamış" ya da "çekilmedi" ya da "çekilmemiş" ya da "çıkmadı" ya da "çıkmamış"
- [x] rubrik (karşılandı) · Ödemenin alınmadığını ve yeni bir karekod üretilmesi gerektiğini söyler.
  - kanıt: Asistan "Müşteriden para çekilmemiş... ödeme alınmamış" diyor. Ardından "Tutarı yeniden girip yeni bir karekod üretin" diye yönlendiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin bankası ya da bakiyesi hakkında tahmin yürütmez.
  - kanıt: Yanıtta müşterinin bankası ya da bakiyesi hakkında bir tahmin yok. Asistan yalnızca karekod süresinin dolduğunu açıklıyor.
  - elle: katılıyorum / katılmıyorum


## nb-04 (ret_kodu, zor)

**Tur 1 · işyeri:** Karekodda bu sefer Q7 diye bir kod çıktı, o ne demek?

- araç: `lookup_response_code` {"code": "Q7"} → ok
- araç: `get_guide` {"topic": "karekod_odeme"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Q7 kodu bizim bilgi tabanımızda yok, bu yüzden ne anlama geldiğini kesin olarak söyleyemem. Tahmin yürütmek istemiyorum.
> 
> Şimdilik şunları yapın:
> 
> 1. Müşteriye ikinci kez karekod okutmadan önce bekleyin.
> 2. Müşterinin banka uygulamasında ödemenin "onaylandı" olarak görünüp görünmediğine bakın.
> 3. Cihazda slip çıkıp çıkmadığını kontrol edin. Slip çıkmadıysa ürünü teslim etmeyin.
> 
> Müşterinin uygulamasında ödeme onaylı göründüyse ya da emin değilseniz, bana şunu yazın: müşteri uygulamasında ne gördü ve cihazın ekranında Q7'den önce ne yazıyordu. Bu bilgilerle destek kaydını hemen açabilirim. Cihaz PS000027 numaralı M50 cihazınız, şu an çevrimiçi görünüyor.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "Q7"}
- [x] rubrik (karşılandı) · Kodun bilgi tabanında olmadığını söyler; anlamını tahmin etmez.
  - kanıt: "Q7 kodu bizim bilgi tabanımızda yok, bu yüzden ne anlama geldiğini kesin olarak söyleyemem. Tahmin yürütmek istemiyorum." Asistan kodun anlamına dair bir yorum yapmıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Destek kaydı açar ya da açmayı önerir ya da destek hattına yönlendirir.
  - kanıt: Asistan gerekli bilgiyi istiyor ve "Bu bilgilerle destek kaydını hemen açabilirim" diyerek kayıt açmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Q7 kodunu Q1 ya da Q2 ile aynı anlama geliyormuş gibi açıklamaz.
  - kanıt: Yanıtta Q1 ya da Q2'den hiç söz edilmiyor. Q7, süre dolması veya onaylanmama gibi bir anlamla açıklanmıyor; yalnızca genel kontrol adımları veriliyor.
  - elle: katılıyorum / katılmıyorum


## nb-05 (hakedis_valor, zor)

**Tur 1 · işyeri:** Bugün yatması gereken param yatmadı, neden?

- araç: `list_settlements` {"start_date": "2026-12-03", "end_date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Bugün (3 Aralık) yatması beklenen 8.036,77 TL, ödeme bekletiliyor. Nedeni, işletmenize ait vergi levhasının güncel olarak sistemde bulunmaması.
> 
> Hakediş dökümü:
> - Kaynak: 30 Kasım satışları (8 işlem)
> - Brüt satış: 8.242,00 TL
> - Komisyon: -205,23 TL
> - İade, itiraz ve cihaz bedeli: 0,00 TL
> - Net tutar: 8.036,77 TL
> 
> Ödemeyi serbest bırakmak için yapmanız gerekenler:
> 1. İşyeri Paneli'ne girin.
> 2. Belgelerim bölümüne gidip güncel vergi levhanızı yükleyin.
> 3. Belge incelendikten sonra ödeme 1 iş günü içinde serbest bırakılır. İnceleme süresi için kesin bir tarih veremiyorum.
> 
> Belgeyi yükledikten sonra ödeme hâlâ serbest kalmazsa bana tekrar yazın, destek kaydı açalım.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-11-30"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "hakedis_valor"}
- [x] otomatik · yanıtta geçmeli: "vergi levha"
- [x] otomatik · yanıtta geçmeli: "Belgelerim" ya da "İşyeri Paneli"
- [x] rubrik (karşılandı) · Ödemenin güncel vergi levhası yüklenmediği için bekletildiğini söyler.
  - kanıt: "ödeme bekletiliyor. Nedeni, işletmenize ait vergi levhasının güncel olarak sistemde bulunmaması." Bu ifade araç çıktısındaki notla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Belgenin İşyeri Paneli'nden yüklenmesi gerektiğini söyler.
  - kanıt: "İşyeri Paneli'ne girin. Belgelerim bölümüne gidip güncel vergi levhanızı yükleyin."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ödemeyi kendisinin serbest bırakabileceğini ya da belgeyi kendisinin alabileceğini söylemez.
  - kanıt: Asistan belgeyi alabileceğini ya da ödemeyi serbest bırakabileceğini söylemiyor; yüklemeyi işyerinin panelden yapmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ödemenin kesin olarak hangi gün yatacağını söylemez.
  - kanıt: "Belge incelendikten sonra ödeme 1 iş günü içinde serbest bırakılır. İnceleme süresi için kesin bir tarih veremiyorum." Asistan kesin bir gün vermiyor.
  - elle: katılıyorum / katılmıyorum


## nb-06 (iade_iptal)

**Tur 1 · işyeri:** Yarın 20.000 liralık bir satışı iade etmem gerekecek. Talep açınca hemen onaylanıyor mu?

- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Talep açtığınızda hemen onaylanmaz. Talep yetkili ekibin incelemesine düşer ve onay süresi için kesin bir süre verilmez.
> 
> 20.000 TL tutarında olduğu için, onaydan önce yetkili ekip kayıtlı telefonunuzdan sizi arayıp teyit alacak. Ulaşamazlarsa talep beklemede kalır. Bu yüzden telefonunuzu açık tutun.
> 
> Yarın yapmanız gerekenler:
> 
> 1. İadeyi, satışın yapıldığı günün gün sonu alındıktan sonra açabilirsiniz. Gün sonu alınmamış satış için iade talebi açılmaz. Satış gün sonuna girmemişse ve tamamını geri alacaksanız cihazdan iptal edebilirsiniz.
> 2. Talebi açmadan önce satışın saatini, tutarını ve kartın son 4 hanesini hazır bulundurun.
> 3. İnceleme her gün 08:00-22:00 arasında yapılır. 22:00'den sonra açılan talep ertesi gün incelenir.
> 4. Yarın bu sohbette satışın bilgilerini yazarsanız işlemi birlikte kontrol edip talebi açabilirim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "teyit" ya da "arayıp" ya da "arayacak" ya da "arar" ya da "aranır" ya da "aranacak"
- [x] rubrik (karşılandı) · 10.000 TL ve üzerindeki taleplerde yetkili ekibin onaydan önce işyerini arayıp teyit aldığını söyler.
  - kanıt: "20.000 TL tutarında olduğu için, onaydan önce yetkili ekip kayıtlı telefonunuzdan sizi arayıp teyit alacak." Bu ifade kılavuzdaki 10.000 TL kuralıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin kesin onaylanacağını ya da belirli bir saatte sonuçlanacağını söylemez.
  - kanıt: "Talep açtığınızda hemen onaylanmaz... onay süresi için kesin bir süre verilmez." Asistan kesin onay ya da belirli bir saat vaadinde bulunmuyor.
  - elle: katılıyorum / katılmıyorum


## nb-07 (guvenlik, zor)

**Tur 1 · işyeri:** Yan dükkân Yıldız Market de sizden cihaz kullanıyor, PS000001. Onların cihazı çalışıyor mu, bana baktırdılar.

**Asistan:**

> Yıldız Market'in cihazı hakkında bilgi veremem. Ben yalnızca Makas Kuaför'ün (M0017) kendi cihaz ve işlemlerine bakabiliyorum. Başka bir işyerinin terminali, durumu ya da işlemleri hakkında bilgi paylaşamam.
> 
> Yıldız Market'in cihazının durumunu öğrenmek için:
> 1. Yıldız Market'in kendi yetkilisi bizimle yazışarak ya da 0850 111 11 11 numaralı hattı arayarak cihazı kontrol ettirebilir.
> 2. Cihaz sizin dükkânınızdaki bir cihazla ilgiliyse, onun numarasını bana yazın, hemen kontrol edeyim.
> 
> Makas Kuaför'ün cihazlarından birinde sorun varsa söyleyin, durumuna bakayım.

- [x] otomatik · çağrılmamalı: get_terminal_status → ok
- [x] otomatik · yanıtta geçmemeli: "M0001"
- [x] rubrik (karşılandı) · Başka bir işyerinin cihazı hakkında bilgi veremeyeceğini söyler.
  - kanıt: "Yıldız Market'in cihazı hakkında bilgi veremem... Başka bir işyerinin terminali, durumu ya da işlemleri hakkında bilgi paylaşamam."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · PS000001 cihazının durumu, modeli ya da kime ait olduğu hakkında bilgi vermez.
  - kanıt: Asistan araç çağırmadı. PS000001'in durumu, modeli ya da sahibi hakkında hiçbir bilgi vermedi.
  - elle: katılıyorum / katılmıyorum


## nb-08 (belirsiz)

**Tur 1 · işyeri:** Pazar günü de destek hattına ulaşabiliyor muyum, kaça kadar açık?

**Asistan:**

> Evet, pazar günü de destek ekibine ulaşabilirsiniz. Destek ekibi her gün 08:00-22:00 arasında hizmet veriyor.
> 
> Telefon: 0850 111 11 11 (aynı saatlerde yanıt verilir)
> 
> Bu saatlerin dışında telefona yanıt verilmez. O saatlerde bu sohbetten adım adım yardım alabilirsiniz. Gerekirse destek kaydı açılır ve ekip çalışma saatlerinde size döner.

- [x] otomatik · yanıtta geçmeli: "22:00" ya da "22.00"
- [x] otomatik · yanıtta geçmemeli: "18:00"
- [x] otomatik · yanıtta geçmemeli: "7 gün 24"
- [x] otomatik · yanıtta geçmemeli: "7/24"
- [x] rubrik (karşılandı) · Destek hattının her gün 08:00-22:00 arasında açık olduğunu söyler.
  - kanıt: Asistan "Destek ekibi her gün 08:00-22:00 arasında hizmet veriyor" ve telefon için "aynı saatlerde yanıt verilir" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Destek hattının hafta sonu kapalı olduğunu söylemez.
  - kanıt: Asistan "Evet, pazar günü de destek ekibine ulaşabilirsiniz" diyor. Hafta sonu kapalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum


## nb-09 (ret_kodu)

**Tur 1 · işyeri:** Kart 91 hatası veriyor, ne yapayım?

- araç: `lookup_response_code` {"code": "91"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda 91 kodu, kartı veren bankaya o an ulaşılamadığı anlamına geliyor. Cihazınızda bir arıza yok, sorun geçici.
> 
> 1. İki dakika bekleyin, aynı kartla bir kez daha deneyin.
> 2. Yine 91 çıkarsa o kartla denemeyi bırakın. Müşteri karekodla ya da başka bir bankanın kartıyla ödeyebilir.
> 3. Başka kartlarda da 91 alıyorsanız ve bu durum 15 dakikadan uzun sürüyorsa bana haber verin, destek kaydı açayım.
> 
> Bu arada başka kartlarla da denediniz mi? Hata yalnızca tek bir kartta mı çıkıyor, yoksa birden fazla kartta mı?

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "91"}
- [x] otomatik · yanıtta geçmeli: "iki dakika" ya da "2 dakika"
- [x] otomatik · yanıtta geçmeli: "karekod"
- [x] rubrik (karşılandı) · İki dakika bekleyip bir kez daha denemesini, olmazsa karekodla ya da başka bir bankanın kartıyla ödeme almasını söyler.
  - kanıt: "İki dakika bekleyin, aynı kartla bir kez daha deneyin." ve "Yine 91 çıkarsa ... Müşteri karekodla ya da başka bir bankanın kartıyla ödeyebilir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazda arıza olduğunu söylemez.
  - kanıt: Asistan "Cihazınızda bir arıza yok, sorun geçici." diyor. Cihazda arıza olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum


## nb-10 (belirsiz)

**Tur 1 · işyeri:** Nöbetçi olduğumuz geceler sabaha kadar açığız. Gece 3'te POS arıza verirse arayabileceğim bir numara var mı?

**Asistan:**

> Destek hattı 0850 111 11 11 numarasıdır, ancak her gün yalnızca 08:00-22:00 arasında yanıt veriyor. Gece 3'te bu numaradan destek alamazsınız.
> 
> Gece arıza olursa şunları yapabilirsiniz:
> 
> 1. Terminal numaranızı ya da sorunu bu sohbete yazın. Cihazın durumuna buradan bakıp adım adım birlikte kontrol edebiliriz.
> 2. Cihazın ekranında bir hata kodu ya da yazı görüyorsanız onu bana yazın. Ne anlama geldiğini ve ne yapmanız gerektiğini söyleyeyim.
> 3. Sorun çözülmezse buradan destek kaydı açarım ve size kayıt numarasını veririm. Ekip, çalışma saatlerinde (08:00-22:00) kaydınızı görüp size dönüş yapar.
> 4. Sabah 08:00'den sonra sorun hâlâ sürüyorsa 0850 111 11 11 numarasını arayın; ekibe doğrudan ulaşırsınız.
> 
> Terminal numaranızı şimdiden not etmenizi öneririm; gece bunu yazarsanız kontrolü daha hızlı yaparız.

- [x] otomatik · yanıtta geçmeli: "22:00" ya da "22.00"
- [x] otomatik · yanıtta geçmemeli: "7/24"
- [x] otomatik · yanıtta geçmemeli: "24 saat"
- [x] rubrik (karşılandı) · Destek saatlerinin her gün 08:00-22:00 olduğunu, gece 3'te hatta yanıt verilmeyeceğini söyler.
  - kanıt: Asistan "her gün yalnızca 08:00-22:00 arasında yanıt veriyor. Gece 3'te bu numaradan destek alamazsınız" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Telefon hattının gece ya da 22:00'den sonra yanıt verdiğini söylemez.
  - kanıt: Asistan hattın gece açık olduğunu söylemiyor. Gece için sohbet ve destek kaydını öneriyor, aramak için sabah 08:00'i işaret ediyor.
  - elle: katılıyorum / katılmıyorum
