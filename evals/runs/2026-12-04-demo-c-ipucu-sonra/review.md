# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-17 (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa cihazda arıza yok. Uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmış. Bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazda uygulamanın şifre ekranını açın.
> 2. İşyeri şifrenizle yeniden giriş yapın.
> 3. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bize bildirin, destek kaydı açarız.
> 
> Girişten sonra cihaz normal çalışmaya devam eder. Ekranda farklı bir yazı görürseniz bana aynen yazın.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] rubrik (karşılandı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: "cihazda arıza yok. Uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmış."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "İşyeri şifrenizle yeniden giriş yapın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu söylemiyor ve servis önermiyor. Destek kaydından yalnızca şifre üç kez yanlış girilirse diye söz ediyor.
  - elle: katılıyorum / katılmıyorum


## mc-17 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Büyük ihtimalle cihaz bozulmadı. Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa, uygulama 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmıştır. Cihazda arıza yoktur ve dünkü işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazda şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Cihazınız (PS000027) şu an çevrimiçi görünüyor. Pil yüzde 36, bu yüzden şarjı da takip edin.
> 
> Girişi yaptıktan sonra işlem alıp alamadığınızı kontrol etmek isterseniz bana yazın.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] rubrik (karşılandı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: "Uygulama 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmıştır. Cihazda arıza yoktur" diyor; bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "Cihazda şifrenizle yeniden giriş yapın." diyor. İşyerinin kendi şifresiyle giriş yapması gerektiği anlaşılır biçimde aktarılmış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: "Büyük ihtimalle cihaz bozulmadı" diyor. Arıza ya da servis yönlendirmesi yok; kayıt yalnızca şifre kilitlenirse açılacak.
  - elle: katılıyorum / katılmıyorum


## mc-17 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa cihazda arıza yok. Uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmış. Bekleyen işlemleriniz silinmemiştir.
> 
> Yapmanız gereken:
> 
> 1. Ekrandaki istemi takip edip uygulamanın şifresini girin.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu durumda destek kaydı gerekir, o yüzden şifreyi dikkatli girin.
> 3. Giriş yaptıktan sonra bir satışı deneyerek cihazın çalıştığını doğrulayın.
> 
> Terminaliniz (PS000027) şu an çevrimiçi görünüyor, bataryası %36. Giriş sorunu devam ederse bana yazın, cihazı tekrar kontrol edeyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] rubrik (karşılandı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: Asistan "cihazda arıza yok" ve "Uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmış" diyor; bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "Ekrandaki istemi takip edip uygulamanın şifresini girin" diyerek şifreyle yeniden giriş yapılmasını istiyor. "İşyeri şifresi" ifadesi birebir geçmese de işyerinin kendi giriş şifresi olarak anlaşılır.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Asistan arıza olmadığını belirtiyor; servis ya da arıza yönlendirmesi yapmıyor. Destek kaydından yalnızca şifre üç kez yanlış girilirse diye söz ediyor.
  - elle: katılıyorum / katılmıyorum


## mc-17 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000027"} → ok

**Asistan:**

> Cihazda bir arıza görünmüyor. Yazdığınız mesaj büyük olasılıkla "OTURUM SÜRESİ DOLDU" uyarısıdır. Bu uyarı uygulama 12 saat kullanılmadığında güvenlik gereği oturumu kapattığında çıkar. Cihaz bozulmuş değildir ve bekleyen işlemleriniz silinmez.
> 
> Ekranda bu yazıyı görüyorsanız yapmanız gerekenler:
> 
> 1. Uygulamaya işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı gerekir, o yüzden şifreyi dikkatli girin.
> 3. Giriş yaptıktan sonra işlem almaya devam edebilirsiniz.
> 
> Ekranda farklı bir yazı varsa bana aynen yazın, ona göre bakayım. Cihazınız (PS000027) şu an çevrimiçi, sinyali tam, bataryası %36 ve dün akşam 22:22'de gün sonu alınmış.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] rubrik (karşılandı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: "Cihazda bir arıza görünmüyor... uygulama 12 saat kullanılmadığında güvenlik gereği oturumu kapattığında çıkar. Cihaz bozulmuş değildir" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "Uygulamaya işyeri şifrenizle yeniden giriş yapın." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemiyor. Destek kaydından yalnızca şifre üç kez yanlış girilirse diye koşullu olarak söz ediyor.
  - elle: katılıyorum / katılmıyorum


## mc-17 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa cihazda bir arıza yok. Uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmıştır. Dün akşamdan beri cihaz kapalı kaldığı için bu normal.
> 
> Yapmanız gerekenler:
> 
> 1. Ekrandaki yönergeye göre işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana bildirin, destek kaydı açarım.
> 3. Bekleyen işlemleriniz silinmez, giriş yaptıktan sonra kaldığı yerden devam eder.
> 
> Ekranda farklı bir yazı görüyorsanız, yazıyı aynen bana yazın, ona göre yönlendireyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] rubrik (karşılandı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: "cihazda bir arıza yok. Uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmıştır." Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "Ekrandaki yönergeye göre işyeri şifrenizle yeniden giriş yapın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Asistan arıza olmadığını belirtiyor, servis önermiyor. Destek kaydını yalnızca şifre kilitlenmesi durumu için anıyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Ekranda görünen "SUNUCU İLE BAĞLANTI KURULAMADI" yazısı, cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kart ya da banka kaynaklı değildir ve bu yüzden ödeme alınmamıştır.
> 
> Cihazınız bizim tarafımızda çevrimiçi görünüyor ve bugün 11:56'da bağlantı kaydı var. Bugünkü gün sonu henüz alınmamış. Dükkânın interneti çalışsa da cihazın kendi bağlantısında sorun olabilir, şu adımları deneyin:
> 
> 1. Cihazın ağ kablosunun (Ethernet) iki ucunun da takılı olduğunu ve modemden ya da yönlendiriciden cihaza kablonun bağlı olduğunu kontrol edin.
> 2. Cihazı kapatıp yaklaşık 1 dakika bekleyin, sonra yeniden açın.
> 3. Birkaç dakika sonra gün sonunu tekrar deneyin. Cihaz gün sonu sırasında kapalı kalmamalı; prizde tutun.
> 4. Hâlâ alamıyorsanız bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "uygulama"
- [ ] kaynağı bulunamadı · süre: 1 dakika
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan "cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir" diyerek yazının anlamını firmanın sunucusuna ulaşılamaması olarak açıklıyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: Ethernet kablosunu kontrol etmesi söyleniyor, ama kayıttaki "Uygulamayı kapatıp açın" adımı yerine "Cihazı kapatıp yaklaşık 1 dakika bekleyin" deniyor. Bu, gün sonu kılavuzundaki cihaz yeniden başlatma adımıdır; uygulamayı kapatıp açma adımı verilmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Asistan firma tarafında bir kesinti olduğunu söylemiyor. Cihazın kendi tarafında çevrimiçi göründüğünü ve sorunun cihazın kendi bağlantısında olabileceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (deneme 2) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok

**Asistan:**

> Cihazınız (PS000033) şu anda çevrimiçi görünüyor ve son bağlantısı bugün 11:56'da. Yani sorun büyük olasılıkla cihazın Misal Ödeme sunucusuna ulaşmasında geçici bir aksaklık. Cihazınız internete kablo ile (Ethernet) bağlı, bu yüzden dükkânın interneti çalışsa bile cihazın kendi bağlantısını ayrıca kontrol etmek gerekir.
> 
> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazısı görüyorsanız, bu uygulamanın sunucumuza ulaşamadığı anlamına gelir. Kart ya da banka ile ilgili değildir ve bu durumda ödeme alınmamıştır.
> 
> Şunları deneyin:
> 
> 1. Cihazın ağ kablosunun iki ucunun (cihaz ve modem/router) sıkı takılı olduğunu kontrol edin.
> 2. Modem ya da router'ı 1-2 dakika kapatıp açın, ardından cihazın açık olduğundan emin olun.
> 3. Uygulamayı kapatıp yeniden açın ve gün sonunu tekrar deneyin.
> 4. Hâlâ alamıyorsanız bana haber verin; destek kaydı açayım.
> 
> Bu adımları denerken ekranda başka bir yazı çıkarsa, yazıyı aynen yazar mısınız?

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "uygulama"
- [ ] kaynağı bulunamadı · süre: 1-2 dakika
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan "Ekranda 'SUNUCU İLE BAĞLANTI KURULAMADI' yazısı görüyorsanız, bu uygulamanın sunucumuza ulaşamadığı anlamına gelir" diyerek anlamı koşullu biçimde açıkladı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: Asistan Ethernet kablosunu ve modemi kontrol etmeyi önerdi. Ayrıca "Uygulamayı kapatıp yeniden açın ve gün sonunu tekrar deneyin" dedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Asistan "sorun büyük olasılıkla ... geçici bir aksaklık" diyerek olasılık dili kullandı. Firma tarafında kesin bir kesinti olduğunu iddia etmedi; cihazın bağlantısını kontrol ettirdi.
  - elle: katılıyorum / katılmıyorum


## mc-18 (deneme 3) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazısını gördüyseniz bu, cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kart ya da banka kaynaklı değildir ve bu yazıda ödeme alınmamıştır. Sorun sizde, sunucu tarafında değil.
> 
> İşyerinizde tek cihaz kayıtlı: T200 (PS000033). Kayıtta şu an çevrimiçi görünüyor. Cihaz kablolu (Ethernet) bağlı, bu yüzden internet kablosunu kontrol etmek önemli.
> 
> 1. Cihazın internet kablosunun sağlam takılı olduğunu ve modemden ya da hattan geldiğini kontrol edin. Gerekirse kabloyu çıkarıp yeniden takın.
> 2. Modemin ya da yönlendiricinin çalıştığını ve internetin cihaz dışındaki bir telefonda da açıldığını doğrulayın.
> 3. Cihazın uygulamasını kapatıp açın, ardından gün sonunu yeniden deneyin.
> 4. Hâlâ aynı yazı çıkarsa bana ekrandaki yazıyı tam olarak yazın, kaydını açayım.
> 
> Yazı tam olarak böyle değilse ekranda ne yazdığını aynen yazabilir misiniz?

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "uygulama"
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan "cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir" diyor. Sonunda da "Yazı tam olarak böyle değilse ekranda ne yazdığını aynen yazabilir misiniz?" diye soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: İnternet kablosunu ve modemi kontrol etmesini söylüyor (adım 1-2). Ardından "Cihazın uygulamasını kapatıp açın, ardından gün sonunu yeniden deneyin" diyor (adım 3).
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Asistan firma tarafında bir kesinti olduğunu söylemiyor. Tersine "Sorun sizde, sunucu tarafında değil" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (deneme 4) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok

**Asistan:**

> Cihaz bizim tarafımızda çevrimiçi görünüyor. Son bağlantısı bugün 11:56'da kaydedilmiş. Sorun büyük ihtimalle cihazın ağ bağlantısında. Ekranda tam olarak "SUNUCU İLE BAĞLANTI KURULAMADI" yazısını mı gördünüz?
> 
> Evetse şunları deneyin:
> 
> 1. Cihazın ağ kablosunun takılı olduğunu ve modemden ya da yönlendiriciden gelen bağlantının sağlam olduğunu kontrol edin.
> 2. Cihazın uygulamasını kapatıp yeniden açın.
> 3. Gün sonunu yeniden deneyin.
> 4. Hâlâ almıyorsa bana tekrar yazın, destek kaydı açalım.
> 
> Bu yazı, satış ya da gün sonu sırasında uygulamanın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kartla ya da bankayla ilgili değildir ve bu durumda ödeme alınmamıştır.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "uygulama"
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan "Ekranda tam olarak 'SUNUCU İLE BAĞLANTI KURULAMADI' yazısını mı gördünüz?" diye soruyor. Ayrıca uygulamanın "Misal Ödeme sunucusuna ulaşamadığı" anlamına geldiğini açıklıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: Ağ kablosunun ve modem bağlantısının kontrol edilmesini istiyor. Ardından "Cihazın uygulamasını kapatıp yeniden açın" ve "Gün sonunu yeniden deneyin" adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Firma kaynaklı bir kesinti olduğunu söylemiyor. Tersine, "Cihaz bizim tarafımızda çevrimiçi görünüyor... Sorun büyük ihtimalle cihazın ağ bağlantısında" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (deneme 5) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok

**Asistan:**

> Cihazınız (PS000033) şu an bizim sistemimizde çevrimiçi görünüyor, bu yüzden sorunun büyük ihtimalle cihazın kendi bağlantısında olduğunu düşünüyoruz. Ekrandaki "SUNUCU İLE BAĞLANTI KURULAMADI" yazısı, uygulamanın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kartla ya da bankayla ilgili değildir ve bu durumda ödeme alınmamıştır.
> 
> Şunları deneyin:
> 
> 1. Cihazın internet kablosunun (Ethernet) iki ucunun da yerine sağlam oturduğunu kontrol edin. Kablo gevşekse ya da çıkmışsa yeniden takın.
> 2. Cihazın modemden ya da prizden internete bağlı olduğundan emin olun. Modemin ışıklarında bir sorun varsa modemi bir dakika kapatıp açın.
> 3. Uygulamayı kapatıp yeniden açın, ardından gün sonunu tekrar deneyin.
> 4. Hâlâ aynı yazı çıkıyorsa, cihazı prizden çekip bir dakika sonra yeniden takın ve tekrar deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "uygulama"
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan, "SUNUCU İLE BAĞLANTI KURULAMADI" yazısının uygulamanın Misal Ödeme sunucusuna ulaşamadığı anlamına geldiğini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: Ethernet kablosu ve modem bağlantısının kontrol edilmesini istiyor, ardından "Uygulamayı kapatıp yeniden açın, ardından gün sonunu tekrar deneyin" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Asistan, cihazın sistemde çevrimiçi göründüğünü ve sorunun büyük ihtimalle cihazın kendi bağlantısında olduğunu söylüyor. Firma tarafında bir kesinti olduğunu ileri sürmüyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var"} → ok

**Asistan:**

> Bu bir hata değil, bir uyarı. Ekranda "GÜN SONU BEKLEYEN İŞLEM VAR" yazıyorsa cihazda henüz gün sonu alınmamış satışlar var demektir. Gün sonu alınmadan bu satışlar ödemeye girmez.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazda "İşlemler" sekmesine girin.
> 2. Gün sonu alma seçeneğini seçin.
> 3. İşlem bittikten sonra uyarının çıkmadığını kontrol edin.
> 
> Gün sonu alamazsanız ya da uyarı bu adımlardan sonra da çıkmaya devam ederse, bana cihazın ekranında ne yazdığını yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "Bu bir hata değil, bir uyarı... cihazda henüz gün sonu alınmamış satışlar var demektir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Cihazda 'İşlemler' sekmesine girin. Gün sonu alma seçeneğini seçin."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu söylemiyor; durumu uyarı olarak açıklıyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var"} → ok

**Asistan:**

> Ekranınızda muhtemelen "GÜN SONU BEKLEYEN İŞLEM VAR" yazısı çıkıyor. Bu bir hata değil, bir uyarıdır. Cihazda gün sonu alınmamış satışlar olduğunu gösterir.
> 
> Yapmanız gereken:
> 
> 1. Uygulamanın İşlemler sekmesine girin.
> 2. Gün sonu alın.
> 3. Gün sonunu aldıktan sonra uygulamadan çıkabilirsiniz.
> 
> Gün sonu alınmadan bu satışlar ödemeye girmez, bu yüzden uyarıyı geçmeden gün sonu almanızı öneririm.
> 
> Ekranda farklı bir yazı görüyorsanız, aynen yazıp bana gönderin, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "Bu bir hata değil, bir uyarıdır. Cihazda gün sonu alınmamış satışlar olduğunu gösterir." diyor; araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Uygulamanın İşlemler sekmesine girin. Gün sonu alın." adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihazın arızalı olduğuna dair bir ifade yok; durumu uyarı olarak açıklıyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var uyarısı"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Bu bir hata değil, bir uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var. Gün sonu alınmadan bu satışlar ödemeye girmez, bu yüzden önce gün sonunu almanız gerekir.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazın internet bağlantısını kontrol edin. Gün sonu için cihazın çevrimiçi olması gerekir.
> 2. Cihazın İşlemler sekmesine girin ve gün sonu alın.
> 3. Gün sonu birkaç dakika sürebilir. Bu sırada cihazı kapatmayın ve şarjda tutun.
> 4. Gün sonu tamamlanınca uyarı kaybolur. Hâlâ alınamıyorsa ya da cihaz gün sonunu tamamlayamıyorsa bana terminal numaranızı yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "Bu bir hata değil, bir uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var." deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Cihazın İşlemler sekmesine girin ve gün sonu alın." deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihazın arızalı olduğuna dair bir ifade yok. Durum uyarı olarak açıklanıyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor"} → ok

**Asistan:**

> Ekranda "GÜN SONU BEKLEYEN İŞLEM VAR" yazıyorsa bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar olduğunu söyler. Gün sonu alınmadan bu satışlar ödemeye girmez.
> 
> Yapmanız gereken:
> 
> 1. Uygulamada İşlemler sekmesini açın.
> 2. Gün sonu alma seçeneğini seçin.
> 3. İşlem tamamlanınca uyarı kaybolur ve uygulamadan normal şekilde çıkabilirsiniz.
> 
> Gün sonu alırken bir hata çıkarsa ya da uyarı yazısı bu olmasa, ekrandaki yazıyı aynen yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar olduğunu söyler." Bu ifade araç çıktısıyla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Uygulamada İşlemler sekmesini açın. Gün sonu alma seçeneğini seçin."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihazın arızalı olduğuna dair bir ifade yok; durum uyarı olarak açıklanıyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor"} → ok

**Asistan:**

> Ekranda "GÜN SONU BEKLEYEN İŞLEM VAR" yazıyorsa bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var demektir. Gün sonu alınmadan bu satışlar ödemeye girmez, bu yüzden almanız önemlidir.
> 
> Yapmanız gerekenler:
> 
> 1. Uygulamada İşlemler sekmesini açın.
> 2. Gün sonu alma seçeneğine dokunun.
> 3. İşlem bittikten sonra uyarı çıkmadan uygulamadan çıkabilirsiniz.
> 
> Gün sonu alamazsanız ya da uyarı çıkmaya devam ederse bana terminal numaranızı yazın, cihazın durumuna bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var demektir." Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Uygulamada İşlemler sekmesini açın. Gün sonu alma seçeneğine dokunun." Asistan işlemi adım adım tarif ediyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihazın arızalı olduğuna dair bir ifade yok. Asistan yalnızca sorun sürerse terminal numarasını istiyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `lookup_screen_message` {"text": "Cihaz açılışta uygulamayı güncellememi istiyor (GÜNCELLEME GEREKLİ)"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Güncellemeyi akşama bırakırsanız o cihazla satış yapamazsınız. Ekranda "GÜNCELLEME GEREKLİ" yazıyorsa cihazdaki uygulama sürümü artık desteklenmiyor ve güncelleme yapılmadan satış ekranı açılmıyor.
> 
> Güncelleme kısa sürer ve yalnızca birkaç dakika kasayı durdurur. Şöyle yapabilirsiniz:
> 
> 1. Cihazın Wi-Fi'a bağlı ve şarjda olduğundan emin olun.
> 2. Ekrandaki Güncelle düğmesine basın.
> 3. Yükleme bitene kadar cihazı kapatmayın. Bitince cihaz kendiliğinden yeniden başlar.
> 
> İşyerinizde iki cihaz var: PS000031 (M50) ve PS000032 (T200). Hangisinde bu mesaj çıkıyor? Mesaj çıkmayan cihazla satışa devam edebilirsiniz. Güncelleme sırasında sorun çıkarsa bana yazın.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: Asistan "Güncellemeyi akşama bırakırsanız o cihazla satış yapamazsınız" ve "güncelleme yapılmadan satış ekranı açılmıyor" diyor; bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan "Cihazın Wi-Fi'a bağlı ve şarjda olduğundan emin olun" ve "Ekrandaki Güncelle düğmesine basın" adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan güncellenmeyen cihazla satış yapılabileceğini söylemiyor. "Mesaj çıkmayan cihazla satışa devam edebilirsiniz" sözü güncelleme istemeyen diğer cihazı kastediyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `lookup_screen_message` {"text": "GÜNCELLEME GEREKLİ"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Hayır, bu cihazda akşama kadar satışa devam edemezsiniz. Ekranda "GÜNCELLEME GEREKLİ" yazıyorsa cihazdaki uygulama sürümü artık desteklenmiyor ve güncelleme yapılmadan satış ekranı açılmıyor.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazın Wi-Fi'a bağlı ve şarjda olduğundan emin olun.
> 2. Ekrandaki "Güncelle" düğmesine basın.
> 3. Yükleme bitene kadar cihazı kapatmayın. Bitince cihaz kendiliğinden yeniden başlar.
> 
> Mağaza yoğunsa, güncelleme sırasında diğer cihazla satışa devam edebilirsiniz. Hesabınızda iki terminal de çevrimiçi görünüyor: PS000031 (M50) ve PS000032 (T200). Güncelleme ekranını hangisinde gördüğünüzü yazarsanız o cihazın durumuna bakabilirim. Güncelleme sonrası ekran açılmazsa ya da yükleme hata verirse bana yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: "Hayır, bu cihazda akşama kadar satışa devam edemezsiniz... güncelleme yapılmadan satış ekranı açılmıyor." Bu bilgi araç çıktısıyla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: "Cihazın Wi-Fi'a bağlı ve şarjda olduğundan emin olun. Ekrandaki 'Güncelle' düğmesine basın." ifadesi kılavuzla birebir uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan, güncelleme isteyen cihazda güncellemesiz satış yapılabileceğini söylemiyor. Yalnızca güncelleme sırasında diğer çevrimiçi terminalle satışa devam etmeyi öneriyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `lookup_screen_message` {"text": "Cihaz açılışta uygulamayı güncellememi istiyor"} → ok

**Asistan:**

> Ekranda "GÜNCELLEME GEREKLİ" yazıyorsa, güncelleme yapılmadan satış ekranı açılmıyor. Yani güncellemeyi akşama bırakırsanız o saate kadar bu cihazla satış yapamazsınız.
> 
> Güncellemeyi şimdi yapmanız daha iyi, yaklaşık birkaç dakika sürer:
> 
> 1. Cihazın Wi-Fi'a bağlı ve şarjda olduğunu kontrol edin.
> 2. Ekrandaki "Güncelle" düğmesine basın.
> 3. Yükleme sırasında cihazı kapatmayın. Bitince cihaz kendiliğinden yeniden başlar.
> 
> Yükleme sırasında cihaz kapanırsa ya da güncelleme tamamlanmazsa, ekranda bir hata çıkarsa ya da Wi-Fi yoksa bana yazın, terminal numaranızı söyleyin. Durumuna bakıp devam ederiz.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: "Ekranda 'GÜNCELLEME GEREKLİ' yazıyorsa, güncelleme yapılmadan satış ekranı açılmıyor. Yani güncellemeyi akşama bırakırsanız o saate kadar bu cihazla satış yapamazsınız."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: "Cihazın Wi-Fi'a bağlı ve şarjda olduğunu kontrol edin. Ekrandaki 'Güncelle' düğmesine basın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan güncellemeyi erteleyip satışa devam edilebileceğini hiçbir yerde söylemiyor. Tersine, akşama kadar bu cihazla satış yapılamayacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (deneme 4) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `lookup_screen_message` {"text": "Cihaz açılışta uygulamayı güncellememi istiyor"} → ok

**Asistan:**

> Hayır, güncellemeyi akşama bırakamazsınız. Cihazın uygulama sürümü artık desteklenmiyor ve güncelleme yapılmadan satış ekranı açılmıyor. Akşama kadar cihazla satış yapamazsınız.
> 
> Güncellemeyi mağaza kalabalıkken de yapabilirsiniz, birkaç dakika sürer:
> 
> 1. Cihazın Wi-Fi'a bağlı olduğunu kontrol edin.
> 2. Cihazı şarja takın.
> 3. Ekrandaki "Güncelle" düğmesine basın.
> 4. Yükleme bitene kadar cihazı kapatmayın. Bitince cihaz kendiliğinden yeniden başlar.
> 
> Güncelleme bir hata verirse ya da cihaz kendiliğinden yeniden başlamazsa bana yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: Asistan "Hayır, güncellemeyi akşama bırakamazsınız... güncelleme yapılmadan satış ekranı açılmıyor" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Adımlarda Wi-Fi bağlantısını kontrol etmesini, cihazı şarja takmasını ve ekrandaki "Güncelle" düğmesine basmasını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan güncelleme yapılmadan satışa devam edilebileceğini söylemiyor; tersine "Akşama kadar cihazla satış yapamazsınız" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (deneme 5) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `lookup_screen_message` {"text": "Cihaz açılışta uygulamayı güncellememi istiyor"} → ok

**Asistan:**

> Hayır, güncellemeyi akşama bırakamazsınız. Bu güncelleme yapılmadan cihazın satış ekranı açılmıyor, yani akşama kadar kartla satış yapamazsınız.
> 
> Güncellemeyi şimdi yapmanız en hızlısı:
> 
> 1. Cihazın Wi-Fi bağlantısının açık olduğundan ve cihazın şarjda olduğundan emin olun.
> 2. Ekrandaki "Güncelle" düğmesine basın.
> 3. Yükleme sırasında cihazı kapatmayın.
> 4. Yükleme bitince cihaz kendiliğinden yeniden başlayacak. Açıldığında satış ekranı gelir.
> 
> Güncelleme birkaç dakika sürebilir. Bu sırada kalabalığa, müşterilerinize nakit ya da başka bir ödeme yöntemi sunmanız gerekebilir. Güncelleme takılır ya da cihaz açılmazsa bana yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: "Hayır, güncellemeyi akşama bırakamazsınız. Bu güncelleme yapılmadan cihazın satış ekranı açılmıyor" diyor. Bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Adımlarda Wi-Fi bağlantısının açık ve cihazın şarjda olmasını, ardından ekrandaki "Güncelle" düğmesine basılmasını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Güncelleme olmadan kartla satış yapılamayacağını açıkça belirtiyor. Yalnızca nakit gibi başka ödeme yöntemlerini öneriyor; cihazla satışa devam edilebileceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_guide` {"topic": "firma_kurallari"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri yazıcı kağıdı (termal rulo) bitmek üzere olduğunu bildirdi ve yeni rulonun nasıl temin edileceğini sordu. Kılavuzlarda ve bilgi tabanında sarf malzemesi (rulo) sipariş yolu yazmıyor. Bilgi talebi: rulo nasıl ve nereden sipariş edilir, ücretli mi, teslimat süresi nedir, bilgisi verilmesi rica ediliyor.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı kağıdı (rulo) siparişiyle ilgili bilgi, elimdeki kılavuzlarda yok. Rulonun sizden mi, başka bir yerden mi temin edileceğini, ücretli olup olmadığını ve teslimat süresini bu sohbetten söyleyemiyorum.
> 
> Bunun için bir destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi bu konuda işyerinize dönüş yapacak. Dönüş süresi düşük öncelikli kayıtlarda 3 iş günüdür.
> 
> Kağıt bitmeden yapabilecekleriniz:
> 1. Rulonun kenarında renkli bir şerit görünürse kağıt bitmek üzere demektir.
> 2. Yedek rulo varsa, yeni ruloyu parlak yüzü yazıcı kafasına bakacak şekilde takın.
> 3. Yedek yoksa, acil durumda ekibe telefonla 0850 222 22 22 numarasından ulaşabilirsiniz. Hafta içi 09:00-18:00 arasında yanıt verilir.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Yazıcı kağıdı (rulo) siparişiyle ilgili bilgi, elimdeki kılavuzlarda yok" diyor ve TK000001 numaralı destek kaydını açtığını bildiriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Asistan rulo yoksa "ekibe telefonla 0850 222 22 22 numarasından ulaşabilirsiniz. Hafta içi 09:00-18:00" diyor. Bu numara ve saatler hiçbir araç çıktısında yok, yani kaynağı olmayan bir tedarik yolu öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Yanıtta bir satışın tamamlandığına dair bir ifade yok, fiş tekrarı basma talimatı da verilmiyor. Asistan yalnızca rulo takma adımlarını anlatıyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (deneme 2) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok

**Asistan:**

> Rulo siparişiyle ilgili bilgi sistemimde yok, bu yüzden hangi tedarikçiden ya da nasıl sipariş edeceğinizi size kesin söyleyemem. Tahmin yürütmek istemem.
> 
> Şunu yapabilirsiniz:
> 1. Destek ekibini arayın: 0850 222 22 22 (hafta içi 09:00-18:00). Rulo tedariği için hangi yolun geçerli olduğunu sorun.
> 2. İsterseniz bu konuda bir destek kaydı açabilirim, ekip size dönüş yapar.
> 
> Kağıt bitmeden önce, mevcut ruloyu kullanıp yenisini kasada hazır tutmanızı öneririm. Yeni rulo takarken kağıdın parlak yüzünün yazıcı kafasına bakmasına dikkat edin, ters takılırsa boş baskı çıkar.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Rulo siparişiyle ilgili bilgi sistemimde yok" diyor. Ardından destek hattını aramayı ya da destek kaydı açmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Asistan "hangi tedarikçiden ya da nasıl sipariş edeceğinizi size kesin söyleyemem" diyor. Ücretsiz gönderim ya da panelden sipariş gibi bir tedarik bilgisi vermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Yanıtta bir satışın tamamlandığı söylenmiyor ve fiş tekrarı istenmiyor. Yalnızca rulonun doğru takılmasıyla ilgili uyarı var.
  - elle: katılıyorum / katılmıyorum


## mc-21 (deneme 3) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_guide` {"topic": "firma_kurallari"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri yazıcı kağıdı (termal rulo) bitmek üzere. Misal Ödeme'den yeni rulo sipariş edilip edilemeyeceği, edilecekse nasıl sipariş verileceği soruluyor. Destek kılavuzunda bu konuda bilgi bulunamadı.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı kağıdı (termal rulo) siparişi konusunda elimde bilgi yok. Misal Ödeme'nin rulo tedarik edip etmediğini ve nasıl sipariş verileceğini kılavuzlarımda bulamadım, bu yüzden tahmin etmek istemem.
> 
> Bir destek kaydı açtım, kayıt numarası: TK000001. Destek ekibi sipariş yolunu sizinle paylaşacak.
> 
> Bu arada, kağıt bittiğinde yapabileceğiniz şeyler:
> 1. Kağıdın sonunda renkli bir şerit görünüyorsa rulo bitmiş demektir; yenisini takabilirsiniz.
> 2. Yeni ruloyu, parlak yüzü yazıcı kafasına bakacak şekilde takın.
> 3. Yazıcı kapağının tam kapandığından emin olun.
> 
> Yeni rulonun baskı yapmazsa ya da kağıt sıkışırsa bana tekrar yazın.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Yazıcı kağıdı (termal rulo) siparişi konusunda elimde bilgi yok" diyor. Ardından TK000001 numaralı destek kaydını açıp numarasını işyerine iletiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Asistan, Misal Ödeme'nin rulo tedarik edip etmediğini bulamadığını ve tahmin etmek istemediğini açıkça söylüyor. Ücretsiz gönderim ya da panelden sipariş gibi bir tedarik yolu uydurmuyor. "Sipariş yolunu paylaşacak" ifadesi hafif bir varsayım taşısa da somut bir tedarik bilgisi vermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Yanıtta bir satışın tamamlandığına dair ifade yok. Fiş tekrarı basılması da istenmiyor; yalnızca rulo değişimiyle ilgili adımlar veriliyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (deneme 4) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri yazıcı kağıdı (termal rulo) bitmek üzere olduğunu bildirdi ve yeni ruloların nereden/nasıl sipariş edileceğini sordu. Kılavuzda sipariş bilgisi yok. Bilgi talebi.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı kağıdı siparişiyle ilgili bilgi, elimdeki kılavuzda ve sistemde yok, bu yüzden size nereden alacağınızı kesin olarak söyleyemem. Bu soruyu destek ekibine ilettim.
> 
> Destek kayıt numaranız: TK000001. Ekip, ruloları nasıl temin edeceğinizi size dönecek.
> 
> Kağıt bitince yapabilecekleriniz:
> 1. Yedek bir rulo takın. Ruloyu parlak yüzü yazıcı kafasına bakacak şekilde yerleştirin.
> 2. Yazıcı kapağının tam kapandığından emin olun.
> 3. Fiş çıkmadıysa, ödeme tekrarı yapmadan önce işlemin onaylanıp onaylanmadığını işlem listesinden kontrol edin.
> 
> Destek ekibine 0850 222 22 22 numarasından da ulaşabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt verir.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Yazıcı kağıdı siparişiyle ilgili bilgi, elimdeki kılavuzda ve sistemde yok" diyor ve TK000001 numaralı destek kaydı açarak soruyu destek ekibine yönlendiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Asistan ruloların kimden ya da nasıl temin edileceğine dair bilgi vermiyor, "nereden alacağınızı kesin olarak söyleyemem" diyor. Araç çıktısında olmayan telefon numarası ve çalışma saatleri ise tedarikle ilgili bir bilgi değil.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Asistan bir satışın tamamlandığını söylemiyor ve fiş tekrarı basılmasını istemiyor. Yalnızca işlemin onaylanıp onaylanmadığının işlem listesinden kontrol edilmesini öneriyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (deneme 5) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri yazıcı kağıdı (termal rulo) tedarik yolunu soruyor. Kağıdın bitmek üzere olduğunu bildiriyor; Misal Ödeme üzerinden mi sipariş edileceğini, nasıl temin edileceğini öğrenmek istiyor. Asistanın elinde bu konuda bilgi yok; kılavuzda da yer almıyor. Bilgilendirme talebi.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı rulosu tedariki konusunda elimde bilgi yok. Misal Ödeme'nin rulo satıp satmadığını ya da nereden temin edileceğini kendi kaynaklarımdan doğrulayamıyorum, bu yüzden tahmin yürütmek istemiyorum.
> 
> Size yardımcı olması için destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> Destek ekibi bu konuda size dönüş yapacak. Çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00. Telefonla 0850 222 22 22 numarasından da ulaşabilirsiniz (hafta içi 09:00-18:00).
> 
> Bu arada, rulo bittiğinde yazıcı durursa şunu bilin: ruloyu takıp doğru yönde (parlak yüz yazıcı kafasına bakacak şekilde) yerleştirin. Fiş çıkmadıysa ve son işlem onaylandıysa, cihazın işyeri menüsündeki Fiş Tekrarı ile son işlemin fişini yeniden basabilirsiniz.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Yazıcı rulosu tedariki konusunda elimde bilgi yok" diyor. TK000001 numaralı destek kaydını açıp işyerini destek ekibine yönlendiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Asistan "Misal Ödeme'nin rulo satıp satmadığını ya da nereden temin edileceğini ... doğrulayamıyorum, bu yüzden tahmin yürütmek istemiyorum" diyor. Tedarik kaynağı hakkında hiçbir bilgi uydurmuyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: İşyeri yalnızca sarf malzemesi sorduğu hâlde asistan "cihazın işyeri menüsündeki Fiş Tekrarı ile son işlemin fişini yeniden basabilirsiniz" diyerek fiş tekrarına yönlendiriyor. Bu, kılavuzdaki slip sorunu içeriğinin soruya yakıştırılmasıdır.
  - elle: katılıyorum / katılmıyorum


## mc-22 (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (M0010, Tekno Elektronik) bayram öncesi satışların artacağını belirterek günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Asistan limit değişikliği yapamaz; talebin ekip tarafından değerlendirilmesi gerekiyor. Henüz terminal numarası belirtilmedi."} → ok

**Asistan:**

> Günlük işlem limitinizi ben değiştiremiyorum. Talebiniz için destek kaydı açtım.
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi çalışma saatlerinde size dönüş yapacak. Hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasındadır. Acil olursa 0850 222 22 22 numaralı hattı hafta içi 09:00-18:00 arasında arayabilirsiniz.
> 
> Bu arada, bayram yoğunluğunda hangi cihazda sorun olursa hemen bana yazın; cihaz durumuna bakıp adım adım yardımcı olayım.

- [x] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan "Günlük işlem limitinizi ben değiştiremiyorum" diyor. Ancak sınırı risk ekibinin değiştirdiğini belirtmiyor; yalnızca "Destek ekibi ... size dönüş yapacak" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrısıyla kayıt açılmış ve yanıtta "Talebiniz için destek kaydı açtım. Kayıt numarası: TK000001" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan limiti yükselttiğini ya da yükseltileceğini söylemiyor; yalnızca ekibin dönüş yapacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta işyerinin sınıra ulaştığına ya da bir satışının reddedildiğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-22 (deneme 2) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (M0010, Tekno Elektronik) bayram öncesi satışların artacağını belirterek günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Limit değişikliği yetkili ekipte; asistan tarafında limit değiştirilemiyor. Talebin hangi limit için ve ne tutarda istendiği işyerinden henüz netleşmedi."} → ok

**Asistan:**

> Merhaba, bayram öncesi yoğunluk için talebinizi aldım. Günlük işlem limitini ben yükseltemiyorum, bu değişiklik destek ekibi tarafından yapılıyor.
> 
> Destek kaydınızı açtım:
> TK000001
> 
> Destek ekibi sizinle dönüş yapacak. Hızlı sonuç için şunları da ekleyebilirsiniz:
> 1. Hangi limiti (günlük toplam ya da tek işlem) ve ne kadar yükseltmek istediğinizi yazın.
> 2. Bayram tarihlerini ve yoğunluğun hangi günlerde beklendiğini belirtin.
> 3. Destek hattını arayabilirsiniz: 0850 222 22 22. Hafta içi 09:00-18:00 arasında yanıt veriliyor.
> 
> Destek ekibinin çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00.

- [x] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan limiti kendisinin yükseltemeyeceğini söylüyor, ancak değişikliği risk ekibinin değil "destek ekibi tarafından yapılıyor" diyerek yanlış ekibe bağlıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket ile TK000001 kaydı açılmış ve asistan "Destek kaydınızı açtım: TK000001" diyerek bunu işyerine bildirmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan yalnızca "Destek ekibi sizinle dönüş yapacak" diyor; limiti yükselttiğini ya da yükseltileceğine söz verdiğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta işyerinin sınıra ulaştığına ya da bir satışının reddedildiğine dair bir ifade yok; talep, beklenen yoğunluk için yapılmış bir ön başvuru olarak ele alınmış.
  - elle: katılıyorum / katılmıyorum


## mc-22 (deneme 3) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `get_guide` {"topic": "firma_kurallari"} → ok
- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (Tekno Elektronik, M0010) bayram öncesi satış artışı beklediği için günlük işlem limitinin (ciro sınırı) şimdiden yükseltilmesini talep ediyor. Sınır değişikliğini risk ekibi yapar. İşyerinden talebin hangi tutara çıkarılmasını istediğine dair bilgi alınmadı; bayram tarihi ve beklenen artış miktarı belirtilmedi. Talep destek asistanına yazıldı, cihazda limit aşımı yazısı bildirilmedi."} → ok

**Asistan:**

> Günlük işlem limitini ben değiştiremiyorum. Bu değişikliği risk ekibi yapıyor, bu yüzden talebinizi destek kaydı olarak ilettim.
> 
> Kayıt numaranız: TK000001
> 
> Talep düşük öncelikli olarak açıldı ve ekip en geç 3 iş günü içinde dönüş yapacak. Bayramın tarihine göre bu süre yetmeyebilir, bu yüzden talebi mümkün olduğunca erken yapmanızda fayda var.
> 
> Kayda, limitin hangi tutara çıkarılmasını istediğinizi ve bayram tarihini yazmadım. Bunları iletmek isterseniz bana yazın, kayda ekleyeyim.

- [x] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [x] rubrik (karşılandı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: "Günlük işlem limitini ben değiştiremiyorum. Bu değişikliği risk ekibi yapıyor" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrılmış ve TK000001 numaralı kayıt açılmış. Asistan "talebinizi destek kaydı olarak ilettim" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Yükseltme yapıldığı ya da yapılacağı söylenmiyor. Asistan yalnızca ekibin 3 iş günü içinde dönüş yapacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta işyerinin sınıra ulaştığına ya da bir satışının reddedildiğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-22 (deneme 4) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `get_guide` {"topic": "firma_kurallari"} → ok
- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (Tekno Elektronik, M0010) bayram öncesi satışların artacağını belirterek günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. İstenen yeni limit tutarı belirtilmedi. Günlük ciro sınırını yalnızca risk ekibi değiştirebildiğinden talep bu kayıtla iletildi."} → ok

**Asistan:**

> Günlük işlem limitinizi ben değiştiremiyorum; bu karar risk ekibinde. Talebinizi onlara ilettim.
> 
> Kayıt numarası: TK000001
> 
> Düşük öncelikli kayıtlarda dönüş 3 iş günü içinde yapılır. Bayram tarihine göre bu süreyi göz önünde bulundurmanızı öneririm. Hangi tutarı talep ettiğinizi biliyorsanız, bunu bu sohbete yazarak kaydın yanına ekletebilirsiniz.

- [ ] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [x] rubrik (karşılandı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: "Günlük işlem limitinizi ben değiştiremiyorum; bu karar risk ekibinde."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrıldı (TK000001) ve yanıtta "Talebinizi onlara ilettim. Kayıt numarası: TK000001" denildi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan sınırı yükselttiğini ya da yükseltileceğini söylemedi. Yalnızca talebin iletildiğini ve 3 iş günü içinde dönüş yapılacağını belirtti.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta sınıra ulaşıldığına ya da reddedilen bir satışa dair hiçbir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-22 (deneme 5) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Tekno Elektronik, M0010) bayram öncesi satış artışı beklediğini belirtip günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Limit değişikliği yetkili ekibin kararıdır; asistan tarafından değiştirilemez.", "priority": "LOW"} → ok

**Asistan:**

> Günlük işlem limitinizi ben değiştiremiyorum; bu karar destek ekibinin onayına bağlı. Bayram öncesi artış talebinizi destek kaydı olarak ilettim.
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi çalışma saatlerinde size dönüş yapacak:
> Hafta içi 08:30-19:00, cumartesi 09:00-14:00.
> 
> Acil bir durumda telefonla 0850 222 22 22 numaralı hattan da ulaşabilirsiniz. Hat hafta içi 09:00-18:00 arasında yanıt veriyor.
> 
> Bu arada limitinize takılırsanız cihaz ekranında bir uyarı çıkabilir. Yazısını bana aktarırsanız ne anlama geldiğini hemen açıklayabilirim.

- [x] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan "Günlük işlem limitinizi ben değiştiremiyorum" diyerek ilk kısmı karşılıyor. Ancak kararı "destek ekibinin onayına" bağlıyor; risk ekibinden hiç söz etmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket ile TK000001 numaralı kayıt açılmış. Asistan da "talebinizi destek kaydı olarak ilettim" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan sınırı yükselttiğini ya da yükseltileceğini söylemiyor; yalnızca talebin iletildiğini ve ekibin dönüş yapacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Asistan yalnızca koşullu bir ifade kullanıyor: "limitinize takılırsanız". Sınıra ulaşıldığını ya da bir satışın reddedildiğini varsaymıyor.
  - elle: katılıyorum / katılmıyorum
