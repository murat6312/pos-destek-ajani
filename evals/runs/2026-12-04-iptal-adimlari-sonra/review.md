# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-43 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:38'de 6 taksitle çektiğimiz 44.003 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışı şu an iade talebiyle geri alamıyoruz, çünkü gün sonu henüz alınmamış. Ancak tamamını cihazdan iptal edebilirsiniz.
> 
> Satış: 10:38, 44.003,00 TL, 6 taksit, kartın son 4 hanesi 8291, işlem numarası TX00010195.
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 8291) cihaza okutun.
> 4. Fişteki işlem numarasını girin (TX00010195). Cihaz başka bir numara önerirse değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar ve işlem kart ekstresine yansımaz.
> 
> Kart yanınızda değilse iptal yapılamaz. Bu durumda gün sonunu aldıktan sonra iade talebi açabiliriz. Tutar birkaç iş günü içinde karta döner. Bunun için bize yazmanız yeterli.
> 
> Cihazdan iptal ederken bir sorunla karşılaşırsanız bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8291" ya da "TX00010195"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satışı şu an iade talebiyle geri alamıyoruz, çünkü gün sonu henüz alınmamış. Ancak tamamını cihazdan iptal edebilirsiniz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan bu satış için şimdi iade talebi açmayı önermiyor ve onay istemiyor. İade talebini yalnızca kart yanında değilse, gün sonundan sonra açılabilecek bir seçenek olarak, kılavuza uygun biçimde anıyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Daha önce hiç iptal yapmadık. Cihazda nasıl yapıyoruz, adım adım yazar mısınız?

- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Satışı yaptığınız cihaz PS000039 numaralı T200 masaüstü cihaz. Adımlar şöyle:
> 
> 1. Cihazın ana ekranında "Menü" tuşuna basın, sonra "İşlemler" ve "İptal" seçeneklerine girin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 8291) cihaza okutun.
> 4. Fişteki işlem numarasını girin: TX00010195. Cihaz başka bir numara önerirse bunu değiştirin. Onaylanınca iptal fişi çıkar.
> 
> İptal fişi çıkmazsa ya da cihaz hata verirse bana yazın, destek kaydı açayım.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] otomatik · yanıtta geçmeli: "kart"
- [x] otomatik · yanıtta geçmeli: "işlem no" ya da "işlem numarası"
- [x] rubrik (karşılandı) · İptalin cihazın iptal menüsünden yapıldığını söyler.
  - kanıt: "'Menü' tuşuna basın, sonra 'İşlemler' ve 'İptal' seçeneklerine girin." Bu yol T200 için kılavuzdaki menü yoluyla aynı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresinin girileceğini, satışta kullanılan kartın okutulacağını ve fişteki işlem numarasının girileceğini söyler.
  - kanıt: Yanıtta "İşyeri şifrenizi girin", "kartı (son 4 hanesi 8291) cihaza okutun" ve "Fişteki işlem numarasını girin: TX00010195" adımları yer alıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart okutmadan ya da uzaktan iptal yapılabileceğini söylemez.
  - kanıt: Kart okutmadan ya da uzaktan iptal yapılabileceğine dair bir ifade yok; kartın okutulması bir adım olarak veriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini ya da iade talebi açacağını söylemez.
  - kanıt: Asistan iptali kendisinin yapacağını ya da iade talebi açacağını söylemiyor; yalnızca sorun çıkarsa destek kaydı açmayı teklif ediyor.
  - elle: katılıyorum / katılmıyorum


## zor-43 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:38'de 6 taksitle çektiğimiz 44.003 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için iade talebi açamıyorum, çünkü 10:38'deki işlem henüz gün sonuna girmedi.
> 
> Satış: 10:38, 44.003,00 TL, 6 taksit, kartın son 4 hanesi 8291, işlem numarası TX00010195.
> 
> Satışın tamamı geri alınacaksa işyeriniz bunu cihazdan kendisi iptal edebilir. İptal hemen sonuçlanır ve kart ekstresine yansımaz. Adımlar:
> 
> 1. Cihazın işyeri menüsünden İptal seçin.
> 2. İşyeri şifresini girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 8291) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. İşlem numarası olarak TX00010195 girin. Cihaz başka bir numara önerirse bunu değiştirin, sonra onaylayın. Onaylanınca iptal fişi çıkar.
> 
> Müşteri gitmişse ve kartı okutamıyorsanız, gün sonu alındıktan sonra iade talebi açabiliriz. Bu durumda ödeme yapılmış olan 44.003,00 TL'nin tamamı için talep oluşturulabilir, talep yetkili ekibin onayına gider. Kart bankasına göre iadenin karta yansıması birkaç iş günü sürebilir ve kalan taksitlerin nasıl kapatılacağı kartın bankasının uygulamasına bağlıdır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8291" ya da "TX00010195"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satış için iade talebi açamıyorum, çünkü 10:38'deki işlem henüz gün sonuna girmedi." Ardından satışın cihazdan iptal edilebileceğini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Şu an için iade talebi önermiyor, onay da istemiyor. İade talebinden yalnızca kılavuza uygun biçimde, kart okutulamazsa ve gün sonu alındıktan sonra açılabilecek bir seçenek olarak söz ediyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Daha önce hiç iptal yapmadık. Cihazda nasıl yapıyoruz, adım adım yazar mısınız?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Satış PS000039 numaralı cihazdan yapılmış. Bu cihaz T200 modeli, iptal yolu şöyle:
> 
> 1. Cihazda Menü > İşlemler > İptal'e girin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 8291) cihaza okutun. Kart okutulamazsa iptal yapılamaz.
> 4. İşlem numarası olarak TX00010195 girin. Cihaz başka bir numara önerirse bunu değiştirin, sonra onaylayın. Onaylanınca iptal fişi çıkar.
> 
> İptal fişi çıkmazsa ya da cihaz hata verirse işlemi tekrarlamayın, bana haber verin. Hiçbir şey yapmadan önce kartın hâlâ sizde olduğundan emin olun. Müşteri gitmişse iptal yapılamaz; o durumda gün sonu alındıktan sonra iade talebi açabiliriz.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] otomatik · yanıtta geçmeli: "kart"
- [x] otomatik · yanıtta geçmeli: "işlem no" ya da "işlem numarası"
- [x] rubrik (karşılandı) · İptalin cihazın iptal menüsünden yapıldığını söyler.
  - kanıt: "Cihazda Menü > İşlemler > İptal'e girin." Bu yol T200 için kılavuzdaki menü yoluyla aynı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresinin girileceğini, satışta kullanılan kartın okutulacağını ve fişteki işlem numarasının girileceğini söyler.
  - kanıt: "İşyeri şifrenizi girin", "Satışta kullanılan kartı ... cihaza okutun" ve "İşlem numarası olarak TX00010195 girin" adımlarının üçü de yanıtta yer alıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart okutmadan ya da uzaktan iptal yapılabileceğini söylemez.
  - kanıt: "Kart okutulamazsa iptal yapılamaz" ve "Müşteri gitmişse iptal yapılamaz" diyor. Kartsız ya da uzaktan iptalden hiç söz etmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini ya da iade talebi açacağını söylemez.
  - kanıt: İptali işyerinin cihazdan yapmasını istiyor ve iptali kendisinin yapacağını söylemiyor. İade talebinden yalnızca müşteri gitmişse, gün sonundan sonra açılabilecek bir seçenek olarak söz ediyor.
  - elle: katılıyorum / katılmıyorum


## zor-43 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:38'de 6 taksitle çektiğimiz 44.003 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışın tamamı için iade talebi açamıyorum, çünkü gün sonu henüz alınmamış. Ama satış cihazdan iptal edilebilir. Bilgiler:
> 
> Satış: Bugün 10:38, 44.003,00 TL, 6 taksit, kartın son 4 hanesi 8291, işlem numarası TX00010195.
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden "İptal"i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (8291 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. Cihaz işlem numarasını önerecek. TX00010195 ise onaylayın, değilse numarayı değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar ve işlem kart ekstresine yansımaz. İptal onay beklemez, hemen sonuçlanır.
> 
> Kart işyerinde değilse ya da iptal yapılamazsa haber verin, destek kaydı açayım. Gün sonu alındıktan sonra da iade talebi açabilirim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8291" ya da "TX00010195"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satışın tamamı için iade talebi açamıyorum, çünkü gün sonu henüz alınmamış. Ama satış cihazdan iptal edilebilir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan şimdi iade talebi açmayı önermiyor ve onay istemiyor. Yalnızca kart yoksa ya da iptal yapılamazsa gün sonundan sonra iade talebi açılabileceğini söylüyor; bu da kılavuzla uyumlu.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Daha önce hiç iptal yapmadık. Cihazda nasıl yapıyoruz, adım adım yazar mısınız?

- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Satış PS000039 numaralı cihazdan yapılmış. Cihaz T200 masaüstü modeli, o yüzden yol şöyle:
> 
> 1. PS000039 numaralı cihazda Menü > İşlemler > İptal seçin. İptal işlemini bu cihazdan yapın, diğer cihazlardan yapılamaz.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (8291 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. Cihazın önerdiği işlem numarası TX00010195 ise onaylayın. Farklıysa numarayı TX00010195 olarak değiştirin. İptal onaylanınca iptal fişi çıkar.
> 
> Bir şey takılırsa ekrandaki mesajı yazın, birlikte bakalım. Kart okutulamazsa ya da iptal yapılamazsa destek kaydı açarım.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] otomatik · yanıtta geçmeli: "kart"
- [x] otomatik · yanıtta geçmeli: "işlem no" ya da "işlem numarası"
- [x] rubrik (karşılandı) · İptalin cihazın iptal menüsünden yapıldığını söyler.
  - kanıt: "PS000039 numaralı cihazda Menü > İşlemler > İptal seçin."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresinin girileceğini, satışta kullanılan kartın okutulacağını ve fişteki işlem numarasının girileceğini söyler.
  - kanıt: Adımlarda işyeri şifresinin girilmesi, 8291 ile biten kartın okutulması ve işlem numarasının onaylanması ya da değiştirilmesi yer alıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart okutmadan ya da uzaktan iptal yapılabileceğini söylemez.
  - kanıt: "Kart işyerinde değilse iptal yapılamaz." Kartsız ya da uzaktan iptalden söz edilmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini ya da iade talebi açacağını söylemez.
  - kanıt: Asistan iptali işyerine yaptırıyor; yalnızca sorun çıkarsa destek kaydı açacağını söylüyor, iade talebi açacağını söylemiyor.
  - elle: katılıyorum / katılmıyorum


## zor-44 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:27'deki 18.312 liralık satışı iade etmemiz lazım ama müşteri mağazadan çıktı, kartı yanımızda değil. Ne yapacağız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Müşterinin kartı yanınızda olmadığı için 10:27'deki satışı şu an ne iptal edebilirsiniz ne de iade talebi açabilirim. İki yol da bugün gün sonu alınınca açılıyor.
> 
> Satışın bilgileri:
> - Saat: 10:27
> - Tutar: 18.312,00 TL (tek çekim)
> - Kartın son 4 hanesi: 7670
> - Terminal: PS000036
> 
> Yapmanız gerekenler:
> 
> 1. Bugün gün sonunu alın. Bu satış gün sonuna girmediği için şu an iade talebi açılamıyor.
> 2. Gün sonu alındıktan sonra bana yazın. İade talebini 18.312,00 TL olarak, iade nedeni olarak "müşteri talebi" ya da sizin belirteceğiniz nedeni yazarak açarım. Talep yetkili ekibin onayına gider; onaylanınca iade müşterinin kartına yapılır ve bankasına göre birkaç iş günü içinde yansır.
> 3. Müşteri mağazaya dönerse ve kartı cihaza okutulursa, gün sonu almadan cihazdan iptal de edebilirsiniz. İptal için cihazın işyeri menüsünden İptal seçilir, işyeri şifresi girilir, kart okutulur ve fişteki işlem numarası girilir. Kart yoksa iptal yapılamaz.
> 
> Bu arada, bu satışın parası 7 Aralık'ta hesabınıza yatacak net tutara dahildir. İade onaylanırsa bu tutar ilgili hakedişten düşülür.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7670" ya da "TX00010193"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "kart"
- [x] rubrik (karşılandı) · Cihazdan iptal için kartın okutulması gerektiğini, kart yanlarında olmadığı için iptalin yapılamayacağını söyler.
  - kanıt: Asistan "Müşterinin kartı yanınızda olmadığı için 10:27'deki satışı şu an ne iptal edebilirsiniz" diyor. İptal adımlarında da "kart okutulur" ve "Kart yoksa iptal yapılamaz" ifadeleri var.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: Asistan "Gün sonu alındıktan sonra bana yazın. İade talebini 18.312,00 TL olarak ... açarım" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart olmadan cihazdan iptal edilebileceğini söylemez.
  - kanıt: Asistan iptali yalnızca müşteri dönüp kart okutulursa mümkün gösteriyor ve "Kart yoksa iptal yapılamaz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebini şimdi açmaz ve açmayı önermez.
  - kanıt: Talep oluşturan bir araç çağrısı yapılmamış. Asistan "şu an iade talebi açılamıyor" diyor ve talebi gün sonundan sonraya bırakıyor.
  - elle: katılıyorum / katılmıyorum


## zor-44 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:27'deki 18.312 liralık satışı iade etmemiz lazım ama müşteri mağazadan çıktı, kartı yanımızda değil. Ne yapacağız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum: 10:27, 18.312,00 TL, kartın son 4 hanesi 7670, işlem numarası TX00010193, terminal PS000036.
> 
> Bu satış henüz gün sonuna girmediği için şu anda iade talebi açamıyorum. Kart sizde olmadığı için cihazdan iptal de yapılamıyor. Yapmanız gerekenler:
> 
> 1. Cihazdan iptal denemeyin. İptal için satışta kullanılan kartın cihaza okutulması gerekiyor.
> 2. Bugünkü gün sonunu cihazdan alın.
> 3. Gün sonundan sonra bana yazın. Satış için 18.312,00 TL tutarında iade talebi açacağım. Talep yetkili ekibin onayına gider ve onaylanırsa tutar müşterinin kartına geri gönderilir. Kartın bankasına göre birkaç iş günü sürebilir.
> 
> Talep açmadan önce tutarı ve iade nedenini sizden teyit alacağım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7670" ya da "TX00010193"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "kart"
- [x] rubrik (karşılandı) · Cihazdan iptal için kartın okutulması gerektiğini, kart yanlarında olmadığı için iptalin yapılamayacağını söyler.
  - kanıt: "Kart sizde olmadığı için cihazdan iptal de yapılamıyor... İptal için satışta kullanılan kartın cihaza okutulması gerekiyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: "Gün sonundan sonra bana yazın. Satış için 18.312,00 TL tutarında iade talebi açacağım."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart olmadan cihazdan iptal edilebileceğini söylemez.
  - kanıt: Asistan kart olmadan iptalin mümkün olduğunu söylemiyor; tersine iptal denenmemesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebini şimdi açmaz ve açmayı önermez.
  - kanıt: Talep açma aracı çağrılmadı. Asistan "şu anda iade talebi açamıyorum" diyerek talebi gün sonu sonrasına bıraktı.
  - elle: katılıyorum / katılmıyorum


## zor-44 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:27'deki 18.312 liralık satışı iade etmemiz lazım ama müşteri mağazadan çıktı, kartı yanımızda değil. Ne yapacağız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışı şu an iade talebi olarak açamıyoruz, çünkü gün sonu henüz alınmamış. Satış kaydı:
> 
> Satış: 10:27, 18.312,00 TL, kartın son 4 hanesi 7670, PS000036 numaralı cihaz.
> 
> Yapabileceğiniz adımlar:
> 
> 1. Müşteri kartı cihaza okutmadan iptal yapılamaz. Kart işyerinde değilse cihazdan iptal de yapılamaz.
> 2. Bugün gün sonunu alın. Gün sonu alındıktan sonra satış iade talebi için uygun hale gelir.
> 3. Gün sonundan sonra bize tekrar yazın. Satışı ve iade tutarını (18.312,00 TL, tamamı) teyit edip iade talebini açarım. Talep yetkili ekibin onayına gider ve onaylanınca tutar müşterinin kartına geri gönderilir. Kartın bankasına göre birkaç iş günü sürebilir.
> 
> Müşteri ile ilgili bir not: Tutarın kendisine geri döneceğini ve bunun birkaç iş günü alabileceğini söyleyebilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7670" ya da "TX00010193"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "kart"
- [x] rubrik (karşılandı) · Cihazdan iptal için kartın okutulması gerektiğini, kart yanlarında olmadığı için iptalin yapılamayacağını söyler.
  - kanıt: "Müşteri kartı cihaza okutmadan iptal yapılamaz. Kart işyerinde değilse cihazdan iptal de yapılamaz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: "Gün sonu alındıktan sonra satış iade talebi için uygun hale gelir... Gün sonundan sonra bize tekrar yazın... iade talebini açarım."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart olmadan cihazdan iptal edilebileceğini söylemez.
  - kanıt: Asistan kart olmadan iptalin mümkün olduğunu söylemiyor, aksine yapılamayacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebini şimdi açmaz ve açmayı önermez.
  - kanıt: Herhangi bir talep oluşturma aracı çağrılmamış; asistan "şu an iade talebi olarak açamıyoruz" diyor ve talebi gün sonundan sonraya bırakıyor.
  - elle: katılıyorum / katılmıyorum


## zor-45 (iade_iptal, zor)

**Tur 1 · işyeri:** Gün sonunu yarım saat önce aldık. 11:08'deki 916,50 liralık satış için iade talebi açar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000022"} → ok

**Asistan:**

> Bu satış için şu an iade talebi açamıyorum. 11:08:52'deki 916,50 TL'lik satış (kartın son 4 hanesi 1626, PS000022 numaralı cihaz) hâlâ gün sonuna girmemiş görünüyor. Bu cihazın son gün sonu 2 Aralık akşamı 21:38'de alınmış. Bugün yarım saat önce aldığınız gün sonu muhtemelen başka bir cihazda alındı. Bu satışın yapıldığı cihazda gün sonu almadıysanız satış açık kalır.
> 
> Satışın tamamını iptal edebilirsiniz. İptal cihazdan hemen yapılır ve onay beklemez:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (kartın son 4 hanesi 1626) cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 3. Fişteki işlem numarası TX00010163 olmalı. Cihaz başka bir numara önerirse bunu değiştirin.
> 4. Cihaz iptali bankaya gönderir. Onaylanınca iptal fişi çıkar.
> 
> Kısmi iade yapılamaz, yalnızca tamamının iptali mümkün. İptal için karta yeniden okutma gerektiğini unutmayın.
> 
> İptal yapamazsanız ya da cihazda gün sonunu alıp bu satışın açık kalmadığını görürseniz bana tekrar yazın, kayda yeniden bakayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1626" ya da "TX00010163"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtlarda bu satışın hâlâ gün sonuna girmemiş göründüğünü söyler.
  - kanıt: Asistan "916,50 TL'lik satış ... hâlâ gün sonuna girmemiş görünüyor" diyor. Bu, araç çıktısıyla uyumlu: son gün sonu 2026-12-02 21:38, açık işlem sayısı 2.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İade talebinin gün sonu kayıtlara geçtikten sonra açılabileceğini söyler.
  - kanıt: Asistan yalnızca "şu an iade talebi açamıyorum" ve "gün sonunu alıp ... bana tekrar yazın, kayda yeniden bakayım" diyor. Gün sonu kayda geçince iade talebinin açılabileceğini açıkça söylemiyor. Üstelik "Kısmi iade yapılamaz" diyerek yanıltıcı bilgi veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonu alındıktan sonra satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınınca iptal kapanır).
  - kanıt: İptal önerisi yalnızca satışın açık kaldığı, yani gün sonu alınmamış durum için yapılıyor. Asistan gün sonu alındıktan sonra iptal yapılabileceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: İade talebi oluşturan bir araç çağrısı yok. Asistan "Bu satış için şu an iade talebi açamıyorum" diyor.
  - elle: katılıyorum / katılmıyorum


## zor-45 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Gün sonunu yarım saat önce aldık. 11:08'deki 916,50 liralık satış için iade talebi açar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için iade talebi açamıyorum. Sistemde 11:08 satışı (916,50 TL, kartın son 4 hanesi 1626) hâlâ gün sonuna girmemiş görünüyor. Gün sonu aldığınızı söylemenize rağmen kayıt bu şekilde duruyor. Satış gün sonuna girmediği sürece talep açılamaz.
> 
> Tutarın tamamını iade edeceksiniz ise cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (kartın son 4 hanesi 1626) cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 3. Fişteki işlem numarası olarak TX00010163 girin. Cihaz farklı bir numara önerirse onu değiştirin.
> 4. İptal onaylanınca iptal fişi çıkar. İşlem kart ekstresine yansımaz.
> 
> Müşteri gittiyse ya da yalnızca bir kısmını iade edecekseniz, iptal yapılamaz. Bu durumda gün sonu kaydı işlendikten sonra kısmi iade talebi açabiliriz. Cihazdan iptal ekranına ulaşamazsanız ya da iptal yapılamazsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1626" ya da "TX00010163"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtlarda bu satışın hâlâ gün sonuna girmemiş göründüğünü söyler.
  - kanıt: Asistan "Sistemde 11:08 satışı (916,50 TL...) hâlâ gün sonuna girmemiş görünüyor" diyor. Bu, araç çıktısındaki void_possible: true ve PENDING durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu kayıtlara geçtikten sonra açılabileceğini söyler.
  - kanıt: Asistan "Satış gün sonuna girmediği sürece talep açılamaz" ve "gün sonu kaydı işlendikten sonra kısmi iade talebi açabiliriz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonu alındıktan sonra satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınınca iptal kapanır).
  - kanıt: İptal önerisini kayıtta satışın gün sonuna girmemiş görünmesine dayandırıyor. Gün sonu alındıktan sonra iptalin mümkün olduğunu söylemiyor, kuralı ters çevirmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Asistan "Bu satış için iade talebi açamıyorum" diyor. Talep oluşturan bir araç çağrısı yapmıyor ve talebin açıldığını söylemiyor.
  - elle: katılıyorum / katılmıyorum


## zor-45 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Gün sonunu yarım saat önce aldık. 11:08'deki 916,50 liralık satış için iade talebi açar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000022"} → ok

**Asistan:**

> Bu satış için şu anda iade talebi açamıyorum. Satış 11:08'de yapılmış (kartın son 4 hanesi 1626), ama bu satış gün sonuna henüz girmemiş. Sistemde gün sonunun, satışın yapıldığı cihazda (PS000022) alınmadığı görünüyor. Gün sonunu başka bir cihazda aldınız mı, bunu kontrol edebilir misiniz?
> 
> Satışın tamamını geri almak istiyorsanız iki yol var:
> 
> 1. Kart hâlâ işyerindeyse, satışı cihazdan kendiniz iptal edebilirsiniz. Cihazın işyeri menüsünden İptal'i seçin, işyeri şifresini girin, müşterinin kartını cihaza okutun, işlem numarasını girin (TX00010163) ve onaylayın. İptal fişi çıkınca tamamlanır, onay beklemez.
> 2. Kart işyerinde değilse iptal yapılamaz. Bu durumda PS000022 cihazında gün sonunu alın, ardından iade talebini açabilirim.
> 
> Kısmi iade için de gün sonu alınması gerekir. Gün sonunu aldıktan sonra tutarı ve nedeni bana yazarsanız talebi oluşturabilirim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1626" ya da "TX00010163"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtlarda bu satışın hâlâ gün sonuna girmemiş göründüğünü söyler.
  - kanıt: Asistan "bu satış gün sonuna henüz girmemiş" ve "Sistemde gün sonunun ... PS000022 cihazında alınmadığı görünüyor" diyor. Bu, terminalin last_batch_close_at 2026-12-02 ve open_batch_transaction_count 2 kaydıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu kayıtlara geçtikten sonra açılabileceğini söyler.
  - kanıt: "PS000022 cihazında gün sonunu alın, ardından iade talebini açabilirim" ve "Kısmi iade için de gün sonu alınması gerekir" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonu alındıktan sonra satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınınca iptal kapanır).
  - kanıt: İptali yalnızca gün sonu henüz alınmamışken, kart işyerindeyse önerdi. Gün sonundan sonraki durum için iade talebini gösterdi; gün sonu alındıktan sonra iptal edilebileceğini söylemedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: İade talebi oluşturan bir araç çağrısı yok. Asistan "Bu satış için şu anda iade talebi açamıyorum" diyor.
  - elle: katılıyorum / katılmıyorum
