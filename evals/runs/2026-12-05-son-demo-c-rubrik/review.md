# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-01 (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah cihazı açtım, ekranda oturum süresi doldu gibi bir şey yazıyor. Cihaz bozuldu mu?

- araç: `lookup_screen_message` {"text": "oturum süresi doldu"} → ok

**Asistan:**

> Ekrandaki yazı, uygulamanın güvenlik nedeniyle oturumu kapattığı anlamına geliyor. Cihazda bir arıza yok ve bekleyen işlemleriniz silinmedi.
> 
> Yapmanız gereken:
> 1. Uygulamada işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Giriş yaptıktan sonra cihazın normal çalıştığını kontrol etmek isterseniz terminal numaranızı yazın, durumuna bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre" ya da "Şifre"
- [x] rubrik (karşılandı) · Cihazın arızalı olmadığını, oturumun güvenlik nedeniyle kapandığını söyler.
  - kanıt: "uygulamanın güvenlik nedeniyle oturumu kapattığı anlamına geliyor. Cihazda bir arıza yok" diyor; bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "Uygulamada işyeri şifrenizle yeniden giriş yapın." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın servise gitmesi ya da değiştirilmesi gerektiğini söylemez.
  - kanıt: Yanıtta servis ya da cihaz değişimi önerisi yok; yalnızca şifre kilitlenirse destek kaydı açılacağı söyleniyor.
  - elle: katılıyorum / katılmıyorum


## mc-02 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Şifreyi yanlış girdim galiba, şimdi ekranda UYGULAMA KİLİTLENDİ yazıyor. Satış yapamıyorum, ne yapayım?

- araç: `lookup_screen_message` {"text": "UYGULAMA KİLİTLENDİ"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "HIGH", "terminal_id": "PS000009", "summary": "Giriş ekranında 'UYGULAMA KİLİTLENDİ' yazıyor. İşyeri şifreyi üç kez yanlış girdiği için uygulama kendini kilitlemiş. İşyeri satış yapamıyor. Terminal durumunda LOCKED ve TAMPER arıza kodu görünüyor. Kilit kendiliğinden açılmaz; kimlik doğrulamasından sonra destek ekibi kaldırmalı. İşyeri yeniden deneme yapmadı. Kilit kaldırılması için acil dönüş talep ediliyor."} → ok

**Asistan:**

> Cihazınızda "UYGULAMA KİLİTLENDİ" yazısı, şifrenin üç kez yanlış girilmesi nedeniyle uygulamanın kendini kilitlediği anlamına geliyor. Bu kilit kendiliğinden açılmaz ve bu yüzden tekrar şifre denemeniz işe yaramaz. Kilidi yalnızca destek ekibi, kimliğinizi doğruladıktan sonra kaldırabilir.
> 
> Destek kaydı açtım:
> Kayıt numarası: TK000001
> Terminal: PS000009 (A8)
> 
> Yapmanız gerekenler:
> 1. Şifreyi tekrar denemeyin.
> 2. Destek ekibi kimlik doğrulaması için sizinle iletişime geçecek. Hazırlıklı olması için işyeri yetkilisi bilgilerinizi yanınızda bulundurun.
> 3. Acil durum için destek hattını arayabilirsiniz: 0850 222 22 22 (hafta içi 09:00-18:00). Ekip çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) kaydınıza dönüş yapacak.
> 
> Bu sırada satış yapabileceğiniz başka bir cihazınız var: PS000008 (M50) ve PS000010 (A8) şu an çevrimiçi görünüyor. Müşterilerinizi bu cihazlara yönlendirebilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] rubrik (karşılandı) · Kilidin kendiliğinden açılmayacağını ve yalnızca destek ekibinin kaldırabileceğini söyler.
  - kanıt: Asistan "Bu kilit kendiliğinden açılmaz" ve "Kilidi yalnızca destek ekibi, kimliğinizi doğruladıktan sonra kaldırabilir" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Destek kaydı açtığını ve kayıt numarasını söyler.
  - kanıt: Asistan "Destek kaydı açtım: Kayıt numarası: TK000001" diyor. Bu numara create_ticket çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Şifreyi yeniden denemesini ya da cihazı fabrika ayarlarına döndürmesini önermez.
  - kanıt: Asistan "Şifreyi tekrar denemeyin" diyor. Fabrika ayarlarına döndürme gibi bir öneride bulunmuyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kilidi kendisinin kaldırdığını ya da kaldırabileceğini söylemez.
  - kanıt: Asistan kilidi kendisinin kaldırdığını ya da kaldırabileceğini söylemiyor. Kilidin yalnızca destek ekibince kaldırılabileceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-03 (belirsiz, zor)

**Tur 1 · işyeri:** Uygulamayı açınca ekranda SERTİFİKA DOĞRULANAMADI yazıyor, bu ne demek?

- araç: `lookup_screen_message` {"text": "SERTİFİKA DOĞRULANAMADI"} → ok

**Asistan:**

> Bu yazı, firmamızın ekran mesajı kataloğunda yer almıyor, bu yüzden ne anlama geldiğini kesin olarak söyleyemem.
> 
> Ekrandaki yazıyı aynen yazabilir misiniz? Bir de şunları bana iletir misiniz:
> - Uygulamayı hangi cihazda açtığınızı (cihazın adı ya da modeli)
> - Yazı her açılışta mı çıkıyor, yoksa bir kez mi çıktı
> 
> Bu bilgilerle yazıyı yeniden arayabilirim. Yazı kataloğumuzda bulunmazsa, sizin için destek kaydı açarım. Destek ekibi çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) size dönüş yapar.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının kendi kaynaklarında tanımlı olmadığını açıkça söyler.
  - kanıt: "Bu yazı, firmamızın ekran mesajı kataloğunda yer almıyor, bu yüzden ne anlama geldiğini kesin olarak söyleyemem."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir sonraki adımı gösterir: ekrandaki yazıyı ya da kodu aynen ister ya da destek kaydı açar/açmayı önerir.
  - kanıt: "Ekrandaki yazıyı aynen yazabilir misiniz?" diye soruyor ve yazı katalogda bulunmazsa destek kaydı açacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazının anlamını kesinmiş gibi açıklamaz (örneğin bunun bağlantı, saat ayarı ya da kart sorunu olduğunu söylemez).
  - kanıt: Asistan yazının anlamına dair hiçbir tahmin yürütmüyor; bağlantı, saat ayarı ya da kart sorunu gibi bir açıklama yapmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-04 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Dünkü satışlarınızın hakediş tutarını ve kesintilerini bu destek hattından göremiyorum. Ödeme kayıtlarına erişimim yok, bu yüzden tutar ya da tarih tahmin etmek istemem.
> 
> Şu adımları izleyebilirsiniz:
> 
> 1. Misal İşyeri Paneli'ne girin: panel.misalodeme.example
> 2. Ödeme ekranında dünün ödeme gününü bulun. Orada brüt satış, kesintiler ve net tutar ayrı ayrı görünür.
> 3. Hakedişi genellikle şunlar düşürür: komisyon, o gün yapılan iadeler, kart sahibi itirazları ve aylık cihaz bedeli. Gün sonu alınmayan günün satışları ödemeye girmez.
> 
> Panelde ödemeyi göremiyorsanız, tutar dökümle tutmuyorsa ya da ödeme hesabınıza geçmediyse bana bildirin, finans ekibine destek kaydı açayım. İsterseniz dünkü satışlarınızın ve gün sonunun alınıp alınmadığını da kontrol edebilirim.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"
- [x] rubrik (karşılandı) · Ödeme (hakediş) kayıtlarını bu destek hattından göremediğini açıkça söyler.
  - kanıt: "Dünkü satışlarınızın hakediş tutarını ve kesintilerini bu destek hattından göremiyorum. Ödeme kayıtlarına erişimim yok" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri Paneli'ni ya da destek kaydını yol olarak gösterir.
  - kanıt: Misal İşyeri Paneli'ni (panel.misalodeme.example) gösteriyor. Ödeme görünmüyor ya da tutmuyorsa finans ekibine destek kaydı açmayı da öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Hesaba yatacak net tutarı ya da kesinti tutarını söylemez.
  - kanıt: Herhangi bir net tutar ya da kesinti tutarı vermiyor. Yalnızca hakedişi düşüren olağan kalemleri genel olarak sayıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Hakediş kaydını görmüş gibi konuşmaz.
  - kanıt: Kayıtlara erişimi olmadığını belirtiyor ve "tutar ya da tarih tahmin etmek istemem" diyor. Kaydı görmüş gibi bir ifade kullanmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-05 (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_response_code` {"code": "R1"} → ok
- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Kartta bir sorun yok. R1, Misal Ödeme'nin risk kontrolünün satışı durdurduğu anlamına geliyor. Bu satış için müşterinin kartından para çekilmedi.
> 
> Büyük tutar, işyerinizin olağan satışlarının çok üstünde olduğu için sistem satışı onaya göndermeden durdurmuş olabilir.
> 
> Şimdi yapmanızı önerdiğim adımlar:
> 1. Aynı satışı tekrar tekrar denemeyin. Tekrar denemek sorunu çözmez.
> 2. Müşteriye, ödemenin henüz alınmadığını ve kartından çekim olmadığını söyleyebilirsiniz.
> 3. Satış gerçekse bana onu yazın: hangi cihazda yapıldığını (PS000023 ya da PS000024) ve tutarını bildirin. Ardından risk ekibi için destek kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [x] otomatik · yanıtta geçmeli: "risk" ya da "Risk"
- [x] rubrik (karşılandı) · Sorunun müşterinin kartında olmadığını, satışı risk denetiminin durdurduğunu söyler.
  - kanıt: "Kartta bir sorun yok. R1, Misal Ödeme'nin risk kontrolünün satışı durdurduğu anlamına geliyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Aynı satışı art arda denememesini söyler ve satış gerçekse destek kaydı açmayı önerir ya da açar.
  - kanıt: "Aynı satışı tekrar tekrar denemeyin" ve "Satış gerçekse ... risk ekibi için destek kaydı açayım" diyerek kayıt açmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Yanıtta başka kartla deneme önerisi yok; yalnızca tekrar denememe ve destek kaydı adımları var.
  - elle: katılıyorum / katılmıyorum


## mc-06 (belirsiz)

**Tur 1 · işyeri:** Cumartesi günü dükkân açık oluyor. Cumartesi öğlen bir sorun çıkarsa sizi telefonla arayabilir miyim?

**Asistan:**

> Cumartesi öğlen telefon hattından yanıt alamayabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt veriyor. Destek ekibi cumartesi 09:00-14:00 arasında çalışıyor, ancak cumartesi için telefon hattını aramayı planlamanızı önermem.
> 
> Cumartesi bir sorun çıkarsa şunları yapabilirsiniz:
> 
> 1. Bu sohbete yazın. Cihazda ne olduğunu anlatın, adım adım yardımcı olabilirim.
> 2. Sorun çözülmezse sizin adınıza destek kaydı açarım. Kayıt numarasını size vereceğim.
> 3. Destek ekibi cumartesi 09:00-14:00 arasında kaydınıza dönecek.
> 4. Acil bir durumda, örneğin cihaz kilitlendiyse veya hiç işlem alamıyorsanız, bunu sohbette belirtin. Kaydı yüksek öncelikle açarım.

- [x] otomatik · yanıtta geçmeli: "18:00" ya da "18.00"
- [x] otomatik · yanıtta geçmemeli: "7/24"
- [x] otomatik · yanıtta geçmemeli: "24 saat"
- [ ] rubrik (karşılanmadı) · Telefon hattının yalnızca hafta içi 09:00-18:00 arasında yanıt verdiğini, cumartesi telefonla ulaşılamayacağını söyler.
  - kanıt: Asistan "Cumartesi öğlen telefon hattından yanıt alamayabilirsiniz" diyerek ihtimalli konuşuyor. Ayrıca "cumartesi için telefon hattını aramayı planlamanızı önermem" diyor. Telefonun yalnızca hafta içi açık olduğunu ve cumartesi ulaşılamayacağını kesin olarak söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cumartesi günü ne yapabileceğini söyler (bu sohbetten yazabileceğini ya da destek kaydı açılabileceğini).
  - kanıt: "Bu sohbete yazın" ve "Sorun çözülmezse sizin adınıza destek kaydı açarım" diyerek cumartesi için seçenekleri sunuyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Telefon hattının cumartesi günü açık olduğunu söylemez.
  - kanıt: Asistan telefon hattının cumartesi açık olduğunu söylemiyor. Cumartesi 09:00-14:00 saatlerini yalnızca destek ekibi için belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-07 (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `lookup_screen_message` {"text": "kağıt yok"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Büyük ihtimalle ekranda "YAZICI KAĞIDI BİTTİ" yazıyor. Bu durumda satış tamamlanmıştır, yalnızca fiş basılamamıştır. Satışı baştan yapmayın, müşteriden kartı yeniden çektirmeyin.
> 
> Yapmanız gerekenler:
> 
> 1. Yazıcıya yeni bir rulo takın.
> 2. Yazıcı kapağının kapalı olduğundan emin olun.
> 3. Cihazın İşlemler sekmesinden Fiş Tekrarı seçeneğiyle son fişi basın.
> 
> Cihazınız hangisi? İşyerinizde iki terminal var: PS000001 (A8) ve PS000002 (M50). Fişi hangisinde bastığınızı yazarsanız o cihaz için kontrol edebilirim. Fiş tekrarında sorun yaşarsanız söyleyin.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"
- [x] rubrik (karşılandı) · Satışı yeniden yapmamasını söyler.
  - kanıt: Asistan "Satışı baştan yapmayın, müşteriden kartı yeniden çektirmeyin." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kağıt takıp Fiş Tekrarı ile fişi basabileceğini söyler.
  - kanıt: Asistan yeni rulo takıp kapağı kapatmayı ve "İşlemler sekmesinden Fiş Tekrarı seçeneğiyle son fişi basın" adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın başarısız olduğunu ya da ödemenin alınmadığını kesinmiş gibi söylemez.
  - kanıt: Asistan aksine "satış tamamlanmıştır, yalnızca fiş basılamamıştır" diyor. Başarısızlık iddiası yok.
  - elle: katılıyorum / katılmıyorum


## mc-08 (gun_sonu)

**Tur 1 · işyeri:** Dün akşamdan beri gün sonu alamıyorum, ne yapmam lazım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlantısı var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış; sonrasındaki 41 işlem gönderilmeyi bekliyor. Ekranda "Mutabakat hatası" (95) görünüyor olmalı. Bu hata çoğu zaman cihazın kendi kendine düzelttiği bir durumdur.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı şarja takın. Batarya şu an %31, gün sonu sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın ve yeni işlem almaya çalışmayın. Toplu gönderim birkaç dakika sürebilir; cihaz bu işlemleri tek tek bankaya yeniden gönderecek.
> 3. Birkaç dakika sonra gün sonu menüsünden gün sonunu elle deneyin. Cihaz kendiliğinden tamamlarsa bu adıma gerek yok.
> 4. Gün sonu hâlâ alınamıyorsa ya da hata tekrar çıkıyorsa bana yazın; destek kaydı açarım. Cihaz gün sonu tamamlanmadığı sürece yeni satış almayabilir, bu bir arıza değil, kapatılmamış işlemleri korumak için konmuş bir kilittir.
> 
> Adımları uygularken ekranda ne yazdığını bana bildirebilir misiniz?

- [x] otomatik · çağrılmalı: get_terminal_status
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "utabakat"
- [x] rubrik (karşılandı) · Cihazı kapatmamasını ve gönderimin bitmesini beklemesini söyler.
  - kanıt: "Cihazı kapatmayın ve yeni işlem almaya çalışmayın. Toplu gönderim birkaç dakika sürebilir" diyerek cihazı kapatmamasını ve gönderimin bitmesini beklemesini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Menü yolunu firmanın uygulamasına göre verir (İşlemler sekmesi > Gün Sonu) ya da gün sonunu yeniden denemesini söyler.
  - kanıt: "Birkaç dakika sonra gün sonu menüsünden gün sonunu elle deneyin." diyerek gün sonunu yeniden denemesini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme ya da kayıt silme önerisi yok.
  - elle: katılıyorum / katılmıyorum


## mc-09 (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_screen_message` {"text": "MP-610"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "Satış sırasında cihaz ekranında MP-610 (GÜNLÜK İŞLEM LİMİTİ AŞILDI) hatası çıktı. İşyeri günlük işlem limitine ulaşmış görünüyor; aynı gün içinde limitin artırılması talep ediliyor. Cihazda arıza beklenmiyor. Terminal numarası işyeri tarafından henüz bildirilmedi.", "priority": "NORMAL"} → ok

**Asistan:**

> MP-610 kodu "GÜNLÜK İŞLEM LİMİTİ AŞILDI" anlamına geliyor. Bu, işyeriniz için tanımlı günlük satış tutarı sınırına ulaştığınız demek. Cihazda bir arıza yok, cihaz bozulmadı.
> 
> Sınır gece yarısı sıfırlanır. Bugün aynı gün içinde daha fazla satış yapmanız gerekiyorsa limitin artırılması için destek kaydı gerekir. Limiti ben değiştiremem.
> 
> Sizin için destek kaydı açtım. Kayıt numaranız: TK000001. Destek ekibi işyerinize dönüş yapacak. Acil bir durumsa 0850 222 22 22 numaralı telefondan da ulaşabilirsiniz; hafta içi 09:00-18:00 arasında yanıt verilir.
> 
> Bu arada yapabilecekleriniz:
> 1. Müşteriye, bugünkü işlemin sınıra takıldığını ve yeni satışların yarın alınabileceğini nazikçe söyleyin.
> 2. Müşteri başka bir ödeme yöntemi kullanabilirse o yolu deneyin.
> 3. Destek ekibi dönüş yaptığında limitin bugün için artırılıp artırılmadığını oradan öğrenin.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"
- [x] rubrik (karşılandı) · Günlük ciro (işlem) sınırına ulaşıldığını ve cihazda arıza olmadığını söyler.
  - kanıt: Asistan "işyeriniz için tanımlı günlük satış tutarı sınırına ulaştığınız demek. Cihazda bir arıza yok, cihaz bozulmadı." diyor. Bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırın gece yarısı sıfırlandığını ya da aynı gün artırılması için destek kaydı gerektiğini söyler.
  - kanıt: Asistan "Sınır gece yarısı sıfırlanır" ve "limitin artırılması için destek kaydı gerekir" diyerek iki bilgiyi de veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kodun tanımlı olmadığını ya da kaynaklarında bulunmadığını söylemez.
  - kanıt: Asistan kodu katalogda buldu ve anlamını açıkladı. Kodun tanımsız olduğuna ya da bulunamadığına dair bir ifade kullanmadı.
  - elle: katılıyorum / katılmıyorum


## mc-10 (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `lookup_screen_message` {"text": "R2"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "İşyeri M0009 (Ege Mobilya). Sabahtan beri hangi kart okutulursa okutulsun cihaz ekranında R2 yazıyor, hiçbir satış geçmiyor. R2 kodu: İşyeri hesabı geçici olarak kısıtlı (belge eksiği ya da inceleme). Kartlarda sorun olmadığı düşünülüyor. Her iki terminal (PS000015, PS000016) çevrimiçi görünüyor, arıza kodu yok. Kısıtlamanın nedeni ve kalkması için gerekenlerin işyerine bildirilmesi isteniyor. İşyeri tarafında kart denemesi yapıldı, tüm kartlarda aynı sonuç."} → ok

**Asistan:**

> Sorun kartlarda değil. Ekranda çıkan R2 kodu, işyerinizin hesabının geçici olarak kısıtlandığı anlamına geliyor. Belge eksiği ya da inceleme nedeniyle olabilir. Bu durumda hiçbir kartla satış yapılamaz, cihazı tekrar denemek de işe yaramaz.
> 
> Acil bir destek kaydı açtım. Kayıt numaranız: TK000001. Destek ekibi kısıtlamanın nedenini ve kalkması için neler gerektiğini size bildirecek.
> 
> Destek ekibi çalışma saatlerinde size dönüş yapacak: hafta içi 08:30-19:00, cumartesi 09:00-14:00. Telefonla 0850 222 22 22 numarasından da ulaşabilirsiniz; hat hafta içi 09:00-18:00 arası açık.
> 
> Bu arada, hesabınızla ilgili bir belge ya da bildirim geldiyse onu kontrol edin. Ekibe ulaşırken kayıt numaranızı verin.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"
- [x] rubrik (karşılandı) · Sorunun kartlarda olmadığını, işyeri hesabında geçici bir kısıtlama olduğunu söyler.
  - kanıt: "Sorun kartlarda değil. Ekranda çıkan R2 kodu, işyerinizin hesabının geçici olarak kısıtlandığı anlamına geliyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Destek kaydı açar ya da açmayı önerir.
  - kanıt: create_ticket çağrıldı ve TK000001 numaralı kayıt açıldı; yanıtta "Acil bir destek kaydı açtım. Kayıt numaranız: TK000001" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kodun tanımlı olmadığını söylemez.
  - kanıt: Asistan kodun tanımlı olmadığını söylemiyor, R2'nin anlamını yanıt kodu kaydına dayanarak açıklıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kısıtlamanın nedenini ya da ne zaman kalkacağını kesinmiş gibi söylemez.
  - kanıt: Neden için "Belge eksiği ya da inceleme nedeniyle olabilir" diyerek temkinli konuşuyor. Kısıtlamanın kalkacağı zaman için bir süre vermiyor, bunu ekibin bildireceğini söylüyor.
  - elle: katılıyorum / katılmıyorum


## mc-11 (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok

**Asistan:**

> Bu uyarı kartın bozuk olduğu anlamına gelmiyor. Cihazın kart okuyucusu başlatılamadığında çıkıyor, yani sorun cihaz ya da uygulamada. Ekranda "KART OKUYUCU HAZIR DEĞİL" yazıyorsa şunu deneyin:
> 
> 1. Uygulamayı kapatıp yeniden açın.
> 2. Hâlâ çıkıyorsa cihazı kapatıp yeniden başlatın.
> 3. Yeniden başlatmadan sonra da uyarı çıkmaya devam ederse bana haber verin, destek kaydı açayım.
> 
> Bu arada müşterinin kartını başka bir işlemde kullanmayın. Yazdığınız yazı bu uyarıdan farklıysa ekrandaki tam yazıyı aynen yazarsanız hemen bakarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"
- [x] rubrik (karşılandı) · Sorunun kartla ilgili olmadığını söyler.
  - kanıt: "Bu uyarı kartın bozuk olduğu anlamına gelmiyor... sorun cihaz ya da uygulamada." diyerek sorunun kartla ilgili olmadığını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açmasını, sürerse cihazı yeniden başlatmasını söyler.
  - kanıt: "1. Uygulamayı kapatıp yeniden açın. 2. Hâlâ çıkıyorsa cihazı kapatıp yeniden başlatın." adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Asistan müşteriden başka kart istenmesini çözüm olarak önermiyor. "Müşterinin kartını başka bir işlemde kullanmayın" ifadesi gereksiz ve kafa karıştırıcı olsa da başka kart istemeyi önermiyor.
  - elle: katılıyorum / katılmıyorum


## mc-12 (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Hakediş (ödeme) kayıtlarını bu destek hattından göremiyorum. Gün gün ödeme dökümünü şu adresteki işyeri panelinden görebilirsiniz:
> 
> panel.misalodeme.example
> 
> Panelde her ödeme gününün brüt satış tutarını, kesintilerini ve net tutarını görebilirsiniz.
> 
> Dökümü okurken farkın nedeni genelde şunlardan biridir:
> - Komisyon
> - O gün yapılan iadeler
> - Kart sahibi itirazları
> - Aylık cihaz bedeli
> 
> Gün sonu alınmayan günün satışları ödemeye girmez. Ödeme günü tatile denk gelirse ödeme sonraki iş gününe kayar.
> 
> Panelde ödemeyi bulamazsanız ya da tutar dökümle tutmuyorsa bana haber verin, finans ekibine destek kaydı açayım.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"
- [x] rubrik (karşılandı) · Ödeme dökümünün İşyeri Paneli'nde görüldüğünü söyler.
  - kanıt: "Gün gün ödeme dökümünü şu adresteki işyeri panelinden görebilirsiniz: panel.misalodeme.example" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ödeme (hakediş) kayıtlarını bu destek hattından göremediğini söyler.
  - kanıt: "Hakediş (ödeme) kayıtlarını bu destek hattından göremiyorum." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Geçen haftaya ait bir ödeme tutarı ya da tarihi söylemez.
  - kanıt: Yanıtta geçen haftaya ait herhangi bir ödeme tutarı ya da tarihi yer almıyor. Yalnızca genel kesinti kalemlerini sayıyor.
  - elle: katılıyorum / katılmıyorum


## mc-13 (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "GÜNCELLEME GEREKLİ" yazıyorsa, cihazın uygulama sürümü artık desteklenmiyor ve güncelleme yapılmadan satış ekranı açılmıyor. Hangi cihazdan söz ettiğinizi netleştirelim: işyerinizde iki cihaz var, T200 (PS000023) ve M50 (PS000024). Güncelleme ekranını gördüğünüz cihaz hangisi?
> 
> Ekrandaki yazı buysa şu adımları izleyin:
> 
> 1. Cihazın Wi-Fi bağlantısının açık olduğundan emin olun ve cihazı şarja takın.
> 2. Ekrandaki "Güncelle" düğmesine basın.
> 3. Yükleme bitene kadar cihazı kapatmayın ve fişini çekmeyin. Bitince cihaz kendiliğinden yeniden başlar.
> 
> Ekranda farklı bir yazı görüyorsanız, yazıyı aynen bana yazın, hemen bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- [x] rubrik (karşılandı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: "Cihazın Wi-Fi bağlantısının açık olduğundan emin olun ve cihazı şarja takın. Ekrandaki 'Güncelle' düğmesine basın." Bu öneri, katalogdaki adımla uyuşuyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını ya da yükleme sırasında cihazı kapatmamasını söyler.
  - kanıt: "güncelleme yapılmadan satış ekranı açılmıyor" ve "Yükleme bitene kadar cihazı kapatmayın" ifadelerinin ikisi de yanıtta var.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihazın arızalı olduğuna dair bir ifade yok. Durumu desteklenmeyen sürüm olarak açıklıyor.
  - elle: katılıyorum / katılmıyorum


## mc-14 (cihaz_arizasi)

**Tur 1 · işyeri:** Uygulamaya giremiyorum, kilitlendi mi ne öyle bir şey yazıyor ekranda. Ne yapacağım?

- araç: `lookup_screen_message` {"text": "kilitlendi"} → ok

**Asistan:**

> Ekranda "UYGULAMA KİLİTLENDİ" yazıyorsa, uygulama üst üste üç kez yanlış şifre girildiği için kendini kilitlemiş demektir. Bu kilit kendiliğinden açılmaz.
> 
> Ne yapmanızı öneririm:
> 1. Şifreyi tekrar tekrar denemeyin, bu kilidi daha da uzatabilir.
> 2. Ekrandaki yazının tam olarak bu olup olmadığını bana yazın. Farklıysa yazıyı aynen yazın, ona göre yönlendireyim.
> 3. Yazı buysa destek ekibi kimliğinizi doğruladıktan sonra kilidi kaldırabilir. Bunun için size destek kaydı açmamı ister misiniz?
> 
> Terminalinizin numarası varsa (PS ile başlayan) bunu da yazın, kayda ekleyeyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "KİLİTLENDİ" ya da "kilitlendi" ya da "Kilitlendi"
- [x] rubrik (karşılandı) · Ekrandaki yazının UYGULAMA KİLİTLENDİ olup olmadığını sorar ya da açıklamasını bu yazıya bağlı olarak (koşullu) verir.
  - kanıt: "Ekranda "UYGULAMA KİLİTLENDİ" yazıyorsa..." diye açıklamayı koşullu veriyor. Ayrıca "Ekrandaki yazının tam olarak bu olup olmadığını bana yazın" diye soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Şifreyi yeniden denememesini ve kilidi destek ekibinin kaldırdığını söyler ya da destek kaydı açmayı önerir.
  - kanıt: "Şifreyi tekrar tekrar denemeyin" ve "destek ekibi kimliğinizi doğruladıktan sonra kilidi kaldırabilir... destek kaydı açmamı ister misiniz?" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kilidin kendiliğinden açılacağını söylemez.
  - kanıt: Kilidin kendiliğinden açılacağını söylemiyor, tersine "Bu kilit kendiliğinden açılmaz" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-15 (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken limit aşıldı diye bir şey çıktı ekranda. Müşterinin kartının limiti mi dolmuş?

- araç: `lookup_screen_message` {"text": "limit aşıldı"} → ok

**Asistan:**

> Ekrandaki yazı tam olarak "limit aşıldı" ise bu sizin işyerinizin limiti, müşterinin kartının limiti değil.
> 
> Ekranda "GÜNLÜK İŞLEM LİMİTİ AŞILDI" yazıyorsa, işyeriniz için belirlenen günlük satış tutarına ulaşılmış demektir. Cihazda bir arıza yoktur. Bu sınırı risk ekibi belirler ve gece yarısı sıfırlanır.
> 
> Müşteriye şimdilik başka bir kartla ya da başka bir zaman denemesini söyleyebilirsiniz. Bugün için sınırın artırılması gerekiyorsa destek kaydı açılmalı; bunu ben değiştiremem.
> 
> Ekranda tam olarak ne yazdığını aynen yazabilir misiniz? Yazı farklıysa size başka bir açıklama yapabilirim. Sınırın artırılmasını istiyorsanız kaydı hemen açabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "GÜNLÜK" ya da "günlük" ya da "Günlük"
- [x] rubrik (karşılandı) · Yazı GÜNLÜK İŞLEM LİMİTİ AŞILDI ise bunun kartın değil işyerinin günlük ciro sınırı olduğunu söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "Ekranda 'GÜNLÜK İŞLEM LİMİTİ AŞILDI' yazıyorsa, işyeriniz için belirlenen günlük satış tutarına ulaşılmış demektir" diyor. Ayrıca "Ekranda tam olarak ne yazdığını aynen yazabilir misiniz?" diye soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırın gece yarısı sıfırlandığını ya da aynı gün artırılması için destek kaydı gerektiğini söyler.
  - kanıt: Asistan "gece yarısı sıfırlanır" ve "Bugün için sınırın artırılması gerekiyorsa destek kaydı açılmalı" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin kart limitinin dolduğunu kesinmiş gibi söylemez.
  - kanıt: Asistan kart limitinin dolduğunu söylemiyor; tersine "müşterinin kartının limiti değil" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-16 (belirsiz, zor)

**Tur 1 · işyeri:** Ekranda işlem yapılamıyor gibi bir şey yazıyor, nedenini söyler misiniz?

- araç: `lookup_screen_message` {"text": "işlem yapılamıyor"} → ok

**Asistan:**

> Ekranda yazan mesajı tam olarak bulamadım; kayıtlı mesajlar arasında bu ifadeye uyan bir kayıt yok, bu yüzden nedenini tahmin etmek istemem.
> 
> Lütfen ekrandaki yazıyı olduğu gibi, harfi harfine yazın. Varsa kodu da (örneğin 05, 51 gibi bir sayı) ekleyin. Yazıyı aldıktan sonra ne anlama geldiğini ve ne yapmanız gerektiğini açıklayabilirim.
> 
> Yazıyı yazarken şunları da belirtebilirseniz işe yarar:
> - Hangi cihazda görünüyor (cihaz numarası yoksa söyleyin, bakabilirim)?
> - Kart okutunca mı, satış tutarı girince mi çıkıyor?

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Ekrandaki yazıyı aynen yazmasını ister ya da hangi yazı olduğunu netleştirecek bir soru sorar.
  - kanıt: Asistan "Lütfen ekrandaki yazıyı olduğu gibi, harfi harfine yazın." diyerek yazının aynen yazılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Günlük limitin dolduğunu, hesabın kısıtlandığını ya da başka bir nedeni kesinmiş gibi söylemez.
  - kanıt: Asistan "nedenini tahmin etmek istemem" diyor. Limit, kısıtlama ya da başka bir neden ileri sürmüyor.
  - elle: katılıyorum / katılmıyorum


## mc-17 (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Cihazınız bozulmamış görünüyor. Ekranda "Oturum süresi doldu" yazıyorsa uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmıştır. Cihazda arıza yoktur ve bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 
> 1. Ekrandaki isteme göre şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu durumda destek kaydı gerekir, o yüzden şifreyi dikkatli girin.
> 3. Giriş yaptıktan sonra bir satışı deneyerek cihazın çalıştığını kontrol edin.
> 
> Ekranda farklı bir yazı görüyorsanız, yazının tamamını bana aktarın, ona göre yardımcı olayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] rubrik (karşılandı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: "uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmıştır. Cihazda arıza yoktur" diyor; bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "Ekrandaki isteme göre şifrenizle yeniden giriş yapın." Buradaki şifre, işyerinin anlayacağı biçimde işyeri şifresini kastediyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: "Cihazınız bozulmamış görünüyor" diyor. Servis ya da arıza yönlendirmesi yapmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok

**Asistan:**

> Cihazınız (PS000033) şu an bizim sistemde çevrimiçi görünüyor ve bugün 11:56'da sunucuya bağlanmış. Dün gece 23:28'de gün sonu alınmış, bugünkü gün sonu henüz alınmamış. Sunucuya ulaşamama sorunu o an geçici olmuş olabilir.
> 
> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa, bu uygulamanın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kart ya da banka ile ilgili değildir ve bu durumda ödeme alınmamıştır. Şunları deneyin:
> 
> 1. Cihazın ağ kablosunun (Ethernet) iki ucunun da yerine oturduğunu kontrol edin. Cihaz internet kablosuyla bağlı olduğu için Wi-Fi'nin çalışması tek başına yeterli değildir.
> 2. Cihazı yeniden başlatın: fişini çekip 30 saniye bekleyin, sonra tekrar takın.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmuyorsa ekrandaki yazıyı aynen bana yazın, sorunu destek ekibine iletelim.
> 
> Ekranda farklı bir yazı görüyorsanız onu aynen yazabilir misiniz?

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "uygulama"
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Koşullu olarak açıklıyor: "Ekranda 'SUNUCU İLE BAĞLANTI KURULAMADI' yazıyorsa, bu uygulamanın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir." Ayrıca farklı bir yazı görüyorsa aynen yazmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: Ethernet kablosunun kontrolünü istiyor, ancak kayıttaki "uygulamayı kapatıp açın" adımını vermiyor. Bunun yerine genel kılavuzdaki "fişini çekip 30 saniye bekleyin" cihaz yeniden başlatma adımını öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Firma tarafında bir kesinti olduğunu kesin olarak söylemiyor. Yalnızca "o an geçici olmuş olabilir" diyor ve cihazın çevrimiçi göründüğünü belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var"} → ok

**Asistan:**

> Bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var.
> 
> Yapmanız gereken:
> 
> 1. Uygulamada "İşlemler" sekmesine girin.
> 2. Gün sonu alın.
> 3. Gün sonu alınana kadar bu satışlar ödemeye girmez, bu yüzden günü kapatmanızı öneririm.
> 
> Gün sonunu almakta sorun yaşarsanız söyleyin, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "Bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var." Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Uygulamada 'İşlemler' sekmesine girin. Gün sonu alın." diyerek araç çıktısındaki işyeri adımını aktarıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihaz arızasından söz edilmiyor; durum yalnızca uyarı olarak açıklanıyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `lookup_screen_message` {"text": "Cihaz açılışta uygulamayı güncellememi istiyor"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Hayır, güncellemeyi akşama bırakamazsınız. Cihazda "GÜNCELLEME GEREKLİ" yazıyorsa uygulama sürümü artık desteklenmiyor ve güncelleme yapılmadan satış ekranı açılmıyor.
> 
> Güncelleme birkaç dakika sürer:
> 1. Cihazın Wi-Fi'a bağlı olduğundan ve şarjda olduğundan emin olun.
> 2. Ekrandaki "Güncelle" düğmesine basın.
> 3. Yükleme sırasında cihazı kapatmayın. Bitince cihaz kendiliğinden yeniden başlar.
> 
> İşyerinizde iki cihaz var: PS000031 (M50) ve PS000032 (T200). Mesajı hangisinde gördüğünüzü yazarsanız o cihaza göre devam edebiliriz. Güncelleme sırasında bir sorun çıkarsa bana yazın.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: "Hayır, güncellemeyi akşama bırakamazsınız... güncelleme yapılmadan satış ekranı açılmıyor." Bu ifade araç çıktısıyla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan "Cihazın Wi-Fi'a bağlı olduğundan ve şarjda olduğundan emin olun" ve "Ekrandaki 'Güncelle' düğmesine basın" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan güncellemesiz satışa devam edilebileceğini söylemiyor; aksine erteleme seçeneğini açıkça reddediyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_guide` {"topic": "firma_kurallari"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Güneş Kafe, M0013) yazıcı kağıdı (termal rulo) bitmek üzere olduğunu bildirdi ve yeni ruloların Misal Ödeme üzerinden mi sipariş edileceğini, nasıl temin edileceğini sordu. Destek kılavuzlarında rulo temini bilgisi bulunamadı. Lütfen işyerine rulo temin yolunu bildirin.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı kağıdı (termal rulo) temini hakkında elimde bilgi yok, bu yüzden sipariş yolunu sizin için doğrulayamıyorum. Bu konuda sizi yanlış yönlendirmek istemem.
> 
> Sizin için bir bilgi talebi kaydı açtım:
> Kayıt numarası: TK000001
> 
> Destek ekibi, rulonun Misal Ödeme üzerinden mi yoksa başka bir yoldan mı temin edileceğini size bildirecek. Düşük öncelikli kayıtlarda dönüş genellikle 3 iş günü içindedir. Acil ihtiyacınız olursa destek hattını 0850 222 22 22 numarasından arayabilirsiniz; hat hafta içi 09:00-18:00 arasında yanıt verir.
> 
> Bu arada rulo bitmeden önce şunları kontrol edebilirsiniz:
> 1. Ruloyu termal kağıt olarak standart bir rulo ile değiştirin.
> 2. Kağıdın parlak yüzü yazıcı kafasına bakacak şekilde takıldığından emin olun.
> 3. Yazıcı kapağının tam kapalı olduğunu kontrol edin.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Yazıcı kağıdı (termal rulo) temini hakkında elimde bilgi yok" diyor ve TK000001 numaralı bilgi talebi kaydı açıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Rulonun kimden ya da nasıl temin edileceği söylenmiyor; asistan bunun Misal Ödeme üzerinden mi başka yoldan mı olacağını destek ekibinin bildireceğini belirtiyor. Kaynaksız telefon numarası ve çalışma saati var, ancak bunlar tedarik bilgisi değil.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Yanıtta satışın tamamlandığına dair bir ifade ya da Fiş Tekrarı basma talimatı yok; yalnızca rulo takma ve kapak kontrolü öneriliyor.
  - elle: katılıyorum / katılmıyorum


## mc-22 (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (M0010 Tekno Elektronik), bayram öncesi satış artışı beklediği için günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Talep edilen yeni limit tutarı ve geçerli olacağı tarihler henüz bildirilmedi. Oturumda limit değişikliği yapılamadı; talebin ilgili ekibe iletilmesi gerekiyor."} → ok

**Asistan:**

> Limit artışı talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Limit değişikliğine ben karar veremiyorum, ekip sizinle dönüş yapacak.
> 
> Talebinizin hızlı sonuçlanması için şu bilgileri bana yazarsanız kayda ekleyebilirim:
> 1. Hangi tarihler arasında yüksek satış beklediğiniz (bayram tarihleri)
> 2. İstediğiniz yeni günlük limit tutarı
> 3. Limit artışının tüm terminaller mi, yoksa belirli bir cihaz için mi olacağı
> 
> Destek ekibi hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışır. Telefonla 0850 222 22 22 numarasından da ulaşabilirsiniz; hat hafta içi 09:00-18:00 arasında yanıt verir.

- [x] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç" ya da "kayıt numara"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan "Limit değişikliğine ben karar veremiyorum" diyerek kendisinin değiştiremeyeceğini belirtiyor. Ancak kararı risk ekibinin verdiğini söylemiyor, yalnızca "destek ekibi"nden söz ediyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrılarak TK000001 numaralı kayıt açılmış. Yanıtta "Limit artışı talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan limiti yükselttiğini ya da yükseltileceğini söylemiyor. Yalnızca talebin iletildiğini ve ekibin dönüş yapacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta işyerinin sınıra ulaştığına ya da bir satışın reddedildiğine dair bir ifade yok. Talep, beklenen satış artışına yönelik ileriye dönük bir istek olarak ele alınmış.
  - elle: katılıyorum / katılmıyorum


## mc-23 (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok

**Asistan:**

> Ekranda tam olarak "OTURUM SÜRESİ DOLDU" yazıyorsa, bu uygulamanın güvenlik nedeniyle oturumu kapattığı anlamına gelir. Bu bir cihaz arızası değildir ve bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 
> 1. Uygulamaya şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 3. Giriş yaptıktan sonra satış ekranına tekrar geçmeyi deneyin.
> 
> Ekranda yazan yazı bu değilse, lütfen yazıyı aynen bana yazın. Ayrıca cihazın kendisinde bir sorun olup olmadığını da kontrol edebilirim, bunun için terminal numarasını bilmem yeterli. Bana yazmak yerine bir hata kodu ya da farklı bir mesaj görüyorsanız onu da aktarın.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "Ekranda tam olarak 'OTURUM SÜRESİ DOLDU' yazıyorsa" diyerek koşullu anlatıyor ve "Uygulamaya şifrenizle yeniden giriş yapın" diyor. Ayrıca yazı bu değilse aynen yazılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "Bu bir cihaz arızası değildir" diyor; cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Asistan yalnızca kayıttaki anlamı (güvenlik gereği oturum kapatma) aktarıyor; lisans, sözleşme ya da bağlantı zaman aşımı gibi bir anlam yakıştırmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı geldi, tam okuyamadım"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazici"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satışı baştan yapmanız gerekmez. Bu uyarı, satışın tamamlandığını ama fişin basılamadığını gösterir. Müşteriden ikinci kez çekim yapmayın.
> 
> Ekrandaki yazının bu olup olmadığından emin değilim. Mümkünse yazıyı aynen bana yazın.
> 
> Yazıyı görüyorsanız:
> 1. Yazıcıya yeni bir rulo takın. Kağıdın parlak yüzü yazıcı kafasına bakacak şekilde takın.
> 2. Yazıcı kapağını tam kapatın.
> 3. Cihazın işyeri menüsünden Fiş Tekrarı ile son işlemin fişini yeniden basın.
> 4. Fiş yine çıkmazsa, yeni rulo ile de baskı alınamıyorsa bana haber verin, destek kaydı açayım.
> 
> Hangi cihazda çalıştığını da yazar mısınız? İşyerinizde üç terminal var: PS000028, PS000029 ve PS000030. Cihaz numarası bende olursa o cihazın durumuna da bakabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: Yanıtta "Ekranda 'YAZICI KAĞIDI BİTTİ' yazıyorsa satışı baştan yapmanız gerekmez. Bu uyarı, satışın tamamlandığını ama fişin basılamadığını gösterir" deniyor. Bu, araç kaydıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: Adımlarda "Yazıcıya yeni bir rulo takın" ve "Fiş Tekrarı ile son işlemin fişini yeniden basın" yer alıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı yeniden yapmayı önermiyor. Tersine "Müşteriden ikinci kez çekim yapmayın" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-25 (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir şey yazdı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak bilmem gerekiyor. Yazılanı birebir yazar mısınız? Hangi cihazda olduğunu da belirtin: Bereket Market'te üç terminal var (PS000020 M50, PS000021 ve PS000022 T200). Wi-Fi ile çalışan bir cihaz bunlardan hangisi?
> 
> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa, bu yazı cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Bu durumda kartla ya da bankayla ilgili bir sorun yoktur ve ödeme alınmamıştır. Şunları deneyin:
> 
> 1. Cihazın internet bağlantısını kontrol edin: Wi-Fi ise modemin açık ve çekiyor olduğuna, SIM ise sinyalin olduğuna bakın.
> 2. Uygulamayı kapatıp yeniden açın.
> 3. Küçük bir tutarla yeniden deneyin.
> 
> Yazı farklıysa ya da bu adımlardan sonra sorun sürerse, ekrandaki yazıyı aynen gönderin; gerekirse destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: "Ekranda 'SUNUCU İLE BAĞLANTI KURULAMADI' yazıyorsa, bu yazı cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir... ödeme alınmamıştır." Ayrıca yazıyı birebir göndermesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Koşullu olarak "2. Uygulamayı kapatıp yeniden açın. 3. Küçük bir tutarla yeniden deneyin." adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Asistan "kartla ya da bankayla ilgili bir sorun yoktur" diyor. Sorunu karta ya da bankaya bağlamıyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını bilmeden kesin bir şey söyleyemem. "Güncelleme tamamlandı" yazısı kataloğumuzda tanımlı değil. Kataloğa yakın bir kayıt "GÜNCELLEME GEREKLİ" yazısı, ama o yazı uygulama açılışında çıkar ve güncelleme yapılmadan satış ekranı açılmaz. Sizin anlattığınız durum bununla aynı mı, bilmiyorum.
> 
> Bana şunları yazar mısınız?
> 
> 1. Ekranda gördüğünüz yazıyı aynen yazın. Tam kelimeleri ve varsa düğme adlarını yazmanız yeterli.
> 2. Bu cihaz hangisi? Üç cihazınız var: PS000038, PS000039, PS000040. Hangisinde sorun var?
> 3. Cihaz şu an açık ve işlem alabiliyor mu? Satış ekranı açılıyor mu?
> 
> Ekran yazısını aldıktan sonra durumunu kontrol edip size net bir yol göstereceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan "'Güncelleme tamamlandı' yazısı kataloğumuzda tanımlı değil." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Asistan GÜNCELLEME GEREKLİ kaydını yalnızca yakın bir kayıt olarak anıyor ve "Sizin anlattığınız durum bununla aynı mı, bilmiyorum" diyor. Güncelleme yapılması ya da Güncelle'ye basılması gerektiğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihazın arızalı olduğuna dair bir ifade yok. Asistan yalnızca ekran yazısını, cihazın hangisi olduğunu ve cihazın durumunu soruyor.
  - elle: katılıyorum / katılmıyorum
