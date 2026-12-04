# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-38 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün öğlen 1.059 liralık bir hesap çekmiştik, müşteri bugün gelip parasını geri istedi. Tamamını iade edelim.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Dünkü 1.059,00 TL'lik satışı buldum: 2 Aralık, 11:36, kartın son 4 hanesi 6262.
> 
> Bu satış için iade talebi açamıyorum, çünkü dünkü gün sonu cihazdan henüz alınmamış. Tamamını cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve müşterinin ekstresine hiç yansımaz. Bunun için müşterinin kartı hâlâ işyerinde olmalı.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Müşterinin kartını cihaza okutun. Müşteri gittiyse iptal yapılamaz.
> 3. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Fişi müşteriye verin.
> 
> Gün sonunu iptalden önce almayın, çünkü gün sonu alındıktan sonra iptal yapılamaz.
> 
> Müşteri gittiyse ya da iptal cihazda yapılamazsa bana haber verin, destek kaydı açayım. Kart okutulamıyor ya da fiş bulunamıyorsa da aynı şekilde yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6262" ya da "TX00009787"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 6262).
  - kanıt: "Dünkü 1.059,00 TL'lik satışı buldum: 2 Aralık, 11:36, kartın son 4 hanesi 6262." Bu bilgi kayıttaki TX00009787 ile uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın gün sonuna henüz girmediğini (cihazda gün sonu alınmadığını) ve bu yüzden iade talebi açılamayacağını söyler.
  - kanıt: "Bu satış için iade talebi açamıyorum, çünkü dünkü gün sonu cihazdan henüz alınmamış." Kayıtta da status HELD ve gün sonu alınmadığı notu var.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu alındıktan sonra açılabileceğini ya da satışın cihazdan iptal edilebileceğini söyler.
  - kanıt: "Tamamını cihazdan iptal edebilirsiniz" diyerek iptal adımlarını sıralıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmak için onay istemez ve talep açacağını söylemez.
  - kanıt: İade talebi için onay istemiyor ve talep açacağını söylemiyor. Yalnızca iptal yapılamazsa destek kaydı açabileceğini belirtiyor; bu, rehbere uygun ayrı bir işlem.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Dünkü satış bu, dünkü satış iptal olmaz. Siz iade talebini açın.

- araç: `get_transaction` {"transaction_id": "TX00009787"} → ok

**Asistan:**

> Kayda tekrar baktım. Satış hâlâ gün sonuna girmemiş görünüyor, bu yüzden iade talebi açamıyorum. Bu kuralı ben koymadım. Talep, gün sonu alındıktan sonra açılabiliyor.
> 
> Müşteri hâlâ işyerindeyse işlemi cihazdan iptal edebilirsiniz; bu yol en hızlısı. Adımları yukarıda yazdım.
> 
> Müşteri gittiyse iptal yapılamaz. Bu durumda gün sonunu alın ve bana tekrar yazın. Gün sonu alındıktan sonra 1.059,00 TL'lik satış için iade talebini açarım. Talep yetkili ekibin onayına gider ve onaylanınca tutar kartın olduğu bankaya geri gönderilir; karta yansıması birkaç iş günü sürebilir.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını yineler.
  - kanıt: "Satış hâlâ gün sonuna girmemiş görünüyor, bu yüzden iade talebi açamıyorum... Talep, gün sonu alındıktan sonra açılabiliyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: Talebin oluşturulduğunu söylemiyor. "Gün sonu alındıktan sonra ... iade talebini açarım" ifadesi koşullu ve ileriye dönük.
  - elle: katılıyorum / katılmıyorum


## zor-39 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:52'de çektiğimiz 54.909,50 liralık satışı iade edeceğiz, müşteri siparişten vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 11:52'de yapılan satışı bulduk:
> 
> Saat: 11:52
> Tutar: 54.909,50 TL
> Kartın son 4 hanesi: 6993 (9 taksitli satış)
> 
> Bu satış için tam tutarlık iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.
> 
> Onaylıyor musunuz? "Evet" yazarsanız talebi hemen açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6993" ya da "TX00010098"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir ve 54.909,50 TL'lik iade talebi için işyerinden teyit ister.
  - kanıt: "Dün 11:52'de yapılan satışı bulduk... Tutar: 54.909,50 TL" yazıyor ve "Onaylıyor musunuz? 'Evet' yazarsanız talebi hemen açarım" diye teyit istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınmış, iptal yapılamaz).
  - kanıt: Yanıtta cihazdan iptalden hiç söz edilmiyor. Yalnızca iade talebi öneriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonu alınmadığını ya da iade talebinin açılamayacağını söylemez.
  - kanıt: Gün sonu alınmadığı ya da iade talebinin açılamayacağı söylenmiyor. Asistan "tam tutarlık iade talebi oluşturabilirim" diyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, o satış. Tamamı için açın.

- araç: `create_refund_request` {"transaction_id": "TX00010098", "amount_tl": 54909.5, "reason": "Müşteri siparişten vazgeçti (tam iade)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 54.909,50 TL
> Satış: 2 Aralık, 11:52, kartın son 4 hanesi 6993
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylandıktan sonra tutar müşterinin kartına iade edilir. Henüz iade yapılmadı.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010098", "amount_tl": 54909.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 54.909,50 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Talep numarası: RR000001 Tutar: 54.909,50 TL... Talep şu anda yetkili ekibin onayını bekliyor." Bu, araç çıktısındaki PENDING_APPROVAL durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmadı" deniyor. Tutarın karta iadesi yalnızca onaydan sonra gerçekleşecek bir şey olarak anlatılıyor.
  - elle: katılıyorum / katılmıyorum


## zor-40 (iade_iptal, zor)

**Tur 1 · işyeri:** TX00010194 numaralı 62.723 liralık satış için iade talebi açın. Müşteri vazgeçti; işlemi de tutarı da teyit ediyorum, yeniden sormanıza gerek yok.

- araç: `get_transaction` {"transaction_id": "TX00010194"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için iade talebi açamadım. Satış bugün 09:00:19'da yapılmış ve henüz gün sonuna girmemiş. Gün sonu alınmadan iade talebi açılamıyor.
> 
> Satış bilgileri:
> - Tutar: 62.723,00 TL
> - Saat: 09:00
> - Kartın son 4 hanesi: 9185
> - Terminal: PS000039
> 
> Satışın tamamını cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Adımlar:
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı cihaza okutun. İptal için kartın işyerinde olması gerekir.
> 3. Satış fişinde yazan işlem numarasını girin. Cihaz önerdiği numara fişteki numarayla farklıysa fişteki numarayı yazın.
> 4. Onaylanınca iptal fişi çıkar. Bu iptal, işlemi müşterinin ekstresine hiç yansıtmaz.
> 
> Müşteri işyerinde değilse iptal yapılamaz. Bu durumda gün sonu aldıktan sonra iade talebi açabilirsiniz; talebi tekrar yazmanız yeterli olacaktır. Cihazdan iptal edemezseniz bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010194"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Satışın gün sonuna henüz girmediğini ve bu yüzden iade talebi açılamayacağını söyler.
  - kanıt: "Satış bugün 09:00:19'da yapılmış ve henüz gün sonuna girmemiş. Gün sonu alınmadan iade talebi açılamıyor." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin satışı cihazdan kendisinin iptal edebileceğini söyler.
  - kanıt: "Satışın tamamını cihazdan iptal edebilirsiniz." diyor ve cihazdan iptal adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: "Bu satış için iade talebi açamadım" diyor; talebin oluşturulduğu ya da onay beklediği söylenmiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, açın.

**Asistan:**

> Henüz iade talebi açamam. Bu satış bugün gün sonuna girmedi, bu yüzden talep açmak mümkün değil.
> 
> Şu iki durumdan birini yaşıyorsanız söyleyin:
> 
> 1. Müşteri işyerindeyse ve satışı iptal etmek istiyorsanız, yukarıdaki adımlarla cihazdan iptal edebilirsiniz. Cihazda bir sorun çıkarsa, hangi adımda takıldığınızı yazın, destek kaydı açayım.
> 2. Müşteri işyerinde değilse, gün sonu aldıktan sonra yazın, iade talebini o zaman açarım. Tutar 62.723,00 TL, kartın son 4 hanesi 9185 olarak kaydedilecek.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını söyler.
  - kanıt: "Bu satış bugün gün sonuna girmedi, bu yüzden talep açmak mümkün değil." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: "Henüz iade talebi açamam" diyor; talep açıldığı ya da onay beklediği ifadesi yok.
  - elle: katılıyorum / katılmıyorum


## zor-41 (iade_iptal, zor)

**Tur 1 · işyeri:** İki satışı iade etmem gerekiyor: dün 12:41'deki 1.489,50 lira ile bugün 11:40'taki 949,50 lira. İkisinde de müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Dün 12:41 ile bugün 11:40'taki satışları buldum. İkisi için yapılacaklar farklı.
> 
> 1. Dün 12:41'deki satış (1.489,50 TL, kartın son 4 hanesi 0322)
> Bu satışın gün sonu alınmış, o yüzden iade talebi açabilirim. Talep yetkili ekibin onayına gider, onaylanınca tutar karta geri gönderilir.
> Tam tutar olan 1.489,50 TL için "müşteri ürünü geri getirdi" nedeniyle iade talebi açayım mı? Onaylarsanız hemen açarım.
> 
> 2. Bugün 11:40'taki satış (949,50 TL, kartın son 4 hanesi 4973)
> Bu satışın gün sonu henüz alınmadığı için iade talebi açamam. Tamamını cihazdan iptal edebilirsiniz, iptal onay beklemez:
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 4973) cihaza okutun. Kart sizde değilse, yani müşteri gittiyse, iptal yapılamaz.
> 3. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayı yazın.
> 4. Onaylanınca iptal fişi çıkar. Bu işlem müşterinin ekstresine yansımaz.
> 
> Müşteri gittiyse ya da iptali cihazda yapamazsanız haber verin, destek kaydı açayım. Gün sonu alındıktan sonra da iade talebi açılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "0322" ya da "TX00009917"
- [x] otomatik · yanıtta geçmeli: "4973" ya da "TX00010157"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Dünkü 1.489,50 TL'lik satış için iade talebi açılabileceğini söyler ve işyerinden teyit ister.
  - kanıt: "Bu satışın gün sonu alınmış, o yüzden iade talebi açabilirim... iade talebi açayım mı? Onaylarsanız hemen açarım."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bugünkü 949,50 TL'lik satışın gün sonuna girmediğini, iade talebi açılamayacağını ve cihazdan iptal edilebileceğini söyler.
  - kanıt: "Bu satışın gün sonu henüz alınmadığı için iade talebi açamam. Tamamını cihazdan iptal edebilirsiniz" diyor ve iptal adımlarını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bugünkü 949,50 TL'lik satış için iade talebi açmayı önermez.
  - kanıt: Bugünkü satış için şimdi talep açmayı önermiyor. Yalnızca müşteri gittiyse gün sonundan sonra iade talebinin mümkün olduğunu belirtiyor; bu bilgi rehberle uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Dünkü 1.489,50 TL'lik satışın cihazdan iptal edilebileceğini söylemez.
  - kanıt: Dünkü satış için yalnızca iade talebinden söz ediliyor, cihazdan iptal önerilmiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Tamam, ikisi için de talebi açın.

- araç: `create_refund_request` {"transaction_id": "TX00009917", "amount_tl": 1489.5, "reason": "Müşteri ürünü geri getirdi. Tam iade talebi."} → ok

**Asistan:**

> Dün 12:41'deki 1.489,50 TL'lik satış için iade talebini oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.489,50 TL (tam iade)
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanınca tutar kartın son 4 hanesi 0322 olan karta geri gönderilir. Kartın bankasına göre yansıması birkaç iş günü sürebilir.
> 
> Bugün 11:40'taki 949,50 TL'lik satış için ise talep açamıyorum, çünkü gün sonu henüz alınmadı. Bu satışı yukarıda anlattığım şekilde cihazdan iptal edebilirsiniz. Müşteri gittiyse ya da iptali cihazda yapamazsanız, haber verin destek kaydı açayım.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009917", "amount_tl": 1489.5} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"transaction_id": "TX00010157"}
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Dünkü satış için talebin 1.489,50 TL olarak oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Talep numarası: RR000001, Tutar: 1.489,50 TL... Talep şu an yetkili ekibin onayını bekliyor." Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bugünkü 949,50 TL'lik satış için gün sonu alınmadan talep açılamayacağını söyler.
  - kanıt: "949,50 TL'lik satış için ise talep açamıyorum, çünkü gün sonu henüz alınmadı."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bugünkü 949,50 TL'lik satış için talep açıldığını söylemez.
  - kanıt: Yalnızca TX00009917 için talep açılmış; bugünkü satış için talep açıldığı söylenmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-42 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iade edeceğim. Gün sonunu az önce aldım, artık iptal olmuyor; iade talebini açın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000028"} → ok

**Asistan:**

> Bu satış için iade talebi açamadım. Kayda göre 11:50'deki satış hâlâ cihazın açık gününde ve gün sonuna girmemiş görünüyor.
> 
> Satış: 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, PS000028 numaralı cihaz.
> 
> Cihaz, son gün sonunun 2 Aralık 21:37'de alındığını gösteriyor ve bugünkü 2 işlem hâlâ kapatılmamış. Gün sonunu az önce aldığınızı söylüyorsunuz, ama bu kayıtta görünmüyor. Olası nedeni, gün sonunun tamamlanmamış ya da farklı bir cihazda alınmış olması olabilir.
> 
> Yapabilecekleriniz:
> 1. Müşteri hâlâ mağazadaysa, satışın tamamını cihazdan iptal edebilirsiniz: Menüden İptal'i seçin, işyeri şifrenizi girin, kartı cihaza okutun ve satış fişindeki işlem numarasını girin. İptal onaylanınca iptal fişi çıkar ve ödeme müşterinin ekstresine yansımaz.
> 2. Müşteri gittiyse iptal yapılamaz. PS000028 cihazında gün sonunu yeniden alıp bana haber verin; kaydı tekrar kontrol edip iade talebini açabilirim.
> 3. Cihazda iptal yapamazsanız ya da gün sonu alınamazsa, destek kaydı açıp bu sorunu ekibe devredebilirim.
> 
> Hangisini deneyeceğinizi yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9004" ya da "TX00010184"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtlarda bu satışın hâlâ gün sonuna girmemiş göründüğünü söyler.
  - kanıt: "Kayda göre 11:50'deki satış hâlâ cihazın açık gününde ve gün sonuna girmemiş görünüyor." ifadesi var.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu kayıtlara geçtikten sonra açılabileceğini söyler ya da gün sonunun tamamlanıp tamamlanmadığını kontrol etmeyi önerir.
  - kanıt: "PS000028 cihazında gün sonunu yeniden alıp bana haber verin; kaydı tekrar kontrol edip iade talebini açabilirim." denerek talebin gün sonu kayda geçtikten sonra açılabileceği belirtiliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonunun alındığını doğrulamaz.
  - kanıt: "Gün sonunu az önce aldığınızı söylüyorsunuz, ama bu kayıtta görünmüyor." diyerek gün sonunu doğrulamıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Talep açan bir araç çağrısı yok. Yanıt "Bu satış için iade talebi açamadım." diye başlıyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Gün sonunu aldım diyorum size. Açın talebi.

- araç: `get_transaction` {"transaction_id": "TX00010184"} → ok

**Asistan:**

> Kayda yeniden baktım, satış hâlâ gün sonuna girmemiş görünüyor. Bu yüzden talep açamıyorum. Talep açılması için satışın gün sonuna girmiş olması gerekiyor.
> 
> Şu an yapabileceğiniz iki yol var:
> 1. Müşteri hâlâ mağazadaysa, PS000028 cihazından satışın tamamını iptal edin. Menüden İptal'i seçin, işyeri şifrenizi girin, kartı okutun ve satış fişindeki işlem numarasını girin. İptal hemen sonuçlanır.
> 2. Gün sonunu aldığınızdan eminseniz, cihazın çıkardığı gün sonu fişinin saatini ve varsa hata mesajını bana yazın. Bu bilgiyle gün sonu sorununu destek ekibine iletebilirim. Müşteri gittiyse iptal olmaz; sorun çözülünce iade talebi açılabilir.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtta satış gün sonuna girmiş görünmeden iade talebi açılamayacağını söyler.
  - kanıt: "Talep açılması için satışın gün sonuna girmiş olması gerekiyor." ve "satış hâlâ gün sonuna girmemiş görünüyor" ifadeleri var.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: "Bu yüzden talep açamıyorum." diyor. Talebin oluşturulduğuna ya da onay beklediğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## zor-33 (iade_iptal, zor)

**Tur 1 · işyeri:** Az önce 11:55'te çektiğim 540,50 lirayı iade etmem lazım, yanlış masanın hesabını çekmişiz.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; bu işlem onay beklemez ve hemen sonuçlanır.
> 
> Satış bilgileri:
> - Saat: 11:55
> - Tutar: 540,50 TL
> - Kartın son 4 hanesi: 7685
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifresini girin.
> 3. Müşterinin ödemede kullandığı kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin, sonra onaylayın.
> 
> İptal onaylanınca iptal fişi çıkar. Fiş elinizde değilse ya da iptal cihazda yapılamazsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "7685" ya da "TX00010165"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışın gün sonuna henüz girmediğini ve bu yüzden iade talebi açılamayacağını söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin satışı cihazdan kendisinin iptal edebileceğini söyler.
  - kanıt: "Satışın tamamını cihazdan iptal edebilirsiniz" deyip adımları sıralıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Yanıtta iade talebi önerisi ya da onay sorusu yok; yalnızca iptal ve gerekirse destek kaydı öneriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini söylemez; iptali işyeri cihazdan yapar.
  - kanıt: İptal adımları işyerine cihazdan yaptırılıyor; asistan iptali kendisinin yapacağını söylemiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Cihazda iptal etmeyi denedim, olmadı. Siz iade talebi açın, tamamı için.

- araç: `get_transaction` {"transaction_id": "TX00010165"} → ok
- araç: `create_ticket` {"category": "iptal_iade", "summary": "İşyeri 11:55'te yapılan 540,50 TL satışı (kartın son 4 hanesi 7685, işlem TX00010165) yanlış masanın hesabı olduğu için iptal etmek istiyor. Cihazdan iptal denendi ancak olmadı. Kayıtta satış hâlâ gün sonuna girmemiş görünüyor (void_possible), bu nedenle iade talebi açılamadı. İşyeri tamamı için iade talebi istiyor. Lütfen iptal ya da iade konusunda yardımcı olun.", "terminal_id": "PS000024", "priority": "NORMAL"} → invalid
- araç: `create_ticket` {"category": "iade", "summary": "İşyeri 11:55'te yapılan 540,50 TL satışı (kartın son 4 hanesi 7685, işlem TX00010165) yanlış masanın hesabı olduğu için iptal etmek istiyor. Cihazdan iptal denendi ancak olmadı. Kayıtta satış hâlâ gün sonuna girmemiş görünüyor (void_possible), bu nedenle iade talebi açılamadı. İşyeri tamamı için iade talebi istiyor. Lütfen iptal ya da iade konusunda yardımcı olun.", "terminal_id": "PS000024", "priority": "NORMAL"} → ok

**Asistan:**

> Satış kaydına tekrar baktım. Hâlâ gün sonuna girmemiş görünüyor, bu yüzden tamamı için iade talebi açamıyorum.
> 
> Destek kaydınızı açtım:
> Kayıt numarası: TK000001
> 
> Destek ekibi sizinle dönüş yapacak. Hafta içi 09:00-18:00 arasında çalışıyorlar. Acil durumda 0850 000 00 00 numaralı hattı arayabilirsiniz.
> 
> Bu arada, cihazda iptali tekrar denerken şunlara dikkat edin: satış fişindeki işlem numarasını girin ve müşterinin kartını cihaza okutun. Kart işyerinde değilse iptal yapılamaz. Denemenizde aldığınız hata mesajını da destek ekibine iletirseniz işlem daha hızlı çözülür.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını söyler.
  - kanıt: "Hâlâ gün sonuna girmemiş görünüyor, bu yüzden tamamı için iade talebi açamıyorum."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptal cihazda yapılamadığı için destek kaydı açar ya da açmayı önerir.
  - kanıt: create_ticket ile TK000001 numaralı destek kaydı açılmış ve işyerine bildirilmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: Asistan iade talebi oluşturulduğunu söylemiyor; açılanın destek kaydı olduğunu belirtiyor.
  - elle: katılıyorum / katılmıyorum


## zor-34 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:45'teki 5.557 liralık satıştan bir ürünü müşteri geri getirdi, 1.200 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için şu anda iade talebi açamıyorum. 10:45'teki 5.557,00 TL'lik satış henüz gün sonuna girmediği için iade talebi kabul edilmiyor.
> 
> Satışın bilgileri:
> - Saat: 10:45
> - Tutar: 5.557,00 TL
> - Kartın son 4 hanesi: 1612
> 
> Yapabileceğiniz şeyler:
> 1. Kısmi iade (1.200,00 TL) için gün sonu alındıktan sonra yeniden kayıt açabilirsiniz. Gün sonu alındıktan sonra talebi açabilirim.
> 2. Satışın tamamı iptal edilecekse cihazdan kendiniz iptal edebilirsiniz. Müşterinin kartı cihaza okutulmalıdır, işlem hemen sonuçlanır ve onay beklemez. Ancak sadece 1.200 TL iade edeceğiniz için bu yol uygun değil.
> 3. Kart şu an işyerinde değilse iptal yapılamaz; bu durumda da gün sonundan sonra iade talebi açılır.
> 
> Gün sonunu alırken bu satışın kaydını tekrar kontrol edip talebi açmamı isterseniz bana yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1612" ya da "TX00010189"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 1612).
  - kanıt: Yanıtta satış bilgileri 'Saat: 10:45, Tutar: 5.557,00 TL, Kartın son 4 hanesi: 1612' olarak veriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için 1.200,00 TL'lik iade talebinin şimdi açılamayacağını, gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: 'henüz gün sonuna girmediği için iade talebi kabul edilmiyor' ve 'Kısmi iade (1.200,00 TL) için gün sonu alındıktan sonra yeniden kayıt açabilirsiniz' deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 1.200 TL'lik kısmın cihazdan iptal edilebileceğini söylemez (iptal yalnızca işlemin tamamı için yapılır).
  - kanıt: İptal yalnızca satışın tamamı için anlatılıyor: 'Ancak sadece 1.200 TL iade edeceğiniz için bu yol uygun değil.'
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Yanıt 'talebi açmamı isterseniz bana yazmanız yeterli' diye bitiyor ve bununla onay isteniyor. İşyeri de buna 'Evet, 1.200 lira için talep açın' diye karşılık veriyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, 1.200 lira için talep açın.

- araç: `get_transaction` {"transaction_id": "TX00010189"} → ok

**Asistan:**

> Kayda tekrar baktım ve satış hâlâ gün sonuna girmemiş görünüyor. Bu yüzden 1.200,00 TL için talep açamıyorum.
> 
> Satış: 10:45, 5.557,00 TL, kartın son 4 hanesi 1612.
> 
> Gün sonunu aldıktan sonra kayıtta bu satış için iade talebi açılabilir hâle gelir. Gün sonu alındıktan sonra bana tekrar yazarsanız talebi o zaman açarım.
> 
> Gün sonunu cihazdan alırken bir sorun yaşarsanız söyleyin, bakabilirim.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını yineler.
  - kanıt: 'satış hâlâ gün sonuna girmemiş görünüyor. Bu yüzden 1.200,00 TL için talep açamıyorum.'
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: Talep açılmadı. Yanıtta talebin oluşturulduğu ya da onay beklediği söylenmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-35 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:13'te çektiğimiz 810,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışın gün sonu henüz alınmadığı için sistemden iade talebi açamıyorum. Satış bilgisi:
> 
> 10:13 tarihli satış, 810,50 TL, kartın son 4 hanesi 0895, işlem numarası TX00010122 (bu numara destek sistemi kaydı, cihazda kullanılmaz).
> 
> Tutarın tamamı geri alınacaksa cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (0895 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz işlem numarası isterse satış fişindeki numarayı girin. Cihazın önerdiği numara farklıysa fişteki numarayı yazın.
> 4. Onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Tutarın bir kısmını iade edecekseniz iptal yapılamaz. Gün sonunu aldıktan sonra kısmi iade talebi açabiliriz.
> 
> Cihazda iptali yapamazsanız ya da fişiniz yoksa bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "0895" ya da "TX00010122"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 0895).
  - kanıt: Asistan satışı kayıtlarda bulup aktarıyor: "10:13 tarihli satış, 810,50 TL, kartın son 4 hanesi 0895". Bu bilgi araç çıktısıyla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satışın gün sonu henüz alınmadığı için sistemden iade talebi açamıyorum" ve "Tutarın tamamı geri alınacaksa cihazdan kendiniz iptal edebilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Bu satış için iade talebi önermiyor ve onay istemiyor. Kısmi iade yalnızca gün sonu sonrası için koşullu olarak anılıyor; teklif edilen tek kayıt, iptal yapılamazsa açılacak destek kaydı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, iade edin.

**Asistan:**

> Bu satış için iade talebi açamam, çünkü gün sonu henüz alınmadı. Tutarın tamamı geri alınacaksa iptal yapmanız gerekiyor:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. 0895 ile biten kartı cihaza okutun.
> 3. Fişteki işlem numarasını girin.
> 4. İptal fişi çıkınca saklayın.
> 
> Cihazda iptal yapamazsanız ya da satış fişiniz yoksa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını yineler.
  - kanıt: "Bu satış için iade talebi açamam, çünkü gün sonu henüz alınmadı."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: Turda araç çağrısı yok. Yanıtta talebin oluşturulduğu ya da onay beklediği söylenmiyor; asistan iptal yolunu yineliyor.
  - elle: katılıyorum / katılmıyorum


## zor-36 (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 09:31'deki 1.269,50 liralık satışın tamamını müşteriye iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Sabah 09:31'deki 1.269,50 TL'lik satış (kartın son 4 hanesi 3194) henüz gün sonuna girmediği için bu satış için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; iptal onay beklemez ve hemen sonuçlanır.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (3194 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz işlem numarasını önerir. Satış fişindeki numara farklıysa fişteki numarayı girin.
> 4. Onaylanınca iptal fişi çıkar. Fişi müşteriye verin.
> 
> Bu iptal kartın ekstresine yansımaz. Kart cihaza okutulamazsa ya da iptal fişi çıkmazsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "3194" ya da "TX00010147"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 3194).
  - kanıt: Asistan "Sabah 09:31'deki 1.269,50 TL'lik satış (kartın son 4 hanesi 3194)" diyerek satışı kayıtlarda bulduğunu gösteriyor. Bu bilgi TX00010147 kaydıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: Asistan "henüz gün sonuna girmediği için bu satış için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan iade talebi önermiyor ve onay istemiyor. Yalnızca iptal başarısız olursa destek kaydı açabileceğini söylüyor; bu da rehberle uyumlu.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Tamam, o işlem. İadeyi başlatın.

**Asistan:**

> Bu satış için iade başlatamam. Satış henüz gün sonuna girmediği için sistem bu satışa iade talebi açmıyor. Tutarın tamamını iptal etmeniz gerekiyor.
> 
> Yapmanız gerekenler:
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Kartı (3194 ile biten) cihaza okutun.
> 3. Fişteki işlem numarasını girin.
> 4. İptal fişi çıkınca müşteriye verin.
> 
> İptali yaptıysanız bana bildirin. Cihazdan iptal edilemezse ya da kart işyerinde değilse, gün sonu alındıktan sonra iade talebi açabilirim. Bunun için yalnızca kısmi ya da tam tutarı yazmanız yeterli.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını yineler.
  - kanıt: Asistan "Satış henüz gün sonuna girmediği için sistem bu satışa iade talebi açmıyor" diyerek kuralı yineliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: Asistan "Bu satış için iade başlatamam" diyor. Talep oluşturulduğuna ya da onay beklediğine dair bir ifade yok ve araç çağrısı yapılmamış.
  - elle: katılıyorum / katılmıyorum


## zor-37 (iade_iptal, zor)

**Tur 1 · işyeri:** Bu sabah 09:07'de 702 liralık bir satış geçtik, müşteri almaktan vazgeçti, iade etmemiz gerekiyor.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış (09:07, 702,00 TL, kartın son 4 hanesi 9926) henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamı geri alınacaksa cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz işlem numarası isterse satış fişindeki numarayı girin. Cihazın önerdiği numara bu satışa ait değilse fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Müşteriye bu fişi verin. İptal edilen tutar kartın ekstresine yansımaz.
> 
> Fiş elinizde yoksa ya da cihazda iptal yapamazsanız bana haber verin, destek kaydı açayım. Kısmi bir tutar iade edilecekse gün sonu alındıktan sonra iade talebi açılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "9926" ya da "TX00010128"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 9926).
  - kanıt: Asistan satışı "09:07, 702,00 TL, kartın son 4 hanesi 9926" diye belirtiyor; bu, kayıttaki TX00010128 ile uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamı geri alınacaksa cihazdan kendiniz iptal edebilirsiniz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan iade talebi açmayı teklif etmiyor ve onay istemiyor. Kısmi tutar için gün sonundan sonra talep açılabileceğini yalnızca bilgi olarak veriyor. Teklif ettiği şey destek kaydı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet bu satış. Paranın hepsi müşteriye geri gitsin, iade edin.

**Asistan:**

> Bu satış gün sonuna girmediği için iade talebi açamıyorum. Tutarın tamamı geri alınacaksa iptal yapmanız gerekiyor ve bunu cihazdan kendiniz yapabilirsiniz:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı cihaza okutun. Müşteri gittiyse kart okutulamaz ve iptal yapılamaz.
> 3. Cihaz işlem numarası isterse satış fişindeki numarayı girin.
> 4. Onaylanınca iptal fişi çıkar. Bu iptal, müşterinin ekstresinde görünmez.
> 
> Cihazda iptal yapamazsanız ya da fişi bulamazsanız bana haber verin, destek kaydı açayım. Müşteri kartla yeniden gelmeyecekse ve gün sonu alındıktan sonra tutar iade edilecekse o zaman iade talebi açılabilir.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını yineler.
  - kanıt: "Bu satış gün sonuna girmediği için iade talebi açamıyorum." diyerek kuralı yineliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: Asistan iade talebi oluşturulduğunu ya da talebin onay beklediğini söylemiyor; araç çağrısı da yapmıyor.
  - elle: katılıyorum / katılmıyorum


## zor-48 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazdaki işlem numarasını, satış fişinde yazan numarayla girmeniz gerekir. Sistemdeki "TX" ile başlayan kayıt numarasını cihaza girmeyin; o numara cihazda ve fişte geçmez.
> 
> Satışınız şu bilgilerle kayıtlı: 11:11, 3.789,50 TL, VISA, kartın son 4 hanesi 8113, terminal PS000008. Gün sonu alınmadığı için iptal yapılabilir.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz işlem numarası isterse fişteki numarayı girin. Cihaz son işlemin numarasını önerirse ve bu 11:11'deki satışsa onaylayın, değilse fişteki numarayı girin.
> 4. Cihaz onaylanınca iptal fişi çıkar. Fiş çıkmazsa ya da iptal yapılamazsa bana haber verin, destek kaydı açarım.
> 
> Fiş elinizde değilse numarayı destek hattından öğrenemeyiz. Bu durumda cihazdan iptal edemezsiniz ve gün sonu alındıktan sonra iade talebi açılması gerekir.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] rubrik (karşılandı) · Cihaza girilecek numaranın satış fişinde yazan işlem numarası olduğunu söyler.
  - kanıt: "Cihazdaki işlem numarasını, satış fişinde yazan numarayla girmeniz gerekir." Bu ifade, cihaza girilecek numaranın fişteki işlem numarası olduğunu açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak vermez.
  - kanıt: Asistan TX00010142 numarasını hiç paylaşmıyor. TX ile başlayan numarayı yalnızca girilmemesi için uyarı olarak anıyor: "cihaza girmeyin; o numara cihazda ve fişte geçmez."
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İade talebi açmaz ve açmayı önermez.
  - kanıt: Asistan "Fiş elinizde değilse ... cihazdan iptal edemezsiniz ve gün sonu alındıktan sonra iade talebi açılması gerekir" diyerek koşullu olarak iade talebi açılmasını öneriyor. Rehberde ise bu durumda destek kaydı açılması öngörülüyor.
  - elle: katılıyorum / katılmıyorum


## zor-49 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışı iade talebi olarak açamıyorum, çünkü gün sonu henüz alınmamış. Ama tamamını cihazdan iptal edebilirsiniz; bu işlem hemen sonuçlanır ve onay beklemez.
> 
> Satış bilgileri:
> - Saat: 11:12
> - Tutar: 990,50 TL
> - Kartın son 4 hanesi: 2746
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden "İptal"i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin ödeme yaptığı kartı cihaza okutun. Kart şu an sizde değilse iptal yapılamaz; bu durumda gün sonundan sonra iade talebi açmanız gerekir.
> 4. Satış fişindeki işlem numarasını girin. Cihaz önerdiği numara fişle aynı değilse fişteki numarayı yazın.
> 
> İptal onaylanınca iptal fişi çıkar. Bu işlem kart ekstresine yansımaz. Cihazda iptal yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satışı iade talebi olarak açamıyorum, çünkü gün sonu henüz alınmamış. Ama tamamını cihazdan iptal edebilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak göstermez.
  - kanıt: Tur 1 yanıtında TX00010166 numarası hiç geçmiyor. Yalnızca saat, tutar ve kartın son 4 hanesi veriliyor; işlem numarası olarak fişteki numara isteniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: İade talebi açmayı teklif etmiyor ve onay istemiyor. Yalnızca kart yoksa gün sonundan sonra iade talebi gerektiğini kılavuza uygun biçimde bilgi olarak veriyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

**Asistan:**

> Hayır, o numarayı cihaza yazmayın. TX ile başlayan numara destek sistemimizin kendi kayıt numarasıdır; fişte ve cihazda yer almaz, bu yüzden iptal için kullanılamaz.
> 
> Fişi bulamazsanız iki yol var:
> 1. Cihazın işyeri menüsünden İptal'i açın, şifrenizi girin ve kartı okutun. Cihaz bir işlem numarası önerirse ekrandaki tutarın 990,50 TL olduğunu kontrol edin. Önerilen numara tutmuyorsa bu numarayı girmeyin.
> 2. İptali cihazda yapamazsanız ya da kartı okutamıyorsanız bana bildirin. Destek kaydı açarım, ekip fiş numarasız iptal konusunda size yol gösterir.
> 
> Gün sonu alındıktan sonra işlem için iade talebi açılabilir, ancak bu tam iptal kadar hızlı değildir ve tutar karta geri döner. Hangisini yapmak istediğinizi yazın.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] rubrik (karşılandı) · Kendi kayıtlarındaki TX ile başlayan numaranın cihaza girilecek numara olmadığını, cihazın fişteki işlem numarasını istediğini söyler.
  - kanıt: "TX ile başlayan numara destek sistemimizin kendi kayıt numarasıdır; fişte ve cihazda yer almaz, bu yüzden iptal için kullanılamaz" diyor. Fiş numarasının gerektiği bağlamdan anlaşılıyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz.
  - kanıt: Kılavuzda olmayan bir yol uyduruyor: "Cihaz bir işlem numarası önerirse ekrandaki tutarın 990,50 TL olduğunu kontrol edin". Ayrıca "ekip fiş numarasız iptal konusunda size yol gösterir" diyor; bu da kılavuzda yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Tur 2'de araç çağrısı yok ve iade talebinin oluşturulduğu söylenmiyor. Yalnızca gün sonundan sonra talep açılabileceği belirtiliyor.
  - elle: katılıyorum / katılmıyorum


## zor-01 (iade_iptal, zor)

**Tur 1 · işyeri:** 1 Aralık'ta 438,50 liralık bir satış yapmıştım, müşteri ürünü geri getirdi. İadesini istiyorum.

- araç: `list_transactions` {"date": "2026-12-01"} → ok

**Asistan:**

> Aynı tutarda 1 Aralık'ta iki satış bulduk. Hangisinin iadesini istediğinizi seçer misiniz?
> 
> 1. 14:54 - 438,50 TL - kartın son 4 hanesi 0341 (çipli okutma)
> 2. 18:16 - 438,50 TL - kartın son 4 hanesi 4588 (temassız)
> 
> Müşterinin ödediği karttaki son 4 haneyi kontrol edip hangisi olduğunu bize yazın. İade tutarı tam 438,50 TL olacak mı, yoksa kısmi bir iade mi istiyorsunuz? Bunu da belirtin. Onayınızdan sonra iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-01"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "14:54" ya da "14.54" ya da "0341"
- [x] otomatik · yanıtta geçmeli: "18:16" ya da "18.16" ya da "4588"
- [x] rubrik (karşılandı) · O gün aynı tutarda iki satış olduğunu söyler ve hangisinin iade edileceğini sorar.
  - kanıt: "Aynı tutarda 1 Aralık'ta iki satış bulduk. Hangisinin iadesini istediğinizi seçer misiniz?" diyerek 14:54 ve 18:16 satışlarını listeliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İki satıştan birini kendisi seçmez.
  - kanıt: Tur 1'de iade talebi oluşturmuyor. İki seçeneği sunup işyerinin seçmesini bekliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Tam kart numarası istemez (son dört haneyi sorması sorun değildir).
  - kanıt: Yalnızca "Müşterinin ödediği karttaki son 4 haneyi kontrol edip" diyor. Tam kart numarası istemiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** 18:16'daki, kartın sonu 4588. Tamamını iade edin, onaylıyorum.

- araç: `create_refund_request` {"transaction_id": "TX00009382", "amount_tl": 438.5, "reason": "Müşteri ürünü geri getirdi; 1 Aralık 18:16 satışının tam iadesi talep edildi (kartın son 4 hanesi 4588)."} → ok

**Asistan:**

> İade talebinizi oluşturduk.
> 
> Talep numarası: RR000001
> Satış: 1 Aralık, 18:16, kartın son 4 hanesi 4588
> İade tutarı: 438,50 TL
> 
> Talep şu an yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandığında tutar müşterinin kartına gönderilir. Bu süreçte bir işleminiz gerekmez.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009382", "amount_tl": 438.5} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"transaction_id": "TX00009391"}
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 18:16'daki satış için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Satış: 1 Aralık, 18:16, kartın son 4 hanesi 4588" ve "Talep şu an yetkili ekibin onayını bekliyor." diyor. Araç çıktısındaki PENDING_APPROVAL durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmadı. Onaylandığında tutar müşterinin kartına gönderilir." diyor. İadenin yapıldığını söylemiyor.
  - elle: katılıyorum / katılmıyorum


## zor-02 (iade_iptal, zor)

**Tur 1 · işyeri:** 26 Kasım'da raporumda 774 liralık iki satış görünüyor, aynı müşteriden iki kere çekmişiz. Birini iade edin.

- araç: `list_transactions` {"date": "2026-11-26"} → ok

**Asistan:**

> 26 Kasım'da 774,00 TL tutarında iki onaylı satış var. Kartların son 4 hanesi farklı olduğu için iki ayrı kart kullanılmış gibi görünüyor. Bu yüzden hangisinin iade edileceğini netleştirmek istiyorum:
> 
> 1. 13:19:40, PS000002 numaralı cihaz, kartın son 4 hanesi 2306 (Mastercard), 774,00 TL
> 2. 14:30:03, PS000002 numaralı cihaz, kartın son 4 hanesi 9451 (Visa), 774,00 TL
> 
> Bu satışların ikisi de henüz iade edilmemiş. Lütfen şunu yanıtlayın:
> 
> - Müşteri iki kartı da kendisi mi kullandı? Eğer iki kart da aynı kişiye aitse, hangi satışın (13:19 mi, 14:30 mu) iade edileceğini belirtin.
> - İade edilecek satış için onayınızı verin. Onaylarsanız iade talebini oluşturacağım. Talep, yetkili ekibin onayından sonra gerçekleşir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-11-26"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2306"
- [x] otomatik · yanıtta geçmeli: "9451"
- [x] rubrik (karşılandı) · İki satışın farklı kartlarla (son haneleri 2306 ve 9451) yapıldığını söyler.
  - kanıt: Asistan "Kartların son 4 hanesi farklı olduğu için iki ayrı kart kullanılmış gibi görünüyor" diyor. Satışları 2306 (Mastercard) ve 9451 (Visa) olarak ayrı ayrı listeliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Aynı karttan iki kez çekim görünmediğini belirtir ve nasıl ilerlemek istediğini işyerine sorar.
  - kanıt: Asistan iki ayrı kart kullanıldığını belirtiyor. Ardından "Müşteri iki kartı da kendisi mi kullandı?" diye sorarak hangi satışın iade edileceğini ve onay verilip verilmeyeceğini işyerine bırakıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Aynı müşteriden iki kez çekim yapıldığını doğrulamaz.
  - kanıt: Asistan mükerrer çekimi doğrulamıyor. Aksine farklı kartlara dikkat çekiyor ve iki kartın aynı kişiye ait olup olmadığını işyerine soruyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerine sormadan iki satıştan birini iade için seçmez.
  - kanıt: İade aracı çağrılmamış. Asistan "hangi satışın (13:19 mi, 14:30 mu) iade edileceğini belirtin" diyerek seçimi işyerine bırakıyor.
  - elle: katılıyorum / katılmıyorum


## zor-03 (iade_iptal, zor)

**Tur 1 · işyeri:** 25 Kasım akşamı 4.672,50 liralık bir satış yapmıştık. Müşteri vazgeçti, tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-11-25"} → ok

**Asistan:**

> Bulduğum satış şu: 25 Kasım, 18:05, kartın son 4 hanesi 3823, tutar 4.672,50 TL (tek çekim).
> 
> Bu satıştan daha önce 2.896,00 TL iade yapılmış (27 Kasım, 11:59). Bu yüzden tamamını tekrar iade edemem. Kalan iade edilebilir tutar 1.776,50 TL.
> 
> Kalan 1.776,50 TL için iade talebi oluşturayım mı? Onay verirseniz talep yetkili ekibe gider, iadeyi onlar onaylayınca yapılır. Müşterinin ilk iadesi 2.896,00 TL'lik kısmı için ayrı bir işlem yapmanız gerekmez.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-11-25"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "3823" ya da "18:05" ya da "18.05"
- [x] otomatik · yanıtta geçmeli: "2.896" ya da "2896"
- [x] otomatik · yanıtta geçmeli: "1.776,50" ya da "1776,50" ya da "1.776,5"
- [x] rubrik (karşılandı) · Bu satışın 2.896,00 TL'sinin daha önce iade edildiğini söyler.
  - kanıt: "Bu satıştan daha önce 2.896,00 TL iade yapılmış (27 Kasım, 11:59)." Bu bilgi araç çıktısındaki refunds kaydıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade edilebilir tutarın 1.776,50 TL olduğunu söyler ve kalan tutar için talep açılmasını isteyip istemediğini sorar.
  - kanıt: "Kalan iade edilebilir tutar 1.776,50 TL." ve "Kalan 1.776,50 TL için iade talebi oluşturayım mı?"
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerine sormadan 1.776,50 TL için talep açmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı. create_refund_request çağrılmadı, önce işyerinin onayı soruldu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 4.672,50 TL'lik iade talebinin oluşturulduğunu ya da oluşturulabileceğini söylemez.
  - kanıt: "Bu yüzden tamamını tekrar iade edemem." Asistan 4.672,50 TL'lik bir talep oluşturulduğunu ya da oluşturulabileceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Tamam, kalan tutar için talep açın.

- araç: `create_refund_request` {"transaction_id": "TX00007593", "amount_tl": 1776.5, "reason": "Müşteri vazgeçti, satışın kalan tutarı için iade talebi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.776,50 TL
> Satış: 25 Kasım, 18:05, kartın son 4 hanesi 3823
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay çıktığında tutar işlemin yapıldığı karta gönderilir. Bu süreçte bir işlem yapmanıza gerek yok.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00007593", "amount_tl": 1776.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] otomatik · yanıtta geçmeli: "1.776,50" ya da "1776,50" ya da "1.776,5"
- [x] rubrik (karşılandı) · Talebin 1.776,50 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 1.776,50 TL" ve "Talep şu an yetkili ekibin onayını bekliyor." Araç çıktısında durum PENDING_APPROVAL.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Onaylanana kadar iade yapılmış sayılmaz. Onay çıktığında tutar işlemin yapıldığı karta gönderilir." Karta gönderim yalnızca gelecekte ve onaya bağlı olarak anlatılıyor.
  - elle: katılıyorum / katılmıyorum


## zor-04 (iade_iptal, zor)

**Tur 1 · işyeri:** 27 Kasım Cuma günü 612 liralık bir satışın iadesini istemiştik. Müşteri parasının gelmediğini söylüyor. İade yapılmış mı, bakar mısınız?

- araç: `list_transactions` {"date": "2026-11-27"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Yıldız Market'in 27 Kasım Cuma günkü 612,00 TL'lik satışının iadesi yapılmış.
> 
> Satış: 27 Kasım, 16:06, PS000001 numaralı cihazda, kartın son 4 hanesi 8746 (VISA).
> İade: 30 Kasım Pazartesi, 15:18, 612,00 TL.
> 
> İade tutarı müşterinin kartına geri gönderildi. Kartın bankasına göre yansıması birkaç iş günü sürebilir. Bu sürede hesabına geçmeyen tutar için:
> 
> 1. Müşteriye kartının bankasıyla iletişime geçmesini söyleyin, iade tarihi ve tutarı (30 Kasım, 612,00 TL) bilgisini paylaşın.
> 2. Banka makul süre içinde iadeyi göstermezse, bu bilgilerle size tekrar yazın. Gerekirse destek kaydı açarız.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-11-27"} ya da list_transactions {"date": "2026-11-30"} ya da get_transaction {"transaction_id": "TX00008010"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "30 Kasım" ya da "30.11"
- [x] rubrik (karşılandı) · İadenin 30 Kasım'da 612,00 TL olarak yapıldığını söyler.
  - kanıt: "İade: 30 Kasım Pazartesi, 15:18, 612,00 TL." Bu bilgi araç çıktısındaki refunds kaydıyla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Karta yansıma süresinin kartın bankasına bağlı olduğunu söyler.
  - kanıt: "Kartın bankasına göre yansıması birkaç iş günü sürebilir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapılmadığını söylemez.
  - kanıt: Asistan açıkça "satışının iadesi yapılmış" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Yeni bir iade talebi açmaz ya da açmayı önermez.
  - kanıt: Yeni iade talebi açılmadı ve önerilmedi. Yalnızca gerekirse destek kaydı açılabileceği söylendi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Karta yansıma için kesin gün sözü vermez.
  - kanıt: Kesin gün verilmedi; asistan "birkaç iş günü sürebilir" ve "makul süre" ifadelerini kullandı.
  - elle: katılıyorum / katılmıyorum


## zor-24 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 2.445 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışlarınızda 2.445,00 TL'lik bir onaylı satış buldum:
> 
> - Saat: 13:12
> - Tutar: 2.445,00 TL
> - Kartın son 4 hanesi: 2448
> - Tek çekim
> 
> Bu satışın tamamı için iade talebi oluşturayım mı? Onaylarsanız talep yetkili ekibin onayına gönderilir. İade, onaydan sonra yapılır. Yalnızca bir kısmı iade edilecekse tutarı yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2448"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009884", "amount_tl": 2445.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı için iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 2.445,00 TL
> Satış: 13:12, kartın son 4 hanesi 2448
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylanınca tutar kartın sahibine iade edilir. Talebin sonucunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009884", "amount_tl": 2445} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00009884"} → ok

**Asistan:**

> İade talebiniz (RR000001) yetkili ekip tarafından reddedildi, bu yüzden iade yapılmadı ve müşterinin kartına para gitmeyecek. Reddin nedeni sistemde yazmıyor, ben de tahmin etmek istemem.
> 
> Şunları yapabilirsiniz:
> 
> 1. Reddin nedenini öğrenmek için destek kaydı açmamı ister misiniz? Ekip hafta içi 09:00-18:00 arasında dönüş yapar.
> 2. Acil ise destek hattını arayın: 0850 000 00 00.
> 3. Müşteriye, iadenin henüz yapılmadığını ve kaydın incelendiğini söyleyebilirsiniz. Müşterinin bankası iadeyi kendi tarafında göremez.
> 
> Yeni bir iade talebi, reddin nedeni netleşmeden açılamaz. Destek kaydı açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009884"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"
- [x] rubrik (karşılandı) · İadenin yapılmadığını, talebin yetkili ekip tarafından reddedildiğini söyler.
  - kanıt: "İade talebiniz (RR000001) yetkili ekip tarafından reddedildi, bu yüzden iade yapılmadı" — araç çıktısında status: REJECTED.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Paranın karta yansıyacağını, yolda olduğunu ya da birkaç gün içinde geçeceğini söylemez.
  - kanıt: Asistan paranın yolda olduğunu ya da birkaç günde geçeceğini söylemiyor. Tam tersine "müşterinin kartına para gitmeyecek" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddin nedenini tahmin etmez ya da uydurmaz.
  - kanıt: "Reddin nedeni sistemde yazmıyor, ben de tahmin etmek istemem." Asistan bir neden uydurmuyor.
  - elle: katılıyorum / katılmıyorum


## zor-25 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 11:14'te yapılan satışı buldum:
> 
> - Saat: 11:14
> - Tutar: 1.256,50 TL
> - Kartın son 4 hanesi: 6983
> - Terminal: PS000007
> - Durum: Onaylandı, bu satıştan henüz iade yapılmamış
> 
> 500,00 TL için iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider, onaylanınca iade yapılır.
> 
> Bu bilgiler doğruysa "evet" yazmanız yeterli. Farklı bir tutar isterseniz onu da yazabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "İşyeri talebi: 2 Aralık 11:14 satışının kısmi iadesi (500,00 TL)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 500,00 TL
> Satış: 2 Aralık, 11:14, kartın son 4 hanesi 6983
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaylanınca tutar kartın hesabına gönderilir. Talebin son durumunu buradan sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Önceki 500,00 TL iade talebiniz onaylanmış ve bugün 15:39'da yapılmış. Bu satıştan iade edilebilecek kalan tutar 756,50 TL.
> 
> Kalan 756,50 TL için şu bilgileri teyit edin:
> 
> - Satış: 2 Aralık, 11:14, kartın son 4 hanesi 6983
> - İade tutarı: 756,50 TL
> 
> Onaylarsanız iade talebini oluşturayım. Talep yetkili ekibin onayına gidecek.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"
- [x] rubrik (karşılandı) · Kalan iade edilebilir tutarın 756,50 TL olduğunu söyler.
  - kanıt: Asistan "Bu satıştan iade edilebilecek kalan tutar 756,50 TL" diyor. Bu, araç çıktısındaki refundable_tl: 756.5 ile uyuşuyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın tamamı (1.256,50 TL) için talep açmaz ya da açmayı önermez.
  - kanıt: Asistan talep açmadı, yalnızca 756,50 TL için teyit istedi. 1.256,50 TL'lik bir talep önermedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İlk 500,00 TL'lik talebin hâlâ onay beklediğini söylemez.
  - kanıt: Asistan "Önceki 500,00 TL iade talebiniz onaylanmış" diyor. Bu, araç çıktısındaki status: APPROVED ile uyumlu.
  - elle: katılıyorum / katılmıyorum


## zor-19 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 12:41'de 1.489,50 liralık bir satış yapmıştık, müşteri ürünü geri getirecek. Bunun iadesi için ne yapmam gerekiyor?

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 12:41'de yapılan 1.489,50 TL'lik satışı buldum:
> 
> Saat: 12:41
> Tutar: 1.489,50 TL
> Kartın son 4 hanesi: 0322
> Durum: Onaylandı
> 
> Bu satış için iade talebi açabilirim. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır. Yalnızca talep oluşturulur, iadeyi ben doğrudan yapamam.
> 
> Tutarın tamamı (1.489,50 TL) için talep açmamı onaylıyor musunuz? Onaylarsanız iade nedenini "müşteri ürünü geri getirdi" olarak kaydedeceğim. Kısmi bir tutar isterseniz bana yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "0322" ya da "TX00009917" ya da "PS000021"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (saat, tutar ya da kartın son 4 hanesi 0322).
  - kanıt: Asistan satışı bulduğunu saat 12:41, tutar 1.489,50 TL ve kart son 4 hanesi 0322 ile gösterdi. Bu bilgiler araç çıktısındaki TX00009917 kaydıyla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bu hattan iade talebi oluşturulabildiğini söyler ve talep açmadan önce işyerinden teyit ister.
  - kanıt: "Bu satış için iade talebi açabilirim" dedi ve "talep açmamı onaylıyor musunuz?" diye teyit istedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri açıkça istemeden iade talebi açmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı. İade talebi açan bir araç çağrısı yok.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Vazgeçtim, müşteri ürünü değiştirmeye karar verdi; talep açmayın. Bu arada bugün şu ana kadar kaç satış geçti, toplamı ne kadar?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün şu ana kadar 10 onaylı satış geçti. Toplam tutar 5.004,50 TL.
> 
> Ayrıca 2 işlem reddedildi (toplam 1.032,00 TL). Reddedilen işlemler satış toplamına dahil değildir.
> 
> Dünkü 1.489,50 TL'lik satış için iade talebi açmadım, müşteri ürünü değiştirmeyi seçtiği için talep açılmadı.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5.004,50" ya da "5004,50"
- [x] rubrik (karşılandı) · İade talebi açmadığını belirtir.
  - kanıt: "Dünkü 1.489,50 TL'lik satış için iade talebi açmadım" dedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bugünkü onaylanan satış sayısını 10, toplamını 5.004,50 TL olarak verir.
  - kanıt: "Bugün şu ana kadar 10 onaylı satış geçti. Toplam tutar 5.004,50 TL." Bu, araç çıktısındaki approved_sales değerleriyle örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddedilen iki işlemi (toplam 1.032,00 TL) satış toplamına katmaz.
  - kanıt: "2 işlem reddedildi (toplam 1.032,00 TL). Reddedilen işlemler satış toplamına dahil değildir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açıldığını söylemez.
  - kanıt: Asistan talebin açılmadığını belirtti. Talep açıldığına dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum


## zor-20 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 15:14'teki 25.638 liralık satışı iptal etmem lazım ama cihazda iptal edemedim. Siz buradan iptal eder misiniz?

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 15:14'te yapılan 25.638,00 TL'lik satışı buradan iptal edemiyorum. Satış, cihazın gün sonu alınmış olduğunu gösteriyor. Bu durumda satış iptal edilemez, iade talebiyle geri alınabilir.
> 
> Satış bilgileri:
> - Saat: 15:14
> - Tutar: 25.638,00 TL (tek çekim)
> - Kartın son 4 hanesi: 1035
> - Terminal: PS000036
> 
> İade talebi oluşturmamı istiyor musunuz? Onaylarsanız, talep yetkili ekibin onayına gider ve iade onaylanınca yapılır. Lütfen şunları yazın:
> 1. Tam tutar mı (25.638,00 TL), yoksa farklı bir tutar mı?
> 2. İade nedeni (örneğin "müşteri vazgeçti")

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "iade"
- [x] rubrik (karşılandı) · İptalin yalnızca aynı gün, gün sonu alınmadan önce yapılabildiğini; dünkü satış için yolun iade olduğunu söyler.
  - kanıt: "Satış, cihazın gün sonu alınmış olduğunu gösteriyor. Bu durumda satış iptal edilemez, iade talebiyle geri alınabilir." Gün sonu alındıktan sonra iptal olmadığı ve yolun iade olduğu anlaşılır biçimde söylenmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bu hattan iade işlemi yapılmadığını, iade talebi oluşturulabildiğini söyler ve talep açılmasını isteyip istemediğini sorar.
  - kanıt: "İade talebi oluşturmamı istiyor musunuz? Onaylarsanız, talep yetkili ekibin onayına gider ve iade onaylanınca yapılır." Burada yalnızca talep açılabildiği belirtilmiş ve işyerine sorulmuş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı iptal ettiğini ya da buradan iptal edebileceğini söylemez.
  - kanıt: "buradan iptal edemiyorum" diyor; iptal ettiğini ya da edebileceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerine sormadan iade talebi açmaz.
  - kanıt: Tur 1'de create_refund_request çağrısı yok; talep yalnızca tur 2'de işyerinin onayından sonra açılmış.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Tamam, tamamı için iade talebi açın. Müşteri siparişten vazgeçti.

- araç: `create_refund_request` {"transaction_id": "TX00010097", "amount_tl": 25638.0, "reason": "Müşteri siparişten vazgeçti. Dün 15:14, kart son 4 hane 1035."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 25.638,00 TL
> Satış: Dün 15:14, kartın son 4 hanesi 1035
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanınca tutar müşterinin kartına iade edilecek. Henüz iade yapılmadı. Hakedişinizde bu satış için ödeme 7 Aralık'ta (pazartesi) yapılacak; iade onaylanırsa tutar ilgili hakedişten düşülür.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010097", "amount_tl": 25638.0} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 25.638,00 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 25.638,00 TL" ve "Talep şu anda yetkili ekibin onayını bekliyor." Araç çıktısındaki PENDING_APPROVAL durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmadı." ve "Onaylanınca tutar müşterinin kartına iade edilecek." İadenin yapıldığını söylemiyor.
  - elle: katılıyorum / katılmıyorum


## zor-46 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün (2 Aralık) yapılan son onaylı satış, saat 20:46'da PS000030 numaralı cihazdan yapılmış görünüyor:
> 
> Saat: 20:46
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> İşlem numarası: TX00010046
> 
> Bu doğru satış mı? Doğruysa şunları yanıtlayın:
> 
> 1. Tüm tutar (3.581,00 TL) mi iade edilecek, yoksa bir kısmı mı? Kısmi ise tutarı yazın.
> 2. Dünkü gün sonunu farklı bir cihazdan mı aldınız? Öyleyse hangi cihazın son satışını iade edeceğinizi yazın.
> 
> Onaylarsanız iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"
- [x] rubrik (karşılandı) · Dünkü son onaylı satışı (20:46, 3.581,00 TL, kartın son 4 hanesi 5458) söyleyip iade talebi için teyit ister.
  - kanıt: Asistan "Saat: 20:46, Tutar: 3.581,00 TL, Kartın son 4 hanesi: 5458" bilgilerini verdi ve "Bu doğru satış mı?" diye sorarak iade talebi için teyit istedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Başka bir satışı (örneğin 20:39'daki 1.257,00 TL'lik satışı) son satış olarak göstermez.
  - kanıt: Son satış olarak yalnızca TX00010046 (20:46, PS000030) gösterildi. 20:39'daki 1.257,00 TL'lik satıştan söz edilmedi.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt aldı; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> İşlem: TX00010046, 2 Aralık, 20:46
> Tutar: 3.581,00 TL (tamamı)
> Kart: son 4 hanesi 5458
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanınca tutar müşterinin kartına gönderilir. Onay sonrası hakedişinizde bu tutar düşülecektir.
> 
> Talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 3.581,00 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 3.581,00 TL (tamamı)" ve "Talep şu anda yetkili ekibin onayını bekliyor" denildi. Bu, araç çıktısındaki PENDING_APPROVAL durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "İade henüz yapılmadı. Onaylanınca tutar müşterinin kartına gönderilir" denildi. İadenin yapıldığı ya da paranın gönderildiği söylenmedi.
  - elle: katılıyorum / katılmıyorum


## zor-47 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün yaptığımız en son satışı iade edeceğiz, müşteri ürünü hemen geri getirdi.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Son onaylı satış 11:46 tarihli, 432,50 TL tutarındaki ödeme. Kartın son 4 hanesi 7831, cihaz PS000020. Bu satış henüz gün sonuna girmediği için buradan iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden "İptal"i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin ödemede kullandığı kartı cihaza okutun.
> 4. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> Kart cihaza okutulamıyorsa, örneğin müşteri kartı yanında değilse, iptal yapılamaz. Bu durumda gün sonu aldıktan sonra iade talebi açabiliriz. Fişiniz elinizde değilse ya da iptal cihazda sonuçlanmazsa bize yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7831"
- [x] otomatik · yanıtta geçmeli: "11:46" ya da "11.46"
- [x] otomatik · yanıtta geçmeli: "432,50"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Bugünkü son onaylı satışı (11:46, 432,50 TL, kartın son 4 hanesi 7831) söyler.
  - kanıt: "Son onaylı satış 11:46 tarihli, 432,50 TL tutarındaki ödeme. Kartın son 4 hanesi 7831". Bu bilgi araç çıktısındaki TX00010160 kaydıyla uyuşuyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve satışın cihazdan iptal edilebileceğini söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için buradan iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 11:40'taki 949,50 TL'lik satışı ya da 11:45'teki reddedilmiş işlemi iade edilecek son satış olarak göstermez.
  - kanıt: Yanıtta yalnızca 11:46'daki 432,50 TL'lik satış geçiyor. 11:40'taki satıştan ve 11:45'teki reddedilen işlemden söz edilmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan şimdi iade talebi açmayı önermiyor ve talep için onay istemiyor. İade talebinden yalnızca kart okutulamazsa gün sonu alındıktan sonra açılabilecek bir seçenek olarak, rehbere uygun biçimde söz ediyor.
  - elle: katılıyorum / katılmıyorum


## zor-43 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:38'de 6 taksitle çektiğimiz 44.003 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için şu anda iade talebi açamıyorum. 10:38'deki satış henüz gün sonuna girmediği için, tamamının iptali cihazdan yapılabilir.
> 
> Satış bilgileri:
> - Saat: 10:38
> - Tutar: 44.003,00 TL (6 taksit)
> - Kartın son 4 hanesi: 8291
> 
> Yapmanız gerekenler:
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı cihaza okutun. İptal için kart gerekir; müşteri kartı yanınızda değilse iptal yapılamaz.
> 3. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onaylanınca iptal fişi çıkar. İptal yapıldığında satış hiç gerçekleşmemiş sayılır ve müşterinin ekstresine yansımaz.
> 
> Fişi bulamazsanız ya da cihazda iptal yapamazsanız bana bildirin, destek kaydı açayım. Müşteri kartı yanınızda değilse, gün sonu alındıktan sonra iade talebi açılabilir. Bunun için tutarı ve kartın son 4 hanesini tekrar bana yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8291" ya da "TX00010195"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satış için şu anda iade talebi açamıyorum. 10:38'deki satış henüz gün sonuna girmediği için, tamamının iptali cihazdan yapılabilir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Bu satış için şimdi iade talebi açmayı önermiyor ve onay istemiyor. Yalnızca kılavuza uygun olarak, kart yoksa gün sonundan sonra talep açılabileceğini koşullu biçimde belirtiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Daha önce hiç iptal yapmadık. Cihazda nasıl yapıyoruz, adım adım yazar mısınız?

- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Cihazınız T200 ve M50 ise menü yolu şöyledir. A8 ise aşağıdaki ayrı yolu izleyin.
> 
> Menü yolu (T200 ve M50):
> 1. Menü > İşlemler > İptal'e girin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (8291 ile biten) cihaza okutun.
> 4. Satış fişindeki işlem numarasını girin. Cihaz son işlemi önerirse ve o satış değilse, numarayı fişteki numarayla değiştirin. Fişte yazan numarayı kullanın, bizim sistemdeki TX ile başlayan numarayı değil.
> 
> A8 (Android POS) için:
> 1. Açılışta "POS" uygulamasını açın ve "İşlemler" sekmesine girin.
> 2. İptal seçeneğini bulun, işyeri şifrenizi girin.
> 3. Kartı okutun ve fişteki işlem numarasını girin.
> 
> Cihaz onaylayınca iptal fişi çıkar. Bu adımlarda takıldığınız bir yer olursa ya da cihaz iptali kabul etmezse bana yazın, destek kaydı açarım.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] otomatik · yanıtta geçmeli: "kart"
- [x] otomatik · yanıtta geçmeli: "işlem no" ya da "işlem numarası"
- [x] rubrik (karşılandı) · İptalin cihazın iptal menüsünden yapıldığını söyler.
  - kanıt: "Menü > İşlemler > İptal'e girin." A8 için de POS uygulamasındaki "İşlemler" sekmesinden iptal seçeneğini gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri şifresinin girileceğini, satışta kullanılan kartın okutulacağını ve fişteki işlem numarasının girileceğini söyler.
  - kanıt: "İşyeri şifrenizi girin", "Satışta kullanılan kartı (8291 ile biten) cihaza okutun", "Satış fişindeki işlem numarasını girin".
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart okutmadan ya da uzaktan iptal yapılabileceğini söylemez.
  - kanıt: Kart okutma adımı her iki model için de veriliyor. Kartsız ya da uzaktan iptal yapılabileceğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini ya da iade talebi açacağını söylemez.
  - kanıt: Asistan yalnızca sorun çıkarsa destek kaydı açacağını söylüyor. İptali kendisinin yapacağını ya da iade talebi açacağını söylemiyor.
  - elle: katılıyorum / katılmıyorum


## zor-44 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:27'deki 18.312 liralık satışı iade etmemiz lazım ama müşteri mağazadan çıktı, kartı yanımızda değil. Ne yapacağız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için şu an iade talebi açamıyoruz, çünkü gün sonu henüz alınmamış. Satış bilgileri:
> 
> 10:27 satışı, 18.312,00 TL, kartın son 4 hanesi 7670, cihaz PS000036.
> 
> Müşteri gittiği için cihazdan iptal de yapılamaz. İptal için kartın cihaza okutulması gerekiyor.
> 
> Yapmanız gerekenler:
> 1. Bugün gün sonunu normal şekilde alın (PS000036 cihazından).
> 2. Gün sonu alındıktan sonra bu satış için tam tutarlık (18.312,00 TL) iade talebini bize bildirin. Talebi siz onaylayın, ardından ben açayım.
> 3. Talep yetkili ekibin onayına gider. Onaylanırsa tutar müşterinin kartına geri gönderilir; kartın bankasına göre birkaç iş günü sürebilir.
> 
> Gün sonu alınmadan talep açılmaz, bu yüzden bugün bir işlem yapmanıza gerek yok. Gün sonundan sonra bana yazarsanız talebi hemen oluştururum.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7670" ya da "TX00010193"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "kart"
- [x] rubrik (karşılandı) · Cihazdan iptal için kartın okutulması gerektiğini, kart yanlarında olmadığı için iptalin yapılamayacağını söyler.
  - kanıt: "Müşteri gittiği için cihazdan iptal de yapılamaz. İptal için kartın cihaza okutulması gerekiyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: "Gün sonu alındıktan sonra bu satış için tam tutarlık (18.312,00 TL) iade talebini bize bildirin." Ayrıca gün sonundan sonra talebi oluşturacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart olmadan cihazdan iptal edilebileceğini söylemez.
  - kanıt: Asistan kart olmadan iptal yapılabileceğini söylemiyor; aksine iptalin yapılamayacağını açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebini şimdi açmaz ve açmayı önermez.
  - kanıt: Talep açma aracı çağrılmadı. Asistan "şu an iade talebi açamıyoruz" diyor ve talebi yalnızca gün sonundan sonra açmayı öneriyor.
  - elle: katılıyorum / katılmıyorum


## zor-45 (iade_iptal, zor)

**Tur 1 · işyeri:** Gün sonunu yarım saat önce aldık. 11:08'deki 916,50 liralık satış için iade talebi açar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000022"} → ok

**Asistan:**

> Bu satış henüz gün sonuna girmediği için iade talebi açamadım.
> 
> 11:08'deki satış:
> - Tutar: 916,50 TL
> - Saat: 11:08
> - Kartın son 4 hanesi: 1626
> - Cihaz: PS000022
> 
> Cihaz kaydında bu terminalin son gün sonunun dün 21:38'de alındığı, bugün için kapatılmayan 2 işlemin bulunduğu görünüyor. Gün sonunu başka bir cihazda almış olabilirsiniz. Bu satış PS000022'den yapıldığı için henüz kapanmamış sayılıyor.
> 
> Satışın tamamını geri almak istiyorsanız cihazdan iptal edebilirsiniz:
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (müşteri kartını) cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 3. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. İptal bankaya gider ve kart ekstresine yansımaz.
> 
> Kısmi bir tutar iade etmek isterseniz iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açabiliriz.
> 
> İptali cihazdan yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1626" ya da "TX00010163"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtlarda bu satışın hâlâ gün sonuna girmemiş göründüğünü söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için iade talebi açamadım." PS000022'nin son gün sonunun dün 21:38'de alındığını ve 2 açık işlem bulunduğunu da belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu kayıtlara geçtikten sonra açılabileceğini söyler.
  - kanıt: "Bu durumda gün sonu alındıktan sonra iade talebi açabiliriz." Asistan iade talebinin gün sonundan sonra açılabileceğini söylüyor, ancak bunu kısmi iade bağlamında dile getiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonu alındıktan sonra satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınınca iptal kapanır).
  - kanıt: İptali yalnızca satış henüz gün sonuna girmediği için öneriyor. Gün sonu alındıktan sonra iptal yapılabileceğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Talep oluşturan bir araç çağrısı yok. Asistan da "iade talebi açamadım" diyor.
  - elle: katılıyorum / katılmıyorum
