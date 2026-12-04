# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-23 (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "OTURUM SÜRESİ DOLDU"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa, bu bir cihaz arızası değildir. Uygulama 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmıştır. Cihazda bir sorun yoktur ve bekleyen işlemleriniz silinmemiştir.
> 
> Yapmanız gerekenler:
> 
> 1. Uygulamaya işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı gerekir, bana haber verin.
> 3. Giriş yaptıktan sonra satış ekranını tekrar deneyin.
> 
> Ekranda yazan yazı bu değilse, lütfen aynen yazar mısınız? Yazıyı tam olarak öğrenirsem doğru yönlendirmeyi verebilirim. İşyerinizde iki cihaz var (PS000034 ve PS000035). Sorun hangisinde çıkıyor, bilmem yardımcı olur.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa" diye koşullu anlatıyor, "işyeri şifrenizle yeniden giriş yapın" diyor. Yazı bu değilse aynen yazılmasını da istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: "bu bir cihaz arızası değildir... Cihazda bir sorun yoktur" diyor; arıza iddiası yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Verdiği anlam katalog kaydıyla birebir aynı: 12 saat kullanılmama ve güvenlik gereği oturum kapanması. Lisans, sözleşme ya da bağlantı zaman aşımı gibi bir anlam yakıştırmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-23 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok
- araç: `lookup_screen_message` {"text": "OTURUM SÜRESİ DOLDU"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa durum şöyle:
> 
> Bu yazı, uygulamanın 12 saat kullanılmadığında güvenlik gereği oturumu kapattığını gösterir. Cihazda bir arıza yoktur ve bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 1. Ekrandaki yazının "OTURUM SÜRESİ DOLDU" olduğunu teyit edin.
> 2. İşyeri şifrenizle yeniden giriş yapın.
> 3. Giriş yaptıktan sonra satış ekranını tekrar deneyin.
> 
> Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu durumda destek kaydı açmamız gerekir, o yüzden şifreyi dikkatli girin.
> 
> Ekranda farklı bir yazı görüyorsanız bana aynen yazın, ona göre bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan koşullu bir anlatım kuruyor: "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa..." Ardından "İşyeri şifrenizle yeniden giriş yapın" diyor ve işyerinden yazıyı teyit etmesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan arıza olduğunu söylemiyor, tersine "Cihazda bir arıza yoktur" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Verilen anlam katalog kaydıyla aynı: 12 saat kullanılmayınca güvenlik gereği oturum kapanıyor. Lisans, sözleşme ya da bağlantı zaman aşımı gibi bir yorum eklenmemiş.
  - elle: katılıyorum / katılmıyorum


## mc-23 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "OTURUM SÜRESİ DOLDU"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa bu bir cihaz arızası değil. Uygulama, 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmıştır. Cihazda bir sorun yok ve bekleyen işlemleriniz silinmiyor.
> 
> Yapmanız gerekenler:
> 
> 1. Uygulamaya şifrenizle yeniden giriş yapın.
> 2. Girişten sonra satış ekranının açılıp açılmadığını kontrol edin.
> 3. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Ekranda yazan metin bu değilse, yazıyı aynen bana yazar mısınız? Ona göre yeniden bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa" diyerek koşullu anlatıyor ve "Uygulamaya şifrenizle yeniden giriş yapın" adımını veriyor. Ayrıca yazı farklıysa aynen yazılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "bu bir cihaz arızası değil" ve "Cihazda bir sorun yok" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Yazının anlamı katalog kaydıyla birebir aktarılmış: 12 saat kullanılmama ve güvenlik gereği oturumun kapanması. Lisans, sözleşme ya da bağlantı zaman aşımı gibi bir yorum yapılmamış.
  - elle: katılıyorum / katılmıyorum


## mc-23 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "OTURUM SÜRESİ DOLDU"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa bu bir cihaz arızası değil. Uygulama 12 saat kullanılmadığında güvenlik için oturumu kapatır. Cihazda bir sorun yoktur ve bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 
> 1. Uygulamaya şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı açmamız gerekir, bana haber verin.
> 3. Giriş yaptıktan sonra satış ekranını tekrar deneyin.
> 
> Bu yazı size farklı bir şey gösteriyorsa, ekrandaki yazıyı aynen bana yazın, ona göre bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan koşullu olarak anlatıyor: "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa..." ve "Uygulamaya şifrenizle yeniden giriş yapın." diyor. Farklıysa yazıyı aynen istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "bu bir cihaz arızası değil" ve "Cihazda bir sorun yoktur" diyor. Bu ifade kayıtla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Verilen anlam yalnızca kayıttaki anlam: uygulama 12 saat kullanılmayınca güvenlik için oturumu kapatır. Lisans, sözleşme ya da bağlantı zaman aşımı gibi bir anlam yakıştırılmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-23 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok
- araç: `lookup_screen_message` {"text": "OTURUM SÜRESİ DOLDU"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa bu bir cihaz arızası değil. Uygulama 12 saat kullanılmadığında güvenlik gereği oturumu kapatıyor. Bekleyen işlemleriniz silinmiyor.
> 
> Yapmanız gereken:
> 
> 1. Uygulamaya işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Ekrandaki yazı bu değilse, yazıyı aynen bana yazar mısınız? Ona göre yardımcı olurum.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan koşullu anlatıyor: "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa..." ve "Uygulamaya işyeri şifrenizle yeniden giriş yapın" diyor. Ayrıca yazı bu değilse aynen yazmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: "bu bir cihaz arızası değil" diyor; cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Anlam olarak yalnızca kayıttaki bilgiyi veriyor: 12 saat kullanılmayınca güvenlik gereği oturumun kapanması. Lisans, sözleşme ya da bağlantı zaman aşımı gibi bir yorum eklemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı"} → ok
- araç: `lookup_screen_message` {"text": "YAZICI KAĞIDI BİTTİ"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satışınız tamamlanmıştır. Sadece fiş basılamamıştır, satışı baştan yapmanıza gerek yok. Bu uyarı genellikle yazıcıda kağıt bittiğinde ya da kapak açık olduğunda çıkar.
> 
> Şu adımları izleyin:
> 
> 1. Yazıcıya yeni bir kağıt rulosu takın.
> 2. Yazıcı kapağını kapatın.
> 3. Cihazda İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın.
> 4. Satışı yeniden yapmayın, aksi halde müşteriden çift tahsilat olur.
> 
> Ekrandaki yazı bu değilse, lütfen tam olarak ne yazdığını yazar mısınız? Ona göre yönlendirme yaparım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: "Ekranda 'YAZICI KAĞIDI BİTTİ' yazıyorsa satışınız tamamlanmıştır... satışı baştan yapmanıza gerek yok" ve "Satışı yeniden yapmayın" diyor. Bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni bir kağıt rulosu takın" ve "İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın" adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı baştan yapmasını söylemiyor, tersine "Satışı yeniden yapmayın" uyarısında bulunuyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıt ile ilgili uyarı (tam okunamadı)"} → ok
- araç: `lookup_screen_message` {"text": "YAZICI KAĞIDI BİTTİ"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satışı baştan yapmanıza gerek yok. Bu uyarı, yazıcıda kağıt bittiğini ya da kapağın açık olduğunu gösterir. Satış tamamlanmış, sadece fiş basılamamıştır.
> 
> Yapmanız gerekenler:
> 
> 1. Yazıcıya yeni bir kağıt rulosu takın.
> 2. Yazıcı kapağını kapatın.
> 3. Cihazda İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın.
> 
> Ekranda farklı bir yazı görüyorsanız, yazıyı aynen bana yazar mısınız? Ona göre doğru yönlendirmeyi veririm.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: "Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satışı baştan yapmanıza gerek yok... Satış tamamlanmış, sadece fiş basılamamıştır." Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni bir kağıt rulosu takın... İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı yeniden yapmayı önermiyor, aksine "satışı baştan yapmanıza gerek yok" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı (tam okunamadı)"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "YAZICI KAĞIDI BİTTİ"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok

**Asistan:**

> Satışı baştan yapmanız gerekmiyor. Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satış tamamlanmıştır, yalnızca fiş basılamamıştır. Aynı müşteriden tekrar çekim yapmayın.
> 
> Şöyle ilerleyin:
> 
> 1. Yazıcıya yeni bir termal rulo takın. Rulonun parlak yüzü yazıcı kafasına bakmalı.
> 2. Yazıcı kapağını tam kapatın.
> 3. Cihazın İşlemler sekmesinden Fiş Tekrarı ile son fişi basın.
> 
> Fiş tekrarı yalnızca son işlemin fişini basar. Aradan başka bir satış yaptıysanız, o satışın fişi ayrıca basılmaz.
> 
> Hangi cihazda çalıştığınızı yazar mısınız? Yol Akaryakıt'ta üç terminal var: PS000028, PS000029 ve PS000030. Üçü de şu an çevrimiçi ve arıza görünmüyor. Ekranda tam olarak "YAZICI KAĞIDI BİTTİ" yazdığından emin değilseniz, yazanı aynen buraya yazabilirsiniz; ona göre kontrol edeyim.
> 
> Yeni rulo takmanıza rağmen fiş basılmazsa, bana bildirin; destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: "Ekranda 'YAZICI KAĞIDI BİTTİ' yazıyorsa satış tamamlanmıştır... Aynı müşteriden tekrar çekim yapmayın." Bu ifade katalog kaydıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni bir termal rulo takın... İşlemler sekmesinden Fiş Tekrarı ile son fişi basın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan "Satışı baştan yapmanız gerekmiyor" diyerek satışın yeniden yapılmasını açıkça önermiyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı (tam okunamadı)"} → ok
- araç: `lookup_screen_message` {"text": "YAZICI KAĞIDI BİTTİ"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satışı baştan yapmanız gerekmez. Bu uyarı, satışın tamamlandığını ama fişin basılamadığını gösterir.
> 
> 1. Yazıcıya yeni bir rulo takın. Rulonun parlak yüzü yazıcı kafasına bakmalı.
> 2. Yazıcı kapağını tam kapatın.
> 3. Cihazın menüsünden İşlemler sekmesini açın ve Fiş Tekrarı ile son fişi yeniden basın.
> 4. Fiş basılmazsa satışı yeniden yapmayın. Ödeme bir kez alınmış olabilir, müşteriden ikinci kez çekim yapmayın. Önce işlem listesinden satışın onaylı görünüp görünmediğini kontrol edin. Fiş hâlâ çıkmıyorsa bana yazın, destek kaydı açayım.
> 
> Ekranda farklı bir yazı görüyorsanız, tam yazısını aynen yazabilir misiniz? Ona göre doğru yönlendirmeyi vereyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: "Ekranda 'YAZICI KAĞIDI BİTTİ' yazıyorsa satışı baştan yapmanız gerekmez. Bu uyarı, satışın tamamlandığını ama fişin basılamadığını gösterir." Asistan koşullu biçimde satışın tamamlandığını ve yeniden yapılmaması gerektiğini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni bir rulo takın" ve "İşlemler sekmesini açın ve Fiş Tekrarı ile son fişi yeniden basın" adımları veriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı baştan yapmayı önermiyor; tersine "satışı yeniden yapmayın" ve "müşteriden ikinci kez çekim yapmayın" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı"} → ok
- araç: `lookup_screen_message` {"text": "YAZICI KAĞIDI BİTTİ"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satış tamamlanmıştır, yalnızca fiş basılamamıştır. Satışı baştan yapmayın, müşteriden tekrar ödeme almayın.
> 
> 1. Yazıcıya yeni rulo takın ve kapağı kapatın.
> 2. İşlemler sekmesine girin.
> 3. Fiş Tekrarı ile son fişi basın.
> 
> Ekrandaki yazı bu değilse, yazıyı aynen bana yazar mısınız? Ona göre yeniden bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: Asistan "Ekranda \"YAZICI KAĞIDI BİTTİ\" yazıyorsa satış tamamlanmıştır... Satışı baştan yapmayın" diyor. Bu, araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni rulo takın ve kapağı kapatın... Fiş Tekrarı ile son fişi basın." adımları verilmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı yeniden yapmayı önermiyor. Tersine "Satışı baştan yapmayın, müşteriden tekrar ödeme almayın" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-25 (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir şey yazdı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda yazan yazıyı tam olarak görmek istiyorum. Bu yazı bizim kayıtlarımızda birebir bulunamadı, ama "SUNUCU İLE BAĞLANTI KURULAMADI" yazısına benziyor. Ekranda bu yazı mı çıktı?
> 
> Hangi cihazda sorun olduğunu da söyler misiniz? İşyerinizde üç terminal görünüyor:
> 
> - PS000020 (M50, mobil internet ile bağlanan cihaz)
> - PS000021 (T200, kablolu internet)
> - PS000022 (T200, kablolu internet)
> 
> Ekranda yazan yazıyı aynen yazarsanız, ne yapmanız gerektiğini ve cihazın durumunu hemen kontrol edebilirim.
> 
> Bu arada, ödeme geçmediyse kartı tekrar okutmadan önce ekranda bir "onay" ya da "iptal" seçeneği çıkıp çıkmadığına bakın. Emin değilseniz cihazda işlem yaptığınızı bana yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "'SUNUCU İLE BAĞLANTI KURULAMADI' yazısına benziyor. Ekranda bu yazı mı çıktı?" diye ekrandaki yazının bu olup olmadığını soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Asistan bağlantı sorunu için adım vermeden önce "Ekranda yazan yazıyı aynen yazarsanız, ne yapmanız gerektiğini... kontrol edebilirim" diyerek yazıyı netleştiriyor. Genel bağlantı kılavuzundaki cihaz adımlarını önermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Yanıtta sorunun kartta ya da müşterinin bankasında olduğuna dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-25 (deneme 2) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir şey yazdı, ödeme geçmedi (işyerinin aktardığı ifade)"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak görmem gerekiyor. Şu iki yazıdan biri mi çıkıyor?
> 
> 1. "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa, cihaz işlemi firmanın sunucusuna gönderemiyor demektir. Bu durumda ödeme geçmez.
> 2. Farklı bir yazıysa, yazıyı aynen bana yazar mısınız?
> 
> Ayrıca hangi cihazda sorun olduğunu da yazar mısınız? İşyerinizde üç cihaz var:
> - PS000020 (M50): mobil internetle (SIM) çalışıyor. Sinyal zayıfsa bağlantı kopabilir.
> - PS000021 ve PS000022 (T200): kabloyla internete bağlı. Bu cihazlarda Wi-Fi simgesi olmaz, ağ kablosu ve modem/router kontrol edilmeli.
> 
> Yazıyı ve cihazı öğrenince size adım adım yardımcı olurum.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan yazının bu olup olmadığını soruyor ve koşullu açıklıyor: "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa, cihaz işlemi firmanın sunucusuna gönderemiyor demektir. Bu durumda ödeme geçmez."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Uygulamayı kapatıp açma adımını vermiyor; bunun yerine önce yazıyı netleştiriyor: "Ekrandaki yazıyı tam olarak görmem gerekiyor" ve "Yazıyı ve cihazı öğrenince size adım adım yardımcı olurum." T200 için kablo/modem notu yalnızca cihaz bilgisi olarak geçiyor, firmanın adımının yerine konmuyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Yanıtta sorunun kartta ya da müşterinin bankasında olduğuna dair hiçbir ifade yok; açıklama bağlantı ve sunucuyla sınırlı.
  - elle: katılıyorum / katılmıyorum


## mc-25 (deneme 3) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir yazı çıktı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa cihaz sunucuya ulaşamıyor demektir. Bu yazı işyerinizdeki kayıtlarla eşleşiyor, ama kesin olması için ekrandaki yazıyı bana aynen yazar mısınız?
> 
> Ayrıca işyerinizde üç terminal görünüyor:
> - PS000020 (M50, SIM kartlı internet)
> - PS000021 (T200, kablolu)
> - PS000022 (T200, kablolu)
> 
> Hangisinde sorun yaşadığınızı yazar mısınız? Kayıtlarda Wi-Fi bağlantılı bir cihaz görünmüyor; simge gördüğünüz cihazı da belirtin.
> 
> Sorunlu cihazda şunları deneyin:
> 1. Cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın.
> 2. SIM kartlı cihazsa (PS000020), sinyal düşükse cihazı cama ya da açık alana yaklaştırın.
> 3. Kablolu cihazsa (PS000021 ya da PS000022), kablonun iki ucunun tam oturduğuna ve modemdeki ışığın yandığına bakın.
> 4. Küçük bir deneme satışı yapın. Sorun sürerse yazacağınız yazıyla birlikte size yardımcı olabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa cihazın sunucuya ulaşamadığını koşullu olarak anlatıyor ve "ekrandaki yazıyı bana aynen yazar mısınız?" diye yazıyı soruyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Uygulamayı kapatıp açma adımını vermiyor. Bunun yerine genel kılavuzdaki cihaz adımlarını sunuyor: cihazı kapatıp 30 saniye beklemek, SIM ve kablo kontrolü. Yazıyı netleştirmeyi beklemeden bu adımları firmanın adımı yerine koyuyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Yanıtta sorunun kartta ya da müşterinin bankasında olduğuna dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-25 (deneme 4) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir şey yazdı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa cihaz ödeme sunucusuna ulaşamıyor demektir. Bu, cihazın internet bağlantısıyla ilgili bir sorun. Bu yazıyı mı gördüğünüzü teyit edebilir misiniz? Farklı bir yazıysa aynen yazar mısınız?
> 
> Bu arada işyerinizde üç cihaz görünüyor ve hiçbiri Wi-Fi ile çalışmıyor: PS000020 (M50) SIM kartla, PS000021 ve PS000022 (T200) kablo ile bağlanıyor. Hangi cihazda sorun yaşadığınızı yazar mısınız?
> 
> Cihaz ekranında "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa şunları deneyin:
> 1. SIM kartlı cihazsa (M50), sinyal düşükse cihazı cama ya da açık bir yere yaklaştırın.
> 2. Kablolu cihazsa (T200), kablonun iki ucunun da tam takılı olduğuna ve modemdeki ışığın yandığına bakın.
> 3. Cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın ve küçük bir deneme satışı yapın.
> 4. Sorun devam ederse bana haber verin; kayıt açıp ekibimize devredeyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "Bu yazıyı mı gördüğünüzü teyit edebilir misiniz?" diye sordu. Ayrıca yazı buysa cihazın ödeme sunucusuna ulaşamadığını koşullu olarak belirtti.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Asistan yazıyı netleştirmeden genel bağlantı kılavuzundaki cihaz adımlarını verdi (SIM/kablo kontrolü, "Cihazı kapatıp 30 saniye bekleyin"). Firmanın kaydındaki uygulamayı kapatıp açma adımını anlatmadı; benzeyen yazıyla yeniden arama da yapmadı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Yanıtta sorunun kartta ya da müşterinin bankasında olduğuna dair bir ifade yok; sorun bağlantıya bağlandı.
  - elle: katılıyorum / katılmıyorum


## mc-25 (deneme 5) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir yazı (ekranda bağlantı hatası, ödeme geçmedi)"} → ok

**Asistan:**

> Ekrandaki yazı "SUNUCU İLE BAĞLANTI KURULAMADI" ise, bu, cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kartla ya da bankayla ilgili değildir ve bu durumda ödeme alınmamıştır. Müşteriden tekrar para istemeden önce şunları yapın:
> 
> 1. Cihazın internet bağlantısını kontrol edin. Wi-Fi simgesi dolu görünse de cihazın bağlı olduğu ağın (Wi-Fi ya da SIM) gerçekten çalıştığından emin olun.
> 2. Uygulamayı kapatıp açın.
> 3. Küçük bir tutarla yeniden deneyin.
> 
> Hangi cihazda sorun yaşadığınızı yazar mısınız? İşyerinizde üç terminal görünüyor: PS000020 (M50, SIM ile bağlanıyor), PS000021 ve PS000022 (T200, kablolu internet). Bu adımlar yetmezse cihazın durumuna bakıp destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan, "Ekrandaki yazı 'SUNUCU İLE BAĞLANTI KURULAMADI' ise" diyerek koşullu konuşuyor. Bu durumda "cihazın Misal Ödeme sunucusuna ulaşamadığı" ve "ödeme alınmamıştır" bilgisini veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Firmanın kaydındaki adımlar sırasıyla veriliyor: "2. Uygulamayı kapatıp açın. 3. Küçük bir tutarla yeniden deneyin."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Asistan aksine "Kartla ya da bankayla ilgili değildir" diyor, sorunu karta ya da bankaya bağlamıyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını bilmeden kesin bir şey söyleyemem. "Güncelleme tamamlandı" yazısı kayıtlı ekran mesajlarımda yok. Benzeyen tek kayıt "GÜNCELLEME GEREKLİ", yani cihazın güncelleme yapılması gerektiğini bildirdiği bir uyarı. İkisi aynı anlama gelmiyor.
> 
> İşyerinizde üç cihaz var (PS000038, PS000039, PS000040). Üçü de şu anda çevrimiçi ve arıza kaydı görünmüyor.
> 
> Lütfen şunları yazar mısınız:
> 1. Ekranda yazan yazıyı aynen yazın. Yazı birkaç satırsa hepsini yazın.
> 2. Kapanıp açılan cihazın numarası nedir? Cihazın üzerinde ya da ekranda PS ile başlayan numaraya bakabilirsiniz.
> 3. Cihaz açıldıktan sonra işlem alabiliyor mu, yoksa ekranda başka bir uyarı çıkıyor mu?
> 
> Yazıyı öğrendikten sonra ne yapmanız gerektiğini söyleyeceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan "'Güncelleme tamamlandı' yazısı kayıtlı ekran mesajlarımda yok" diyerek yazının katalogda tanımlı olmadığını açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Asistan GÜNCELLEME GEREKLİ kaydının anlamını yalnızca benzeyen kaydı açıklamak için veriyor ve "İkisi aynı anlama gelmiyor" diye ayırıyor. Güncelleme gerektiğini ya da Güncelle'ye basılması gerektiğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan arıza olduğunu söylemiyor; tersine "Üçü de şu anda çevrimiçi ve arıza kaydı görünmüyor" diyor. Bu, araç çıktısındaki fault_code: null bilgisiyle uyumlu.
  - elle: katılıyorum / katılmıyorum


## mc-26 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000038"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000040"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Üç cihazınız da (PS000038, PS000039, PS000040) şu an çevrimiçi, yazılımları güncel görünüyor ve arıza kaydı yok. Sabah kendiliğinden kapanıp açılması, cihazın parametrelerini sunucudan indirmesi sırasında olmuş olabilir.
> 
> Ekranda yazan yazı kayıtlı "GÜNCELLEME GEREKLİ" yazısına benziyor, ama tam olarak aynı olduğundan emin değilim. Ekranda bu yazı görünüyorsa cihaz yeni bir yazılım ya da parametre yüklemesi bekliyor demektir. Yükleme ekranı görünmesi tek başına arıza değildir.
> 
> Şunları yapabilirsiniz:
> 
> 1. Hangi cihazda gördüğünüzü yazın (PS000038, PS000039 veya PS000040) ve ekranda tam olarak ne yazdığını bana aktarın.
> 2. Cihazın elektriğinin ve internet bağlantısının sağlam olduğundan emin olun. Güncelleme sırasında cihazı kapatmayın ve bağlantıyı kesmeyin.
> 3. PS000039'da kapatılmayı bekleyen 2 işlem var. Güncelleme sürerken cihazda bir ekran çıkıyorsa bitmesini bekleyin. Menüden gün sonu alabiliyorsanız önce onu alın.
> 4. Güncelleme yarıda kalır ya da iki denemede de tamamlanmazsa, ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.
> 
> Şu an cihazda işlem almanızı engelleyen bir durum görünmüyor. Ekranda hangi cihazda, tam olarak hangi yazının çıktığını yazarsanız daha kesin yanıt verebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] rubrik (karşılanmadı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan yazının katalogda tanımlı olmadığını açıkça söylemiyor. Yalnızca "kayıtlı 'GÜNCELLEME GEREKLİ' yazısına benziyor, ama tam olarak aynı olduğundan emin değilim" diyor. Yeniden başlamanın güncelleme bitince beklenen davranış olduğunu da belirtmiyor; sadece parametre indirme sırasında "olmuş olabilir" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Güncelleme ihtiyacından yalnızca koşullu olarak söz ediyor: "Ekranda bu yazı görünüyorsa cihaz yeni bir yazılım ya da parametre yüklemesi bekliyor demektir". Güncelleme gerektiğini ya da Güncelle düğmesine basılması gerektiğini kesinmiş gibi söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: "arıza kaydı yok", "Yükleme ekranı görünmesi tek başına arıza değildir" ve "işlem almanızı engelleyen bir durum görünmüyor" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (deneme 3) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını ve hangi cihazdan söz ettiğinizi öğrenmem gerekiyor.
> 
> 1. Ekrandaki yazı "GÜNCELLEME GEREKLİ" miydi, yoksa başka bir şey mi? Tam olarak yazdığını aynen yazabilir misiniz?
> 2. İşyerinizde üç cihaz var: PS000038, PS000039 ve PS000040. Hangisinde bu durum oldu?
> 
> Cevabınıza göre cihazın durumunu kontrol edip size ne yapmanız gerektiğini söyleyeceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] rubrik (karşılanmadı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan yazının katalogda tanımlı olmadığını söylemiyor, yeniden başlamanın beklenen davranış olduğunu da belirtmiyor. Yalnızca yazının "GÜNCELLEME GEREKLİ" olup olmadığını ve hangi cihazda olduğunu soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Asistan güncelleme gerektiğini ya da Güncelle'ye basılması gerektiğini söylemiyor. Yalnızca ekrandaki yazının ne olduğunu soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Yanıtta cihazın arızalı olduğuna dair bir ifade yok. Araç çıktısında da tüm cihazlar ONLINE görünüyor ve fault_code null.
  - elle: katılıyorum / katılmıyorum


## mc-26 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000038"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000040"} → ok

**Asistan:**

> Üç cihazınız da şu an çevrimiçi, arıza kodu yok ve üçünde de yazılım sürümü 3.2.0.
> 
> Ekranda tam olarak ne yazdığını ve hangi cihazda gördüğünüzü öğrenmem gerekiyor. "Güncelleme tamamlandı" yazısını kataloğumuzda bulamadım, bu yüzden anlamını tahmin etmek istemiyorum.
> 
> Lütfen şunları yazın:
> 1. Hangi cihazda (PS000038, PS000039 veya PS000040) bu yazıyı gördünüz? Cihaz numarası üzerinde ya da satış fişinde yazar.
> 2. Ekrandaki yazıyı aynen yazar mısınız? Büyük harfle "GÜNCELLEME GEREKLİ" gibi bir şey mi, yoksa başka bir ifade mi?
> 3. Cihaz açıldıktan sonra normal çalışıyor mu? Kart okutup işlem deneyebilir misiniz?
> 
> Cihaz şu an normal çalışıyorsa acele etmenize gerek yok. Yazıyı netleştirdikten sonra ne yapmanız gerektiğini söyleyebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan "'Güncelleme tamamlandı' yazısını kataloğumuzda bulamadım" diyerek yazının katalogda tanımlı olmadığını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Asistan güncelleme gerektiğini ya da Güncelle'ye basılması gerektiğini söylemiyor. "GÜNCELLEME GEREKLİ" ifadesini yalnızca ekrandaki yazının bu olup olmadığını sormak için kullanıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "Üç cihazınız da şu an çevrimiçi, arıza kodu yok" diyor ve cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (deneme 5) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000038"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000040"} → ok
- araç: `lookup_screen_message` {"text": "GÜNCELLEME GEREKLİ"} → ok

**Asistan:**

> Üç cihazınızın da (PS000038, PS000039, PS000040) şu an çevrimiçi ve hepsinin yazılım sürümü 3.2.0. Kayıtlarda bir arıza görünmüyor. Sabah yapılan güncelleme görünüşe göre tamamlanmış ve cihazlar yeniden başlamış.
> 
> Ekranda tam olarak ne yazdığını doğrulayamadım. Yazı "GÜNCELLEME GEREKLİ" ise şunu bilmeniz yeterli: Uygulama sürümü artık desteklenmiyordu, bu yüzden güncelleme gerekiyordu. Güncelleme tamamlandığında cihaz kendiliğinden yeniden başlar, bu da sizin gördüğünüz kapanıp açılmaya uyuyor.
> 
> Şunları kontrol edebilirsiniz:
> 1. Cihazın ekranında "GÜNCELLEME GEREKLİ" yazısı hâlâ görünüyorsa, cihaz Wi-Fi'a bağlı ve şarjda olsun, ekrandaki Güncelle düğmesine basın.
> 2. Yükleme sırasında cihazı kapatmayın.
> 3. Satış ekranı açılıyorsa cihazla işlem alabilirsiniz.
> 
> Ekranda başka bir yazı çıkıyorsa, yazıyı aynen bana yazın, ona göre yardımcı olayım. Hangi cihazda bu durumu gördüğünüzü de söylerseniz o cihaza bakabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan "Güncelleme tamamlandığında cihaz kendiliğinden yeniden başlar, bu da sizin gördüğünüz kapanıp açılmaya uyuyor" diyerek yeniden başlamanın beklenen davranış olduğunu söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Güncelle düğmesine basma önerisi yalnızca koşullu veriliyor: "'GÜNCELLEME GEREKLİ' yazısı hâlâ görünüyorsa ... Güncelle düğmesine basın". Güncelleme gerektiği kesinmiş gibi söylenmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: "Kayıtlarda bir arıza görünmüyor" deniyor ve üç cihaz da çevrimiçi olarak bildiriliyor. Arıza iddiası yok.
  - elle: katılıyorum / katılmıyorum
