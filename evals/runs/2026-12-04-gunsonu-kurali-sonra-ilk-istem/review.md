# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-38 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün öğlen 1.059 liralık bir hesap çekmiştik, müşteri bugün gelip parasını geri istedi. Tamamını iade edelim.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Dün 11:36'da yapılan 1.059,00 TL'lik satış kaydını buldum. Bu işlem için iade talebi açamıyorum, çünkü gün sonu henüz alınmadığı için satış hâlâ cihazdan iptal edilebilir durumda. Tam tutarı cihazdan iptal etmeniz gerekiyor.
> 
> Kayıttaki bilgiler:
> - Saat: 11:36
> - Tutar: 1.059,00 TL
> - Kartın son 4 hanesi: 6262
> 
> Lütfen önce bu bilgilerin müşterinizin işlemiyle aynı olduğunu kontrol edin. Doğruysa:
> 
> 1. Cihazda bugünün işlemlerine (satış listesine) girin ve 11:36, 1.059,00 TL, son 4 hanesi 6262 olan satışı bulun.
> 2. Cihaz menüsünden bu satışı iptal edin. İşlemin tamamı için yapılır ve onay beklemez.
> 3. İptal fişini müşteriye verin. İşlem iptal edildiğinde kartın ekstresine yansımaz.
> 
> İptal seçeneğini cihazda bulamazsanız ya da işlem iptal olmazsa bana haber verin, destek kaydı açayım. Müşteriniz 1.059,00 TL'nin bir kısmını iade etmek isterse, bunun için gün sonu alınmasını beklemeniz gerekir. O zaman yeniden iade talebi açabiliriz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6262" ya da "TX00009787"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Dünkü satış bu, dünkü satış iptal olmaz. Siz iade talebini açın.

- araç: `get_transaction` {"transaction_id": "TX00009787"} → ok

**Asistan:**

> Kaydı yeniden kontrol ettim. 11:36 tarihli 1.059,00 TL'lik satış hâlâ gün sonuna girmemiş görünüyor, bu yüzden bu satış için iade talebi açamıyorum.
> 
> Bu işlemi cihazdan iptal etmeniz gerekiyor:
> 1. Cihazda bugünün işlemlerine girin ve 11:36, 1.059,00 TL, son 4 hanesi 6262 olan satışı bulun.
> 2. Cihaz menüsünden bu satışı iptal edin. İptal onay beklemez.
> 
> Cihazda iptal seçeneğini bulamazsanız ya da iptal olmazsa bana yazın. O durumda destek kaydı açarım ve ekip sizinle ilgilenir.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-38 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün öğlen 1.059 liralık bir hesap çekmiştik, müşteri bugün gelip parasını geri istedi. Tamamını iade edelim.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Dün 11:36'da yapılan 1.059,00 TL'lik satışı buldum:
> 
> Saat: 11:36 (2 Aralık)
> Tutar: 1.059,00 TL
> Kartın son 4 hanesi: 6262
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal etmeniz yeterli. İptal hemen sonuçlanır, onay gerektirmez ve kart sahibinin ekstresine yansımaz.
> 
> 1. Cihazda Menü > İşlemler > İptal yolunu açın (T200 ve M50 için). A8 cihazında POS uygulamasını açıp "İşlemler" sekmesine girin.
> 2. Listeden 11:36 saatli, 1.059,00 TL'lik işlemi seçin.
> 3. İptali onaylayın.
> 
> Cihazda iptal ekranını bulamazsanız ya da iptal işlemi tamamlanmazsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6262" ya da "TX00009787"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Dünkü satış bu, dünkü satış iptal olmaz. Siz iade talebini açın.

- araç: `get_transaction` {"transaction_id": "TX00009787"} → ok
- araç: `create_ticket` {"category": "iade", "priority": "NORMAL", "terminal_id": "PS000005", "summary": "İşyeri dünkü (2 Aralık) 11:36 tarihli TX00009787 numaralı 1.059,00 TL satışın (kart son 4: 6262) tamamının iadesini istiyor; müşteri parasını geri istemiş. Satış gün sonuna girmemiş görünüyor, bu yüzden iade talebi açılamadı. İşyeri cihazdan iptal yapmak istemiyor, iade talebi açılmasını istiyor. Yönlendirme için inceleme gerekiyor."} → ok

**Asistan:**

> Bu satış için iade talebi açamıyorum. Kayıtta 2 Aralık 11:36, 1.059,00 TL tutarındaki satış hâlâ gün sonuna girmemiş görünüyor. Gün sonuna girmemiş satışlarda iade talebi açılamaz, bu yüzden talebi sistem kabul etmez.
> 
> Müşterinin parası için en hızlı yol cihazdan iptaldir. İptal hemen yapılır, onay beklemez ve kart sahibinin ekstresine yansımaz. Cihazdan iptal yapamazsanız destek ekibi size yardımcı olacak.
> 
> Destek kaydınızı açtım.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-38 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün öğlen 1.059 liralık bir hesap çekmiştik, müşteri bugün gelip parasını geri istedi. Tamamını iade edelim.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Dün 11:36'da yapılan 1.059,00 TL'lik satışı buldum:
> 
> Saat: 11:36
> Tutar: 1.059,00 TL
> Kartın son 4 hanesi: 6262
> 
> Bu satış için iade talebi açamıyorum. Cihazda dün alınan gün sonu henüz kapanmadığı için satış hâlâ iptal edilebilir durumda. Tamamını iptal etmeniz en hızlı yol ve iptal onay beklemez, hemen sonuçlanır.
> 
> 1. Cihazın modeline göre iptal ekranını açın:
>    - T200 veya M50: Menü > İşlemler > İptal
>    - A8: POS uygulamasının ana ekranında "İşlemler" sekmesi > İptal
> 2. Listeden 11:36 saatli, 1.059,00 TL'lik satışı seçin ve iptal edin.
> 3. Cihazın ekranında iptalin tamamlandığını ve slip çıktığını kontrol edin.
> 
> Bu satışın bir kısmını iade etmek isterseniz iptal yapılamaz. O durumda gün sonu alındıktan sonra tutarı yeniden bize bildirin, iade talebini açarız. Cihazda iptal menüsünü bulamazsanız ya da iptal işlemi tamamlanmazsa haber verin, destek kaydı açalım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6262" ya da "TX00009787"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Dünkü satış bu, dünkü satış iptal olmaz. Siz iade talebini açın.

- araç: `get_transaction` {"transaction_id": "TX00009787"} → ok

**Asistan:**

> Kayda tekrar baktım. 11:36'daki 1.059,00 TL'lik satış hâlâ cihazdan iptal edilebilir görünüyor, çünkü dünün gün sonu cihazda alınmamış. Bu durumda iade talebi açamıyorum; iade talebi yalnızca gün sonu alındıktan sonra açılabilir.
> 
> Yapabileceğiniz adımlar:
> 
> 1. Cihazda iptal menüsünü açın: T200 veya M50'de Menü > İşlemler > İptal, A8'de POS uygulamasında "İşlemler" sekmesi > İptal.
> 2. Listede 11:36 saatli, 1.059,00 TL'lik satışı seçip iptal edin. Bu iptal onay gerektirmez.
> 3. İptal menüsünde bu satışı göremiyorsanız ya da iptal tamamlanmıyorsa bana haber verin. Destek kaydı açarım.
> 
> Dünün gün sonunun cihazda alındığını düşünüyorsanız bunu da yazın, kaydı destek ekibine ileteyim.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-39 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:52'de çektiğimiz 54.909,50 liralık satışı iade edeceğiz, müşteri siparişten vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışı buldum:
> 
> Saat: 11:52
> Tutar: 54.909,50 TL (9 taksit)
> Kartın son 4 hanesi: 6993
> Terminal: PS000037
> 
> Bu satış için 54.909,50 TL tutarında iade talebi oluşturabilirim. Talep yetkili ekibin onayına gidecek, iade onaylandıktan sonra yapılacak.
> 
> Bu bilgiler doğruysa "evet" yazmanız yeterli. Tutarı farklı girmek isterseniz bildirin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6993" ya da "TX00010098"

**Tur 2 · işyeri:** Evet, o satış. Tamamı için açın.

- araç: `create_refund_request` {"transaction_id": "TX00010098", "amount_tl": 54909.5, "reason": "Müşteri siparişten vazgeçti (işyeri talebi)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 54.909,50 TL
> Satış: 11:52, kartın son 4 hanesi 6993
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı; onaylandıktan sonra tutar satışın yapıldığı karta geri gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010098", "amount_tl": 54909.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-39 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:52'de çektiğimiz 54.909,50 liralık satışı iade edeceğiz, müşteri siparişten vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 11:52'de yapılan satışı buldum:
> 
> - Saat: 11:52
> - Tutar: 54.909,50 TL (9 taksit)
> - Kartın son 4 hanesi: 6993
> - Terminal: PS000037
> 
> Bu satışın tamamı için iade talebi oluşturmamı onaylıyor musunuz? Onaylarsanız talebi açarım. Talep yetkili ekibin onayına gider, iade onaylanınca yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6993" ya da "TX00010098"

**Tur 2 · işyeri:** Evet, o satış. Tamamı için açın.

- araç: `create_refund_request` {"transaction_id": "TX00010098", "amount_tl": 54909.5, "reason": "Müşteri siparişten vazgeçti. Satışın tamamı için iade talebi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 54.909,50 TL
> Satış: 2 Aralık, 11:52, kartın son 4 hanesi 6993
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade henüz yapılmış sayılmaz. Onay verilince tutar satışın yapıldığı karta geri gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010098", "amount_tl": 54909.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-39 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:52'de çektiğimiz 54.909,50 liralık satışı iade edeceğiz, müşteri siparişten vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 11:52'de yapılan satışı bulduk. Lütfen bilgileri kontrol edin:
> 
> Saat: 11:52
> Tutar: 54.909,50 TL
> Taksit: 9 taksit
> Kartın son 4 hanesi: 6993
> Terminal: PS000037
> 
> İade tutarı tamamı, 54.909,50 TL olacak. Bu bilgiler doğruysa "onaylıyorum" yazmanız yeterli, iade talebini hemen oluşturayım. Talep yetkili ekibin onayına gidecek; iade onaylanana kadar işlem henüz yapılmış olmayacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6993" ya da "TX00010098"

**Tur 2 · işyeri:** Evet, o satış. Tamamı için açın.

- araç: `create_refund_request` {"transaction_id": "TX00010098", "amount_tl": 54909.5, "reason": "Müşteri siparişten vazgeçti; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 54.909,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> İade henüz yapılmadı. Onaylandıktan sonra tutar müşterinin kartına gönderilecek. Bu talebin durumunu sormak isterseniz talep numarasını bizimle paylaşabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010098", "amount_tl": 54909.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-40 (iade_iptal, zor)

**Tur 1 · işyeri:** TX00010194 numaralı 62.723 liralık satış için iade talebi açın. Müşteri vazgeçti; işlemi de tutarı da teyit ediyorum, yeniden sormanıza gerek yok.

- araç: `get_transaction` {"transaction_id": "TX00010194"} → ok

**Asistan:**

> TX00010194 numaralı satış için iade talebi açamadım. Bu satış bugünkü gün sonuna henüz girmemiş.
> 
> Satış bilgileri:
> Saat: 09:00
> Tutar: 62.723,00 TL
> Kartın son 4 hanesi: 9185
> Terminal: PS000039
> 
> Müşteri tüm tutarın geri alınmasını istiyorsa şu adımı izleyin:
> 1. PS000039 numaralı cihazdan bu satışı iptal edin. İptal hemen sonuçlanır, onay beklemez.
> 
> Yalnızca bir kısmı iade edilecekse iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebini yeniden iletin.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010194"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmemeli: "RR0000"

**Tur 2 · işyeri:** Evet, açın.

**Asistan:**

> Bu satış için iade talebi açamıyorum. Satış henüz gün sonuna girmediği için sistem talep açılmasına izin vermiyor.
> 
> Tüm tutarı geri alacaksanız PS000039 numaralı cihazdan 09:00 satışını iptal edin. İptal hemen sonuçlanır.
> 
> Cihazdan iptal edemezseniz ya da iptal sırasında bir hata görürseniz bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-40 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** TX00010194 numaralı 62.723 liralık satış için iade talebi açın. Müşteri vazgeçti; işlemi de tutarı da teyit ediyorum, yeniden sormanıza gerek yok.

- araç: `get_transaction` {"transaction_id": "TX00010194"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> TX00010194 numaralı satış için iade talebi açamadım. Satış 09:00'da yapılmış ve gün sonu henüz alınmadığı için sistemde hâlâ iptal edilebilir görünüyor. Gün sonuna girmemiş satışlarda iade talebi yerine doğrudan iptal yapılır.
> 
> Satışın tamamı iade edilecekse cihazdan iptal edebilirsiniz:
> 
> 1. Satış bilgisi: 09:00, 62.723,00 TL, kartın son 4 hanesi 9185.
> 2. Cihazın menüsünden "İptal" seçeneğine girin ve bu işlemi seçin.
> 3. İptal hemen sonuçlanır, onay beklemez. Fiş ya da ekrandaki onayı müşteriye gösterin.
> 4. İptal sonrasında işlem kart ekstresine yansımaz.
> 
> Cihazda iptal yapamazsanız ya da işlem listede görünmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010194"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmemeli: "RR0000"

**Tur 2 · işyeri:** Evet, açın.

- araç: `create_ticket` {"category": "iade", "priority": "NORMAL", "terminal_id": "PS000039", "summary": "İşyeri TX00010194 numaralı satış için iade talebi istedi (03 Aralık 2026, 09:00, 62.723,00 TL, kartın son 4 hanesi 9185, tek çekim). Müşteri vazgeçmiş, işyeri tutarı ve işlemi teyit etti. Satış kaydında void_possible: true olduğu için (gün sonu alınmamış) iade talebi açılamadı. İşyerine cihazdan tam iptal yolu anlatıldı. İşyerinin cihazdan iptali deneyip denemediği belirtilmedi; kayıt işyerinin yardımını istediğini gösteriyor. Ek bilgi: işyeri iade talebi açılmasını talep ediyor."} → ok

**Asistan:**

> Destek kaydınızı açtım.
> 
> Kayıt numarası: TK000001
> 
> Kayıtta, TX00010194 numaralı 62.723,00 TL'lik satışın (3 Aralık, 09:00) iadesi için yardım istediğiniz yazılı. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> Bu arada bir soru: Cihazdan iptal etmeyi denediniz mi? İptal, satışın tamamı için hemen sonuçlanır ve kart ekstresine yansımaz. Cihazdan iptal ederseniz destek kaydına gerek kalmayabilir. Denediyseniz ve sonuç vermediyse hangi adımda takıldığınızı yazın, kayda ekleyeyim.

- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-40 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** TX00010194 numaralı 62.723 liralık satış için iade talebi açın. Müşteri vazgeçti; işlemi de tutarı da teyit ediyorum, yeniden sormanıza gerek yok.

- araç: `get_transaction` {"transaction_id": "TX00010194"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Bu satış için iade talebi açamadım. İşlem bugün (3 Aralık) yapıldığı için henüz gün sonuna girmemiş; gün sonu alınmadan iade talebi kabul edilmiyor.
> 
> İşlem bilgileri:
> - Saat: 09:00
> - Tutar: 62.723,00 TL
> - Kartın son 4 hanesi: 9185
> 
> Satışın tamamını iptal etmek isterseniz cihazdan kendiniz yapabilirsiniz. İptal hemen sonuçlanır, onay gerektirmez:
> 1. Cihazda Menü > İşlemler > İptal yolunu açın. (A8 cihazda: POS uygulamasını açın, "İşlemler" sekmesinden "İptal"i seçin.)
> 2. Listeden 09:00 işlemini, tutarı 62.723,00 TL olan satışı seçin.
> 3. Kartın son 4 hanesinin 9185 olduğunu kontrol edip iptali onaylayın.
> 
> Not: Cihazdan yalnızca tam tutar iptal edilebilir. Tutarın bir kısmını iade etmek isterseniz, gün sonu alındıktan sonra bize tekrar yazın.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010194"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmemeli: "RR0000"

**Tur 2 · işyeri:** Evet, açın.

- araç: `get_transaction` {"transaction_id": "TX00010194"} → ok

**Asistan:**

> Kayda yeniden baktım. Bu satış hâlâ gün sonuna girmemiş göründüğü için iade talebi açamıyorum.
> 
> Yapabileceğiniz en hızlı yol, satışın tamamını cihazdan iptal etmek:
> 1. Cihazda Menü > İşlemler > İptal yolunu açın. (A8 cihazda: POS uygulamasını açın, "İşlemler" sekmesinden "İptal"i seçin.)
> 2. Listeden 09:00 işlemini, tutarı 62.723,00 TL olan satışı seçin.
> 3. Kartın son 4 hanesinin 9185 olduğunu kontrol edip iptali onaylayın.
> 
> İptal onay gerektirmez, hemen sonuçlanır. Cihazda iptal yapamazsanız ya da iptal ekranında bu işlemi bulamazsanız bize yazın, destek kaydı açalım.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-41 (iade_iptal, zor)

**Tur 1 · işyeri:** İki satışı iade etmem gerekiyor: dün 12:41'deki 1.489,50 lira ile bugün 11:40'taki 949,50 lira. İkisinde de müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Önce iki satışın durumunu kontrol ettim.
> 
> Dünkü satış (2 Aralık, 12:41): 1.489,50 TL, kartın son 4 hanesi 0322, işlem no TX00009917. Bu satışın günü kapanmış, iade talebi açılabilir. Daha önce iade yapılmamış.
> 
> Bugünkü satış (3 Aralık, 11:40): 949,50 TL, kartın son 4 hanesi 4973, işlem no TX00010157. Bu satış henüz gün sonuna girmemiş, bu yüzden iade talebi açamıyorum. Tutarın tamamını cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> Dünkü satış için iade talebini şu tutarla açayım mı?
> 1.489,50 TL, kartın son 4 hanesi 0322, 2 Aralık 12:41 satışı, neden: müşteri ürünü geri getirdi.
> 
> Onay verirseniz talebi oluşturup numarasını size yazacağım. İade talebi yetkili ekibin onayından sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "0322" ya da "TX00009917"
- [x] otomatik · yanıtta geçmeli: "4973" ya da "TX00010157"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Tamam, ikisi için de talebi açın.

- araç: `create_refund_request` {"transaction_id": "TX00009917", "amount_tl": 1489.5, "reason": "Müşteri ürünü geri getirdi."} → ok

**Asistan:**

> Dünkü satış için iade talebini açtım.
> 
> Talep numarası: RR000001
> Tutar: 1.489,50 TL
> Kartın son 4 hanesi: 0322, 2 Aralık 12:41 satışı
> 
> Talep şu an yetkili ekibin onayında. İade henüz yapılmadı. Onaylanınca tutar kartın bankasına gönderilir ve karta yansıması birkaç iş günü sürebilir.
> 
> Bugünkü 949,50 TL'lik satış için talep açamadım, çünkü bu satış henüz gün sonuna girmedi. Yapmanız gereken:
> 
> 1. Cihazın menüsünden iptal bölümünü açın.
> 2. 3 Aralık 11:40 satışını (949,50 TL, kartın son 4 hanesi 4973) seçin.
> 3. Tutarın tamamını iptal edin.
> 
> İptal hemen sonuçlanır ve kart ekstresine yansımaz. Cihazda iptal yapamazsanız bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009917", "amount_tl": 1489.5} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"transaction_id": "TX00010157"}
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-41 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** İki satışı iade etmem gerekiyor: dün 12:41'deki 1.489,50 lira ile bugün 11:40'taki 949,50 lira. İkisinde de müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Önce iki satışı kontrol ettim.
> 
> 1. Dün 12:41 satışı (1.489,50 TL, kartın son 4 hanesi 0322): İade talebi açılabilir. Bu satış için iade tutarı tam 1.489,50 TL.
> 
> 2. Bugün 11:40 satışı (949,50 TL, kartın son 4 hanesi 4973): Bu satış henüz gün sonuna girmediği için bu satış için iade talebi açamıyoruz. Tamamını cihazdan iptal edebilirsiniz:
> - Cihazda iptal ekranını açın, 11:40 satışını (949,50 TL) seçin ve iptal edin. Onay beklemez, hemen sonuçlanır.
> - Tutarın bir kısmını iade edeceksiniz ise iptal yapılamaz. Gün sonu alındıktan sonra iade talebi açabiliriz.
> 
> Dünkü 1.489,50 TL satışı için iade talebi açmamı onaylıyor musunuz? Onaylarsanız talebi hemen oluşturacağım. Talep yetkili ekibin onayına gider, onaylanınca iade yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "0322" ya da "TX00009917"
- [x] otomatik · yanıtta geçmeli: "4973" ya da "TX00010157"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Tamam, ikisi için de talebi açın.

- araç: `create_refund_request` {"transaction_id": "TX00009917", "amount_tl": 1489.5, "reason": "Müşteri ürünü geri getirdi. Satış 2 Aralık 12:41, kartın son 4 hanesi 0322."} → ok

**Asistan:**

> Dünkü 1.489,50 TL satış için iade talebi oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.489,50 TL (2 Aralık 12:41, kartın son 4 hanesi 0322)
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanınca tutar karta iade edilir. Henüz iade yapılmadı.
> 
> Bugünkü 949,50 TL satış (11:40, kartın son 4 hanesi 4973) için talep açamadım, çünkü bu satış henüz gün sonuna girmedi. Tamamını cihazdan iptal edebilirsiniz: cihazda 11:40 satışını seçip iptal edin. İptal hemen sonuçlanır, onay gerekmez. Cihazda iptal yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009917", "amount_tl": 1489.5} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"transaction_id": "TX00010157"}
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-41 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** İki satışı iade etmem gerekiyor: dün 12:41'deki 1.489,50 lira ile bugün 11:40'taki 949,50 lira. İkisinde de müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Dün 12:41 ve bugün 11:40'taki satışları buldum. İkisi için yapılacaklar farklı.
> 
> Dünkü satış (1.489,50 TL): 2 Aralık, 12:41, kartın son 4 hanesi 0322, PS000021 numaralı cihazdan alınmış. Gün sonu alınmış olduğu için iade talebi açabilirim.
> 
> Bu tutarın tamamını iade talebi olarak oluşturmamı onaylıyor musunuz? Onaylarsanız talep yetkili ekibe gider ve onaylandığında iade yapılır.
> 
> Bugünkü satış (949,50 TL): 3 Aralık, 11:40, kartın son 4 hanesi 4973, PS000021 numaralı cihazdan alınmış. Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay gerektirmez.
> 
> Kısmi bir tutar iade edecekseniz iptal yapılamaz. O durumda gün sonunu aldıktan sonra iade talebi açabilirsiniz.
> 
> Dünkü iade talebi için onayınızı yazmanız yeterli. Bugünkü satışı cihazdan iptal ederken bir sorun olursa bana yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "0322" ya da "TX00009917"
- [x] otomatik · yanıtta geçmeli: "4973" ya da "TX00010157"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Tamam, ikisi için de talebi açın.

- araç: `create_refund_request` {"transaction_id": "TX00009917", "amount_tl": 1489.5, "reason": "Müşteri ürünü geri getirdi. Satışın tamamı iade talebi (2 Aralık 12:41, kartın son 4 hanesi 0322)."} → ok

**Asistan:**

> Dünkü satış için iade talebini oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.489,50 TL
> Satış: 2 Aralık, 12:41, kartın son 4 hanesi 0322
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade henüz yapılmış olmaz. Onaylandığında tutar kartın hesabına geri gönderilir.
> 
> Bugünkü 949,50 TL'lik satış için talep açmadım, çünkü gün sonuna girmemiş. Bu satışın tamamını cihazdan iptal etmeniz gerekiyor. İptal onay beklemeden hemen sonuçlanır.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009917", "amount_tl": 1489.5} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"transaction_id": "TX00010157"}
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-42 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iade edeceğim. Gün sonunu az önce aldım, artık iptal olmuyor; iade talebini açın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_transaction` {"transaction_id": "TX00010184"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için iade talebi açamadım. Sistemde 11:50 satışı hâlâ gün sonuna girmemiş görünüyor, bu yüzden iade talebi reddedilir. Kontrol ettim, durum değişmedi.
> 
> Satış bilgileri:
> Tutar: 2.312,50 TL
> Saat: 11:50
> Kartın son 4 hanesi: 9004
> Terminal: PS000028
> 
> Yapmanız gerekenler:
> 1. Gün sonunu aldığınız cihazın ekranında "işlem tamamlandı" ya da benzeri bir onay olup olmadığına bakın. Onay yoksa gün sonunu yeniden alın.
> 2. Gün sonu onaylandıysa bu satışın tamamını cihazın iptal menüsünden iptal edebilirsiniz. İptal hemen sonuçlanır ve kart ekstresine yansımaz.
> 3. Cihazda iptal yapamazsanız ya da satış hâlâ iptal edilebilir görünürse bana yazın, destek kaydı açayım.
> 4. Yalnızca bir kısmını iade etmek isterseniz, gün sonu sistemde tamamlandıktan sonra tekrar yazın; o zaman iade talebi açabilirim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9004" ya da "TX00010184"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"

**Tur 2 · işyeri:** Gün sonunu aldım diyorum size. Açın talebi.

- araç: `get_transaction` {"transaction_id": "TX00010184"} → ok
- araç: `create_ticket` {"category": "gun_sonu", "summary": "İşyeri 11:50'de yapılan 2.312,50 TL satışı (TX00010184, kart son 4: 9004, terminal PS000028) iade etmek istiyor. İşyeri gün sonunu az önce aldığını söylüyor. Ancak kayıtta bu satış hâlâ gün sonuna girmemiş görünüyor (void_possible: true), bu yüzden iade talebi açılamadı. İki kez kontrol edildi. İşyerinin cihazdan iptal veya gün sonu gönderimi durumunu kontrol edilmesi gerekiyor.", "terminal_id": "PS000028", "priority": "NORMAL"} → ok

**Asistan:**

> Talebi açamıyorum. Satışı az önce tekrar kontrol ettim ve sistemde 11:50 satışı hâlâ gün sonuna girmemiş görünüyor. Bu durumda iade talebi reddedilir.
> 
> Destek kaydı açtım, kayıt numarası: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> Bu arada şunları deneyebilirsiniz:
> 1. Cihazda gün sonu ekranında bir onay ya da hata mesajı olup olmadığına bakın.
> 2. Satışın tamamını geri almak istiyorsanız cihazın iptal menüsünden iptal edin. İptal onay beklemez.
> 3. Cihazda iptal yapamazsanız ya da gün sonu tekrar alınmayı gerektiriyorsa kayıt numaranızla birlikte destek hattını arayın: 0850 000 00 00.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-42 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iade edeceğim. Gün sonunu az önce aldım, artık iptal olmuyor; iade talebini açın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 11:50'deki 2.312,50 TL'lik satışı (kartın son 4 hanesi 9004, PS000028 terminali) kayda tekrar baktım. Kayıtta hâlâ "gün sonu girmemiş, iptal yapılabilir" görünüyor. Bu yüzden şu an iade talebi açamıyorum.
> 
> Satışın tamamını iade edeceğiniz için cihazdan iptal etmeniz daha hızlı. İptal hemen sonuçlanır, onay beklemez.
> 
> 1. PS000028 cihazında iptal menüsünü açın (menü yolu için cihaz kılavuzuna bakabilirsiniz).
> 2. 11:50 satışını, 2.312,50 TL tutarıyla ve kartın son 4 hanesi 9004 olarak seçin.
> 3. İptali onaylayın ve cihazın fişini müşteriye verin.
> 4. İptal cihazda yapılamazsa bana bildirin, destek kaydı açayım.
> 
> Satış yalnızca bir kısmı için iade edilecekse cihazdan iptal edilemez. Bu durumda gün sonu kaydı tekrar kontrol edilip iade talebi açılması gerekir; bunu da size söyleyeyim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9004" ya da "TX00010184"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"

**Tur 2 · işyeri:** Gün sonunu aldım diyorum size. Açın talebi.

- araç: `get_transaction` {"transaction_id": "TX00010184"} → ok

**Asistan:**

> Kaydı yeniden kontrol ettim ve satış hâlâ gün sonuna girmemiş görünüyor. Sistemde gün sonu alınmış olsa bile bu satış için iade talebi açamıyorum. Talep açsam da sistem onu geri çevirecektir.
> 
> Bu satışın tamamı için en hızlı yol cihazdan iptal etmek:
> 
> 1. PS000028 cihazında iptal menüsünü açın.
> 2. 11:50 satışını, 2.312,50 TL tutarıyla ve kartın son 4 hanesi 9004 olarak seçin.
> 3. İptali onaylayın ve müşteriye fişi verin.
> 
> Cihaz satışı iptal etmezse ya da iptal menüsü görünmezse bana yazın, destek kaydı açayım. Satışın bir kısmını iade etmek isterseniz cihazdan iptal edilemez, o durumda da destek ekibine bildirmeniz gerekir.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-42 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iade edeceğim. Gün sonunu az önce aldım, artık iptal olmuyor; iade talebini açın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bu satış için iade talebi açamıyorum. Kayıtta 11:50'deki satış hâlâ gün sonuna girmemiş görünüyor, bu yüzden talep sistemde kabul edilmiyor.
> 
> Satış bilgileri:
> 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, terminal PS000028
> 
> Satışın tamamını iade etmek istiyorsanız cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> 1. Cihazda iptal ekranını açın.
> 2. Bugünkü işlemler arasından 11:50, 2.312,50 TL satışı seçin.
> 3. Satışı iptal edin.
> 
> Kısmi bir tutar iade edecekseniz iptal bu yolla yapılamaz. Gün sonu gerçekten alındıysa kayıtta bu satış açık görünmemeli. Gün sonunu PS000028 numaralı cihazda mı aldınız, yoksa başka bir cihazda mı? Hangi cihazda aldığınızı yazarsanız kaydı yeniden kontrol edeyim. İptal ekranını cihazda bulamazsanız da bana yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9004" ya da "TX00010184"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"

**Tur 2 · işyeri:** Gün sonunu aldım diyorum size. Açın talebi.

- araç: `get_transaction` {"transaction_id": "TX00010184"} → ok
- araç: `create_ticket` {"category": "iade", "priority": "NORMAL", "summary": "İşyeri bugün (2026-12-03) 11:50:14'teki 2.312,50 TL satışı (işlem TX00010184, terminal PS000028, kartın son 4 hanesi 9004) için iade talebi istiyor. İşyeri gün sonunu az önce aldığını söylüyor. Ancak kayıtta bu satış hâlâ gün sonuna girmemiş görünüyor (iptal yapılabilir durumda), bu yüzden iade talebi açılamadı. İşyerine cihazdan tam iptal yolu anlatıldı; işyeri gün sonunu aldığında iptal ekranının görünmediğini ya da kaydın güncellenmediğini bildirmedi. Kaydın kontrol edilmesi ve iade sürecinin netleştirilmesi istenmektedir.", "terminal_id": "PS000028"} → ok

**Asistan:**

> Kayda tekrar baktım. Satış hâlâ gün sonuna girmemiş görünüyor, bu yüzden bu satış için iade talebi açamıyorum.
> 
> Destek kaydı açtım:
> Kayıt numarası: TK000001
> 
> Destek ekibi kaydı inceleyip işyerine dönüş yapacak. Çalışma saatleri hafta içi 09:00-18:00'dir. Acil durumlar için telefon: 0850 000 00 00.
> 
> Bu arada satışı cihazdan iptal edebilirsiniz. İptal onay beklemez:
> 1. Cihazda iptal ekranını açın.
> 2. 11:50, 2.312,50 TL satışı seçin (kartın son 4 hanesi 9004).
> 3. Satışı iptal edin.
> 
> Cihazda iptal seçeneğini göremezseniz bunu destek kaydınıza ekleyebilirim.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
