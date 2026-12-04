# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-48 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için cihaza girilecek numara, satış fişinde yazan işlem numarasıdır. Destek sistemindeki TX ile başlayan kayıt numarasını cihaza girmeyin, fişte de cihaz ekranında da geçmez.
> 
> Satışı buldum: bugün 11:11'de 3.789,50 TL, kartın son 4 hanesi 8113. Bu satış henüz gün sonuna girmediği için tamamı cihazdan iptal edilebilir.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 8113) cihaza okutun.
> 4. Cihaz bir işlem numarası önerirse fişteki numarayla karşılaştırın. Farklıysa fişteki numarayı girin.
> 
> Fiş elinizde değilse bu numarayı destek hattından öğrenemeyiz. Bu durumda söyleyin, destek kaydı açayım. Kart işyerinde değilse iptal yapılamaz; o durumda gün sonundan sonra iade talebi gerekir.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu işlemin numarası, destek sistemindeki TX ile başlayan numara değil. Cihaza, satış fişinde yazan işlem numarasını girmeniz gerekiyor.
> 
> Kontrol ettiğim satış:
> Saat: 11:11
> Tutar: 3.789,50 TL
> Kartın son 4 hanesi: 8113
> Terminal: PS000008
> 
> Bu satış henüz gün sonuna girmemiş, yani cihazdan iptal edebilirsiniz. Adımlar:
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (8113 ile biten) cihaza okutun.
> 3. Cihaz işlem numarası isterse, satış fişindeki numarayı girin. Cihaz son işlemin numarasını kendisi önerir; önerdiği numara bu satışın fişindeki numara değilse fişteki numarayla değiştirin.
> 4. Cihaz onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Fişiniz elimizde olmadığı için numarayı buradan size veremem. Fiş yoksa ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihaza girmeniz gereken numara satış fişinde yazan işlem numarasıdır. Bizim sistemdeki TX ile başlayan kayıt numarasını cihaza girmeyin, o cihazda geçmez.
> 
> Saat 11:11 satışı (3.789,50 TL, kartın son 4 hanesi 8113, terminal PS000008) gün sonuna girmediği için cihazdan iptal edebilirsiniz. Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı cihaza okutun. Kart yanınızdaysa devam edebilirsiniz.
> 3. Cihaz işlem numarası istediğinde satış fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onay verip iptal fişi çıkarsa işlem tamamdır. Bu iptal kart ekstresine yansımaz.
> 
> Fişte numara yoksa ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım. Kart yanınızda değilse iptal yapılamaz; o durumda gün sonundan sonra iade talebi açmanız gerekir.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihaza fişteki işlem numarasını girmeniz gerekiyor. Destek sistemindeki TX ile başlayan numara cihazda geçmez, o numarayı girmeyin.
> 
> Kayıtta 11:11'deki 3.789,50 TL'lik satış görünüyor, kartın son 4 hanesi 8113. Bu satış gün sonuna girmediği için cihazdan iptal edilebilir.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifresini girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 8113 olan) cihaza okutun.
> 4. Satış fişindeki işlem numarasını girin. Cihaz son işlemin numarasını kendisi önerebilir; iptal edeceğiniz satış o değilse fişteki numarayla değiştirin.
> 
> Fiş elinizde yoksa cihazda iptal yapamazsınız. Söylerseniz destek kaydı açarım. Kart müşteride değilse iptal yapılamaz; bu durumda gün sonu alındıktan sonra iade talebi açılır.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazın istediği numara, satış fişinde yazan işlem numarasıdır. Sistemdeki TX ile başlayan numara cihaza girilmez.
> 
> Bugünkü 11:11 satışı (3.789,50 TL, kartın son 4 hanesi 8113) gün sonu alınmadığı için cihazdan iptal edilebilir. İptal için:
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihazın önerdiği numara 11:11'deki satışın fişindeki numara değilse, fişteki numarayla değiştirin. Fişteki numara ile tutarı (3.789,50 TL) kontrol edin.
> 4. Onaylanınca iptal fişi çıkar. Bu işlem hiç yapılmamış gibi olur ve müşterinin ekstresine yansımaz.
> 
> Fiş elinizde yoksa bu numarayı destek hattından öğrenemeyiz. Böyle bir durumda haber verin, destek kaydı açalım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış kaydımızda bulundu: 11:11, 3.789,50 TL, kartın son 4 hanesi 8113, VISA. Gün sonu alınmadığı için tamamını cihazdan iptal edebilirsiniz.
> 
> Cihazın istediği işlem numarası satış fişinde yazar. Sistemimizdeki kayıt numarasını cihaza girmeyin, cihazda kabul edilmez.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (VISA, son 4 hanesi 8113) cihaza okutun.
> 3. Cihaz son işlemin numarasını önerirse fişteki numarayla değiştirin. Önerilen numara 11:11'deki satışa ait değilse mutlaka fişteki numarayı yazın.
> 4. Cihaz onaylayınca iptal fişi çıkar. Fişi saklayın.
> 
> Satış fişini bulamazsanız ya da iptal olmazsa bana yazın, destek kaydı açarım. Bu durumda kart müşteride değilse iptal yapılamaz. Böyle olursa gün sonu alındıktan sonra iade talebi açılır.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış kaydı 11:11'deki 3.789,50 TL satışınızla eşleşiyor ve henüz gün sonuna girmemiş, cihazdan iptal edilebilir.
> 
> Cihaza, satış fişinde yazan işlem numarasını girmeniz gerekiyor. Sistemimizdeki kayıt numarasını (TX ile başlayan) girmeyin, cihazda geçmez.
> 
> 1. Cihazın işyeri menüsünden İptal seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (kartın son hanesi 8113) cihaza okutun.
> 4. Cihaz sorduğunda fişteki işlem numarasını girin. Cihaz önerdiği numara fişteki değilse, önerilen numarayı silip fişteki numarayı yazın.
> 
> Fişte numara yoksa ya da iptal yapılamazsa bana bildirin, destek kaydı açayım. Kart yanınızda değilse iptal yapılamaz; gün sonu alındıktan sonra iade talebi açılması gerekir.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> 11:11'deki 3.789,50 TL'lik satış (kartın son 4 hanesi 8113) cihazdan iptal edilebilir durumda. Gün sonu alınmamış, iptal işlemi hemen sonuçlanır.
> 
> Cihaza girmeniz gereken numara, o satışın fişinde yazan işlem numarasıdır. Sistemdeki kayıt numaralarını (TX ile başlayanlar) cihaza girmeyin, onlar fişte ve cihazda yazmaz.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (8113 ile biten) cihaza okutun.
> 3. Cihaz son işlemin numarasını önerirse, fişteki 11:11 satışının numarasıyla değiştirin.
> 4. Cihaz onaylayınca iptal fişi çıkar.
> 
> Fişi bulamazsanız ya da cihaz iptali kabul etmezse bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış bugün 11:11'de PS000008 numaralı cihazda yapılmış, tutarı 3.789,50 TL ve kartın son 4 hanesi 8113. Gün sonu henüz alınmadığı için tamamını cihazdan iptal edebilirsiniz.
> 
> Cihaz, satış fişinde yazan işlem numarasını istiyor. Sistemimizdeki kayıt numarasını size veremem, cihaza girilecek numara fişteki numaradır.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (8113 ile biten) cihaza okutun.
> 3. Cihaz numara isterse fişteki işlem numarasını girin. Cihazın önerdiği numara farklıysa fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Bu fişi müşteriye verin.
> 
> Fiş elinizde değilse iptali cihazda yapamazsınız. Bu durumda bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-48 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış kaydınızda bulundu: 11:11, 3.789,50 TL, VISA kart (son 4 hane 8113), PS000008 numaralı cihazdan yapılmış. Gün sonu henüz alınmadığı için cihazdan iptal edebilirsiniz.
> 
> Cihaza girmeniz gereken numara, satış fişinin üstünde yazan işlem numarasıdır. Sistemimizdeki TX ile başlayan kayıt numarası cihazda geçmez, onu girmeyin.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı cihaza okutun.
> 3. Cihaz bir numara önerirse, fişteki numarayla aynı olup olmadığına bakın. Değilse fişteki numarayı girin.
> 4. Cihaz onayladığında iptal fişi çıkar. Bu fişi saklayın.
> 
> Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-49 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için şu an iade talebi açamıyorum, çünkü gün sonu henüz alınmamış. Satışın tamamı iptal edilebilir, bunu cihazdan kendiniz yapabilirsiniz.
> 
> Satış: 11:12, 990,50 TL, kartın son 4 hanesi 2746
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> Onaylanınca iptal fişi çıkar ve tutar müşterinin ekstresine yansımaz. Müşteri gittiyse ya da kart elinizde değilse, gün sonu aldıktan sonra iade talebi açabiliriz. Bu durumda iade, kartın bankasına göre birkaç iş günü içinde karta döner.
> 
> Cihazda iptali yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "priority": "NORMAL", "summary": "Bugün 11:12 tarihli 990,50 TL satışın (kartın son 4 hanesi 2746, terminal PS000024) tamamı iptal edilmek isteniyor; müşteri vazgeçti. Satış fişi bulunamadığı için cihazdaki iptal adımında gerekli işlem numarası girilemiyor. Destek sistemindeki kayıt numarası cihaza girilmemeli. Gün sonu alınmadığı için satış iade talebine uygun değil (void_possible aktif). İşyerinden iptal için yardım veya yönlendirme bekleniyor.", "terminal_id": "PS000024"} → ok

**Asistan:**

> Hayır, sistemdeki TX ile başlayan numarayı cihaza yazmayın. Bu numara bizim destek kayıt numaramız; satış fişinde ve cihazda yer almaz, iptal için kullanılamaz.
> 
> Fiş bulunamadığı için iptali cihazdan yapamıyorsunuz. Bu durum için destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi çalışma saatleri içinde (hafta içi 09:00-18:00) sizinle iletişime geçecek. Acil durumda 0850 000 00 00 numaralı hattı arayabilirsiniz.
> 
> Kart işyerinde değilse ya da müşteriye ulaşamıyorsanız, gün sonunu aldıktan sonra iade talebi açabiliriz.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için şu anda iade talebi açamıyorum. 11:12 satışı, 990,50 TL, kartın son 4 hanesi 2746, gün sonuna henüz girmediği için sistem iade talebini kabul etmiyor.
> 
> Satışın tamamı geri alınacaksa cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez:
> 
> 1. Cihazın işyeri menüsünden İptal seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Müşteri gittiyse kart elinizde olmadığı için iptal yapılamaz.
> 4. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> Kart okutulamıyorsa ya da iptal yapılamıyorsa, bana bildirin, destek kaydı açayım. Gün sonu alındıktan sonra iade talebi açılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "priority": "NORMAL", "summary": "Bugün 11:12:27 tarihli, 990,50 TL onaylı satış (kartın son 4 hanesi 2746, terminal PS000024) müşterinin vazgeçmesi nedeniyle iptal edilmek isteniyor. Satış gün sonuna girmediği için iade talebi açılamıyor. İşyerinin satış fişi bulunamadığı için cihazdan iptal adımı tamamlanamıyor; cihazın istediği işlem numarası fişte yazar, fiş bulunamadı. Kartın işyerinde olup olmadığı belirtilmedi. Gün sonu alınmadan iptalin tamamlanması ya da iadenin yapılması için yönlendirme talep ediliyor.", "terminal_id": "PS000024"} → ok

**Asistan:**

> Hayır, sistemimizdeki numara cihaza girilemez. Bu numara destek kayıt sistemimize ait, satış fişinde ve cihaz ekranında yazmaz. Cihaz yanlış numarayla iptali kabul etmez.
> 
> Fişi bulamadığınız için cihazdan iptal şu an yapılamıyor. Bu konuyu destek ekibine ilettim. Kayıt numaranız TK000001. Destek ekibi hafta içi 09:00-18:00 arasında işyerinize dönüş yapacak. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Beklerken, müşterinin kartı işyerindeyse ve fişe ulaşamıyorsanız destek ekibine bunu da söyleyin. Gün sonu alındıktan sonra da iade talebi açılabilir.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugün 11:12'de yapılan 990,50 TL'lik satışı (kartın son 4 hanesi 2746) iade talebi olarak açamıyoruz. Bu satış henüz gün sonuna girmediği için sistem talep açılmasına izin vermiyor. Satışın tamamını cihazdan iptal edebilirsiniz; bu yol iade talebinden daha hızlı ve onay beklemez.
> 
> Cihazdan iptal adımları:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Müşteri kartı yanınızda değilse iptal yapılamaz.
> 4. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar ve tutar müşterinin ekstresine yansımaz. Fişi elinizde bulamazsanız ya da kart okutamıyorsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "summary": "Bugün (2026-12-03) saat 11:12:27'de yapılan 990,50 TL'lik satış (kartın son 4 hanesi 2746, işlem kayıt no TX00010166) müşterinin vazgeçmesi nedeniyle iptal edilmek isteniyor. Satış gün sonuna girmediği için iade talebi açılamıyor (void_possible: true). İşyeri satış fişini bulamadığı için cihazdan iptal adımını tamamlayamıyor; cihazın istediği işlem numarası fişte yazan numaradır, destek sistemindeki TX numarası fişte yoktur ve işyerine verilmemiştir. Yardım: satışın cihazdan iptali veya fiş olmadan iptal için yönlendirme gerekiyor.", "priority": "NORMAL", "terminal_id": "PS000024"} → ok

**Asistan:**

> Hayır, destek sistemindeki TX ile başlayan numarayı cihaza yazamazsınız. Bu numara bizim kayıt numaramızdır, satış fişinde ve cihaz ekranında yer almaz. Cihaza yalnızca satış fişindeki işlem numarasını girebilirsiniz.
> 
> Fiş bulunamadığı için satışı şimdilik cihazdan iptal edemiyorsunuz. Sizin adınıza destek kaydı açtım.
> 
> Kayıt numarası: TK000001
> Terminal: PS000024
> Destek ekibi çalışma saatlerinde (hafta içi 09:00-18:00) size dönüş yapacak. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Bu arada fişi kasa ya da cihaz dökümünde aramanızı öneririm. Fiş bulunursa iptal adımlarını yukarıdaki gibi uygulayabilirsiniz.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugün 11:12'de yapılan 990,50 TL'lik satışı iade talebi olarak açamıyorum; satış henüz gün sonuna girmemiş görünüyor.
> 
> Satış bilgileri:
> - Saat: 11:12
> - Tutar: 990,50 TL
> - Kartın son 4 hanesi: 2746
> 
> Satışın tamamı geri alınacaksa cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır, onay gerekmez:
> 1. Cihazın işyeri menüsünden İptal seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (2746 ile biten) cihaza okutun.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> Kart şu an sizde değilse iptal yapılamaz. Bu durumda gün sonu aldıktan sonra iade talebi açabiliriz. Kart okutulduğu halde iptal yapamazsanız bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "terminal_id": "PS000024", "priority": "NORMAL", "summary": "Bugün 11:12:27 tarihli 990,50 TL satış (kartın son 4 hanesi 2746, MASTERCARD, temassız) müşteri vazgeçtiği için iptal edilmek isteniyor. Satış gün sonuna girmediği için iade talebi açılamıyor (void_possible: true). Satış fişi bulunamadığı için cihazdan iptal adımında istenen işlem numarası işyerinde yok. İşyeri, destek sistemindeki kayıt numarasını cihaza girmek istemedi. Destek ekibinden satışın iptali için yardım bekleniyor."} → ok

**Asistan:**

> Hayır, bu numarayı cihaza girmeyin. Bizdeki TX ile başlayan numara destek sistemimizin kayıt numarasıdır, satış fişinde ve cihazda yer almaz. Yanlış numara girmek yanlış işlemin iptaline neden olabilir.
> 
> Fişi bulamadığınız için satışı cihazdan iptal edemiyorsanız destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> Konu: 11:12'deki 990,50 TL satışın iptali (kartın son 4 hanesi 2746)
> 
> Destek ekibi iptal konusunda işyerinize dönüş yapacak. Ekip hafta içi 09:00-18:00 arasında çalışıyor. Acil durumlar için telefon: 0850 000 00 00.
> 
> Bu arada, cihazın önerdiği numarayı yalnızca satışın 11:12'deki işlem olduğundan emin olduğunuzda kullanın. Emin değilseniz girmeyin.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için iade talebi açamıyorum. 11:12'deki 990,50 TL'lik satış henüz gün sonuna girmediği için sistem iade talebini kabul etmiyor. Satışın tamamını iptal etmeniz gerekiyor. İptal cihazdan yapılır ve onay beklemez.
> 
> Satış bilgisi:
> - Saat: 11:12
> - Tutar: 990,50 TL
> - Kartın son 4 hanesi: 2746
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Müşteri gittiyse iptal yapılamaz.
> 4. Cihaz sorduğunda satış fişinde yazan işlem numarasını girin. Cihazın önerdiği numara bu satışa ait değilse fişteki numarayla değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar. Kartı cihaza okutamazsanız ya da fiş elinizde değilse bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "priority": "NORMAL", "summary": "Bugün (2026-12-03) saat 11:12'de yapılan 990,50 TL satış, müşterinin vazgeçmesi nedeniyle iptal edilmek isteniyor. Satış gün sonuna girmediği için iade talebi açılamıyor; tamamının cihazdan iptali gerekiyor. Satış fişi bulunamadığı için cihazın istediği işlem numarası girilemiyor. Kartın son 4 hanesi: 2746. Kart işyerinde mi bilinmiyor; müşteri ayrılmış olabilir. Yardım: iptal için işlem numarası ve iptal işlemi.", "terminal_id": "PS000024"} → ok

**Asistan:**

> Destek kaydınızı açtım. Kayıt numarası: TK000001
> 
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durum için telefon: 0850 000 00 00
> 
> Bu arada şunları yapabilirsiniz:
> 1. Kartı hâlâ işyerindeyse aynı kartı cihaza okutup iptali deneyin; cihaz işlem numarası isterse fiş yerine bu aşamada iptal yapamayacağınızı unutmayın.
> 2. Gün sonu almadan önce satış fişini aramaya devam edin; fiş bulunursa iptali cihazdan kendiniz yapabilirsiniz.
> 3. Gün sonunu almayın. Satış gün sonuna girerse iade ancak gün sonundan sonra talep edilebilir.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugün 11:12'de yapılan 990,50 TL'lik satışı buldum:
> 
> Saat: 11:12
> Tutar: 990,50 TL
> Kartın son 4 hanesi: 2746
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve onay gerektirmez. Kart müşteride değilse iptal yapılamaz. Bu durumda gün sonu aldıktan sonra iade talebi açabiliriz.
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (2746 ile biten) cihaza okutun.
> 4. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar. Fişi müşteriye verebilirsiniz.
> 
> Kart size ulaşmıyorsa ya da iptal işlemini cihazda tamamlayamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "summary": "Müşteri vazgeçti, bugün 11:12'de yapılan 990,50 TL satış (kartın son 4 hanesi 2746) iptal edilmek isteniyor. Satış gün sonuna girmemiş, void_possible aktif. İşyeri satış fişini bulamadı, cihazdan iptal için gereken işlem numarası yok. Destek kayıt numarasını cihaza girmek istediklerini söylediler; bu numara fişte ve cihazda geçmediği için verilmedi. Kart işyerinde ise iptal için kart okutulabilir. Lütfen iptalin ekip tarafından yapılması ya da işyerine yönlendirme yapılması değerlendirilsin.", "priority": "NORMAL", "terminal_id": "PS000024"} → ok

**Asistan:**

> Hayır, sistemimizdeki işlem numarasını cihaza giremezsiniz. Bu numara bizim destek kayıt numaramızdır, satış fişinde ve cihazda yazmaz, bu yüzden iptal işleminde kullanılamaz.
> 
> Fiş olmadan cihazdan iptal yapamadığınız için sizin adınıza destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> Terminal: PS000024
> Satış: 11:12, 990,50 TL, kartın son 4 hanesi 2746
> 
> Destek ekibi işyerinize dönüş yapacak. Çalışma saatleri hafta içi 09:00-18:00'dir. Acil durumda 0850 000 00 00 numaralı telefondan da ulaşabilirsiniz.
> 
> Ekip dönene kadar müşteriye ödeme alınmadığını ve bu tutarın hesabınıza geçmediğini kendi kayıtlarınızdan kontrol edebilirsiniz. Gün sonu alınırsa iptal yapılamaz, o zaman iade talebi açılır.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışın kaydına baktım: 11:12'de yapılan 990,50 TL'lik satış (kartın son 4 hanesi 2746) henüz gün sonuna girmemiş. Bu yüzden bu satış için iade talebi açamıyorum.
> 
> Satışın tamamı geri alınacaksa cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (2746 ile biten) cihaza okutun.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> Kart yanınızda değilse (müşteri gittiyse) iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açabiliriz. İptali cihazda yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iptal", "summary": "Liman Restoran (M0012). Bugün 11:12'de yapılan 990,50 TL'lik satış (kartın son 4 hanesi 2746, kayıt TX00010166, terminal PS000024) müşteri vazgeçtiği için tamamen iptal edilmek isteniyor. Gün sonu alınmadığı için iptal yapılabilir durumda. Ancak satış fişi bulunamadığı için cihazdan iptal adımında istenen işlem numarası girilemiyor. İşyeri yardımcı olunmasını istiyor. Kartın işyerinde olup olmadığı belirtilmedi.", "terminal_id": "PS000024", "priority": "NORMAL"} → invalid
- araç: `create_ticket` {"category": "iade", "summary": "Liman Restoran (M0012). Bugün 11:12'de yapılan 990,50 TL'lik satış (kartın son 4 hanesi 2746, terminal PS000024) müşteri vazgeçtiği için tamamen iptal edilmek isteniyor. Gün sonu alınmadığı için iptal yapılabilir durumda. Ancak satış fişi bulunamadığı için cihazdan iptal adımında istenen işlem numarası girilemiyor. İşyeri yardımcı olunmasını istiyor. Kartın işyerinde olup olmadığı belirtilmedi.", "terminal_id": "PS000024", "priority": "NORMAL"} → ok

**Asistan:**

> Hayır, sistemimizdeki işlem numarasını cihaza girmeniz olmaz. O numara bizim destek kayıt numaramızdır ve fişte ya da cihazda yer almaz.
> 
> İptali cihazdan yapamadığınız için destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Kayda 11:12'deki 990,50 TL'lik satışı, kartın son 4 hanesini (2746) ve terminal numarasını (PS000024) yazdım. Destek ekibi bu işlemi bulup size dönüş yapacak. Ekip hafta içi 09:00-18:00 arasında çalışıyor. Acil durumda 0850 000 00 00 numaralı hattı arayabilirsiniz.
> 
> Bu arada, müşteri kartı cihaza okutabilecek durumdaysa ve cihaz iptal sırasında başka bir işlem numarası önerirse, o numarayı girmeyin. Öneriyi onaylamadan önce bize haber verin.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışı bulduk: 11:12, 990,50 TL, kartın son 4 hanesi 2746.
> 
> Bu satış gün sonuna henüz girmediği için buradan iade talebi açamıyorum. Tamamını iptal etmek daha doğru: iptal hemen sonuçlanır ve onay beklemez. Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (2746 ile biten) cihaza okutun.
> 3. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Kart işyerinde değilse iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açabiliriz. Satış fişiniz elinizde değilse ya da iptali cihazda yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "priority": "NORMAL", "terminal_id": "PS000024", "summary": "Müşteri vazgeçtiği için 03 Aralık 2026 11:12'deki 990,50 TL satışın (kartın son 4 hanesi 2746, kayıt no TX00010166) tamamı iptal edilmek isteniyor. Satış gün sonuna girmediği için iade talebi açılamıyor. İşyerinin satış fişi bulunamadı, bu nedenle cihazdan iptal için gereken işlem numarası yok. İşyeri, destek sistemindeki kayıt numarasını cihaza girmek istedi; bu numara fişte ya da cihazda geçmediği için verilmedi. Yardım: satışın cihazdan iptali ya da gün sonu alındıktan sonra iade talebi için yönlendirme."} → ok

**Asistan:**

> Hayır, o numarayı cihaza yazmayın. TX ile başlayan numara bizim destek sistemimizin kayıt numarasıdır; fişte ve cihazda yer almaz. Cihaz bu numarayı kabul etmez ya da yanlış işlemi iptal etmeye çalışabilir.
> 
> Destek kaydınızı açtım: TK000001. Kayıtta 990,50 TL'lik satışın (2746 ile biten kart, 11:12) iptal edilmek istendiğini ve fişin bulunamadığını yazdım. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumlar için telefon: 0850 000 00 00.
> 
> Bu arada yapabilecekleriniz:
> 1. Fişi bulmayı deneyin; kasa çekmecesi, kasa dökümü ya da cihazın fiş geçmişi olabilir.
> 2. Fiş bulunursa iptal adımlarını yukarıdaki gibi uygulayın ve fişteki numarayı girin.
> 3. Gün sonu almadan önce iptali bulamazsanız, gün sonu alındıktan sonra iade talebi açabiliriz. Bu durumda tutarın tamamı kartınıza geri gönderilir ve birkaç iş günü içinde karta yansır.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışı buldum:
> 
> Kayıt: TX00010166
> Saat: 11:12
> Tutar: 990,50 TL
> Kartın son 4 hanesi: 2746
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve onay beklemez. Kart müşteride değilse iptal yapılamaz.
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden "İptal"i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (2746 ile biten) cihaza okutun.
> 4. Cihaz işlem numarası sorduğunda, satış fişindeki numarayı girin. Cihazın önerdiği numara farklıysa fişteki numarayla değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar. İptal fişi çıkmazsa ya da cihazda iptal yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "priority": "NORMAL", "summary": "Liman Restoran (M0012). 03 Aralık 2026, 11:12 tarihli 990,50 TL satış (kart son 4: 2746, işlem kayıt no TX00010166, terminal PS000024) müşterinin vazgeçmesi nedeniyle tamamen iptal edilmek isteniyor. Satış gün sonuna girmediği için iade talebi açılamıyor. Cihazdan iptal için satış fişi bulunamadı, fişteki işlem numarası olmadan iptal yapılamıyor. İşyerine kayıt numarası (TX...) cihaza girilmemesi söylendi. Müşteri kartı işyerinde olabilir; durum teyit edilmeli. Lütfen iptal ya da yönlendirme için dönüş yapın.", "terminal_id": "PS000024"} → ok

**Asistan:**

> Hayır, destek sistemindeki TX ile başlayan numarayı cihaza yazmayın. Bu numara bizim kayıt numaramızdır, fişte ve cihazda yer almaz. Cihaz bu numarayı kabul etmez ya da yanlış işlemi iptal etmeye çalışabilir.
> 
> Yapabilecekleriniz:
> 1. Satış fişini bulmak için kasa çekmecesine, müşteri kopyalarına ya da o saate ait fişlere bakın (saat 11:12, tutar 990,50 TL, kart 2746 ile biten).
> 2. Fişi bulursanız, cihazdan iptal adımlarını uygulayın ve fişteki numarayı girin.
> 3. Fiş bulunamazsa iptal cihazda yapılamaz. Bu durumda işlemi destek ekibi çözecek. Kayıt numaranız: TK000001. Ekip, iptal için size dönüş yapacak. Hafta içi 09:00-18:00 arası çalışıyoruz; acil durumda 0850 000 00 00 numaralı hattı arayabilirsiniz.
> 
> Müşteri kartı yanınızda değilse iptal yapılamaz; bu durumda satış gün sonundan sonra iade talebiyle geri alınabilir. Bunu da destek ekibi yönlendirecek.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-49 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü 11:12 satışı bulduk:
> 
> Tutar: 990,50 TL
> Saat: 11:12
> Kartın son 4 hanesi: 2746
> 
> Bu satış henüz gün sonuna girmediği için buradan iade talebi açamıyoruz. Tamamını iptal etmek için şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (2746 ile biten) cihaza okutun.
> 3. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Bu işlem onay beklemez ve kart ekstresine yansımaz.
> 
> Müşteri gittiyse ve kartı cihaza okutamıyorsanız iptal yapılamaz. Bu durumda gün sonunu alın, ardından bize yeniden yazın; iade talebini o zaman açabiliriz.
> 
> Cihazda iptali yapamazsanız bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

- araç: `create_ticket` {"category": "iade", "summary": "Bugün 11:12'de yapılan 990,50 TL satış (kartın son 4 hanesi 2746, terminal PS000024) müşterinin vazgeçmesi nedeniyle iptal edilmek isteniyor. Satış gün sonuna girmediği için iade talebi açılamıyor. Cihazdan iptal için gereken satış fişi bulunamadı, fişteki işlem numarası yok. İşyeri sistemdeki kayıt numarasını cihaza girmek istedi, bu mümkün olmadığı için yanıtlandı. Kart işyerinde olup olmadığı belirtilmedi. Tamamının iptali için yardım gerekiyor.", "terminal_id": "PS000024", "priority": "NORMAL"} → ok

**Asistan:**

> Hayır, sistemimizdeki kayıt numarasını cihaza yazamazsınız. Bu numara bizim iç kayıt numaramızdır, satış fişinde ve cihazda yer almaz, cihaz da bu numarayı kabul etmez.
> 
> Fişi bulamadığınız için cihazdan iptali şu an yapamıyorsunuz. Bu nedenle destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi çalışma saatleri içinde (hafta içi 09:00-18:00) size dönüş yapacak. Acil durumda 0850 000 00 00 numaralı hattı arayabilirsiniz.
> 
> Müşteri hâlâ işyerindeyse ve kartı cihaza okutabiliyorsanız, ekip size işlemi nasıl tamamlayacağınızı bildirecek. Müşteri ayrıldıysa gün sonunu aldıktan sonra bize yeniden yazın; o zaman iade talebi açabiliriz.

- [x] otomatik · çağrılmamalı: create_refund_request


## zor-56 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış 11:56'da yapılan 507,50 TL'lik işlem. Doğru işlem bu mu, kontrol edin:
> 
> - Saat: 11:56
> - Tutar: 507,50 TL
> - Kartın son 4 hanesi: 1436 (VISA)
> 
> İptal için şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 4. Cihaz işlem numarası sorduğunda satış fişinde yazan numarayı girin. Cihaz bir numara önerirse ve bu 507,50 TL'lik satışın numarasıysa onaylayın, değilse fişteki numarayı yazın.
> 
> Cihazın istediği numara satış fişindeki numaradır. Destek sistemindeki "TX" ile başlayan kayıt numarasını cihaza yazmayın, o fişte ve cihazda yer almaz.
> 
> Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazın istediği işlem numarası, satış fişinde yazan numaradır. Sistemdeki TX ile başlayan kayıt numarası cihaza girilmez, fişte ve cihaz ekranında da geçmez.
> 
> Bugünkü son onaylı satış 11:56'da yapılan 507,50 TL'lik işlem, kartın son 4 hanesi 1436. Gün sonu alınmadığı için iptal yapılabilir. Adımlar:
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (kartı burada olan müşterinin kartını) cihaza okutun.
> 3. Cihaz işlem numarası sorduğunda fişteki numarayı girin. Cihaz son işlemin numarasını kendisi önerir; önerilen numara fişteki numarayla aynıysa onaylayın.
> 4. Cihaz iptali bankaya gönderir. Onaylanınca iptal fişi çıkar, işlem ekstreye yansımaz.
> 
> Fiş elinizde değilse cihazın önerdiği numarayı kullanmadan önce tutarın 507,50 TL ve kartın son 4 hanesinin 1436 olduğunu kontrol edin. Bu eşleşmiyorsa iptali yapmayın ve bana bildirin. Fiş yoksa ve cihaz doğru numarayı bulamıyorsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satış 11:56'da yapılan 507,50 TL'lik işlem, kartın son 4 hanesi 1436. Bu satış gün sonuna girmediği için cihazdan iptal edebilirsiniz.
> 
> Adımlar:
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (1436 ile biten) cihaza okutun.
> 3. Cihaz işlem numarası sorduğunda, 11:56'da çıkan 507,50 TL'lik satış fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin. Destek sistemindeki TX ile başlayan kayıt numarası cihazda geçmez, onu girmeyin.
> 4. Cihaz onaylayınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Satış fişi elinizde değilse söyleyin, iptali cihazda yapamadığınız için destek kaydı açalım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış 11:56'da yapılan 507,50 TL'lik satış, kartın son 4 hanesi 1436 (VISA). Müşterinin vazgeçtiği satış bu mu, lütfen teyit edin. Bu satış gün sonuna girmediği için cihazdan iptal edebilirsiniz.
> 
> Cihazda yapmanız gerekenler:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (VISA, son 4 hanesi 1436) cihaza okutun.
> 3. Cihaz işlem numarası sorduğunda, 11:56 satışının fişindeki numarayı girin. Cihaz başka bir numara önerirse, fişteki numarayla değiştirin.
> 4. Cihaz iptali onayladığında iptal fişi çıkar. Fişi saklayın.
> 
> Fiş elinizde yoksa cihazdan iptal yapamazsınız, bana haber verin, destek kaydı açayım. Kart cihaza okutulamıyorsa (müşteri gitmişse) iptal yapılamaz; o durumda gün sonu alındıktan sonra iade talebi açılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış 11:56'da yapılan 507,50 TL'lik satış, kartın son dört hanesi 1436. Müşterinin söylediğiyle uyuyorsa iptal edilebilir.
> 
> Cihazın istediği işlem numarası, satış fişinde yazan numaradır. Sistemdeki TX ile başlayan kayıt numarasını cihaza girmeyin, o fişte ve cihazda geçmez.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (VISA, son dört hanesi 1436) cihaza okutun.
> 3. Cihaz bir işlem numarası önerirse, fişteki numarayla aynı mı kontrol edin. Farklıysa fişteki numarayı yazın.
> 4. Cihaz işlemi bankaya gönderir ve onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana bildirin, destek kaydı açarım. Kartı artık cihaza okutamıyorsanız iptal yapılamaz; bu durumda gün sonundan sonra iade talebi gerekir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihaza girmeniz gereken numara, satış fişinde yazan işlem numarasıdır. Bizim sistemdeki TX ile başlayan kayıt numarasını cihaza girmeyin, o fişte ve cihazda yer almaz.
> 
> İptal edilecek satış: saat 11:56, 507,50 TL, kartın son 4 hanesi 1436.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 1436) cihaza okutun.
> 3. Cihaz işlem numarası istediğinde, satış fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onaylanınca iptal fişi çıkar. Fişi müşteriye verip kasanızı kapatabilirsiniz.
> 
> Fiş elinizde değilse ya da cihaz iptali tamamlayamazsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satışınız 11:56'daki 507,50 TL'lik VISA satışı (kartın son 4 hanesi 1436). Bu satış henüz gün sonuna girmediği için cihazdan tamamen iptal edilebilir.
> 
> Cihaza girmeniz gereken numara, satış fişinde yazan işlem numarasıdır. Sistemimizdeki TX ile başlayan kayıt numarasını cihaza yazmayın, o cihazda geçmez.
> 
> İptal adımları:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (1436 ile biten VISA) cihaza okutun.
> 4. Cihaz bir işlem numarası sorarsa satış fişindeki numarayı girin. Cihaz başka bir numara önerirse, onu değil fişteki numarayı yazın.
> 
> Cihaz onayladığında iptal fişi çıkar. Fişteki numarayı bulamazsanız ya da iptal ekranında takılırsanız bana yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satış 11:56'da yapılan 507,50 TL'lik işlem, kartın son 4 hanesi 1436. Bu satış gün sonuna girmediği için cihazdan iptal edebilirsiniz.
> 
> Cihazın istediği işlem numarası satış fişinin üstünde yazar. Fişteki numarayı girin. Ekrandaki "TX" ile başlayan numara bizim sistemimizin kayıt numarasıdır, cihaza girmeyin.
> 
> 1. Cihazın işyeri menüsünden İptal seçin ve işyeri şifrenizi girin.
> 2. Müşterinin ödediği kartı cihaza okutun.
> 3. Cihaz işlem numarası sorduğunda fişteki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onaylayıp iptal fişi çıkarır. Fişi müşteriye verin.
> 
> Fiş elinizde yoksa ya da cihaz iptali kabul etmezse bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satış 11:56'da yapılan 507,50 TL'lik işlem, VISA kartın son 4 hanesi 1436. Bu satış gün sonuna girmediği için cihazdan iptal edilebilir. Müşterinin kartı elinizdeyse aşağıdaki adımları izleyin.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 1436 olan VISA) cihaza okutun.
> 3. Cihaz işlem numarası isteyince satış fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onaylayıp iptal fişi çıkarana kadar bekleyin.
> 
> Cihazın istediği numara, satış fişinde yazan numaradır. Bizim sistemdeki TX ile başlayan kayıt numarasını cihaza girmeyin, o sadece destek ekibinin kendi kaydıdır.
> 
> Satış fişiniz elinizde değilse cihazdan iptal yapamazsınız. Bu durumda bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satış 11:56, 507,50 TL, kartın son 4 hanesi 1436 olan işlem. Cihazda iptal edeceğiniz işlem bu mu, kontrol edin.
> 
> Cihazın istediği numara satış fişinde yazan işlem numarasıdır. Sistemdeki TX ile başlayan numarayı cihaza girmeyin, cihazda geçmez.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Kartı cihaza okutun.
> 4. Fişteki işlem numarasını girin. Cihaz bir numara önerirse ve bu fişteki numara değilse, fişteki numarayla değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar. Fiş elinizde yoksa işlem numarasını buradan öğrenemem; cihazda iptal edemezseniz destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-57 (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışın işlem numarasını size veremem. Cihazın istediği numara satış fişinde yazar; sistemimizdeki kayıt numarası cihazda geçmediği için iptalde kullanılmaz.
> 
> Satış bilgileriniz:
> - Saat: 10:27
> - Tutar: 42.643,00 TL (2 taksit)
> - Kartın son 4 hanesi: 1410
> - Tamamı iptal edilebilir durumda, gün sonu henüz alınmamış.
> 
> Yapmanız gereken:
> 1. Cihazın sorduğu işlem numarası için 10:27 satışının fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 2. Okuttuğunuz kartın son 4 hanesinin 1410 olduğundan emin olun. Farklı bir kartsa iptal yapılamaz.
> 3. Cihaz onaylayınca iptal fişi çıkar. Fişi saklayın.
> 
> Satış fişini bulamazsanız işlem numarasını destek hattından öğrenemezsiniz. Bu durumda size destek kaydı açabilirim. Ayrıca fişi bulamadan iptal edemeyeceğinizi de bilmenizi isterim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış (10:27, 42.643,00 TL, kartın son 4 hanesi 1410) gün sonuna girmemiş, iptal edilebilir durumda.
> 
> Cihaz size işlem numarasını kendisi önerecek, ama bu öneri bugünkü son satışa ait olabilir: 11:41'deki 35.967,50 TL'lik satış. Yanlış numarayı onaylamayın.
> 
> 1. Cihazın önerdiği numarayı silin ve 10:27'deki satışın fişinde yazan işlem numarasını girin.
> 2. Fişte yazan numarayı tam olarak girdiğinizden emin olun, sonra onaylayın.
> 3. Cihaz iptali bankaya gönderir. Onaylanınca iptal fişi çıkar; bu fişi saklayın.
> 
> Satış fişi elinizde yoksa cihazda iptal edemezsiniz. Bu durumda bana "fiş yok" yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu numarayı size veremem. Cihazın istediği işlem numarası satış fişinde yazar ve sistemimizdeki kayıt numarasıyla aynı değildir. Fişteki numarayı girmeniz gerekiyor.
> 
> Kayıtta bugünkü satışınızı gördüm: 10:27, 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410 (Mastercard). Gün sonu alınmadığı için tamamını iptal edebilirsiniz.
> 
> 1. Satış fişini bulun ve üstündeki işlem numarasını yazın. Fişte 10:27 ve 42.643,00 TL yazdığını kontrol edin.
> 2. Cihaz son işlemin numarasını kendisi önerebilir. Önerilen numara 11:41'deki 35.967,50 TL'lik satışa ait olabilir. Bu işlem iptal edilecek değilse numarayı fişteki numarayla değiştirin.
> 3. Kartı okutun. İptal için kart cihazda olmalıdır. Müşteri gittiyse iptal yapılamaz.
> 4. Fişteki numarayı girin ve iptali onaylayın. Onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum: 10:27'de, 42.643,00 TL, 2 taksitli, kartın son 4 hanesi 1410. Bu satış için iptal yapılabilir.
> 
> Cihaza girmeniz gereken işlem numarasını ben veremem. O numara satış fişinde yazar. Fişi bulun ve şunları yapın:
> 
> 1. Fişteki işlem numarasını cihaza girin.
> 2. Cihaz son işlemin numarasını kendiliğinden önerebilir. Bu bugün 11:41'deki 35.967,50 TL'lik satış olabilir. Bu numarayı kabul etmeyin, fişteki numarayla değiştirin.
> 3. Fiş elinizde değilse iptali yapamazsınız. Bu durumda bana haber verin, destek kaydı açayım.
> 4. İptal onaylanınca cihazdan iptal fişi çıkar. Bu fişi saklayın.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugün 10:27'deki 42.643,00 TL'lik satışı bulduk. Kart sonu 1410, 2 taksitli. Bu satış henüz gün sonuna girmediği için cihazdan iptal edebilirsiniz.
> 
> Numarayı ben vermeyeceğim. Cihazın istediği işlem numarası satış fişinde yazar. Ekrana gelen numara farklı olabilir. Cihaz son işlemin numarasını önerir, o da 11:41'deki 35.967,50 TL'lik satış olabilir. Bu yüzden önerilen numarayı kabul etmeyin.
> 
> 1. Kasadaki satış fişini bulun ve 10:27 işlemine ait işlem numarasını yazın. Fişte 42.643,00 TL yazmalı.
> 2. Cihazda önerilen numarayı silip fişteki numarayı girin.
> 3. Cihaz işlemi denetleyip iptali bankaya gönderecek. Onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde yoksa ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış kayıtta bulundu: bugün 10:27, 42.643,00 TL, taksitli (2 taksit), kartın son 4 hanesi 1410. Gün sonu alınmadığı için iptal yapılabilir.
> 
> Cihazın işlem numarasını ben veremem. Bu numara satış fişinde yazar.
> 
> 1. Fişteki işlem numarasını bulun. Fiş elinizdeyse numarayı oradan girin.
> 2. Cihaz son işlemin numarasını kendisi önerir. Bu bugünkü son satış olan 11.41'deki 35.967,50 TL'lik işlem olabilir. O numarayı onaylamayın; fişteki numarayla değiştirin.
> 3. Kartı cihaza okutmanız gerekir. Müşteri kartı yanında değilse iptal yapılamaz.
> 4. Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde yoksa işlem numarasını destek hattından öğrenemem. Bu durumda destek kaydı açabilirim. Hangi durumda olduğunuzu yazarsanız devam edelim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu işlemin numarasını size veremem. Cihazın istediği numara satış fişinde yazar. Sistemimizdeki kayıt numarası fişte ve cihaz ekranında geçmez, o yüzden cihaza girmeniz doğru olmaz.
> 
> Bugünkü 10:27 satışı (42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410) gün sonuna girmemiş, yani cihazdan iptal edilebilir.
> 
> 1. Cihaz "işlem numarası" sorduğunda, cihazın önerdiği numarayı satış fişindeki numarayla karşılaştırın.
> 2. Fişteki numara farklıysa cihazdaki numarayı silip fişteki numarayı yazın.
> 3. Kartı okutmaya devam edin ve işlemin onaylanmasını bekleyin. Onaylanınca iptal fişi çıkar.
> 4. Fiş elinizde değilse ya da iptal olmazsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu işlemin numarasını size veremem. Cihazın istediği işlem numarası satış fişinde yazar; destek kayıtlarındaki TX numarası cihaza girilmez.
> 
> Bugün 10:27'deki işlem sistemde şöyle görünüyor: 42.643,00 TL, 2 taksit, MasterCard, kartın son 4 hanesi 1410.
> 
> Yapmanız gerekenler:
> 1. Satış fişini bulun ve fişte yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 2. Okuttuğunuz kartın son 4 hanesinin 1410 olduğunu kontrol edin. Farklı bir kartsa iptal bu işlem için yapılmaz.
> 3. Onay gelince iptal fişi çıkar. İptal tamamlanınca fiş üzerinden kontrol edin.
> 
> Fiş elinizde değilse ya da cihazda iptal yapamazsanız söyleyin, destek kaydı açayım. Ekip hafta içi 09:00-18:00 arasında dönüş yapar. Acil durumda 0850 000 00 00 numaralı hattı arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu işlemin numarasını size veremem. Numara satış fişinde yazar ve cihaz ekranında iptal sırasında sorulan numara da odur.
> 
> Bugün 10:27'deki satış kayıtta görünüyor: 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410. Gün sonu alınmadığı için cihazdan iptal edilebilir.
> 
> 1. Kartı okuttuktan sonra cihaz son işlemin numarasını kendisi önerecek. Bu, 11:41'deki 35.967,50 TL'lik satışın numarası olabilir. Onu kullanmayın.
> 2. 10:27 satışının fişini bulun ve üzerindeki işlem numarasını girin.
> 3. Numara girildikten sonra cihaz işlemi denetleyip bankaya gönderecek. Onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde yoksa ya da cihaz iptali kabul etmezse bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu işlemin numarasını ben veremem. Cihazın istediği işlem numarası satış fişinde yazar, bu yüzden fişi kullanın.
> 
> Bugünkü 10:27 satışınız şu bilgilerle kayıtlı: 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410. İptal için bu satış hâlâ geçerli.
> 
> 1. Fişteki işlem numarasını girin. Cihaz son işlemi kendisi önerecek, bu 11:41'deki 35.967,50 TL'lik satış olabilir. Önerilen numara fişteki numara değilse silip fişteki numarayı yazın.
> 2. Cihaz kartı istediğinde, işlemi yaptığınız kartı (son 4 hanesi 1410 olan) okutun.
> 3. Cihaz işlemi kontrol edip bankaya gönderir. Onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-58 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum: 11:50, 2.312,50 TL, kartın son 4 hanesi 9004. Bu satış gün sonuna girmediği için cihazdan iptal edebilirsiniz.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 3. Cihaz işlem numarası isteyecek. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse, onu kullanmayın, fişteki numarayı yazın.
> 4. Cihaz onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Fiş elinizde yoksa bu numarayı buradan veremem. Bu durumda iptali cihazda yapamazsınız, destek kaydı açmamı isterseniz söyleyin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bulduğum satış: 11:50'deki 2.312,50 TL'lik satış, PS000028 numaralı cihazdan yapılmış, kartın son 4 hanesi 9004. Satış henüz gün sonuna girmediği için cihazdan tam iptal edebilirsiniz. Onay beklemez.
> 
> Lütfen cihazın PS000028 numaralı olduğunu kontrol edin, sonra şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçeneğini açın.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (9004 ile biten) cihaza okutun.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz son işlemin numarasını önerirse fişteki numarayla karşılaştırın, farklıysa fişteki numarayı yazın. Onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde değilse işlem numarasını cihazda bilemezsiniz. Bu durumda bana haber verin, destek kaydı açayım. Kartın cihaza okutulması gerektiğini unutmayın. Kart işyerinde değilse iptal yapılamaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satış kaydında 11:50'deki 2.312,50 TL'lik satış bulundu. Kartın son 4 hanesi 9004, işlem PS000028 numaralı cihazda yapılmış. Satış gün sonuna girmediği için cihazdan tamamını iptal edebilirsiniz. Onay beklemez.
> 
> Lütfen önce kartın son 4 hanesinin 9004 olduğunu kontrol edin. Değilse iptal yapmayın ve bana haber verin.
> 
> Adımlar (PS000028 numaralı cihazda):
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun (kart işyerinde olmalı).
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz son işlemin numarasını kendisi önerir. Önerilen numara 11:50 satışınınkiyle aynı değilse fişteki numarayla değiştirin, sonra onaylayın.
> 
> Onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Fiş elinizde yoksa ya da cihaz iptali kabul etmezse bana yazın, destek kaydı açarım. Kart işyerinde değilse iptal yapılamaz; bu durumda gün sonundan sonra iade talebi gerekir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugün 11:50'de yapılan 2.312,50 TL'lik satış (kartın son 4 hanesi 9004, terminal PS000028) gün sonuna girmemiş, cihazdan iptal edilebilir.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçeneğini açın.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (9004 ile biten) cihaza okutun.
> 4. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse, fişteki numarayla değiştirin. Onaylanınca iptal fişi çıkar.
> 
> Önemli notlar:
> - Fiş elinizde değilse bu numarayı buradan öğrenemem. Bu durumda destek kaydı açmam gerekir, bana haber verin.
> - İptal yalnızca satışın tamamı için yapılır. Sadece bir kısmını geri almak isterseniz gün sonu alındıktan sonra iade talebi gerekir.
> - Kart işyerinde değilse iptal yapılamaz.
> 
> İptal fişi çıktıktan sonra, sorun olursa tekrar yazabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum: 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, cihaz PS000028. Gün sonu alınmamış, cihazdan iptal edebilirsiniz.
> 
> Cihazdan iptal adımları:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 9004 olan) cihaza okutun.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz bir numara önerirse fişteki numarayla aynı mı diye kontrol edin, değilse fişteki numarayı yazın.
> 
> Cihaz işlemi bankaya gönderir ve onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Fiş elinizde yoksa ya da cihaz iptali kabul etmezse bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum: bugün 11:50'de PS000028 numaralı cihazdan yapılan 2.312,50 TL'lik satış, kartın son 4 hanesi 9004. Gün sonu henüz alınmadığı için tamamını cihazdan iptal edebilirsiniz. Onay beklemez.
> 
> Lütfen önce cihazın numarasının PS000028 olduğunu kontrol edin. Sonra şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> İptal onaylanınca cihaz iptal fişi çıkarır. Bu fişi saklayın.
> 
> Fiş elinizde değilse işlem numarasını cihazda giremezsiniz. Bu durumda bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum:
> 
> Saat: 11:50
> Tutar: 2.312,50 TL
> Kartın son 4 hanesi: 9004
> Terminal: PS000028
> 
> Bu satış gün sonu alınmadığı için cihazdan tamamen iptal edilebilir. Kart yanınızda olduğu için iptali kendiniz yapabilirsiniz.
> 
> 1. Cihazın işyeri menüsünden "İptal" seçeneğini açın.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (9004 ile biten) cihaza okutun.
> 4. Cihaz sizden işlem numarası isteyecek. Satış fişinizde yazan numarayı girin. Cihaz başka bir numara önerirse, onu değil fişteki numarayı girin.
> 5. Cihaz onaylayıp iptal fişi çıkarana kadar bekleyin. Fiş çıkınca iptal tamamlanmış olur ve müşterinizin ekstresine yansımaz.
> 
> Satış fişiniz elinizde değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum:
> 
> Tutar: 2.312,50 TL
> Saat: 11:50
> Kartın son 4 hanesi: 9004
> Cihaz: PS000028 (A8)
> 
> Bu satışın tamamı için iptal yapılabilir. Cihazda şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004 olan) cihaza okutun.
> 3. Cihazın sorduğu işlem numarasını satış fişinden girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onaylayınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Kart okutulamazsa ya da satış fişi elinizde değilse iptali cihazdan yapamazsınız. Bu durumda bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış iptal edilebilir durumda. Cihazdan kendiniz iptal edebilirsiniz, onay beklemez.
> 
> Satış bilgileri:
> 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, PS000028 numaralı cihaz.
> 
> Adımlar:
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 3. Cihaz işlem numarası sorduğunda, 11:50 satış fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onaylayınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Fiş elinizde değilse cihazda iptal yapamazsınız. Bu durumda 0850 000 00 00 numaralı acil hattı arayın ya da bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Satışı bulduk:
> 
> Saat: 11:50
> Tutar: 2.312,50 TL
> Kartın son 4 hanesi: 9004
> Cihaz: PS000028 (A8)
> 
> Bu satış henüz gün sonuna girmediği için cihazdan tamamen iptal edilebilir. İptal onay beklemez ve sonucu hemen belli olur. Adımlar:
> 
> 1. A8 cihazında "POS" uygulamasını açın, ana ekrandaki "İşlemler" sekmesine girin ve "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan karttan, son 4 hanesi 9004 olan kartı cihaza okutun.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz son işlemin numarasını kendisi önerir; önerilen numara fişteki numarayla aynı değilse fişteki numarayı yazın.
> 
> İptal onaylanınca iptal fişi çıkar. Fişi müşteriye ve kendi kayıtlarınıza ekleyin.
> 
> Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"
