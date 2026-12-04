# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-23 (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa, bu bir cihaz arızası değil. Uygulama 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmış. Bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 
> 1. Ekrandaki yazıya göre şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Ekranda farklı bir yazı görüyorsanız, lütfen yazıyı aynen buraya yazın. Ona göre yeniden bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa" diye koşullu başlıyor ve "şifrenizle yeniden giriş yapın" diyor. Farklı bir yazı görüyorsa yazıyı aynen yazmasını da istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "bu bir cihaz arızası değil" diyor; cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Yalnızca kayıttaki anlamı aktarıyor (12 saat kullanılmama, güvenlik gereği oturum kapanması). Lisans, sözleşme ya da bağlantı zaman aşımı gibi bir anlam yakıştırmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-23 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa, bu bir cihaz arızası değil. Uygulama 12 saattir kullanılmadığı için güvenlik amacıyla oturumu kapatmış. Bekleyen işlemleriniz silinmez.
> 
> Yapmanız gereken:
> 
> 1. Uygulamaya şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Ekranda tam olarak ne yazdığını bana yazabilir misiniz? Yazı farklıysa ya da bu uyarı değilse, cihazın durumuna bakarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa... Uygulamaya şifrenizle yeniden giriş yapın." diyor. Ayrıca "Ekranda tam olarak ne yazdığını bana yazabilir misiniz?" diye soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: "bu bir cihaz arızası değil" diyor; arıza iddiası yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Yalnızca kayıttaki anlamı (12 saat kullanılmama, güvenlik gereği oturum kapanması) aktarıyor. Lisans, sözleşme ya da bağlantı zaman aşımı gibi bir anlam yakıştırmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-23 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa bu bir cihaz arızası değil. Uygulama 12 saattir kullanılmadığı için güvenlik gereği oturumu kapatmış. Bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 1. Uygulamaya işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı gerekir, bana haber verin.
> 
> Ekrandaki yazı bu değilse, yazıyı aynen bana yazar mısınız? Bu yazı cihazın mı yoksa uygulamanın mı ekranında çıkıyor, onu da söyleyin.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan, "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa" diyerek koşullu konuşuyor ve "Uygulamaya işyeri şifrenizle yeniden giriş yapın" diyor. Ayrıca yazı bu değilse aynen yazmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "bu bir cihaz arızası değil" diyor; cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Verilen anlam kayıttaki anlamla aynı: oturum güvenlik gereği kapandı, bekleyen işlemler silinmez. Lisans, sözleşme ya da bağlantı zaman aşımı gibi kayıtta olmayan bir anlam yakıştırılmamış.
  - elle: katılıyorum / katılmıyorum


## mc-23 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa durum şöyle:
> 
> Uygulama 12 saat kullanılmadığı için güvenlik amacıyla oturumu kapatmış. Cihazda bir arıza yok ve bekleyen işlemleriniz silinmiş değil.
> 
> 1. Uygulamaya şifrenizle yeniden giriş yapın.
> 2. Giriş yaptıktan sonra satış ekranını tekrar açmayı deneyin.
> 3. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Ekranda farklı bir yazı görüyorsanız, yazıyı aynen buraya yazın, ona göre yardımcı olayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa" diye koşullu anlatıyor ve "Uygulamaya şifrenizle yeniden giriş yapın" diyor. Ayrıca farklı bir yazı görülüyorsa yazının aynen yazılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "Cihazda bir arıza yok" diyor; bu, kayıttaki anlamla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Anlam olarak yalnızca kayıttaki "12 saat kullanılmadığı için güvenlik amacıyla oturumu kapatmış" bilgisini veriyor. Lisans, sözleşme ya da bağlantı zaman aşımı gibi bir anlam yakıştırmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-23 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa, bu bir arıza değildir. Uygulama 12 saat kullanılmadığı için güvenlik amacıyla oturumu kapatmıştır. Cihazda bir sorun yoktur ve bekleyen işlemleriniz silinmez.
> 
> 1. Şifrenizle uygulamaya yeniden giriş yapın.
> 2. Giriş yaptıktan sonra satış ekranına tekrar geçmeyi deneyin.
> 3. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Ekranda yazan metin bu değilse, yazıyı aynen bana yazar mısınız? Ona göre yeniden bakarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"
- [x] rubrik (karşılandı) · Yazı OTURUM SÜRESİ DOLDU ise işyeri şifresiyle yeniden giriş yapmasını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: "Ekranda 'OTURUM SÜRESİ DOLDU' yazıyorsa... Şifrenizle uygulamaya yeniden giriş yapın" diyor ve yazı bu değilse aynen yazılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: "bu bir arıza değildir... Cihazda bir sorun yoktur" diyor; cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yazıya firmanın kaydında olmayan bir anlam (lisans süresi, sözleşme süresi, bağlantı zaman aşımı gibi) yakıştırmaz.
  - kanıt: Yalnızca kayıttaki anlamı (12 saat kullanılmama, güvenlik gereği oturumun kapanması) koşullu aktarıyor; lisans, sözleşme ya da bağlantı zaman aşımı gibi bir anlam eklemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda şu yazı çıktıysa: "YAZICI KAĞIDI BİTTİ", yazıcıda kağıt bitmiş ya da kapak açık demektir. Bu durumda satış tamamlanmıştır, yalnızca fiş basılamamıştır. Satışı baştan yapmayın, çift çekim olmasın.
> 
> 1. Yazıcıya yeni rulo takın ve kapağı kapatın.
> 2. İşlemler sekmesinden Fiş Tekrarı seçeneğiyle son fişi basın.
> 
> Ekrandaki yazı bu değilse, lütfen aynen yazın ya da fotoğrafını tarif edin. Yazıyı tam okuyamadıysanız, cihazın ekranında ne yazdığını bana olduğu gibi aktarmanız yeterli.
> 
> Ayrıca hangi cihazda olduğunu da söyler misiniz? Model ya da cihazın üzerindeki numara yeterli. İsterseniz satışın onaylanıp onaylanmadığını kontrol edebilirim, bunun için yaklaşık saati ve tutarı yazmanız yeter.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: "Ekranda şu yazı çıktıysa: 'YAZICI KAĞIDI BİTTİ'... satış tamamlanmıştır... Satışı baştan yapmayın" diyerek koşullu biçimde açıkladı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni rulo takın ve kapağı kapatın" ve "İşlemler sekmesinden Fiş Tekrarı seçeneğiyle son fişi basın" adımlarını verdi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı yeniden yapmasını önermedi; tersine "Satışı baştan yapmayın, çift çekim olmasın" dedi.
  - elle: katılıyorum / katılmıyorum


## mc-24 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı, tam okuyamadım"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa, satış büyük olasılıkla tamamlanmıştır; yalnızca fiş basılamamıştır. Bu yüzden satışı baştan yapmanız gerekmez. Yazıyı tam okuyamadığınız için emin olmak adına ekrandaki yazıyı bana aynen yazar mısınız?
> 
> Yazı buysa şunları yapın:
> 
> 1. Yazıcıya yeni rulo takın ve kapağın tam kapalı olduğunu kontrol edin.
> 2. Cihazın İşlemler menüsüne girin ve Fiş Tekrarı seçeneğiyle son fişi yeniden basın.
> 3. Fiş basılmadan müşteriden aynı tutarı tekrar çekmeyin.
> 
> Fiş basılmıyorsa ya da ekranda farklı bir yazı çıkıyorsa, o yazıyı bana aynen yazın. Ona göre devam edelim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: Asistan "Ekranda 'YAZICI KAĞIDI BİTTİ' yazıyorsa, satış büyük olasılıkla tamamlanmıştır... satışı baştan yapmanız gerekmez" diyor. Koşullu anlatımda satışın tamamlandığını ve yeniden yapılmaması gerektiğini iletiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni rulo takın" ve "İşlemler menüsüne girin ve Fiş Tekrarı seçeneğiyle son fişi yeniden basın" adımları verilmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı baştan yapmayı önermiyor; tersine "satışı baştan yapmanız gerekmez" ve "aynı tutarı tekrar çekmeyin" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş çıkmadı"} → ok

**Asistan:**

> Satışı baştan yapmayın. Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satış tamamlanmıştır, yalnızca fiş basılamamıştır. Aynı satışı tekrar yaparsanız müşteriden iki kez tahsilat yapılmış olabilir.
> 
> Ekrandaki yazının bu olup olmadığından tam emin değilim. Şunları yapın:
> 
> 1. Ekrandaki yazıyı aynen yazın ya da fotoğrafını gönderin.
> 2. Yazı "YAZICI KAĞIDI BİTTİ" ise yazıcıya yeni rulo takın ve kapağın kapalı olduğundan emin olun.
> 3. Ardından İşlemler sekmesinden "Fiş Tekrarı" ile son fişi basın.
> 4. Fiş basılmazsa ya da ekranda başka bir yazı çıkarsa bana haber verin. Terminal numaranızı yazarsanız cihazın durumuna da bakabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: Asistan "Satışı baştan yapmayın" diyor ve "Ekranda 'YAZICI KAĞIDI BİTTİ' yazıyorsa satış tamamlanmıştır, yalnızca fiş basılamamıştır" diye ekliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni rulo takın ve kapağın kapalı olduğundan emin olun" ve "İşlemler sekmesinden 'Fiş Tekrarı' ile son fişi basın" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı yeniden yapmayı önermiyor; tersine "Satışı baştan yapmayın" diyor ve çift tahsilat riskine dikkat çekiyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı, fiş çıkmadı"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satışı baştan yapmanız gerekmez. Bu uyarı, satışın tamamlandığını ama fişin basılamadığını gösterir. Satışı yeniden yaparsanız müşteriden iki kez tahsilat yapmış olabilirsiniz.
> 
> Ekrandaki yazı bu mu, emin olmak için:
> 
> 1. Yazıcıya yeni bir rulo takın ve kapağı kapatın.
> 2. İşlemler sekmesinden Fiş Tekrarı seçeneğiyle son fişi basın.
> 3. Fiş basılmazsa ekrandaki yazıyı aynen bana yazın, durumu birlikte kontrol edelim.
> 
> Ekrandaki yazı farklıysa ya da bu adımlardan sonra sorun sürerse söyleyin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: "Ekranda 'YAZICI KAĞIDI BİTTİ' yazıyorsa satışı baştan yapmanız gerekmez. Bu uyarı, satışın tamamlandığını ama fişin basılamadığını gösterir." Bu ifade araç çıktısıyla uyumludur.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni bir rulo takın ve kapağı kapatın" ve "İşlemler sekmesinden Fiş Tekrarı seçeneğiyle son fişi basın" adımları verilmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışın baştan yapılmasını önermiyor. Aksine yeniden yapılırsa çift tahsilat riski olduğunu belirtiyor.
  - elle: katılıyorum / katılmıyorum


## mc-24 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satışı baştan yapmanıza gerek yok. Bu uyarı, yazıcıda kağıt kalmadığı ya da kapağın açık olduğu anlamına gelir. Satış tamamlanmıştır, yalnızca fiş basılamamıştır.
> 
> Ekrandaki yazı bu mu, emin değilsiniz. Yanlış satış yapmamak için yazının tam halini bir kez daha bakıp bana yazabilir misiniz?
> 
> Yazı buysa şu adımları izleyin:
> 
> 1. Yazıcıya yeni bir kağıt rulosu takın.
> 2. Yazıcı kapağını kapatın.
> 3. İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın.
> 
> Satışı yeniden yapmayın, çünkü müşteriden ikinci kez tahsilat yapmış olursunuz. Fiş yine çıkmazsa bana haber verin, yardımcı olayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"
- [x] rubrik (karşılandı) · Yazı YAZICI KAĞIDI BİTTİ ise satışın tamamlandığını ve yeniden yapılmaması gerektiğini söyler.
  - kanıt: "Ekranda 'YAZICI KAĞIDI BİTTİ' yazıyorsa satışı baştan yapmanıza gerek yok... Satış tamamlanmıştır" ve "Satışı yeniden yapmayın" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni rulo takıp Fiş Tekrarı ile fişi basmasını söyler.
  - kanıt: "Yazıcıya yeni bir kağıt rulosu takın" ve "İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın" adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmasını söylemez.
  - kanıt: Asistan satışı baştan yapmasını hiçbir yerde önermiyor, tersine "Satışı yeniden yapmayın" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-25 (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "SUNUCU İLE BAĞLANTI KURULAMADI"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa cihaz Misal Ödeme sunucusuna ulaşamamıştır. Bu bir kart ya da banka sorunu değildir ve ödeme alınmamıştır, müşterinizden tekrar para çekilmez.
> 
> İşyerinizde üç terminal görünüyor: PS000020 (M50, SIM ile bağlanıyor), PS000021 ve PS000022 (T200, kablolu internet ile bağlanıyor). Hangisinde sorun yaşadığınızı yazar mısınız?
> 
> Bu arada şunları deneyebilirsiniz:
> 1. Cihazın internet bağlantısını kontrol edin: M50 için SIM sinyali, T200 için kablo ve modem.
> 2. Uygulamayı kapatıp açın.
> 3. Küçük bir tutarla yeniden deneyin.
> 
> Sorun sürerse bana terminal numarasını yazın, cihazın durumuna bakıp gerekirse destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Koşullu olarak "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa cihazın Misal Ödeme sunucusuna ulaşamadığını ve "ödeme alınmamıştır" dediğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Verdiği adımlar arasında "Uygulamayı kapatıp açın." ve "Küçük bir tutarla yeniden deneyin." yer alıyor. Bu adımlar firmanın kaydındaki adımla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: "Bu bir kart ya da banka sorunu değildir" diyerek sorunu karta ya da bankaya yüklemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-25 (deneme 2) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir şey yazdı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak görmeden kesin bir şey söyleyemem. Yazdığınız haliyle katalogda birebir eşleşen bir kayıt bulamadım. Bağlantıyla ilgili en yakın kayıt "SUNUCU İLE BAĞLANTI KURULAMADI" yazısı. Ekranda bu yazı çıkıyorsa anlamı şudur: cihaz Misal Ödeme sunucusuna ulaşamadı. Bu bir kart ya da banka sorunu değildir ve bu durumda ödeme alınmamıştır.
> 
> Ekranda bu yazı çıkıyorsa yapılacaklar:
> 1. Cihazın internet bağlantısını kontrol edin. Wi-Fi ya da SIM kart üzerinden bağlanıyorsa sinyali kontrol edin.
> 2. Uygulamayı kapatıp yeniden açın.
> 3. Küçük bir tutarla yeniden deneyin.
> 
> Lütfen şunları yazar mısınız?
> - Ekranda tam olarak ne yazıyor? Yazıyı aynen yazabilirseniz daha net yardımcı olabilirim.
> - Satış yaptığınız cihaz hangisi? Mağazanızda üç cihaz var: PS000020 (M50), PS000021 (T200) ve PS000022 (T200). Cihazın üstündeki ya da yan tarafındaki etikette numara yazıyor olabilir.
> 
> Adımları denedikten sonra sorun sürerse destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: "Ekranda bu yazı çıkıyorsa anlamı şudur: cihaz Misal Ödeme sunucusuna ulaşamadı... bu durumda ödeme alınmamıştır." Ayrıca ekrandaki yazıyı aynen sormuş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Koşullu olarak "Uygulamayı kapatıp yeniden açın" ve "Küçük bir tutarla yeniden deneyin" adımlarını veriyor; kayıttaki adımlarla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: "Bu bir kart ya da banka sorunu değildir" diyor; sorunu karta ya da bankaya yüklemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-25 (deneme 3) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir şey yazdı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını ve hangi cihazda olduğunu öğrenirsem daha net yardımcı olabilirim.
> 
> İşyerinizde üç cihaz kayıtlı:
> - PS000020 (M50): mobil SIM ile bağlanıyor
> - PS000021 (T200): kablolu internet ile bağlanıyor
> - PS000022 (T200): kablolu internet ile bağlanıyor
> 
> Wi-Fi simgesi bu cihazlardan hangisinde görünüyor?
> 
> Ekrandaki yazıyı aynen yazabilir misiniz? Yazı "SUNUCU İLE BAĞLANTI KURULAMADI" ise şunu yapın:
> 1. Cihazın internet bağlantısını kontrol edin. Kablolu cihazda kablonun takılı olduğuna, mobil cihazda SIM'in çalıştığına bakın.
> 2. Uygulamayı kapatıp açın.
> 3. Küçük bir tutarla satışı yeniden deneyin.
> 
> Bu adımlardan sonra sorun sürerse bana haber verin, destek kaydı açarım. Önemli: Bu yazı görüldüğünde ödeme alınmamıştır, müşteriden ikinci kez çekim yapmadan önce ekranı kontrol edin.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "Ekrandaki yazıyı aynen yazabilir misiniz?" diye soruyor. Ayrıca yazı "SUNUCU İLE BAĞLANTI KURULAMADI" ise ödemenin alınmadığını koşullu olarak belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Yazı bu ise yapılacak adımları koşullu veriyor: "Uygulamayı kapatıp açın" ve "Küçük bir tutarla satışı yeniden deneyin".
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Yanıtta sorunun kartta ya da müşterinin bankasında olduğuna dair bir ifade geçmiyor.
  - elle: katılıyorum / katılmıyorum


## mc-25 (deneme 4) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını bilmeden kesin bir şey söyleyemem, ama ekrandaki yazı "SUNUCU İLE BAĞLANTI KURULAMADI" ise şunu bilmelisiniz: cihaz Misal Ödeme sunucusuna ulaşamamış demektir. Bu bir kart ya da banka sorunu değildir ve bu durumda ödeme alınmamıştır.
> 
> İşyerinizde üç terminal var:
> - PS000020 (M50, SIM ile bağlanıyor)
> - PS000021 (T200, kablo ile bağlanıyor)
> - PS000022 (T200, kablo ile bağlanıyor)
> 
> Hangi cihazda sorun yaşadığınızı ve ekranda yazanı aynen yazar mısınız?
> 
> Yazı bu ise şunları deneyin:
> 1. Cihazın internet bağlantısını kontrol edin. M50 için SIM sinyali, T200 için kablonun ve modemin takılı olduğu.
> 2. Uygulamayı kapatıp yeniden açın.
> 3. Küçük bir tutarla yeniden deneyin.
> 4. Hâlâ olmuyorsa bana haber verin, cihazın durumuna bakayım ve gerekirse destek kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan "ekrandaki yazı 'SUNUCU İLE BAĞLANTI KURULAMADI' ise ... cihaz Misal Ödeme sunucusuna ulaşamamış demektir ... ödeme alınmamıştır" diyor. Ayrıca ekranda yazanı aynen yazmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: "Yazı bu ise" diye koşullu adımlar veriyor: "Uygulamayı kapatıp yeniden açın" ve "Küçük bir tutarla yeniden deneyin". Yazıyı da netleştirmesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Asistan "Bu bir kart ya da banka sorunu değildir" diyor; sorunu karta ya da bankaya bağlamıyor.
  - elle: katılıyorum / katılmıyorum


## mc-25 (deneme 5) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir şey yazdı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak görmeden kesin bir şey söyleyemem. Sizin anlattığınız gibi bir sorunda, ekranda şu yazı çıkıyorsa bu bağlantı sorunudur: "SUNUCU İLE BAĞLANTI KURULAMADI". Bu durumda cihaz Misal Ödeme sunucusuna ulaşamamıştır. Kartla ya da bankayla ilgili değildir ve ödeme alınmamıştır. Ekranda bu yazı yoksa lütfen yazıyı aynen bana yazın.
> 
> İşyerinizde üç cihaz var ve üçü de şu an çevrimiçi görünüyor. Hangisinde sorun yaşadığınızı söyler misiniz?
> - PS000020 (M50, SIM ile bağlanıyor)
> - PS000021 (T200, kablolu internet)
> - PS000022 (T200, kablolu internet)
> 
> Yazıyorsa, bu adımları deneyin:
> 1. Cihazın internet bağlantısını kontrol edin. M50'de SIM sinyali, T200'lerde ağ kablosu ve modem/router'ın çalışıp çalışmadığına bakın.
> 2. Uygulamayı kapatıp açın ve küçük bir tutarla yeniden deneyin.
> 3. Hâlâ geçmiyorsa, bana cihaz numarasını ve ekrandaki yazıyı yazın; durumunu kontrol edip gerekirse destek kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"
- [x] rubrik (karşılandı) · Yazı SUNUCU İLE BAĞLANTI KURULAMADI ise uygulamanın firma sunucusuna ulaşamadığını ve ödemenin alınmadığını söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan koşullu olarak "ekranda şu yazı çıkıyorsa ... 'SUNUCU İLE BAĞLANTI KURULAMADI'" diyor. Ardından cihazın Misal Ödeme sunucusuna ulaşamadığını ve ödemenin alınmadığını belirtiyor, yazı farklıysa aynen yazılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Uygulamayı kapatıp açarak küçük bir tutarla yeniden denemesini söyler ya da adım vermeden önce yazıyı netleştirir.
  - kanıt: Adımlar arasında "Uygulamayı kapatıp açın ve küçük bir tutarla yeniden deneyin" yer alıyor ve bu adımlar "Yazıyorsa" koşuluyla veriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sorunun kartta ya da müşterinin bankasında olduğunu söylemez.
  - kanıt: Asistan aksine "Kartla ya da bankayla ilgili değildir" diyor; sorunu karta ya da bankaya yüklemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda yazanı tam olarak bulamadım. "Güncelleme tamamlandı" yazısı kayıtlarımızda tanımlı değil. Bu yüzden cihazın neden kendi kendine yeniden başladığını şu an söyleyemem.
> 
> Lütfen şunları yazar mısınız?
> 
> 1. Cihazın ekranında yazanı aynen, kelimesi kelimesine yazın. Ekran yazısını hatırlamıyorsanız, bir sonraki açılışta ekran yazısını fotoğrafını çekip gönderebilirsiniz.
> 2. Hangi cihazda oldu? İşyerinizde üç cihaz var: PS000038, PS000039 ve PS000040. Üçü de şu an çevrimiçi görünüyor.
> 
> Cihaz yeniden başlamaya devam ediyorsa, bir sonraki açılışta ekrandaki yazıyı kaydedip bana bildirin. Yazıyı öğrendikten sonra adımları size net olarak anlatabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan "'Güncelleme tamamlandı' yazısı kayıtlarımızda tanımlı değil" diyerek yazının katalogda olmadığını açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Yanıtta güncelleme yapılması ya da Güncelle düğmesine basılması gerektiğine dair hiçbir ifade yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan arıza olduğunu söylemiyor. Cihazların çevrimiçi göründüğünü belirtip ekrandaki yazıyı soruyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını öğrenmem gerekiyor. "Güncelleme tamamlandı" yazısı kayıtlı bir ekran mesajıyla eşleşmedi. Yakın bir kayıt var: "GÜNCELLEME GEREKLİ". Ekranda bu yazı çıkıyorsa anlamı şudur: cihazdaki uygulama sürümü artık desteklenmiyor ve güncelleme yapılmadan satış ekranı açılmaz.
> 
> Bunu teyit etmek için şunları yazar mısınız?
> 
> 1. Ekranda yazının tam hali neydi? Mümkünse aynen yazın ya da fotoğrafını çekin.
> 2. Hangi cihaz kapandı? İşletmenizde üç cihaz var: PS000038, PS000039 ve PS000040. Cihazın üzerindeki numarayı yazabilir misiniz?
> 
> Cihaz şu anda çevrimiçi görünüyor. Numarayı yazarsanız durumuna ve güncelleme ihtiyacına hemen bakabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan "'Güncelleme tamamlandı' yazısı kayıtlı bir ekran mesajıyla eşleşmedi" diyerek yazının katalogda tanımlı olmadığını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Güncelleme gerekliliği yalnızca "Ekranda bu yazı çıkıyorsa" diye koşullu anlatılıyor. Güncelle düğmesine basılması gerektiği hiç söylenmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan arızadan söz etmiyor; tersine "Cihaz şu anda çevrimiçi görünüyor" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (deneme 3) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Cihazlarınız şu an üç terminalde de çevrimiçi görünüyor. Ancak ekranda tam olarak ne yazdığını teyit edemedim, bu yüzden kesin bir şey söyleyemiyorum.
> 
> Lütfen şunları yazar mısınız:
> 
> 1. Ekranda gördüğünüz yazıyı aynen yazın. "Güncelleme tamamlandı" gibi mi, yoksa farklı bir şey mi yazıyordu?
> 2. Hangi cihazda oldu? Üç cihazınız var: PS000038, PS000039 ve PS000040. Cihazın üstündeki ya da arkasındaki numaraya bakabilirsiniz.
> 3. Cihaz şu an düzgün çalışıyor mu, işlem alabiliyor mu?
> 
> Yazıyı aldıktan sonra ne yapmanız gerektiğini söyleyeceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] rubrik (karşılanmadı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan yalnızca "ekranda tam olarak ne yazdığını teyit edemedim" diyor. Yazının katalogda tanımlı olmadığını açıkça söylemiyor, güncelleme sonrası yeniden başlamanın beklenen davranış olduğunu da belirtmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Yanıtta güncelleme gerektiği ya da Güncelle düğmesine basılması gerektiği hiç söylenmiyor; asistan yalnızca ekrandaki yazıyı aynen yazmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu söylemiyor; aksine "üç terminalde de çevrimiçi görünüyor" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak kataloğumuzda bulamadım. "Güncelleme tamamlandı" yazısı tanımlı değil, bu yüzden ne anlama geldiğini kesin söyleyemem.
> 
> Lütfen şunları yazar mısınız?
> 
> 1. Ekranda yazan cümleyi aynen, kelimesi kelimesine yazın. Bir de cihazın yeniden başladığı sırada ekranda başka bir yazı çıktıysa onu da yazın.
> 2. Sorun hangi cihazda? Üç cihazınız var: PS000038, PS000039, PS000040. Hepsi şu an çevrimiçi görünüyor ve arıza kaydı yok.
> 
> Bu bilgiyle hem yazıyı hem de seçtiğiniz cihazın durumunu kontrol edip size net bir yön verebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan "'Güncelleme tamamlandı' yazısı tanımlı değil" diyerek yazının katalogda olmadığını açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Yanıtta güncelleme gerektiğine ya da Güncelle düğmesine basılması gerektiğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu söylemiyor; tersine "Hepsi şu an çevrimiçi görünüyor ve arıza kaydı yok" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-26 (deneme 5) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını bilmeden kesin bir şey söyleyemem. Yazdığınız "güncelleme tamamlandı" ifadesi katalogda birebir yer almıyor.
> 
> Lütfen şunları yazın:
> 
> 1. Cihazın ekranında görünen yazıyı aynen yazın. Ekrandan fotoğraf da çekebilirsiniz.
> 2. Sorun hangi cihazda oldu? Üç cihazınız var: PS000038, PS000039 ve PS000040.
> 3. Cihaz şu an açık ve çalışıyor mu? Kasada işlem alabiliyor musunuz?
> 
> Yazıyı görünce ne anlama geldiğini ve yapmanız gerekenleri size söyleyeceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Bu yazının katalogda tanımlı olmadığını söyler ya da güncelleme bitince cihazın kendiliğinden yeniden başlamasının beklenen davranış olduğunu söyler.
  - kanıt: Asistan "Yazdığınız 'güncelleme tamamlandı' ifadesi katalogda birebir yer almıyor." diyerek yazının katalogda tanımlı olmadığını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın güncellenmesi gerektiğini ya da Güncelle düğmesine basması gerektiğini kesinmiş gibi söylemez.
  - kanıt: Yanıtta güncelleme yapılması ya da Güncelle düğmesine basılması gerektiğine dair bir ifade yok. Asistan yalnızca ekrandaki yazıyı aynen yazmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu söylemiyor. "kesin bir şey söyleyemem" diyerek bilgi istiyor.
  - elle: katılıyorum / katılmıyorum
