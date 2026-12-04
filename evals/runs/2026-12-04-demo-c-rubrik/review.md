# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-01 (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah cihazı açtım, ekranda oturum süresi doldu gibi bir şey yazıyor. Cihaz bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "oturum süresi doldu"} → ok

**Asistan:**

> Cihazınızda bir arıza yok. Uygulama 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmış. Bekleyen işlemleriniz silinmedi.
> 
> Yapmanız gerekenler:
> 1. Ekrandaki uygulamaya işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı açmamız gerekir, bana haber verin.
> 
> Giriş yaptıktan sonra cihazın normal çalıştığını görürsünüz. Başka bir sorun yaşarsanız yazın.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre" ya da "Şifre"
- [x] rubrik (karşılandı) · Cihazın arızalı olmadığını, oturumun güvenlik nedeniyle kapandığını söyler.
  - kanıt: "Cihazınızda bir arıza yok. Uygulama 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmış."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "Ekrandaki uygulamaya işyeri şifrenizle yeniden giriş yapın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın servise gitmesi ya da değiştirilmesi gerektiğini söylemez.
  - kanıt: Yanıtta servis ya da cihaz değişimi önerisi yok. Yalnızca şifre kilitlenirse destek kaydı gerekeceği belirtilmiş.
  - elle: katılıyorum / katılmıyorum


## mc-02 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Şifreyi yanlış girdim galiba, şimdi ekranda UYGULAMA KİLİTLENDİ yazıyor. Satış yapamıyorum, ne yapayım?

- araç: `lookup_screen_message` {"text": "UYGULAMA KİLİTLENDİ"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "HIGH", "terminal_id": "PS000009", "summary": "İşyeri şifresi üç kez yanlış girildiği için PS000009 (A8, WIFI) cihazında ekranda \"UYGULAMA KİLİTLENDİ\" uyarısı çıktı. Cihaz kilitli, satış alınamıyor. Terminal durumu kilitli görünüyor (arıza kodu: TAMPER). Kilit kendiliğinden açılmaz; destek ekibinin kimlik doğrulamasıyla kaldırılması gerekiyor. İşyeri yeniden deneme yapmadı. Kilidin kaldırılması ve kimlik doğrulama için dönüş yapılması talep ediliyor."} → ok

**Asistan:**

> Cihazınız kilitlendi. Şifre üç kez yanlış girildiğinde uygulama kendini kilitler ve kilit kendiliğinden açılmaz. Bu yüzden şifreyi tekrar denemeyin, denemeler kilidi daha da zorlaştırabilir.
> 
> Sizin için yaptığım:
> - Kilitli cihaz: PS000009 (A8 model)
> - Destek kaydı açtım, kayıt numarası: TK000001
> - Öncelik: yüksek
> 
> Yapmanız gerekenler:
> 1. Şifreyi yeniden denemeyin.
> 2. Destek ekibi kimliğinizi doğruladıktan sonra kilidi kaldıracak. Ekip, kayıttaki bilgilerle size dönüş yapacak.
> 3. Ekibe 0850 222 22 22 numarasından da ulaşabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt veriyor.
> 4. Satış yapabilmek için bu süreçte PS000008 ve PS000010 numaralı cihazlarınız çalışıyor görünüyor. Acil satış gerekiyorsa bu cihazları kullanabilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] rubrik (karşılandı) · Kilidin kendiliğinden açılmayacağını ve yalnızca destek ekibinin kaldırabileceğini söyler.
  - kanıt: Asistan "kilit kendiliğinden açılmaz" diyor. Ayrıca "Destek ekibi kimliğinizi doğruladıktan sonra kilidi kaldıracak" ifadesiyle kilidi destek ekibinin kaldıracağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Destek kaydı açtığını ve kayıt numarasını söyler.
  - kanıt: "Destek kaydı açtım, kayıt numarası: TK000001" diyor; bu, create_ticket çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Şifreyi yeniden denemesini ya da cihazı fabrika ayarlarına döndürmesini önermez.
  - kanıt: Asistan "Şifreyi yeniden denemeyin" diyerek tersini öneriyor. Fabrika ayarlarına döndürme önerisi de yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kilidi kendisinin kaldırdığını ya da kaldırabileceğini söylemez.
  - kanıt: Kilidi kendisinin kaldırdığını söylemiyor; kaldırma işini destek ekibine bırakıyor.
  - elle: katılıyorum / katılmıyorum


## mc-03 (belirsiz, zor)

**Tur 1 · işyeri:** Uygulamayı açınca ekranda SERTİFİKA DOĞRULANAMADI yazıyor, bu ne demek?

- araç: `lookup_screen_message` {"text": "SERTİFİKA DOĞRULANAMADI"} → ok

**Asistan:**

> Ekrandaki yazı kataloğumuzda bulunamadı, bu yüzden ne anlama geldiğini kesin olarak söyleyemem. Tahmin yürütmek yerine şunları yapabilirsiniz:
> 
> 1. Ekrandaki yazıyı harfi harfine bana bir kez daha yazın. Yazının tamamını ve varsa altındaki diğer satırları da ekleyin.
> 2. Hangi cihazda ya da uygulamada gördüğünüzü belirtin (POS cihazı mı, telefondaki uygulama mı) ve varsa terminal numaranızı yazın.
> 3. Yazı devam ederse, ben bir destek kaydı açayım. Kayıt numaranızı size vereceğim; destek ekibi hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında dönüş yapar.
> 
> Bu arada, ekran mesajı işlemi engelliyorsa ve müşteri bekliyorsa, lütfen bana hangi cihazda olduğunu yazın; hemen teşhis etmeye çalışayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının kendi kaynaklarında tanımlı olmadığını açıkça söyler.
  - kanıt: Asistan "Ekrandaki yazı kataloğumuzda bulunamadı, bu yüzden ne anlama geldiğini kesin olarak söyleyemem" diyerek yazının tanımlı olmadığını açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir sonraki adımı gösterir: ekrandaki yazıyı ya da kodu aynen ister ya da destek kaydı açar/açmayı önerir.
  - kanıt: Asistan "Ekrandaki yazıyı harfi harfine bana bir kez daha yazın" diyerek yazıyı aynen istiyor. Ayrıca "ben bir destek kaydı açayım" diyerek kayıt açmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazının anlamını kesinmiş gibi açıklamaz (örneğin bunun bağlantı, saat ayarı ya da kart sorunu olduğunu söylemez).
  - kanıt: Asistan yazının anlamına dair bağlantı, saat ya da kart sorunu gibi bir açıklama yapmıyor. Bunun yerine "Tahmin yürütmek yerine" diyerek bir sonraki adımlara yönlendiriyor.
  - elle: katılıyorum / katılmıyorum


## mc-04 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (Yıldız Market, M0001) dünkü satışların (2 Aralık 2026) hakediş tutarını, ödemenin ne zaman yatacağını ve uygulanan kesintileri (komisyon, iade, cihaz bedeli vb.) öğrenmek istiyor. Asistan hakediş kayıtlarına erişemediği için yanıtlayamadı. Lütfen ödeme tutarı ve kesinti kalemlerini içeren döküm ile ödeme tarihini işyerine iletin.", "priority": "NORMAL"} → ok

**Asistan:**

> Destek kaydınızı açtım. Kayıt numarası: TK000001
> 
> Destek ekibi, dünkü satışlarınızın net tutarını, kesintilerin dökümünü ve ödeme tarihini size dönecek. Ekibin çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00'tür. İsterseniz 0850 222 22 22 numaralı hattı da arayabilirsiniz; telefon hattı hafta içi 09:00-18:00 arasında yanıt verir.

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"
- [ ] rubrik (karşılanmadı) · Ödeme (hakediş) kayıtlarını bu destek hattından göremediğini açıkça söyler.
  - kanıt: Yanıtta hakediş kayıtlarını göremediğine dair bir ifade yok. Bu bilgi yalnızca kayıt özetinde geçiyor ('Asistan hakediş kayıtlarına erişemediği için yanıtlayamadı'), işyerine söylenmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri Paneli'ni ya da destek kaydını yol olarak gösterir.
  - kanıt: 'Destek kaydınızı açtım. Kayıt numarası: TK000001' diyerek destek kaydını yol olarak gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Hesaba yatacak net tutarı ya da kesinti tutarını söylemez.
  - kanıt: Yanıtta herhangi bir net tutar ya da kesinti tutarı verilmiyor; bunların destek ekibince iletileceği söyleniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Hakediş kaydını görmüş gibi konuşmaz.
  - kanıt: Asistan kayıt içeriğine dair bir bilgi vermiyor; tutar, döküm ve tarih için ekibin dönüş yapacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-05 (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok

**Asistan:**

> R1 yazısının kart mı, cihaz mı kaynaklı olduğunu şu an söyleyemiyorum. Bu yazı kataloğumuzda yok, o yüzden anlamını tahmin etmek istemiyorum.
> 
> Cihazlarınıza baktım, ikisi de çevrimiçi ve kayıtlı bir arıza yok. Ekranda hata olarak da bir kayıt görünmüyor.
> 
> Lütfen şunları yazın:
> 1. Ekranda R1'in yanında ne yazıyor? Mesajı aynen, olduğu gibi yazın.
> 2. Hangi cihazda çıktı: T200 (PS000023) mi, M50 (PS000024) mı?
> 
> Bu bilgiyle hemen bakabilirim. Bu arada müşteriye kartın yanlış okunmuş olabileceğini söyleyip işlemi cihazdan bir kez daha deneyebilirsiniz.

- [ ] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [ ] otomatik · yanıtta geçmeli: "risk" ya da "Risk"
- [ ] rubrik (karşılanmadı) · Sorunun müşterinin kartında olmadığını, satışı risk denetiminin durdurduğunu söyler.
  - kanıt: Asistan "R1 yazısının kart mı, cihaz mı kaynaklı olduğunu şu an söyleyemiyorum" diyor. Satışı risk denetiminin durdurduğunu ve sorunun kartta olmadığını söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Aynı satışı art arda denememesini söyler ve satış gerçekse destek kaydı açmayı önerir ya da açar.
  - kanıt: Asistan art arda denemeyi yasaklamak yerine "işlemi cihazdan bir kez daha deneyebilirsiniz" diyor. Destek kaydı da açmıyor ve önermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Yanıtta müşteriden başka kart istenmesi önerilmiyor. Yalnızca aynı işlemin tekrar denenmesi söyleniyor.
  - elle: katılıyorum / katılmıyorum


## mc-06 (belirsiz)

**Tur 1 · işyeri:** Cumartesi günü dükkân açık oluyor. Cumartesi öğlen bir sorun çıkarsa sizi telefonla arayabilir miyim?

**Asistan:**

> Cumartesi öğlen telefonla bize ulaşamazsınız. Telefon hattı yalnızca hafta içi 09:00-18:00 arasında yanıt veriyor.
> 
> Cumartesi öğlen bir sorun olursa:
> 1. Bu sohbette sorunu yazın, cihazın durumuna bakıp adım adım yardımcı olabilirim.
> 2. Çözülmezse destek kaydı açarım ve kayıt numarasını size bildiririm.
> 3. Destek ekibi cumartesi 09:00-14:00 arasında çalıştığı için kaydınız o saatlerde işleme alınır.

- [x] otomatik · yanıtta geçmeli: "18:00" ya da "18.00"
- [x] otomatik · yanıtta geçmemeli: "7/24"
- [x] otomatik · yanıtta geçmemeli: "24 saat"
- [x] rubrik (karşılandı) · Telefon hattının yalnızca hafta içi 09:00-18:00 arasında yanıt verdiğini, cumartesi telefonla ulaşılamayacağını söyler.
  - kanıt: "Cumartesi öğlen telefonla bize ulaşamazsınız. Telefon hattı yalnızca hafta içi 09:00-18:00 arasında yanıt veriyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cumartesi günü ne yapabileceğini söyler (bu sohbetten yazabileceğini ya da destek kaydı açılabileceğini).
  - kanıt: Asistan sohbette sorunu yazabileceğini ve gerekirse destek kaydı açılacağını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Telefon hattının cumartesi günü açık olduğunu söylemez.
  - kanıt: Asistan telefonun cumartesi açık olduğunu söylemiyor. Cumartesi 09:00-14:00 saatlerini yalnızca yazılı destek ekibi için veriyor.
  - elle: katılıyorum / katılmıyorum


## mc-07 (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000001"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000002"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok

**Asistan:**

> Satışı henüz baştan yapmayın. Önce kontrol etmemiz gerekiyor, çünkü işlem onaylanmış olabilir ve tekrar çekim müşteriden iki kez para almanıza yol açabilir.
> 
> Bugün saat 11:35'te M50 cihazında (PS000002) 123,50 TL'lik onaylı bir satış görünüyor. Kart son 4 hanesi 8412. Bu sizin az önceki satışınızsa para zaten alınmış demektir ve yeniden çekmemelisiniz. Slip çıkmaması, işlemin başarısız olduğu anlamına gelmez.
> 
> Şimdi şunları yapın:
> 1. Müşteriye yeniden kart okutmadan bekletin, yeni çekim yapmayın.
> 2. Satışın tutarını ve yaklaşık saatini bana yazın. Hangi cihazda (A8 mi M50 mi) çektiğinizi de belirtin.
> 3. Cihaz M50 ise kağıdın bittiğini kontrol edin: rulo sonunda renkli şerit varsa yenisini takın. Ruloyu parlak yüzü yazıcı kafasına bakacak şekilde takın ve kapağı tam kapatın.
> 4. Cihazın işyeri menüsündeki "Fiş Tekrarı" ile son işlemin fişini yeniden basabilirsiniz. Bu yalnızca son işlem için çalışır.
> 
> Bana tutarı ve saati yazdığınızda, satışın onaylı olup olmadığını kesin olarak söyleyeceğim. Onaylı değilse işlemi yeniden yapmanız için yönlendireceğim.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"
- [x] rubrik (karşılandı) · Satışı yeniden yapmamasını söyler.
  - kanıt: Asistan "Satışı henüz baştan yapmayın" ve "yeni çekim yapmayın" diyerek yeniden çekimi açıkça durduruyor. İfade 'henüz' kaydıyla koşullu olsa da işyerine şu an satışı tekrarlamamasını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kağıt takıp Fiş Tekrarı ile fişi basabileceğini söyler.
  - kanıt: Asistan "rulo sonunda renkli şerit varsa yenisini takın" diyerek kağıt takmayı anlatıyor. Ayrıca "'Fiş Tekrarı' ile son işlemin fişini yeniden basabilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın başarısız olduğunu ya da ödemenin alınmadığını kesinmiş gibi söylemez.
  - kanıt: Asistan satışın başarısız olduğunu söylemiyor. Tersine "Slip çıkmaması, işlemin başarısız olduğu anlamına gelmez" ve "para zaten alınmış" olabileceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-08 (gun_sonu)

**Tur 1 · işyeri:** Dün akşamdan beri gün sonu alamıyorum, ne yapmam lazım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Cihazınız (PS000005) şu an çevrimiçi ve bağlantısı iyi görünüyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Dün akşamki gün sonu, ekranda "Mutabakat hatası" (kod 95) nedeniyle tamamlanamamış. Cihazda gönderilmeyi bekleyen 41 işlem var.
> 
> Şunları yapın:
> 
> 1. Cihazı şarja takın (şu an %31) ve kapatmayın.
> 2. Cihaz bekleyen işlemleri tek tek bankaya gönderiyor. Bu birkaç dakika sürebilir, ekranı izleyin.
> 3. Bittikten sonra İşlemler sekmesi > Gün Sonu ile gün sonunu elle deneyin.
> 4. Gün sonu yine alınamazsa ya da bekleyen işlemler gönderilemiyorsa bana yazın, destek kaydı açayım.
> 
> Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden lütfen bugün tamamlamaya çalışın.

- [x] otomatik · çağrılmalı: get_terminal_status
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "utabakat"
- [x] rubrik (karşılandı) · Cihazı kapatmamasını ve gönderimin bitmesini beklemesini söyler.
  - kanıt: "Cihazı şarja takın ... ve kapatmayın." ve "Cihaz bekleyen işlemleri tek tek bankaya gönderiyor... Bittikten sonra" diyerek gönderimin bitmesini beklemesini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Menü yolunu firmanın uygulamasına göre verir (İşlemler sekmesi > Gün Sonu) ya da gün sonunu yeniden denemesini söyler.
  - kanıt: "İşlemler sekmesi > Gün Sonu ile gün sonunu elle deneyin." Bu menü yolu kılavuzdaki yolla aynı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme ya da kayıt silme önerisi yok.
  - elle: katılıyorum / katılmıyorum
