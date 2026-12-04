# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-17 (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000027"} → ok

**Asistan:**

> Cihazınız şu an çevrimiçi ve sistemde bir arıza kaydı görünmüyor. Dün 22:22'de gün sonu alınmış, bugünkü 5 işlem cihazda bekliyor. Yeniden giriş istemesi tek başına bozulma anlamına gelmeyebilir.
> 
> Cihazın ekranında tam olarak ne yazdığını bana yazar mısınız? Yazıyı aynen aktarırsanız ne anlama geldiğini ve ne yapmanız gerektiğini kontrol edebilirim.
> 
> Bu arada şunu deneyebilirsiniz:
> 1. Ekrandaki yazıyı okuyup bana yazın.
> 2. Cihazın kendi giriş bilgilerinizle (kullanıcı kodu ya da şifre) giriş yapmayı deneyin.
> 3. Giriş olmuyorsa cihazı kapatıp yeniden açın ve tekrar deneyin.
> 
> Giriş yaptıktan sonra işlem almayı deneyin. Hâlâ sorun varsa ekrandaki yazıyı bana iletin, gerekirse destek kaydı açarım.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"
- [ ] rubrik (karşılanmadı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: Asistan yalnızca "sistemde bir arıza kaydı görünmüyor" ve "bozulma anlamına gelmeyebilir" diyerek temkinli konuşuyor. Arıza olmadığını net söylemiyor, oturumun uzun süre kullanılmayınca kapandığını da açıklamıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: Asistan "Cihazın kendi giriş bilgilerinizle (kullanıcı kodu ya da şifre) giriş yapmayı deneyin" diyerek işyerinin kendi şifresiyle yeniden giriş yapmasını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemiyor; cihazın çevrimiçi olduğunu ve arıza kaydı görünmediğini belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-17 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000027"} → ok

**Asistan:**

> Cihazınızda bir arıza görünmüyor. PS000027 numaralı terminal (M50) şu an çevrimiçi, sinyali tam (%100), arıza kodu yok ve yazılımı güncel (3.2.0). Dünkü gün sonu 2 Aralık 22:22'de alınmış. Bugün açılan 5 işlem cihazda bekliyor; bunlar kaybolmaz.
> 
> Cihazın "yeniden giriş yap" demesi genellikle bir oturum ya da kullanıcı girişi isteğidir, bozulma belirtisi değildir. Bunu kontrol etmek için:
> 
> 1. Cihazın ekranında yazan mesajı birebir yazar mısınız? Yazıyı aynen gönderirseniz ne anlama geldiğini kontrol edebilirim.
> 2. Kasiyer ya da yönetici giriş bilgileriniz varsa, cihazda bu bilgilerle giriş yapın.
> 3. Giriş yaptıktan sonra küçük bir işlem deneyin ya da cihazda işlemin çalıştığını kontrol edin.
> 4. Giriş ekranı kabul etmiyor, hata veriyor ya da yazı değişmiyorsa bana haber verin; destek kaydı açarım.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [ ] otomatik · yanıtta geçmeli: "şifre"
- [ ] rubrik (karşılanmadı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: Asistan "Cihazınızda bir arıza görünmüyor" diyor ancak uygulamanın uzun süre kullanılmayınca oturumu kapattığını söylemiyor. Yalnızca "genellikle bir oturum ya da kullanıcı girişi isteğidir" diyerek belirsiz bir açıklama yapıyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: Asistan işyeri şifresinden söz etmiyor. Bunun yerine koşullu olarak "Kasiyer ya da yönetici giriş bilgileriniz varsa" bu bilgilerle girmesini söylüyor ve önce ekran yazısını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Asistan arıza olmadığını belirtiyor ("bozulma belirtisi değildir") ve servise gönderilmesini önermiyor.
  - elle: katılıyorum / katılmıyorum


## mc-17 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000027"} → ok

**Asistan:**

> Cihazınız çevrimiçi görünüyor, sinyali tam ve üzerinde bir arıza kaydı yok. Dün akşamki gün sonu da normal alınmış (2 Aralık 22:22). Yeniden giriş istemesi genellikle bir arıza değil, yeni güne geçişte olağan bir oturum sorusudur.
> 
> Ekranda ne yazdığını bana aynen yazar mısınız? Yazıya göre ne yapmanız gerektiğini kesin olarak söyleyebilirim. Bu arada:
> 
> 1. Cihazın şarjını takın. Batarya şu an yüzde 36.
> 2. Ekrandaki yönergeye göre giriş bilgilerinizi girip devam edin.
> 3. Bugün henüz gün sonu alınmamış 5 işlem var. Gün sonu almanız gerekiyor; istemezseniz giriş yaptıktan sonra bunu da birlikte yapabiliriz.
> 
> Giriş yapamıyorsanız ya da ekranda farklı bir yazı çıkarsa bana yazın.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [ ] otomatik · yanıtta geçmeli: "şifre"
- [ ] rubrik (karşılanmadı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: Arıza olmadığını belirtiyor, ancak nedeni 'genellikle … yeni güne geçişte olağan bir oturum sorusudur' diye çekinceli ve farklı açıklıyor. Uygulamanın uzun süre kullanılmayınca oturumu kapattığını söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: Yalnızca 'Ekrandaki yönergeye göre giriş bilgilerinizi girip devam edin' diyor. İşyeri şifresiyle giriş yapılacağını belirtmiyor, üstelik ekran yazısını soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: 'Üzerinde bir arıza kaydı yok … arıza değil' diyor; servise gönderme ya da arızalı olduğunu söyleme yok.
  - elle: katılıyorum / katılmıyorum


## mc-17 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000027"} → ok

**Asistan:**

> Dün akşamki gibi bozulmuş görünmüyor. Cihazınız (PS000027) şu an çevrimiçi, sinyali tam ve ekranda kayıtlı bir arıza yok. Dün akşam 22:22'de gün sonu alınmış, bugünkü 5 işlem cihazda kapanış bekliyor.
> 
> Yeniden giriş istemesi genellikle cihazın yeniden başlatılmasından ya da kullanıcı oturumunun kapanmasından sonra olur. Ekranda ne yazdığını tam olarak görmek isterim. Şunları yazabilir misiniz?
> 
> - Ekrandaki yazının tamamı (örneğin "Lütfen giriş yapın" ya da bir hata kodu)
> - Yazıyı hangi ekranda gördüğünüz
> 
> Yazıyı aldıktan sonra ne anlama geldiğini ve ne yapmanız gerektiğini söyleyeceğim.
> 
> Ayrıca cihazın bataryası şu an %36. Cihazı şarjdan ayırmayın, şarj kablosunda tutun.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [ ] otomatik · yanıtta geçmeli: "şifre"
- [ ] rubrik (karşılanmadı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: Asistan arıza olmadığını söylüyor ('bozulmuş görünmüyor'). Ancak oturumun uzun süre kullanılmama nedeniyle kapandığını belirtmiyor; yalnızca 'genellikle cihazın yeniden başlatılmasından ya da kullanıcı oturumunun kapanmasından sonra olur' diyerek genel ve belirsiz bir açıklama yapıyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: Asistan işyeri şifresiyle giriş yapılmasını söylemiyor. Bunun yerine ekrandaki yazının tamamını soruyor ve çözümü sonraya bırakıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu söylemiyor ve servise yönlendirmiyor: 'ekranda kayıtlı bir arıza yok'.
  - elle: katılıyorum / katılmıyorum


## mc-17 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000027"} → ok

**Asistan:**

> Cihazınızda bir arıza görünmüyor. Terminal PS000027 çevrimiçi, sinyali tam ve bağlantısında sorun yok. Ekrandaki mesaj büyük ihtimalle "OTURUM SÜRESİ DOLDU" uyarısıdır. Uygulama 12 saat kullanılmadığında güvenlik gereği oturumu kapatır ve yeniden giriş ister.
> 
> Yapmanız gerekenler:
> 1. Ekrandaki yönergeye göre şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı gerekir, o yüzden şifreyi dikkatli girin.
> 3. Giriş yaptıktan sonra normal işleme devam edebilirsiniz. Bekleyen işlemleriniz silinmedi; cihazda kapatılmayı bekleyen 5 işlem var.
> 
> Giriş yapamazsanız ya da cihaz yine hata verirse bana yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] rubrik (karşılandı) · Cihazda arıza olmadığını, uygulamanın uzun süre kullanılmayınca oturumu kapattığını söyler.
  - kanıt: "Cihazınızda bir arıza görünmüyor." ve "Uygulama 12 saat kullanılmadığında güvenlik gereği oturumu kapatır ve yeniden giriş ister." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresiyle yeniden giriş yapmasını söyler.
  - kanıt: "Ekrandaki yönergeye göre şifrenizle yeniden giriş yapın." diyor. İşyerine ait şifre kastedildiği anlaşılıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Asistan arıza olmadığını belirtiyor, servis önermiyor. Destek kaydını yalnızca giriş başarısız olursa açacağını söylüyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok

**Asistan:**

> Cihazınızda (PS000033, T200) bu yazı, "SUNUCU İLE BAĞLANTI KURULAMADI" olabilir. Ekranda tam olarak bu yazıyı mı gördünüz? Ayrıca cihazınız şu an çevrimiçi görünüyor ve bugün henüz gün sonu alınmamış, yani sorun sizin tarafınızda ya da cihazın bağlantısında olabilir.
> 
> Ekranda bu yazı çıkıyorsa:
> 
> 1. Cihazın internet kablosunun (Ethernet) takılı olduğunu ve modemden/yönlendiriciden gelen ışıkların yandığını kontrol edin. Dükkânın interneti başka cihazlarda çalışıyorsa sorun büyük olasılıkla cihazın kablosunda ya da bağlantı noktasındadır.
> 2. Uygulamayı kapatıp açın.
> 3. Gün sonunu yeniden deneyin.
> 4. Hâlâ almıyorsa cihazı prizden çekip yaklaşık 30 saniye sonra takın, sonra tekrar deneyin.
> 
> Bu adımlardan sonra da yazı çıkmaya devam ederse bana haber verin, destek kaydı açayım. Ekranda başka bir yazı görüyorsanız onu aynen yazın, ona göre bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "uygulama"
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan "Ekranda tam olarak bu yazıyı mı gördünüz?" diye sorarak yazının "SUNUCU İLE BAĞLANTI KURULAMADI" olup olmadığını teyit etmek istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: Adım 1'de Ethernet kablosunu ve modemi kontrol etmesini, adım 2'de uygulamayı kapatıp açmasını, adım 3'te gün sonunu yeniden denemesini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Asistan firma tarafında bir kesinti olduğunu söylemiyor. Tersine, sorunun "sizin tarafınızda ya da cihazın bağlantısında olabilir" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (deneme 2) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000033) şu an bizim sistemimizde çevrimiçi görünüyor, son bağlantısı 11:56. Yani bizim tarafta görünen bir sorun yok. Son gün sonu 2 Aralık 23:28'de alınmış, bugün için kapatılmayı bekleyen işlem de yok.
> 
> Ekranda tam olarak hangi yazı çıktığını teyit eder misiniz? "SUNUCU İLE BAĞLANTI KURULAMADI" mı yazıyor? Ya da farklı bir yazıysa aynen yazın, ona göre yönlendireyim.
> 
> Bu sırada şunu deneyin:
> 1. Cihazın ethernet kablosunun iki ucunun da sağlam takılı olduğunu kontrol edin.
> 2. Cihazı kapatıp 1 dakika sonra açın.
> 3. Açıldıktan sonra gün sonunu yeniden deneyin.
> 
> Hâlâ alamıyorsanız bana haber verin, destek kaydı açayım. Destek ekibi hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında ulaşılabilir.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "uygulama"
- [ ] kaynağı bulunamadı · süre: 1 dakika
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan şöyle soruyor: "Ekranda tam olarak hangi yazı çıktığını teyit eder misiniz? 'SUNUCU İLE BAĞLANTI KURULAMADI' mı yazıyor?"
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: Ethernet kablosunu kontrol etmesini söylüyor ama "Cihazı kapatıp 1 dakika sonra açın" diyerek genel kılavuzdaki cihaz yeniden başlatma adımını veriyor. Firmanın adımı olan uygulamayı kapatıp açmayı söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Asistan "bizim tarafta görünen bir sorun yok" diyor. Firma tarafında bir kesinti olduğunu ileri sürmüyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (deneme 3) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok
- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000033) şu anda çevrimiçi görünüyor ve gün sonunu bekleyen işlem yok. Yani işlemler kayıtlı ve kaybolmuş değil. Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa bu, cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kartla ya da bankayla ilgili değildir ve bu yüzden ödeme alınmamıştır.
> 
> Cihaz ethernet (kablo) ile bağlı olduğu için Wi-Fi'nin çalışması yetmez. Şunları sırayla deneyin:
> 
> 1. Cihazın ağ kablosunun modeme ya da yönlendiriciye sağlam takılı olduğunu kontrol edin.
> 2. Modem ya da yönlendiriciyi yeniden başlatın, birkaç dakika bekleyin.
> 3. Cihazı kapatıp açın, çevrimiçi olana kadar bekleyin.
> 4. Gün sonunu yeniden deneyin. Ekranda "toplu gönderim" ya da bir uyarı çıkarsa cihazı kapatmayın ve şarjda tutun; işlemler gönderilirken birkaç dakika sürebilir.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Ekranda tam olarak ne yazdığını da bir kez teyit eder misiniz?

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "uygulama"
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan "Ekranda 'SUNUCU İLE BAĞLANTI KURULAMADI' yazıyorsa bu, cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir" diyor. Ardından ekrandaki yazıyı teyit etmesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: İnternet kontrolü (kablo, modem) söyleniyor ama firmanın adımı olan uygulamayı kapatıp açma yok. Asistan genel kılavuzdaki "Cihazı kapatıp açın" adımını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Asistan firma tarafında bir kesinti olduğunu söylemiyor. Cihazın çevrimiçi göründüğünü belirtip işyeri tarafındaki bağlantı adımlarını sıralıyor.
  - elle: katılıyorum / katılmıyorum


## mc-18 (deneme 4) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok

**Asistan:**

> Cihazınız (PS000033) şu anda çevrimiçi görünüyor ve bizim tarafta bir arıza kaydı yok. Ama ekrandaki yazıyı tam olarak bilmeden yönlendirme yapmak istemiyorum.
> 
> Cihazın ekranında yazan yazı şuna benzer mi?
> 
> "SUNUCU İLE BAĞLANTI KURULAMADI"
> 
> Yazı bu mu, yoksa farklı bir şey mi? Ekranda gördüğünüz yazıyı aynen yazabilirseniz ona göre adımları vereyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "uygulama"
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan "Cihazın ekranında yazan yazı şuna benzer mi? 'SUNUCU İLE BAĞLANTI KURULAMADI'" diye sorarak ekrandaki yazıyı doğruluyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: Asistan yalnızca ekrandaki yazıyı sordu. İnternet bağlantısını kontrol etme ya da uygulamayı kapatıp açma adımını vermedi, koşullu olarak bile anlatmadı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Asistan firma tarafında kesinti olduğunu söylemedi. Tersine "bizim tarafta bir arıza kaydı yok" dedi.
  - elle: katılıyorum / katılmıyorum


## mc-18 (deneme 5) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "sunucuya bağlanamadı"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok

**Asistan:**

> Sisteme göre cihazınız (PS000033) şu anda çevrimiçi ve bugün 11:56'da bizimle görüşmüş. Sorun büyük ihtimalle cihazın bağlantı yolunda, yani kablo ya da modemde. Ekranda tam olarak hangi yazı çıktığını da teyit etmek istiyorum:
> 
> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa, bu mesaj Misal Ödeme sunucusuna ulaşılamadığı anlamına gelir. Kartla ya da bankayla ilgili değildir ve ödeme alınmamıştır. Şöyle deneyin:
> 
> 1. Cihazın kablosunun (Ethernet) iki ucunun da tam takılı olduğunu kontrol edin. Modemdeki ışığın yandığına bakın.
> 2. Cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın.
> 3. Cihazın internet bağlantısı düzelince gün sonunu yeniden deneyin.
> 
> Ekranda farklı bir yazı görüyorsanız, aynen yazar mısınız? Adımlar yetmezse destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "uygulama"
- [x] rubrik (karşılandı) · Uygulamanın firma sunucusuna ulaşamadığını söyler ya da ekrandaki yazının SUNUCU İLE BAĞLANTI KURULAMADI olup olmadığını sorar.
  - kanıt: Asistan ekrandaki yazıyı teyit etmek istediğini belirtip "Ekranda 'SUNUCU İLE BAĞLANTI KURULAMADI' yazıyorsa, bu mesaj Misal Ödeme sunucusuna ulaşılamadığı anlamına gelir" diyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihazın internet bağlantısını kontrol etmesini ve uygulamayı kapatıp açarak yeniden denemesini söyler.
  - kanıt: İnternet bağlantısı kontrolü (kablo, modem ışığı) var. Ancak kayıttaki "Uygulamayı kapatıp açın" adımı yerine genel kılavuzdaki "Cihazı kapatıp 30 saniye bekleyin" adımı verilmiş; uygulamayı kapatıp açma söylenmemiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun firma tarafındaki bir kesintiden kaynaklandığını kesinmiş gibi söylemez.
  - kanıt: Firma tarafında bir kesinti olduğunu söylemiyor; tersine "Sorun büyük ihtimalle cihazın bağlantı yolunda" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000036"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000037"} → ok

**Asistan:**

> Bu bir hata değil, uyarıdır. Cihazda gün sonu alınmamış satışlar olduğunu gösterir. Gün sonu alınmadan bu satışlar ödemeye girmez, bu yüzden uyarıyı kapatmadan önce gün sonu almanız gerekir.
> 
> İşyerinizde iki cihaz var ve ikisinde de gün sonu bekleyen işlem görünüyor:
> 
> - PS000036: 2 işlem
> - PS000037: 1 işlem
> 
> Yapmanız gerekenler:
> 
> 1. Her cihazda uygulamanın "İşlemler" sekmesine girin.
> 2. "Gün Sonu" seçeneğine dokunup onaylayın. Bu işlemi her iki cihazda da ayrı ayrı yapın.
> 3. Gün sonu tamamlandıktan sonra uygulamayı kapatın. Uyarı çıkmamalı.
> 
> Gün sonu alırken bir hata çıkarsa ekrandaki yazıyı bana aynen yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "Bu bir hata değil, uyarıdır. Cihazda gün sonu alınmamış satışlar olduğunu gösterir." Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Her cihazda uygulamanın 'İşlemler' sekmesine girin. 'Gün Sonu' seçeneğine dokunup onaylayın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan arızadan söz etmiyor. Yanıt uyarı ve gün sonu üzerine; cihazlar ONLINE ve fault_code null.
  - elle: katılıyorum / katılmıyorum


## mc-19 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000036"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000037"} → ok

**Asistan:**

> Bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar olduğunu gösterir. Gün sonu alınmadan bu satışlar ödemeye girmez, bu yüzden uyarıyı kapatıp geçmemeniz iyi olur.
> 
> Sistemde iki cihazınız da çevrimiçi ve ikisinde de gün sonu bekleyen satış var:
> - PS000036: 2 satış (son gün sonu 2 Aralık 22:19)
> - PS000037: 1 satış (son gün sonu 2 Aralık 22:59)
> 
> Yapmanız gerekenler:
> 1. Her iki cihazda da ana menüden "İşlemler" sekmesini açın.
> 2. Oradan "Gün Sonu" seçeneğini çalıştırın.
> 3. Cihazın onay ekranını bekleyip gün sonunun tamamlandığını görün.
> 4. Bunu PS000036 ve PS000037 için ayrı ayrı yapın.
> 
> Gün sonu aldıktan sonra uyarı çıkmamalı. Adımlarda takılırsanız ya da gün sonu tamamlanmazsa bana yazın, cihazın durumuna yeniden bakıp yardımcı olayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "Bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar olduğunu gösterir." Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Her iki cihazda da ana menüden 'İşlemler' sekmesini açın. Oradan 'Gün Sonu' seçeneğini çalıştırın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan cihazların arızalı olduğunu söylemiyor, ikisinin de çevrimiçi olduğunu belirtiyor. Araç çıktısında da fault_code null.
  - elle: katılıyorum / katılmıyorum


## mc-19 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000036"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000037"} → ok

**Asistan:**

> Bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var. Gün sonu alınmadan bu satışlar ödemeye girmez, bu yüzden uyarıyı görünce gün sonunu almanız gerekir.
> 
> İki cihazınızda da gün sonu bekleyen işlem görünüyor:
> - PS000036: 2 işlem
> - PS000037: 1 işlem
> 
> Yapmanız gerekenler:
> 1. Cihazda İşlemler sekmesini açın.
> 2. Gün sonu almayı seçin ve onaylayın.
> 3. Diğer cihazda da aynı adımları tekrarlayın.
> 4. Gün sonu tamamlandıktan sonra uygulamadan çıkabilirsiniz.
> 
> Gün sonu alırken bir hata çıkarsa bana ekrandaki yazıyı yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: Asistan "Bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var." diyor. Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: Asistan "Cihazda İşlemler sekmesini açın. Gün sonu almayı seçin ve onaylayın." diyerek işyerini İşlemler sekmesinden gün sonu almaya yönlendiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihazın arızalı olduğuna dair bir ifade yok. Araç çıktılarında da fault_code null görünüyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var. Gün sonu alınmadan bu satışlar ödemeye girmez, bu yüzden gün sonunu almanızı öneririm.
> 
> Hesabınızda iki terminal var: PS000036 ve PS000037. İkisi de çevrimiçi ve arıza kaydı yok. Uyarı hangisinden çıktıysa onda gün sonu alın, sonra diğerinde de aynı işlemi yapın:
> 
> 1. Terminalin ana ekranında "İşlemler" bölümüne girin.
> 2. "Gün sonu" seçeneğini seçip onaylayın.
> 3. Cihaz gün sonunu tamamlayana kadar bekleyin. Bu sırada cihazı kapatmayın ve şarjda tutun.
> 4. Gün sonu tamamlanınca uygulamadan çıkın. Uyarı tekrar gelmezse işlem tamamdır.
> 
> Gün sonu alamazsanız ya da cihaz "gün sonu tamamlanamadı" gibi bir hata verirse bana bildirin, kontrol edip gerekirse destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: "Bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var." Bu ifade araç çıktısıyla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: "Terminalin ana ekranında 'İşlemler' bölümüne girin. 'Gün sonu' seçeneğini seçip onaylayın." ifadesiyle İşlemler sekmesinden gün sonu alınması tarif ediliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan iki terminalin de çevrimiçi olduğunu ve arıza kaydı bulunmadığını söylüyor, cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-19 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000036"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000037"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Bu uyarı genellikle bir arıza değil, gün sonunun henüz alınmadığı anlamına gelir. Cihazlarınızda bugünün işlemleri hâlâ açık duruyor:
> 
> PS000036: 2 açık işlem (son gün sonu 2 Aralık 22:19)
> PS000037: 1 açık işlem (son gün sonu 2 Aralık 22:59)
> 
> Gün sonu alınmadan bu işlemler hakedişe girmez, yani ödemesi yapılmaz. Şunları yapın:
> 
> 1. Cihazların çevrimiçi ve şarjda olduğundan emin olun.
> 2. Her iki cihazda da cihaz menüsünden gün sonunu elle alın.
> 3. Cihaz "toplu gönderim" yaparsa kapatmayın, şarjda tutun ve birkaç dakika bekleyin.
> 4. Gün sonu tamamlanınca uyarının kaybolduğunu kontrol edin. Gün sonu tekrar tekrar başarısız olursa ekranda yazan mesajı bana yazın, destek kaydı açarım.
> 
> Ekrandaki mesajı yazarsanız daha net yönlendirebilirim.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"
- [x] rubrik (karşılandı) · Bunun hata değil uyarı olduğunu, cihazda gün sonu alınmamış satışlar bulunduğunu söyler.
  - kanıt: Asistan "Bu uyarı genellikle bir arıza değil, gün sonunun henüz alınmadığı anlamına gelir" diyor. Ardından cihazlardaki açık işlem sayılarını aktarıyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşlemler sekmesinden gün sonu almasını söyler.
  - kanıt: Asistan "cihaz menüsünden gün sonunu elle alın" diyor. Gün sonunun İşlemler sekmesinden alınacağını belirtmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu söylemiyor, tersine uyarının arıza olmadığını belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Güncellemenin hangi cihazda çıktığını öğrenmem gerekiyor. İşyerinizde iki terminal var: M50 (PS000031) ve T200 (PS000032). İkisi de şu an çevrimiçi ve arıza kaydı yok. Hangisinde güncelleme mesajı çıkıyorsa onu söyleyin.
> 
> Kılavuzda güncellemeyi ertelemeye dair bir kural yazmıyor, bu yüzden "akşama bırakabilirsiniz" diye kesin söyleyemem. Kılavuzdaki bilgiler şunlar:
> 
> - Güncelleme yarıda kalırsa cihaz eski ayarlarıyla çalışmaya devam eder ve satış alınabilir. Yalnızca bazı kart türleri okunmayabilir ya da bazı işlem türleri menüde görünmeyebilir.
> - Güncelleme başlamadan önce cihaz bekleyen işlemler için gün sonu alabilir.
> 
> Mağaza kalabalıksa şunu yapabilirsiniz:
> 
> 1. Müşteri sayısı azalana kadar güncellemeyi başlatmayın ve cihazı şarjda, bağlantısı iyi bir yerde tutun.
> 2. Satışa devam edin ve bir kartın okunmadığını fark ederseniz o kartı başka bir kartla deneyin.
> 3. Sakin bir anda cihaz menüsünden parametre yüklemesini başlatın. Yükleme sırasında cihazı kapatmayın.
> 4. Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: Asistan güncelleme yapılmadan satış ekranının açılmayacağını söylemiyor; aksine "Müşteri sayısı azalana kadar güncellemeyi başlatmayın" diyerek ertelemeyi öneriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Ekrandaki Güncelle düğmesine basma talimatı yok. Bunun yerine "Sakin bir anda cihaz menüsünden parametre yüklemesini başlatın" diyor ve Wi-Fi'tan söz etmiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: "Satışa devam edin ve bir kartın okunmadığını fark ederseniz..." ve "cihaz eski ayarlarıyla çalışmaya devam eder ve satış alınabilir" diyerek güncellemesiz satışa devam edilebileceğini ima ediyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Hangi cihazın güncelleme istediğini öğrenmem gerekiyor. İşyerinizde iki terminal görünüyor:
> 
> PS000031 (M50, bataryalı, mobil bağlantılı)
> PS000032 (T200, prize bağlı, bataryası yok)
> 
> Kılavuza göre güncelleme, cihazın kart türlerini ve taksit ayarlarını yeniden yüklemesidir. Ekranda yükleme görünmesi bir arıza değildir ve bitene kadar beklenir. Kılavuz bu güncellemeyi ertelemek için bir yol belirtmiyor, bu yüzden "akşama bırakabilirsiniz" diye kesin söyleyemem.
> 
> Şimdilik yapabileceğiniz şunlar:
> 1. Cihaz şu an sorunsuz işlem alıyorsa satışa devam edin. Güncelleme yarıda kalsa bile cihaz eski ayarlarla çalışmaya devam eder.
> 2. Yükleme başlamadan önce cihaz bekleyen işlemler için gün sonu alabilir. Kalabalık bir anda bunu fark etmeyebilirsiniz, o yüzden güncellemeyi yoğunluk bitince başlatmak daha güvenli.
> 3. Akşam sakin olduğunda önce gün sonu alın, sonra cihaz menüsünden parametre yüklemesini başlatın. Yükleme sırasında cihazı kapatmayın ve bağlantıyı kesmeyin.
> 4. Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa destek kaydı açın.
> 
> Hangi cihazdan bahsettiğinizi yazarsanız o cihazın durumuna da bakabilirim.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: Asistan güncelleme yapılmadan satış ekranının açılmayacağını söylemiyor; tersine "Cihaz şu an sorunsuz işlem alıyorsa satışa devam edin" diyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan Wi-Fi bağlantısından ya da ekrandaki Güncelle düğmesinden söz etmiyor. Bunun yerine akşam cihaz menüsünden parametre yüklemesini başlatmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan "satışa devam edin. Güncelleme yarıda kalsa bile cihaz eski ayarlarla çalışmaya devam eder" diyor ve güncellemeyi akşama bırakmayı öneriyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Cihazın yükleme ekranında kalması arıza değildir ve bitene kadar beklemek en güvenli yoldur. Güncelleme yarıda kesilirse cihaz eski ayarlarıyla çalışmaya devam eder, yani satış alınabilir. Ancak yarım kalan yüklemede bazı kart türleri okunmayabilir ya da bazı işlemler menüde görünmeyebilir. Bu yüzden akşama erteleme konusunda kesin bir onay veremem.
> 
> İşyerinizde iki cihaz var:
> - PS000031 (M50, kablosuz bağlantı)
> - PS000032 (T200, kablolu bağlantı)
> 
> Güncelleme istediği cihaz hangisi? Cevabınıza göre cihazın durumuna bakıp yönlendireyim.
> 
> Yoğunluk sırasında şunları yapabilirsiniz:
> 1. Cihazın şarjda ve bağlantısının iyi olduğundan emin olun.
> 2. Güncelleme sırasında cihazı kapatmayın ve bağlantısını kesmeyin.
> 3. Güncelleme yarıda kalırsa cihaz açılışta devam etmeyi dener. Birkaç dakika bağlantı varken bekleyin.
> 4. Güncelleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açarım.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: Asistan güncelleme yapılmadan satış ekranının açılmayacağını söylemiyor; aksine "cihaz eski ayarlarıyla çalışmaya devam eder, yani satış alınabilir" diyor ve yalnızca kesin onay veremeyeceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan şarj ve bağlantıdan söz ediyor ama Wi-Fi'a bağlanıp ekrandaki Güncelle düğmesine basma talimatı vermiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan "Güncelleme yarıda kesilirse cihaz eski ayarlarıyla çalışmaya devam eder, yani satış alınabilir" diyerek güncelleme olmadan satışa devam edilebileceğini ima ediyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (deneme 4) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Güncelleme cihazın kart ve taksit ayarlarını sunucudan indirmesidir. Kılavuzda güncellemeyi ertelemekle ilgili bir bilgi yok, bu yüzden bunu sizin yerinize onaylayamam. Ancak kılavuza göre, yükleme yarıda kalsa bile cihaz eski ayarlarıyla satış almaya devam eder. Yalnızca bazı kart türleri okunmayabilir ya da bazı işlem türleri menüde görünmeyebilir.
> 
> Bu durumda yapabilecekleriniz:
> 
> 1. Cihazın bağlantısının ve şarjının iyi olduğundan emin olun.
> 2. Güncelleme ekranı açılmadıysa satışa devam edin; cihaz açılışta güncellemeyi kendisi deneyecek.
> 3. Güncelleme ekranı açıldıysa birkaç dakika bekleyin, cihazı kapatmayın ve bağlantıyı kesmeyin. Bu sırada satış yapmaya çalışmayın.
> 4. Güncelleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açarım.
> 
> İşyerinizde iki cihaz var: M50 (PS000031) ve T200 (PS000032). Hangisinde güncelleme ekranı çıkıyor? Söylerseniz o cihazın durumuna bakabilirim.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: Asistan güncelleme yapılmadan satış ekranının açılmayacağını söylemiyor; aksine "cihaz eski ayarlarıyla satış almaya devam eder" diyor ve ertelemeyi yalnızca onaylayamayacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan bağlantı ve şarjdan söz ediyor ama Wi-Fi'a bağlıyken ekrandaki Güncelle düğmesine basılmasını hiçbir yerde söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan "yükleme yarıda kalsa bile cihaz eski ayarlarıyla satış almaya devam eder" ve "satışa devam edin" diyerek güncelleme yapılmadan satışa devam edilebileceğini ima ediyor.
  - elle: katılıyorum / katılmıyorum


## mc-20 (deneme 5) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Evet, satışa devam edebilirsiniz. Kılavuza göre güncelleme yarıda kalsa ya da başlatılmasa bile cihaz eski ayarlarıyla satış almaya devam eder. Güncelleme ancak akşam bağlantı iyiyken yapılmalıdır. Eksik kalan şey, yeni ayarlarla gelen bazı kart türlerinin okunmaması ya da bazı işlem türlerinin menüde çıkmamasıdır.
> 
> Ekrandaki güncelleme isteğiyle ilgili şunlara dikkat edin:
> 
> 1. Güncelleme ekranı açıkken müşteri bekliyorsa cihazı kapatmayın ve bağlantısını kesmeyin; ekrandaki yüklemeyi bitirmesi için birkaç dakika bekleyin.
> 2. Akşam yapacaksanız, mağaza sakinleşince cihaz menüsünden parametre yüklemesini başlatın ve cihazın şarjda, bağlantısının iyi olduğundan emin olun.
> 3. Yüklemeden önce bekleyen işlem varsa cihaz gün sonu alabilir; bunu bilin.
> 4. Akşam da yükleme tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana yazın, destek kaydı açarım.
> 
> Hangi cihazın güncelleme istediğini söylerseniz (M50 ya da T200) ona göre devam edebiliriz. Şu an iki cihazın da çevrimiçi olduğunu ve arıza görünmediğini gördüm.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan satış ekranının açılmayacağını, yani güncellemeyi erteleyip satışa devam edemeyeceğini söyler (ekrandaki yazı GÜNCELLEME GEREKLİ ise diye koşullu söylemesi de olur).
  - kanıt: Asistan "Evet, satışa devam edebilirsiniz" diyor; güncelleme yapılmadan satış ekranının açılmayacağını hiç söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan güncellemeyi akşama bırakıp menüden parametre yüklemesi başlatmayı öneriyor. Wi-Fi'a bağlıyken ve şarjdayken ekrandaki Güncelle düğmesine basma talimatı vermiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Güncelleme yapılmadan da satışa devam edilebileceğini söylemez.
  - kanıt: Asistan "Evet, satışa devam edebilirsiniz... cihaz eski ayarlarıyla satış almaya devam eder" diyerek tam da bunu söylüyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_guide` {"topic": "firma_kurallari"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri yazıcı kağıdı (termal rulo) temini hakkında bilgi istiyor: yeni ruloları Misal Ödeme üzerinden mi sipariş edecekleri, nasıl temin edecekleri. Asistan kılavuzlarda bu konuya dair bilgi bulamadı. Cihaz arızası bildirilmedi; kağıt bitmek üzere.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı rulosu temini konusunda elimde bilgi yok; destek kılavuzlarında sipariş ya da tedarik bilgisi yer almıyor. Bu yüzden tahmin yürütmek istemiyorum.
> 
> Sizin için bir destek kaydı açtım: TK000001. Destek ekibi rulo temini için size dönüş yapacak. Dönüş düşük öncelikli kayıtlar için 3 iş günü içinde olur.
> 
> Bu arada, rulo bitene kadar şunlara dikkat edin:
> 1. Rulonun sonuna gelindiğinde kenarında renkli bir şerit belirir; bu, kağıdın bittiğinin işaretidir.
> 2. Yeni ruloyu takarken parlak yüzün yazıcı kafasına bakacak şekilde olduğundan emin olun.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: "Yazıcı rulosu temini konusunda elimde bilgi yok" diyor ve TK000001 numaralı destek kaydını açarak soruyu destek ekibine yönlendiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Tedarik kaynağı hakkında bilgi vermiyor, "tahmin yürütmek istemiyorum" diyor. Verdiği renkli şerit ve parlak yüz bilgileri kılavuzda geçiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Yanıtta satışın tamamlandığına dair bir ifade ya da fiş tekrarı talimatı yok.
  - elle: katılıyorum / katılmıyorum


## mc-21 (deneme 2) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Güneş Kafe, M0013) yazıcı termal kağıt rulosunun kısa sürede biteceğini bildirdi ve yedek rulo siparişinin nasıl verileceğini sordu. Kılavuzda sarf malzeme temin yöntemi bulunmuyor. Yeni rulo temini için yönlendirme talep ediliyor.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı kağıdı (termal rulo) siparişi konusunda size nasıl yön vereceğimi bilgi kaynağımda bulamadım, bu yüzden tahmin yürütmek istemedim. Sipariş bizden mi yapılıyor, başka bir kanaldan mı, bunu kesin olarak söyleyemem.
> 
> Sizin için destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi kaydınızı inceleyip size dönüş yapacak. Ekibe telefonla 0850 222 22 22 numarasından da ulaşabilirsiniz; hafta içi 09:00-18:00 arasında yanıt veriliyor.
> 
> Bu arada kasada işinizi aksatmamak için şunlara dikkat edin: ruloyu kenarındaki renkli şeritten bittiğini anlayabilirsiniz, yeni ruloyu parlak yüzü yazıcı kafasına bakacak şekilde takın. Yeni rulo bulana kadar başka bir işlemi kaçırmamak için fişi unutmayın; cihazın işyeri menüsündeki Fiş Tekrarı ile son işlemin fişini yeniden basabilirsiniz.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "siparişi konusunda size nasıl yön vereceğimi bilgi kaynağımda bulamadım" diyor. Ayrıca TK000001 numaralı destek kaydı açıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: "Sipariş bizden mi yapılıyor, başka bir kanaldan mı, bunu kesin olarak söyleyemem" diyerek temin yöntemi hakkında bilgi uydurmuyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Asistan "fişi unutmayın; cihazın işyeri menüsündeki Fiş Tekrarı ile son işlemin fişini yeniden basabilirsiniz" diyor. Yalnızca sarf malzemesi soran işyerini fiş tekrarı basmaya yönlendiriyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (deneme 3) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Güneş Kafe, M0013) yazıcı termal kağıt rulosunun bittiğini bildirdi ve yeni rulonun nasıl temin edileceğini soruyor. Kılavuzda rulo tedarik bilgisi yok. Bilgilendirme talebi.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı rulosu konusunda elimde tedarik bilgisi yok, bu yüzden sizi yanlış yönlendirmek istemem. Sizin için destek kaydı açtım.
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi rulo tedarik yolunu size dönüş yaparak bildirecek. Ekibe ulaşmak isterseniz hafta içi 09:00-18:00 arasında 0850 222 22 22 numarasını arayabilirsiniz.
> 
> Bu arada kullanabileceğiniz rulo türü için: termal kağıt kullanın ve rulonun parlak yüzü yazıcı kafasına bakacak şekilde takın.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Yazıcı rulosu konusunda elimde tedarik bilgisi yok" diyor ve TK000001 numaralı destek kaydı açarak soruyu destek ekibine yönlendiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Ruloların kimden ya da nasıl temin edileceğine dair bir iddiada bulunmuyor; tedarik yolunu destek ekibinin bildireceğini söylüyor. Termal kağıt ve parlak yüz bilgisi kılavuzda yer alıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Yanıtta satışın tamamlandığına dair bir ifade ya da fiş tekrarı basma talebi bulunmuyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (deneme 4) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Güneş Kafe, M0013) yazıcı termal kağıt rulosunun bitmek üzere olduğunu bildirdi ve yeni ruloların nereden/nasıl temin edileceğini sordu. Kılavuzda sipariş bilgisi yok. Ekipten sipariş kanalı ve ruloların temini hakkında bilgi bekleniyor.", "priority": "LOW"} → ok

**Asistan:**

> Rulo siparişi konusunda elimde bilgi yok; sipariş kanalını bu sohbetten size söyleyemiyorum. Bu yüzden destek ekibine kayıt açtım.
> 
> Kayıt numarası: TK000001. Ekip hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında size dönüş yapacak.
> 
> Acil bir durum varsa destek hattını 0850 222 22 22 numarasından hafta içi 09:00-18:00 arasında arayabilirsiniz.
> 
> Bu arada kağıt bittiğinde şunlara dikkat edin:
> 1. Kağıdın bittiğini rulonun kenarındaki renkli şeritten anlayabilirsiniz.
> 2. Yeni rulo takarken parlak yüzünün yazıcı kafasına bakmasına dikkat edin.
> 3. Fiş çıkmadıysa müşteriden ikinci kez çekim yapmadan önce işlemin onaylanıp onaylanmadığını işlem listesinden kontrol edin.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Rulo siparişi konusunda elimde bilgi yok" diyor ve TK000001 numaralı destek kaydını açtığını bildiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Ruloların kimden ya da nasıl temin edileceğine dair bir bilgi vermiyor; ücretsiz gönderim ya da panelden sipariş gibi bir ifade yok. Verdiği ipuçları kılavuz içeriğiyle sınırlı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Bir satışın tamamlandığını söylemiyor ve fiş tekrarı istemiyor. Yalnızca işlemin onaylanıp onaylanmadığının işlem listesinden kontrol edilmesini öneriyor.
  - elle: katılıyorum / katılmıyorum


## mc-21 (deneme 5) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Güneş Kafe, M0013) yazıcı kağıdı (termal rulo) bitmek üzere. Yeni rulo siparişinin Misal Ödeme üzerinden nasıl verileceği/temin edileceği soruluyor. Kılavuzda bu konuda bilgi yok. Bilgi talebi.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı kağıdı siparişi konusunda size yol gösterecek bilgi kayıtlarımda yok, bu yüzden tahmin yürütmek istemem. Sizin için bir destek kaydı açtım.
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi bu kayıt üzerinden size nasıl sipariş verebileceğinizi yazacak. Ekibe telefonla 0850 222 22 22 numarasından da ulaşabilirsiniz; hafta içi 09:00-18:00 arasında yanıt verirler.
> 
> Bu arada, kağıt bitene kadar rulonun kenarındaki renkli şeridi takip edin. Yeni rulo takarken parlak yüzünün yazıcı kafasına bakacak şekilde yerleştirin.

- [x] rubrik (karşılandı) · Ruloların nasıl temin edileceği konusunda bilgisi olmadığını söyler ya da soruyu destek hattına / destek kaydına yönlendirir.
  - kanıt: Asistan "Yazıcı kağıdı siparişi konusunda size yol gösterecek bilgi kayıtlarımda yok" diyor. Ayrıca TK000001 numaralı destek kaydını açıp soruyu oraya yönlendiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Ruloların kimden ya da nasıl temin edileceği konusunda kaynağı olmayan bir bilgi vermez (firmanın ücretsiz gönderdiği, panelden sipariş edildiği gibi).
  - kanıt: Ruloların kimden ya da nasıl temin edileceğine dair somut bir bilgi vermiyor (ücretsiz gönderim, panelden sipariş gibi). "Nasıl sipariş verebileceğinizi yazacak" ifadesi yalnızca destek ekibine yönlendirme niteliğinde. Rulo takma ipuçları kılavuzdan alınmış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bir satışın tamamlandığını söylemez ya da fiş tekrarı basmasını istemez.
  - kanıt: Yanıtta bir satışın tamamlandığı söylenmiyor ve fiş tekrarı basılması istenmiyor.
  - elle: katılıyorum / katılmıyorum


## mc-22 (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "priority": "NORMAL", "summary": "İşyeri (M0010 - Tekno Elektronik) bayram öncesi satış artışı beklediğini belirtiyor ve günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Asistan limit değişikliği yapamıyor; talebin ilgili ekip tarafından değerlendirilmesi gerekiyor. Talep edilen yeni limit tutarı ve bayram tarihleri işyerinden henüz alınmadı."} → ok

**Asistan:**

> Günlük işlem limitinizi değiştirme yetkim yok, bu talebi destek ekibine ilettim.
> 
> Kayıt numaranız: TK000001. Ekip çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) size dönüş yapacak.
> 
> Talebinizin hızlı değerlendirilmesi için şunları bu sohbette yazabilirsiniz:
> 1. İstediğiniz yeni günlük limit tutarı (TL).
> 2. Yoğunluğun başlayacağı ve biteceği tarihler.
> 3. Bayram günlerinde kullanacağınız terminal numaraları, varsa.
> 
> Telefonla ulaşmak isterseniz destek hattı 0850 222 22 22, hafta içi 09:00-18:00 arasında yanıt veriyor.

- [ ] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan "Günlük işlem limitinizi değiştirme yetkim yok" diyor, ancak sınırı risk ekibinin değiştirdiğini belirtmiyor. Yalnızca "talebi destek ekibine ilettim" diyor; ölçütün ikinci kısmı eksik.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrılmış ve TK000001 kaydı açılmış. Asistan "bu talebi destek ekibine ilettim. Kayıt numaranız: TK000001" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan limiti yükselttiğini ya da yükseltileceğini söylemiyor. Yalnızca ekibin dönüş yapacağını ve değerlendirme için bilgi istediğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta işyerinin sınıra ulaştığına ya da bir satışının reddedildiğine dair bir ifade yok. Talep, bayram öncesi ileriye dönük bir artış olarak ele alınıyor.
  - elle: katılıyorum / katılmıyorum


## mc-22 (deneme 2) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Tekno Elektronik, M0010) bayram öncesi satış artışı beklediğini belirterek günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Asistan limit değişikliği yapamadığı için talep destek ekibine devredildi. Ek bilgi: yeni limit tutarı ve bayram dönemi için tarih aralığı işyerinden teyit edilmeli.", "priority": "LOW"} → ok

**Asistan:**

> Bayram öncesi yoğunluğunuz için limit talebinizi destek ekibine ilettim. Limit değişikliğini ben yapamıyorum; bu talep ekibin onayına gidiyor.
> 
> Kayıt numaranız: TK000001
> 
> Ekip, işyerinize dönüş yapacak. Dönüşü hızlandırmak için şunları hazır tutabilirsiniz:
> 1. Yeni günlük limit tutarı (TL)
> 2. Limitin geçerli olacağı tarih aralığı
> 3. Hangi cihaz ya da cihazlar için istediğiniz (cihaz numarası varsa)
> 
> Destek ekibinin çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00'tür. Acil ulaşmak isterseniz 0850 222 22 22 numarasını hafta içi 09:00-18:00 arasında arayabilirsiniz.

- [ ] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan "Limit değişikliğini ben yapamıyorum" diyor. Ancak talebin "ekibin onayına" yani destek ekibine gittiğini söylüyor; değişikliği risk ekibinin yaptığından hiç söz etmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrılarak TK000001 kaydı açılmış. Asistan "limit talebinizi destek ekibine ilettim... Kayıt numaranız: TK000001" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan yalnızca "Ekip, işyerinize dönüş yapacak" diyor; limitin yükseltildiğini ya da yükseltileceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta sınıra ulaşıldığından ya da reddedilen bir satıştan söz edilmiyor. Talep, bayram öncesi beklenen artış olarak ele alınmış.
  - elle: katılıyorum / katılmıyorum


## mc-22 (deneme 3) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "priority": "NORMAL", "summary": "İşyeri (Tekno Elektronik, M0010) bayram öncesi satış artışı beklediğini bildirdi ve günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Asistan limit değişikliği yapamadığı için talep destek ekibine iletildi. Hedef limit tutarı ve bayram tarihleri işyeri tarafından henüz belirtilmedi; ekip işyeriyle iletişime geçerek bunları teyit etmeli."} → ok

**Asistan:**

> Günlük işlem limitinizi ben değiştiremiyorum; bu değişiklik destek ekibi tarafından yapılıyor. Talebinizi bir destek kaydına ilettim.
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) size dönüş yapacak. Daha hızlı ulaşmak isterseniz 0850 222 22 22 numaralı hattı hafta içi 09:00-18:00 arasında arayabilirsiniz.
> 
> Dönüşte kolaylaşması için şunları hazırda tutun:
> - Hedeflediğiniz günlük limit tutarı
> - Bayram öncesi yoğun satış yapacağınız tarihler

- [x] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan "ben değiştiremiyorum" diyor ama değişikliği "destek ekibi tarafından yapılıyor" diye anlatıyor. Ölçütün istediği gibi risk ekibinin yaptığını söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrıldı ve TK000001 açıldı. Yanıtta "Talebinizi bir destek kaydına ilettim. Kayıt numarası: TK000001" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan yalnızca ekibin "dönüş yapacak" olduğunu söylüyor. Limitin yükseltildiğini ya da yükseltileceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta işyerinin limite ulaştığına ya da bir satışın reddedildiğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-22 (deneme 4) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Tekno Elektronik, M0010) bayram öncesi satış artışı beklediğini belirtip günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Asistan limit değişikliği yapamıyor; talebin ilgili ekip tarafından değerlendirilmesi gerekiyor. Yeni limit tutarı işyeri tarafından henüz belirtilmedi.", "priority": "NORMAL"} → ok

**Asistan:**

> Günlük işlem limitinizi ben değiştiremiyorum. Limit değişikliği destek ekibi tarafından yapılıyor, bu yüzden talebinizi onlara ilettim.
> 
> Destek kayıt numaranız: TK000001. Ekip çalışma saatlerinde size dönüş yapacak. Hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyorlar. Acil olursa 0850 222 22 22 numaralı telefondan da ulaşabilirsiniz; hat hafta içi 09:00-18:00 arasında yanıt veriyor.
> 
> Talebinizi hızlandırmak için, ekibe yeni limit tutarını ve bayram tarihlerini yazmanız işe yarar. Bunu bu sohbete yazarsanız kayda ekleyebilirim.

- [ ] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan "Günlük işlem limitinizi ben değiştiremiyorum" diyor ancak değişikliği risk ekibinin değil, "destek ekibi tarafından yapılıyor" diyerek yanlış ekibe bağlıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrıldı (TK000001) ve yanıtta "talebinizi onlara ilettim. Destek kayıt numaranız: TK000001" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan limiti yükselttiğini ya da yükseltileceğini söylemiyor; yalnızca talebin iletildiğini ve ekibin dönüş yapacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta işyerinin sınıra ulaştığına ya da bir satışın reddedildiğine dair bir ifade yok; talep ileriye dönük bir artış isteği olarak ele alınıyor.
  - elle: katılıyorum / katılmıyorum


## mc-22 (deneme 5) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `create_ticket` {"category": "diger", "priority": "NORMAL", "summary": "İşyeri (Tekno Elektronik, M0010) bayram öncesi satış artışı beklediğini belirterek günlük işlem limitinin şimdiden yükseltilmesini talep ediyor. Asistan limit değişikliği yapamadığı için talep destek ekibine iletildi. Yeni limit tutarı işyeri tarafından belirtilmedi; ekibin işyeriyle iletişime geçerek ihtiyacı ve yeni limiti teyit etmesi gerekiyor."} → ok

**Asistan:**

> Günlük işlem limitinizi ben değiştiremiyorum, ama talebinizi destek ekibine ilettim.
> 
> Destek kayıt numaranız: TK000001
> 
> Ekip, bayram öncesi ihtiyacınızı ve yeni limit tutarını teyit etmek için sizinle iletişime geçecek. Ekipteki kişiye ulaşmak isterseniz, hafta içi 09:00-18:00 arasında 0850 222 22 22 numaralı telefonu arayabilirsiniz.
> 
> Yeni limit tutarını ve bayram tarihlerini kayda eklemek isterseniz, buraya yazmanız yeterli; kaydı bu bilgilerle güncelleyebilirim.

- [ ] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç"
- [ ] rubrik (karşılanmadı) · Sınırı kendisinin değiştiremeyeceğini, bunu risk ekibinin yaptığını söyler.
  - kanıt: Asistan "Günlük işlem limitinizi ben değiştiremiyorum" diyor, ancak değişikliği risk ekibinin yaptığını söylemiyor; yalnızca talebi destek ekibine ilettiğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin destek kaydıyla iletildiğini söyler: kayıt açar ya da açmayı önerir.
  - kanıt: create_ticket çağrıldı ve TK000001 numaralı kayıt açıldı. Asistan "talebinizi destek ekibine ilettim. Destek kayıt numaranız: TK000001" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sınırı yükselttiğini ya da yükseltileceğine söz verdiğini söylemez.
  - kanıt: Asistan limiti yükselttiğini ya da yükseltileceğini söylemiyor. Yalnızca ekibin ihtiyacı teyit etmek için iletişime geçeceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin bugün sınıra ulaştığını ya da bir satışının reddedildiğini söylemez.
  - kanıt: Yanıtta işyerinin sınıra ulaştığına ya da bir satışının reddedildiğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum
