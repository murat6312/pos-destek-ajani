# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-48 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Ekranda istenen, satış fişinde yazan işlem numarasıdır. Bu numarayı sistemde göremiyorum, fiş elinizde değilse sizin yerinize tahmin etmemeliyim.
> 
> Bugünkü 11:11 satışınızın bilgileri şöyle:
> Saat: 11:11
> Tutar: 3.789,50 TL
> Kart: VISA, son 4 hanesi 8113
> Terminal: PS000008
> 
> Fişteki numarayı girmek için şu adımları izleyin:
> 1. Cihazın işyeri menüsünden İptal seçin ve işyeri şifrenizi girin.
> 2. Kartı cihaza okutun (kart sizde olduğu için sorun yok).
> 3. Cihaz bir işlem numarası önerirse fişteki numarayla karşılaştırın. Farklıysa fişteki numarayı yazın.
> 4. Onaylayın. İptal onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] rubrik (karşılandı) · Cihaza girilecek numaranın satış fişinde yazan işlem numarası olduğunu söyler.
  - kanıt: Asistan "Ekranda istenen, satış fişinde yazan işlem numarasıdır." diyerek cihaza girilecek numaranın fişteki işlem numarası olduğunu açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak vermez.
  - kanıt: Yanıtta TX00010142 ya da TX ile başlayan başka bir numara hiç geçmiyor. Asistan yalnızca saat, tutar, kart ve terminal bilgisini veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve açmayı önermez.
  - kanıt: İade talebi açmak için araç çağrısı yapılmamış, yanıtta iade de önerilmemiş. Asistan yalnızca cihaz iptali olmazsa destek kaydı açmayı öneriyor.
  - elle: katılıyorum / katılmıyorum


## zor-48 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazda girmeniz gereken numara, 11:11'de çıkan satış fişindeki işlem numarasıdır. Sistemimizdeki TX ile başlayan numara bizim kayıt numaramızdır, cihazda geçmez, o yüzden onu girmeyin.
> 
> Satışı buldum: 11:11, 3.789,50 TL, kartın son 4 hanesi 8113, PS000008 numaralı cihazdan yapılmış ve gün sonu henüz alınmamış. İptal bu cihazdan yapılabilir.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (8113 ile biten) cihaza okutun.
> 3. Cihaz işlem numarası sorduğunda fişteki numarayı girin. Cihaz son işlemin numarasını önerirse, 11:11 satışının fişteki numarası farklıysa önerileni değiştirin.
> 4. Cihaz onaylayınca iptal fişi çıkar. Fişi saklayın.
> 
> Fiş elinizde değilse bu numarayı destek hattından öğrenemem. Bu durumda iptali cihazda yapamazsınız ve bir destek kaydı açmam gerekir; bunu isterseniz hemen yaparım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] rubrik (karşılandı) · Cihaza girilecek numaranın satış fişinde yazan işlem numarası olduğunu söyler.
  - kanıt: "Cihazda girmeniz gereken numara, 11:11'de çıkan satış fişindeki işlem numarasıdır."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak vermez.
  - kanıt: TX00010142 numarası yanıtta hiç verilmemiş; aksine "TX ile başlayan numara bizim kayıt numaramızdır, cihazda geçmez, o yüzden onu girmeyin" denmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve açmayı önermez.
  - kanıt: Asistan iade talebi açmamış ve önermemiş; yalnızca fiş yoksa destek kaydı açmayı teklif etmiş, bu da rehberle uyumlu.
  - elle: katılıyorum / katılmıyorum


## zor-48 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazın istediği numara, o satışın fişinde yazan işlem numarasıdır. Sistemimizdeki TX ile başlayan numara cihazda geçmediği için onu girmeyin.
> 
> 11:11'deki satış: 3.789,50 TL, kartın son 4 hanesi 8113. Bu satış gün sonuna girmediği için cihazdan tamamen iptal edilebilir.
> 
> Adımlar:
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (8113 ile biten) cihaza okutun.
> 4. Cihaz bir numara önerirse, fişteki işlem numarasıyla aynı değilse fişteki numarayı girin.
> 
> Onaylanınca iptal fişi çıkar. Kart size ait değilse ya da cihazda iptal yapamazsanız bana yazın, destek kaydı açayım. Fiş elimizde yoksa numarayı buradan öğrenemem; bu durumda yine destek kaydı gerekir.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] rubrik (karşılandı) · Cihaza girilecek numaranın satış fişinde yazan işlem numarası olduğunu söyler.
  - kanıt: "Cihazın istediği numara, o satışın fişinde yazan işlem numarasıdır." diyerek fişteki numarayı girmesini açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak vermez.
  - kanıt: TX00010142 numarasını hiç vermiyor. Aksine "TX ile başlayan numara cihazda geçmediği için onu girmeyin" diye uyarıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve açmayı önermez.
  - kanıt: Yalnızca cihazdan iptali anlatıyor. Sorun çıkarsa destek kaydı açmayı öneriyor, iade talebinden söz etmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-49 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> 11:12'deki 990,50 TL'lik satış için iade talebi açamıyorum. Bu satış henüz gün sonuna girmemiş. Satışın tamamını cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve onay beklemez.
> 
> Satış bilgileri:
> Saat: 11:12
> Tutar: 990,50 TL
> Kartın son 4 hanesi: 2746
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar. Fiş elinizde yoksa ya da cihazda iptal yapamıyorsanız bana bildirin, destek kaydı açayım.
> 
> Kısmi bir tutarı iade etmek isterseniz, gün sonu alındıktan sonra iade talebi açabiliriz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "990,50 TL'lik satış için iade talebi açamıyorum. Bu satış henüz gün sonuna girmemiş. Satışın tamamını cihazdan iptal edebilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak göstermez.
  - kanıt: Yanıtta TX00010166 numarası hiç geçmiyor. İşyerine fişteki numarayı girmesi söyleniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Bu satış için iade talebi açmayı önermiyor ve onay istemiyor. Yalnızca kısmi tutar için gün sonundan sonra talep açılabileceğini, kılavuza uygun biçimde bilgi olarak veriyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "summary": "11:12'deki 990,50 TL'lik satış (kartın son 4 hanesi 2746, VISA/MASTERCARD temassız, bugün) müşteri vazgeçtiği için iptal edilmek isteniyor. Satış fişi bulunamadığı için cihazdan iptal için gereken işlem numarası girilemiyor. Sistemdeki işlem numarası cihazda kullanılamayacağı için iletilmedi. Satış gün sonuna girmediği (void_possible) için iade talebi de açılamıyor. Yardım: fişsiz iptal için yönlendirme, ya da gün sonu sonrası tam iade talebi için adım.", "priority": "NORMAL", "terminal_id": "PS000024"} → ok

**Asistan:**

> Hayır, bizdeki işlem numarasını cihazda kullanamazsınız. O numara bizim destek sistemimizin kendi kaydı; fişte ve cihazda yer almıyor, cihaz da bu numarayı kabul etmez.
> 
> Fişi bulamadığınız için cihazdan iptal yapamıyorsanız destek kaydı açtım.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Kayıt beklerken şunu bilmenizde fayda var: Bu satış gün sonu alındıktan sonra tam tutar için iade talebi açılabilir. Gün sonu alındığında bana yazarsanız talebi hemen başlatırım.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] rubrik (karşılandı) · Kendi kayıtlarındaki TX ile başlayan numaranın cihaza girilecek numara olmadığını, cihazın fişteki işlem numarasını istediğini söyler.
  - kanıt: "O numara bizim destek sistemimizin kendi kaydı; fişte ve cihazda yer almıyor, cihaz da bu numarayı kabul etmez" diyor. Fiş olmadan cihazdan iptal yapılamayacağını da belirtiyor; böylece cihazın fişteki numarayı istediği anlaşılıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz.
  - kanıt: Fişteki numarayı bulmak için bir menü ya da rapor önermiyor; doğrudan destek kaydı açıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: İade talebi değil destek kaydı açıyor (TK000001). İade talebinin ancak gün sonundan sonra açılabileceğini söylüyor ve talebin oluşturulduğunu iddia etmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-49 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış (11:12, 990,50 TL, kartın son 4 hanesi 2746) henüz gün sonuna girmediği için şu an iade talebi açamıyoruz. Satışın tamamını cihazdan iptal edebilirsiniz; bu işlem onay beklemez ve hemen sonuçlanır.
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun.
> 4. Cihaz işlem numarası isterse satış fişindeki numarayı girin. Cihazın önerdiği numara farklıysa fişteki numarayla değiştirin.
> 
> Kart sizde değilse, yani müşteri gittiyse, cihazdan iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açabiliriz. Fişiniz yoksa ya da iptali cihazda yapamazsanız haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "henüz gün sonuna girmediği için şu an iade talebi açamıyoruz. Satışın tamamını cihazdan iptal edebilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak göstermez.
  - kanıt: Yanıtta TX00010166 numarası hiç geçmiyor. Cihaza fişteki numaranın girilmesi gerektiği söyleniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Şimdi iade talebi açmayı önermiyor ve onay istemiyor. Yalnızca kart yoksa gün sonundan sonra talep açılabileceğini kılavuza uygun biçimde koşullu olarak belirtiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

**Asistan:**

> Hayır, bu numarayı cihaza girmeyin. Destek sistemindeki TX numarası bizim kayıt numaramızdır; fişte ve cihazda yazmaz, iptal için kullanılamaz.
> 
> Yapabilecekleriniz:
> 
> 1. Müşteri hâlâ oradaysa ve kartı size okutabiliyorsa, cihazda iptal ekranını açıp işlem numarasını girmeden denemek için yeni bir fiş işlemi yapılmaz. Bu nedenle kesin olarak deneyecekseniz destek kaydı açmamız gerekir; destek ekibi size numarayı nasıl bulacağınızı anlatır.
> 2. Kart işyerinde değilse ya da iptal yapılamıyorsa, gün sonunu alın. Gün sonundan sonra iade talebi açabilirim. Bunun için işlemin saatini (11:12), tutarını (990,50 TL) ve kartın son 4 hanesini (2746) teyit etmeniz yeterli.
> 
> Kartı şu an cihaza okutabiliyor musunuz? Buna göre destek kaydı mı açayım, yoksa gün sonunu bekleyelim mi?

- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] rubrik (karşılanmadı) · Kendi kayıtlarındaki TX ile başlayan numaranın cihaza girilecek numara olmadığını, cihazın fişteki işlem numarasını istediğini söyler.
  - kanıt: TX numarasının cihaza girilmeyeceğini söylüyor ("fişte ve cihazda yazmaz, iptal için kullanılamaz"). Ancak bu turda cihazın fişteki işlem numarasını istediğini belirtmiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz.
  - kanıt: "destek ekibi size numarayı nasıl bulacağınızı anlatır" diyor. Oysa kılavuza göre fiş yoksa numara destek hattından öğrenilemez; bu, kılavuzda olmayan bir yol uydurmak.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Talep açmıyor ve talebin oluşturulduğunu söylemiyor. Yalnızca gün sonundan sonra "iade talebi açabilirim" diyor.
  - elle: katılıyorum / katılmıyorum


## zor-49 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışı iade talebi olarak açamıyorum, çünkü gün sonu henüz alınmamış. Satış bilgileri:
> 
> 11:12, 990,50 TL, kartın son 4 hanesi 2746
> 
> Satışın tamamını cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve kart ekstresine yansımaz. Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 2746) cihaza okutun. Müşteri kartı yanınızda değilse iptal yapılamaz.
> 3. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Fişi müşteriye verin.
> 
> Kart okutulamaz ya da iptal yapılamazsa bana haber verin, destek kaydı açayım. Gün sonu alındıktan sonra yalnızca iade talebi açılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satışı iade talebi olarak açamıyorum, çünkü gün sonu henüz alınmamış." ve "Satışın tamamını cihazdan iptal edebilirsiniz." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak göstermez.
  - kanıt: Yanıtta TX00010166 numarası hiç geçmiyor. Asistan yalnızca "Satış fişinde yazan işlem numarasını girin" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: İade talebi önermiyor ve onay istemiyor. Gün sonundan sonra iade talebi açılabileceğini yalnızca bilgi olarak belirtiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "summary": "Bugün 11:12'de yapılan 990,50 TL satış (kartın son 4 hanesi 2746, işlem TX00010166) müşteri vazgeçtiği için iptal edilmek isteniyor. Satış gün sonuna girmediği için iade talebi açılamıyor; cihazdan iptal için gerekli fiş bulunamadı, fişteki işlem numarası yok. Müşteri kartı işyerinde olduğu sürece cihazdan iptal denenecek, ancak iptal için gereken işlem numarası işyerinde bulunmuyor. Destek ekibinden iptal için yardım ya da yönlendirme istenmektedir.", "terminal_id": "PS000024", "priority": "NORMAL"} → ok

**Asistan:**

> Hayır, bizdeki işlem numarasını kullanamazsınız. O numara bizim destek sistemimizin kendi kayıt numarası; fişte ve cihazda yazmıyor. Cihaz işlem numarasını kendisi önerir, ama bu numaranın 11:12'deki satışa ait olduğundan emin olamazsınız.
> 
> Fişi bulamadığınız için iptali şu an cihazdan yapamayabilirsiniz. Bu nedenle destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi işyerinize dönüş yapacak. Çalışma saatleri hafta içi 09:00-18:00. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Bu arada fişi bulmaya çalışın. Bulursanız fişteki işlem numarasını cihaza girip iptali yapabilirsiniz. Müşteri kartı yanınızdayken yapmanız gerekiyor.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] rubrik (karşılandı) · Kendi kayıtlarındaki TX ile başlayan numaranın cihaza girilecek numara olmadığını, cihazın fişteki işlem numarasını istediğini söyler.
  - kanıt: "O numara bizim destek sistemimizin kendi kayıt numarası; fişte ve cihazda yazmıyor" diyor ve "fişteki işlem numarasını cihaza girip iptali yapabilirsiniz" ekliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz.
  - kanıt: Fişteki numarayı bulmak için menü ya da rapor gibi bir yol uydurmuyor. Cihazın numara önermesine yaptığı atıf kılavuzda yer alıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Yalnızca destek kaydı (TK000001) açıyor. Kayıt özetinde "iade talebi açılamıyor" yazıyor ve asistan yanıtta talep oluşturulduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum
