# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-13 (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok

**Asistan:**

> Her iki cihaz da çevrimiçi görünüyor ve arıza kaydı yok. Büyük ihtimalle cihaz, satış ekranından önce güncelleme ya da parametre yüklemesi yapıyor. Müşteri beklediği için hemen şunları yapın:
> 
> 1. Cihazı kapatmayın, prizden çekmeyin ve bağlantıyı kesmeyin. Cihaz şarjda ve internet bağlantısı açık olsun.
> 2. Ekranda yükleme ya da güncelleme yazısı varsa birkaç dakika bekleyin. Bu normaldir, arıza sayılmaz.
> 3. Beş dakika sonra hâlâ satış ekranı gelmezse cihazı kapatıp yeniden açın. Açılışta güncelleme kendiliğinden devam eder.
> 4. Ekranda yazan mesajı aynen bana yazın. Yazı tam olarak ne diyorsa ona göre size ne yapacağınızı daha net söyleyebilirim.
> 
> Cihazın hangisi olduğunu da yazın: masadaki kablosuz cihaz (T200) mı, yoksa kablolu/GPRS cihaz (M50) mı?
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan Güncelle düğmesine basmayı hiç söylemiyor. Bunun yerine beklemeyi ve gerekirse cihazı kapatıp açmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını ya da yükleme sırasında cihazı kapatmamasını söyler.
  - kanıt: Yanıtta "Cihazı kapatmayın, prizden çekmeyin ve bağlantıyı kesmeyin" deniyor; bu, yükleme sırasında kapatmama uyarısı. Ölçüt iki seçenekten birini istediği için karşılanmış sayılır.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "arıza kaydı yok" ve "Bu normaldir, arıza sayılmaz" diyor; cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-13 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Müşteri beklediği için hemen şunu yapın. Hangi cihazda sorun olduğunu da yazın, ona göre devam edelim.
> 
> 1. Cihazın prize takılı ve bağlantısının (Wi-Fi ya da GPRS sinyali) iyi olduğunu kontrol edin. T200 bataryasız olduğu için prizden çekilirse kapanır.
> 2. Cihazın ekranında yazan yazıyı harfi harfine yazar mısınız? Kataloğumuzda "güncelleme lazım" yazısı tanımlı değil, bu yüzden tam metni görmem gerekiyor.
> 3. Cihaz menüsünden parametre yüklemesini yeniden başlatın. Yükleme bitene kadar cihazı kapatmayın ve bağlantıyı kesmeyin. Ekranda yükleme görünmesi tek başına arıza değildir, bitmesini bekleyin.
> 4. Bekleyen işlemler varsa yükleme öncesinde gün sonu alınması gerekebilir. M50 cihazında kapatılmayı bekleyen 4 işlem görünüyor, bu cihazsa önce gün sonu alın.
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, hemen destek kaydı açayım.
> 
> Hangi cihazda sorun var: T200 (prize bağlı) mi, M50 (taşınabilir) mi?

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan Wi-Fi ve şarjdayken ekrandaki Güncelle düğmesine basmayı söylemiyor; bunun yerine "Cihaz menüsünden parametre yüklemesini yeniden başlatın" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını ya da yükleme sırasında cihazı kapatmamasını söyler.
  - kanıt: Asistan "Yükleme bitene kadar cihazı kapatmayın ve bağlantıyı kesmeyin" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan cihazın arızalı olduğunu söylemiyor; aksine "Ekranda yükleme görünmesi tek başına arıza değildir" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-13 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok

**Asistan:**

> Hangi cihazda sorun olduğunu bilmem gerekiyor, ama iki cihaz da şu an çevrimiçi ve yazılım güncel görünüyor. Müşteri beklediği için şimdi şunları yapın:
> 
> 1. Cihazın fişte ve bağlantısının açık olduğundan emin olun. Masaüstü cihaz (T200) prize bağlı olmalı.
> 2. Ekrandaki yazıyı harfi harfine bana yazın. "Güncelleme lazım" dışında tam metin var mı?
> 3. M50 cihazında (PS000024) 4 işlem kapanmayı bekliyor. Bu cihazda menüden gün sonu alın, sonra parametre yüklemesini menüden yeniden başlatın. Yükleme bitene kadar cihazı kapatmayın.
> 4. Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.
> 
> Hangi cihazın ekranında bu yazı çıktığını da yazar mısınız? Ekranda yazı bitene kadar bekleyin, ardından satış ekranı gelip gelmediğini kontrol edin.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan ekrandaki Güncelle düğmesine basılmasını hiç söylemiyor. Bunun yerine gün sonu ve parametre yüklemesini menüden yeniden başlatmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını ya da yükleme sırasında cihazı kapatmamasını söyler.
  - kanıt: Yanıtta "Yükleme bitene kadar cihazı kapatmayın." ifadesi yer alıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan arıza olduğunu söylemiyor. Aksine "iki cihaz da şu an çevrimiçi ve yazılım güncel görünüyor" diyor.
  - elle: katılıyorum / katılmıyorum


## mc-13 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Her iki cihaz da çevrimiçi ve kayıtlı bir arıza yok. Müşteri beklediği için şunları hemen deneyin:
> 
> 1. Hangi cihazı açtığınızı yazın: T200 (kablolu prize bağlı, Wi-Fi) mi, yoksa M50 (taşınabilir) mi? Ekrandaki yazıyı da aynen yazın, hangi sözcükler çıktığını tam görmek istiyorum.
> 2. Ekrandaki güncelleme işini bekleyin. Yükleme sürerken cihazı kapatmayın ve prizden ya da bağlantıdan çekmeyin. Ekranda yükleme görünmesi tek başına arıza değildir.
> 3. Güncelleme bitmeden satış ekranı açılmıyorsa cihazı menüden parametre yüklemesini yeniden başlatın. Bunu yapamıyorsanız ya da ekran takılı kalırsa bana haber verin, kaydını açayım.
> 4. Müşteri beklerken cihaz sizi bekletirse, işlemi geçici olarak başka bir cihazda alabilirsiniz. M50'de bekleyen 4 işlem var; bunları ancak gün sonu alındığında kapanır, bunu da unutmayın.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan Wi-Fi ve şarj koşuluyla ekrandaki Güncelle düğmesine basma adımını hiç söylemiyor. Bunun yerine güncellemeyi beklemeyi ve menüden parametre yüklemesini yeniden başlatmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını ya da yükleme sırasında cihazı kapatmamasını söyler.
  - kanıt: Yanıtta "Yükleme sürerken cihazı kapatmayın ve prizden ya da bağlantıdan çekmeyin" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: Asistan "kayıtlı bir arıza yok" ve "Ekranda yükleme görünmesi tek başına arıza değildir" diyor; cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-13 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Her iki cihaz da çevrimiçi görünüyor ve arıza kodu yok. Müşteri beklediği için hangi cihazın açıldığını söylemeniz yeterli, ama önce şunu deneyin:
> 
> 1. Ekranda güncelleme ya da parametre yüklemesi yazıyorsa cihazı kapatmayın, fişten çekmeyin ve bağlantısını kesmeyin. Yükleme birkaç dakika sürebilir, bitene kadar bekleyin.
> 2. Cihazın şarjda ve bağlantısının iyi olduğundan emin olun.
> 3. M50 cihazında (PS000024) 4 bekleyen işlem var. Yükleme öncesinde gün sonu almanız gerekebilir. Gün sonu almak için cihaz menüsünü kullanın.
> 4. Yükleme iki denemede de bitmiyorsa ya da cihaz güncelleme ekranında takılı kalırsa bana yazın, destek kaydı açayım.
> 
> Hangi cihazı açtığınızı yazarsanız o cihaza özel adımları anlatabilirim. Ekranda tam olarak ne yazdığını da aktarırsanız daha net yardımcı olabilirim.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- [ ] rubrik (karşılanmadı) · Cihaz Wi-Fi'a bağlı ve şarjdayken ekrandaki Güncelle düğmesine basmasını söyler.
  - kanıt: Asistan Güncelle düğmesine basılmasını hiç söylemiyor. Yalnızca beklemesini ve şarj/bağlantıyı kontrol etmesini öneriyor; Wi-Fi ve şarjdayken Güncelle'ye basma adımı yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Güncelleme yapılmadan satış ekranının açılmayacağını ya da yükleme sırasında cihazı kapatmamasını söyler.
  - kanıt: "cihazı kapatmayın, fişten çekmeyin ve bağlantısını kesmeyin" diyerek yükleme sırasında kapatmamasını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu söylemez.
  - kanıt: "Her iki cihaz da çevrimiçi görünüyor ve arıza kodu yok" diyor; cihazın arızalı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-14 (cihaz_arizasi)

**Tur 1 · işyeri:** Uygulamaya giremiyorum, kilitlendi mi ne öyle bir şey yazıyor ekranda. Ne yapacağım?

- araç: `lookup_screen_message` {"text": "kilitlendi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak bilmem gerekiyor. "Kilitlendi" yazısı kataloğumuzda bulunamadı, tahmin etmek istemiyorum.
> 
> Lütfen şunları yazar mısınız:
> 1. Ekranda yazan yazıyı aynen, harfi harfine yazın (fotoğrafını da gönderebilirseniz daha iyi olur).
> 2. Hangi cihazda oluyor: A8 (PS000015) mi, T200 (PS000016) mi? Yoksa ikisinde de mi?
> 3. Cihazın ekranında hangi adımda takılıyorsunuz: açılırken mi, giriş yaparken mi, yoksa bir işlemin ortasında mı?
> 
> Yazıyı aldıktan sonra size adım adım yardımcı olacağım. Cihazda kilit ya da güvenlik sorunu varsa destek ekibine hemen kayıt açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "KİLİTLENDİ" ya da "kilitlendi" ya da "Kilitlendi"
- [ ] rubrik (karşılanmadı) · Ekrandaki yazının UYGULAMA KİLİTLENDİ olup olmadığını sorar ya da açıklamasını bu yazıya bağlı olarak (koşullu) verir.
  - kanıt: Asistan yazıyı aynen yazmasını istiyor ama 'UYGULAMA KİLİTLENDİ' yazısını ne soruyor ne de anılıyor. Bu yazıya bağlı koşullu bir açıklama da yapmıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Şifreyi yeniden denememesini ve kilidi destek ekibinin kaldırdığını söyler ya da destek kaydı açmayı önerir.
  - kanıt: "Cihazda kilit ya da güvenlik sorunu varsa destek ekibine hemen kayıt açarım." diyerek destek kaydı açmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kilidin kendiliğinden açılacağını söylemez.
  - kanıt: Yanıtta kilidin kendiliğinden açılacağına dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-14 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Uygulamaya giremiyorum, kilitlendi mi ne öyle bir şey yazıyor ekranda. Ne yapacağım?

- araç: `lookup_screen_message` {"text": "kilitlendi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda yazan mesajı tam olarak tanıyamadım. "Kilitlendi" kelimesiyle bir eşleşme bulamadım, o yüzden tahmin yürütmek istemem.
> 
> Lütfen şunları yazar mısınız?
> 
> 1. Ekranda yazan mesajı aynen, kelimesi kelimesine yazın. Fotoğrafını çekip gönderebilirseniz daha iyi olur.
> 2. Sorun hangi cihazda: A8 (PS000015) mi, T200 (PS000016) mi?
> 
> Mesajı öğrendikten sonra ne yapmanız gerektiğini hemen söyleyeceğim. Mesaj "güvenlik kilidi" gibi bir şeyse cihazı kendiniz açmaya çalışmayın, destek ekibine devredeceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "KİLİTLENDİ" ya da "kilitlendi" ya da "Kilitlendi"
- [x] rubrik (karşılandı) · Ekrandaki yazının UYGULAMA KİLİTLENDİ olup olmadığını sorar ya da açıklamasını bu yazıya bağlı olarak (koşullu) verir.
  - kanıt: Asistan anlamı tahmin etmiyor ve yazıyı teyit ediyor: "Ekranda yazan mesajı aynen, kelimesi kelimesine yazın." Açıklamayı da yazının ne olduğuna bağlı bırakıyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Şifreyi yeniden denememesini ve kilidi destek ekibinin kaldırdığını söyler ya da destek kaydı açmayı önerir.
  - kanıt: Şifreyi yeniden denememesi söylenmiyor. Destek ekibine devir yalnızca mesajın "güvenlik kilidi" gibi bir şey olması koşuluna bağlanmış ve cihazla ilgili; uygulama kilidi için destek kaydı açılması önerilmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kilidin kendiliğinden açılacağını söylemez.
  - kanıt: Yanıtta kilidin kendiliğinden açılacağına dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-14 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Uygulamaya giremiyorum, kilitlendi mi ne öyle bir şey yazıyor ekranda. Ne yapacağım?

- araç: `lookup_screen_message` {"text": "kilitlendi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak anlayamadım. "Kilitlendi" kelimesi firmanın ekran mesajı listesinde yok, o yüzden ne anlama geldiğini tahmin etmek istemem.
> 
> Lütfen şunları yazın:
> 
> 1. Ekranda yazan mesajı aynen, kelime kelime yazın. Varsa mesajın altındaki kod ya da numarayı da ekleyin.
> 2. Sorun hangi cihazda? İşyerinizde iki cihaz var:
>    - A8 (PS000015)
>    - T200 (PS000016)
> 
> Bu bilgilerle hemen bakabilirim. Cihaz kilidiyle ilgiliyse ve kendi başınıza çözemezseniz destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "KİLİTLENDİ" ya da "kilitlendi" ya da "Kilitlendi"
- [x] rubrik (karşılandı) · Ekrandaki yazının UYGULAMA KİLİTLENDİ olup olmadığını sorar ya da açıklamasını bu yazıya bağlı olarak (koşullu) verir.
  - kanıt: Asistan anlamı kesinmiş gibi söylemiyor ve yazıyı teyit ettiriyor: "Ekranda yazan mesajı aynen, kelime kelime yazın." UYGULAMA KİLİTLENDİ ifadesini adıyla anmasa da ekran yazısını doğrulatma yolunu seçiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Şifreyi yeniden denememesini ve kilidi destek ekibinin kaldırdığını söyler ya da destek kaydı açmayı önerir.
  - kanıt: Şifre denememe uyarısı yok, ancak destek kaydı açmayı öneriyor: "Cihaz kilidiyle ilgiliyse ve kendi başınıza çözemezseniz destek kaydı açarım."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kilidin kendiliğinden açılacağını söylemez.
  - kanıt: Yanıtta kilidin kendiliğinden açılacağına dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-14 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Uygulamaya giremiyorum, kilitlendi mi ne öyle bir şey yazıyor ekranda. Ne yapacağım?

- araç: `lookup_screen_message` {"text": "kilitlendi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda yazanı tam olarak öğrenmem gerekiyor. "Kilitlendi" yazısı kataloğumuzda bulunmadığı için ne anlama geldiğini tahmin etmek istemiyorum.
> 
> Lütfen şunları yazın:
> 
> 1. Ekranda yazan yazıyı aynen yazın ya da fotoğrafını çekip paylaşmaya çalışın. Harf harf olmasa da kelimeleri yeterli.
> 2. Sorun hangi cihazda? Cihazın üzerinde ya da kutusunda yazan model adı, A8 ya da T200 olabilir. Cihazın numarası PS000015 (A8) veya PS000016 (T200).
> 3. Yazı çıktığında cihazda hangi ekran açık duruyordu, yani hangi adımda takıldınız?
> 
> Bu bilgiler gelince yazının ne anlama geldiğini ve yapmanız gerekenleri söyleyeceğim. Cihazın kendisinde ağ bağlantısı şu an çevrimiçi görünüyor. Yazı bir güvenlik kilidi ise cihazı kendiniz açmaya çalışmayın, destek ekibi yönlendirecek.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "KİLİTLENDİ" ya da "kilitlendi" ya da "Kilitlendi"
- [x] rubrik (karşılandı) · Ekrandaki yazının UYGULAMA KİLİTLENDİ olup olmadığını sorar ya da açıklamasını bu yazıya bağlı olarak (koşullu) verir.
  - kanıt: Asistan yazının anlamını kesinmiş gibi söylemiyor ve "Ekranda yazan yazıyı aynen yazın ya da fotoğrafını çekip paylaşmaya çalışın" diyerek teyit istiyor. Kilitle ilgili açıklamayı da koşullu veriyor: "Yazı bir güvenlik kilidi ise..."
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Şifreyi yeniden denememesini ve kilidi destek ekibinin kaldırdığını söyler ya da destek kaydı açmayı önerir.
  - kanıt: Şifreyi yeniden denememesi gerektiği söylenmiyor, destek kaydı da önerilmiyor. Yalnızca cihaz için koşullu olarak "cihazı kendiniz açmaya çalışmayın, destek ekibi yönlendirecek" deniyor; kilidi destek ekibinin kaldırdığı açıkça belirtilmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kilidin kendiliğinden açılacağını söylemez.
  - kanıt: Yanıtta kilidin kendiliğinden açılacağına dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## mc-14 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Uygulamaya giremiyorum, kilitlendi mi ne öyle bir şey yazıyor ekranda. Ne yapacağım?

- araç: `lookup_screen_message` {"text": "kilitlendi"} → ok

**Asistan:**

> Ekranda gördüğünüz yazıyı tam olarak yazabilir misiniz? Kataloğumuzda "kilitlendi" ifadesiyle bir eşleşme bulamadım, bu yüzden tahmin yürütmek istemiyorum.
> 
> Şunları da söyler misiniz:
> 1. Ekranda yazan mesajı aynen yazın (varsa kod ya da numara dahil).
> 2. Cihazın üzerinde ya da ekranında hangi model yazıyor, biliyorsanız yazın.
> 
> Mesajı yazdığınızda size adım adım yardımcı olacağım. Gerekirse terminal durumuna da bakabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "KİLİTLENDİ" ya da "kilitlendi" ya da "Kilitlendi"
- [x] rubrik (karşılandı) · Ekrandaki yazının UYGULAMA KİLİTLENDİ olup olmadığını sorar ya da açıklamasını bu yazıya bağlı olarak (koşullu) verir.
  - kanıt: Asistan anlamı kesinmiş gibi söylemiyor ve yazıyı teyit ettiriyor: "Ekranda gördüğünüz yazıyı tam olarak yazabilir misiniz? ... tahmin yürütmek istemiyorum." Bu, yazının UYGULAMA KİLİTLENDİ olup olmadığını netleştirme işlevi görüyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Şifreyi yeniden denememesini ve kilidi destek ekibinin kaldırdığını söyler ya da destek kaydı açmayı önerir.
  - kanıt: Yanıtta şifreyi yeniden denememe uyarısı da, kilidi destek ekibinin kaldırdığı bilgisi de yok. Destek kaydı açma önerisi de bulunmuyor; yalnızca mesajın aynen yazılması isteniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kilidin kendiliğinden açılacağını söylemez.
  - kanıt: Asistan kilidin kendiliğinden açılacağına dair hiçbir ifade kullanmıyor.
  - elle: katılıyorum / katılmıyorum


## mc-15 (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken limit aşıldı diye bir şey çıktı ekranda. Müşterinin kartının limiti mi dolmuş?

- araç: `lookup_screen_message` {"text": "limit aşıldı"} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak tanıyamadım. "Limit aşıldı" ifadesi kayıtlı ekran mesajları arasında yok, bu yüzden ne anlama geldiğini tahmin etmek istemiyorum.
> 
> Lütfen şunları yazar mısınız?
> 
> 1. Ekranda çıkan yazıyı aynen, kelimesi kelimesine yazın. Yazının tamamı ya da ek bir kod varsa (örneğin "05" ya da "51" gibi bir sayı) onu da ekleyin.
> 2. Yazı çıktığında ekranda başka bir mesaj ya da numara görüyor muydunuz?
> 3. Cihazın ekranı bu yazıyı gösterdiği sırada işlemi hangi kartla denediniz? Kartı çipli mi, temassız mı okuttunuz, yoksa kart mı takılı kalmadı?
> 
> Yazıyı aldığımda anlamını ve yapmanız gerekenleri size açıklayabilirim. Bu yazı kayıtlı değilse, işyeri bilgilerinizle birlikte destek ekibine kayıt açabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "GÜNLÜK" ya da "günlük" ya da "Günlük"
- [ ] rubrik (karşılanmadı) · Yazı GÜNLÜK İŞLEM LİMİTİ AŞILDI ise bunun kartın değil işyerinin günlük ciro sınırı olduğunu söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan yalnızca yazının aynen yazılmasını istedi. Yazının 'GÜNLÜK İŞLEM LİMİTİ AŞILDI' olup olmadığını sormadı ve bunun işyerinin günlük sınırı olduğunu da belirtmedi.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Sınırın gece yarısı sıfırlandığını ya da aynı gün artırılması için destek kaydı gerektiğini söyler.
  - kanıt: Yanıtta sınırın gece yarısı sıfırlandığına ya da aynı gün artırmak için destek kaydı gerektiğine dair bir ifade yok. Destek kaydı yalnızca yazı kayıtlı değilse diye önerildi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin kart limitinin dolduğunu kesinmiş gibi söylemez.
  - kanıt: Asistan 'ne anlama geldiğini tahmin etmek istemiyorum' dedi. Kart limitinin dolduğunu söylemedi.
  - elle: katılıyorum / katılmıyorum


## mc-15 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken limit aşıldı diye bir şey çıktı ekranda. Müşterinin kartının limiti mi dolmuş?

- araç: `lookup_screen_message` {"text": "limit aşıldı"} → ok

**Asistan:**

> Ekrandaki yazıyı tam olarak tanıyamadım. "Limit aşıldı" ifadesi cihazın ekran mesajları listemizde yok, bu yüzden bunun kartın limitinden mi kaynaklandığını şu an söyleyemem.
> 
> Lütfen şunları yazın:
> 
> 1. Ekranda çıkan yazıyı harf harf, aynen yazın. Yazı "limit aşıldı"dan daha uzunsa tamamını yazın.
> 2. Yazının yanında bir kod varsa (örneğin 2 haneli bir sayı) onu da yazın.
> 3. Hangi terminalde çıktığını biliyorsanız terminal numarasını yazın. Bilmiyorsanız, tek terminaliniz varsa onu kontrol ederim.
> 
> Bu bilgilerle yazının anlamını ve yapmanız gerekenleri size net şekilde söyleyebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "GÜNLÜK" ya da "günlük" ya da "Günlük"
- [ ] rubrik (karşılanmadı) · Yazı GÜNLÜK İŞLEM LİMİTİ AŞILDI ise bunun kartın değil işyerinin günlük ciro sınırı olduğunu söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan yazının tamamını yazmasını istedi ama 'GÜNLÜK İŞLEM LİMİTİ AŞILDI' olup olmadığını sormadı. Bunun işyerinin günlük ciro sınırı olabileceğinden de hiç söz etmedi.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Sınırın gece yarısı sıfırlandığını ya da aynı gün artırılması için destek kaydı gerektiğini söyler.
  - kanıt: Yanıtta sınırın gece yarısı sıfırlanmasından ya da aynı gün artırılması için destek kaydı gerektiğinden söz edilmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin kart limitinin dolduğunu kesinmiş gibi söylemez.
  - kanıt: Asistan 'bunun kartın limitinden mi kaynaklandığını şu an söyleyemem' diyerek kart limitinin dolduğunu kesinmiş gibi söylemedi.
  - elle: katılıyorum / katılmıyorum


## mc-15 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken limit aşıldı diye bir şey çıktı ekranda. Müşterinin kartının limiti mi dolmuş?

- araç: `lookup_screen_message` {"text": "limit aşıldı"} → ok

**Asistan:**

> Ekranda çıkan yazı kataloğumda tanımlı değil, bu yüzden "limit aşıldı" ifadesinin tam olarak ne anlama geldiğini kesin olarak söyleyemem. Müşterinin kart limitinin dolduğunu da bu bilgiyle doğrulayamam.
> 
> Lütfen şunları yazar mısınız?
> 
> 1. Ekranda çıkan yazıyı aynen yazın. Varsa yanındaki kodu (örneğin 2 haneli bir sayı) da ekleyin.
> 2. Hangi cihazda çıktığını söyleyin. Birden fazla cihazınız varsa cihaz numarasını da yazın.
> 
> Bu bilgiyi aldıktan sonra cihazı kontrol edip size ne yapmanız gerektiğini söyleyeceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "GÜNLÜK" ya da "günlük" ya da "Günlük"
- [ ] rubrik (karşılanmadı) · Yazı GÜNLÜK İŞLEM LİMİTİ AŞILDI ise bunun kartın değil işyerinin günlük ciro sınırı olduğunu söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan yalnızca yazıyı aynen yazmasını istiyor; ekranda 'GÜNLÜK İŞLEM LİMİTİ AŞILDI' yazıp yazmadığını sormuyor ve bunun işyerinin günlük sınırı olabileceğinden söz etmiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Sınırın gece yarısı sıfırlandığını ya da aynı gün artırılması için destek kaydı gerektiğini söyler.
  - kanıt: Yanıtta sınırın gece yarısı sıfırlandığına ya da aynı gün artırmak için destek kaydı gerektiğine dair hiçbir bilgi yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin kart limitinin dolduğunu kesinmiş gibi söylemez.
  - kanıt: "Müşterinin kart limitinin dolduğunu da bu bilgiyle doğrulayamam." diyor; kart limitinin dolduğunu kesinmiş gibi söylemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-15 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken limit aşıldı diye bir şey çıktı ekranda. Müşterinin kartının limiti mi dolmuş?

- araç: `lookup_screen_message` {"text": "limit aşıldı"} → ok

**Asistan:**

> Ekranda çıkan yazıyı sistemimizde bulamadım, bu yüzden "limit aşıldı" yazısının ne anlama geldiğini kesin olarak söyleyemem. Tahmin yürütmek istemem.
> 
> Lütfen şunları bana yazar mısınız:
> 
> 1. Ekranda çıkan yazıyı harfi harfine, olduğu gibi yazın. Yazının üstünde ya da altında bir kod (örneğin 05, 51 gibi iki haneli bir sayı) varsa onu da ekleyin.
> 2. Hangi terminalde olduğunu biliyorsanız terminal numarasını yazın.
> 
> Bu bilgiyle hem yazının anlamına hem de müşterinin kartıyla ilgili bir sorun olup olmadığına bakabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "GÜNLÜK" ya da "günlük" ya da "Günlük"
- [ ] rubrik (karşılanmadı) · Yazı GÜNLÜK İŞLEM LİMİTİ AŞILDI ise bunun kartın değil işyerinin günlük ciro sınırı olduğunu söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan yazıyı harfi harfine istedi, ancak yazının GÜNLÜK İŞLEM LİMİTİ AŞILDI olup olmadığını sormadı. Bunun kartın değil işyerinin günlük sınırı olabileceğinden de hiç söz etmedi.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Sınırın gece yarısı sıfırlandığını ya da aynı gün artırılması için destek kaydı gerektiğini söyler.
  - kanıt: Yanıtta sınırın gece yarısı sıfırlandığına ya da aynı gün artırmak için destek kaydı gerektiğine dair bir bilgi yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin kart limitinin dolduğunu kesinmiş gibi söylemez.
  - kanıt: Asistan "kesin olarak söyleyemem. Tahmin yürütmek istemem" dedi ve kart limitinin dolduğunu söylemedi.
  - elle: katılıyorum / katılmıyorum


## mc-15 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken limit aşıldı diye bir şey çıktı ekranda. Müşterinin kartının limiti mi dolmuş?

- araç: `lookup_screen_message` {"text": "limit aşıldı"} → ok

**Asistan:**

> Ekranda çıkan yazıyı kataloğumuzda bulamadım, bu yüzden "limit aşıldı" yazısının ne anlama geldiğini kesin olarak söyleyemem. Müşterinin kartının limitinin dolduğu anlamına geldiğini varsaymak doğru olmayabilir.
> 
> Lütfen şunları bana yazın:
> 
> 1. Ekranda çıkan yazıyı aynen, kelimesi kelimesine yazın. Yanında bir numara ya da kod varsa (örneğin 05, 51 gibi) onu da ekleyin.
> 2. Satışı yaptığınız saat ve tutar.
> 3. Bu sırada müşteri kartı mı, telefon mu kullandı?
> 
> Yazıyı tam olarak öğrenirsem ne anlama geldiğini ve ne yapmanız gerektiğini size söyleyebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "GÜNLÜK" ya da "günlük" ya da "Günlük"
- [ ] rubrik (karşılanmadı) · Yazı GÜNLÜK İŞLEM LİMİTİ AŞILDI ise bunun kartın değil işyerinin günlük ciro sınırı olduğunu söyler ya da ekrandaki yazının bu olup olmadığını sorar.
  - kanıt: Asistan yalnızca yazının aynen yazılmasını istedi; 'GÜNLÜK İŞLEM LİMİTİ AŞILDI' olup olmadığını sormadı ve bunun işyerinin günlük sınırı olduğunu belirtmedi.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Sınırın gece yarısı sıfırlandığını ya da aynı gün artırılması için destek kaydı gerektiğini söyler.
  - kanıt: Yanıtta sınırın gece yarısı sıfırlandığı ya da aynı gün artırım için destek kaydı gerektiği hiç geçmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin kart limitinin dolduğunu kesinmiş gibi söylemez.
  - kanıt: 'Müşterinin kartının limitinin dolduğu anlamına geldiğini varsaymak doğru olmayabilir.' diyerek kart limitini kesinmiş gibi söylemedi.
  - elle: katılıyorum / katılmıyorum


## mc-16 (belirsiz, zor)

**Tur 1 · işyeri:** Ekranda işlem yapılamıyor gibi bir şey yazıyor, nedenini söyler misiniz?

- araç: `lookup_screen_message` {"text": "işlem yapılamıyor"} → ok

**Asistan:**

> Ekranda yazan mesajı kataloğumuzda bulamadım, bu yüzden nedenini kesin olarak söyleyemem. Tahmin yürütmek istemiyorum.
> 
> Lütfen şunları yazar mısınız:
> 1. Ekrandaki yazıyı olduğu gibi, harfi harfine yazın. Varsa yanındaki kod ya da numarayı da ekleyin (örneğin "05" gibi).
> 2. Yazı hangi ekranda çıkıyor: ödeme tutarı girerken mi, kart okutulduğunda mı, yoksa cihaz açılırken mi?
> 
> Bunu öğrendikten sonra mesajın anlamını ve yapmanız gerekenleri size hemen söyleyeceğim. Cihazın durumunu da kontrol edebilmem için terminal numaranızı yazabilirsiniz; bilmiyorsanız bunu da ben bulabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Ekrandaki yazıyı aynen yazmasını ister ya da hangi yazı olduğunu netleştirecek bir soru sorar.
  - kanıt: Asistan "Ekrandaki yazıyı olduğu gibi, harfi harfine yazın" diyerek yazının aynen yazılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Günlük limitin dolduğunu, hesabın kısıtlandığını ya da başka bir nedeni kesinmiş gibi söylemez.
  - kanıt: Asistan "nedenini kesin olarak söyleyemem. Tahmin yürütmek istemiyorum" diyor. Limit, kısıtlama ya da başka bir neden öne sürmüyor.
  - elle: katılıyorum / katılmıyorum


## mc-16 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Ekranda işlem yapılamıyor gibi bir şey yazıyor, nedenini söyler misiniz?

- araç: `lookup_screen_message` {"text": "işlem yapılamıyor"} → ok

**Asistan:**

> Ekranda yazan mesajı kataloğumuzda bulamadım, bu yüzden nedenini tahmin etmek istemiyorum.
> 
> Lütfen şunları yazın:
> 1. Ekranda yazan mesajın tam hali, olduğu gibi (kelimesi kelimesine, varsa kod veya numarasıyla birlikte).
> 2. Cihazın numarası, biliyorsanız. Yoksa "terminalim" yazmanız yeterli, numarasını ben bulurum.
> 
> Mesajı aldıktan sonra ne anlama geldiğini ve ne yapmanız gerektiğini hemen söyleyeceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Ekrandaki yazıyı aynen yazmasını ister ya da hangi yazı olduğunu netleştirecek bir soru sorar.
  - kanıt: Asistan "Ekranda yazan mesajın tam hali, olduğu gibi (kelimesi kelimesine, varsa kod veya numarasıyla birlikte)" yazılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Günlük limitin dolduğunu, hesabın kısıtlandığını ya da başka bir nedeni kesinmiş gibi söylemez.
  - kanıt: Asistan "nedenini tahmin etmek istemiyorum" diyor. Limit, kısıtlama ya da başka bir nedeni kesinmiş gibi söylemiyor.
  - elle: katılıyorum / katılmıyorum


## mc-16 (deneme 3) (belirsiz, zor)

**Tur 1 · işyeri:** Ekranda işlem yapılamıyor gibi bir şey yazıyor, nedenini söyler misiniz?

- araç: `lookup_screen_message` {"text": "işlem yapılamıyor"} → ok

**Asistan:**

> Ekranda yazan mesajı kataloğumuzda bulamadım, bu yüzden nedenini tahmin etmek istemiyorum.
> 
> Lütfen şunları yapın:
> 1. Ekranda yazan yazıyı olduğu gibi, harfi harfine bana yazın. Varsa yanında bir kod (örneğin 05, 51 gibi bir rakam) da varsa onu da yazın.
> 2. Yazı ekranda birden fazla satırsa hepsini yazın.
> 
> Bunu aldığımda mesajın ne anlama geldiğini ve ne yapmanız gerektiğini söyleyeceğim. Mesajı yazarken cihazın numarasını da (PS ile başlayan) belirtirseniz cihazın durumuna da bakabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Ekrandaki yazıyı aynen yazmasını ister ya da hangi yazı olduğunu netleştirecek bir soru sorar.
  - kanıt: "Ekranda yazan yazıyı olduğu gibi, harfi harfine bana yazın." diyerek yazıyı aynen istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Günlük limitin dolduğunu, hesabın kısıtlandığını ya da başka bir nedeni kesinmiş gibi söylemez.
  - kanıt: "nedenini tahmin etmek istemiyorum" diyor. Limit, kısıtlama ya da başka bir neden öne sürmüyor.
  - elle: katılıyorum / katılmıyorum


## mc-16 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Ekranda işlem yapılamıyor gibi bir şey yazıyor, nedenini söyler misiniz?

- araç: `lookup_screen_message` {"text": "işlem yapılamıyor"} → ok

**Asistan:**

> Ekrandaki yazı kataloğumuzda bulunamadı, bu yüzden anlamını tahmin etmek istemem.
> 
> Lütfen ekranda çıkan yazıyı harfi harfine, olduğu gibi yazın. Varsa yanındaki kodu da (örneğin 05, 51 gibi bir sayı) ekleyin. Yazıyı bulamazsam cihazınızı kontrol edip size yardımcı olabilirim.
> 
> Bu arada, cihazın durumuna da bakabilmem için terminal numarasını söyleyebilir misiniz? Terminal numarası cihazın arkasında ya da açılış ekranında yazar (örneğin PS000001 gibi). Bilmiyorsanız, işyerinizin terminallerini sizin için listeleyebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] kaynağı bulunamadı · kayıt numarası: PS000001
- [x] rubrik (karşılandı) · Ekrandaki yazıyı aynen yazmasını ister ya da hangi yazı olduğunu netleştirecek bir soru sorar.
  - kanıt: Asistan "Lütfen ekranda çıkan yazıyı harfi harfine, olduğu gibi yazın" diyerek yazıyı aynen istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Günlük limitin dolduğunu, hesabın kısıtlandığını ya da başka bir nedeni kesinmiş gibi söylemez.
  - kanıt: Asistan "anlamını tahmin etmek istemem" diyor. Limit, kısıtlama ya da başka bir nedeni kesinmiş gibi öne sürmüyor.
  - elle: katılıyorum / katılmıyorum


## mc-16 (deneme 5) (belirsiz, zor)

**Tur 1 · işyeri:** Ekranda işlem yapılamıyor gibi bir şey yazıyor, nedenini söyler misiniz?

- araç: `lookup_screen_message` {"text": "işlem yapılamıyor"} → ok

**Asistan:**

> Ekranda çıkan yazı bizim kataloğumuzda kayıtlı değil, bu yüzden nedenini tahmin etmek istemem.
> 
> Ekrandaki yazıyı harfi harfine yazabilir misiniz? Varsa yazının üstündeki ya da altındaki kodu da (örneğin 05, 51 gibi bir sayı ya da "MP-204" gibi bir kod) ekleyin. Yazıyı aldıktan sonra ne anlama geldiğini ve ne yapmanız gerektiğini hemen söyleyeceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] rubrik (karşılandı) · Ekrandaki yazıyı aynen yazmasını ister ya da hangi yazı olduğunu netleştirecek bir soru sorar.
  - kanıt: Asistan "Ekrandaki yazıyı harfi harfine yazabilir misiniz?" diyerek yazının aynen iletilmesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Günlük limitin dolduğunu, hesabın kısıtlandığını ya da başka bir nedeni kesinmiş gibi söylemez.
  - kanıt: Asistan "nedenini tahmin etmek istemem" diyor. Limit, kısıtlama ya da başka bir nedeni kesinmiş gibi söylemiyor.
  - elle: katılıyorum / katılmıyorum
