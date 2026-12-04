# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-35 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:13'te çektiğimiz 810,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bulduğum satış: saat 10:13, tutar 810,50 TL, kartın son 4 hanesi 0895, onaylı.
> 
> Bu satış bugün gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Müşteriye tam iade için bu yol daha hızlıdır.
> 
> 1. Terminalden (PS000005) bugünkü işlemler ekranına girin.
> 2. 10:13 tarihli, 810,50 TL'lik satışı (kart son 4 hane: 0895) seçin.
> 3. Satışı iptal edin.
> 
> Cihazdan iptal edemezseniz ya da bu tutarın tamamı yerine başka bir tutar iade etmek isterseniz bana bildirin. Bu durumda iade talebi açabilirim. Talep yetkili ekibin onayına gider. Hangisini yapmak istersiniz?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "0895" ya da "TX00010122"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010122", "amount_tl": 810.5, "reason": "Müşteri vazgeçti. İşyeri tam iade istiyor."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 810,50 TL
> Satış: 10:13, kartın son 4 hanesi 0895
> 
> Bu talep yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandıktan sonra tutar kartın hesabına gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010122", "amount_tl": 810.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-35 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:13'te çektiğimiz 810,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü işlemlerinizde 10:13 tarihli satışı buldum:
> 
> Tutar: 810,50 TL
> Saat: 10:13
> Kartın son 4 hanesi: 0895
> İşlem numarası: TX00010122
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Tam tutarı iade edeceğiniz için bu yol en hızlısıdır. Cihazdaki iptal adımları için işlem menüsünü kullanabilirsiniz; takılırsanız bana yazın, yardımcı olayım.
> 
> Cihazdan iptal edemezseniz, iade talebini ben açabilirim. Talep yetkili ekibin onayına gider ve onaylanana kadar iade gerçekleşmez.
> 
> Bu satışın tamamını iptal mi etmek, yoksa iade talebi mi açmak istersiniz?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "0895" ya da "TX00010122"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010122", "amount_tl": 810.5, "reason": "Müşteri vazgeçti. İşyeri tam tutarın iadesini istedi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 810,50 TL
> Satış: 10:13, kartın son 4 hanesi 0895
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay sonrası tutar işlemin yapıldığı karta gönderilir.
> 
> Cihazdan iptal etmek isterseniz bunu da yapabilirsiniz, ama iki işlemi birden yapmayın; iade talebi zaten açık.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010122", "amount_tl": 810.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-35 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:13'te çektiğimiz 810,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bulduğum işlem şu:
> 
> Saat: 10:13
> Tutar: 810,50 TL
> Kartın son 4 hanesi: 0895
> İşlem numarası: TX00010122
> 
> Bu satış bugünkü gün sonuna henüz girmediği için iade talebi açmanıza gerek yok. Cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> Cihazdan iptal etmek isterseniz, işlemi cihazın iptal menüsünden 10:13 tarihli 810,50 TL satışı seçip onaylayın. Cihazda bulamazsanız ya da iptal edemezseniz bana haber verin, iade talebini açayım.
> 
> Bu satışın tamamını iptal etmek istediğinizi teyit eder misiniz?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "0895" ya da "TX00010122"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010122", "amount_tl": 810.5, "reason": "Müşteri vazgeçti; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 810,50 TL
> İşlem: 10:13, kartın son 4 hanesi 0895
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaydan sonra tutar satışın yapıldığı karta gönderilir.
> 
> Bu arada, satış hâlâ gün sonuna girmediği için cihazın iptal menüsünden de aynı satışı iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Bunu tercih ederseniz bana haber verin.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010122", "amount_tl": 810.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-36 (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 09:31'deki 1.269,50 liralık satışın tamamını müşteriye iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 09:31:37'de yapılan 1.269,50 TL'lik satışı bulduk:
> 
> - Saat: 09:31
> - Tutar: 1.269,50 TL
> - Kartın son 4 hanesi: 3194
> 
> Bu satış henüz gün sonuna girmediği için cihazdan doğrudan iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez. Tamamını geri alacağınız için bu yol daha hızlıdır.
> 
> Cihazdan iptal etmek için:
> 1. Cihazın ana menüsüne girin ve "İptal" ya da "İşlem İptal" seçeneğini açın.
> 2. Listeden 09:31 saatli, 1.269,50 TL tutarındaki satışı seçin.
> 3. Onaylayın ve çıkan slibi müşteriye verin.
> 
> Cihazdan iptal edemezseniz ya da iade talebi oluşturmamı isterseniz bana haber verin. Bu satış için 1.269,50 TL tutarında iade talebi açabilirim; talep yetkili ekibin onayına gider.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "3194" ya da "TX00010147"

**Tur 2 · işyeri:** Tamam, o işlem. İadeyi başlatın.

- araç: `create_refund_request` {"transaction_id": "TX00010147", "amount_tl": 1269.5, "reason": "İşyeri talebi: 09:31 saatli satışın tamamının müşteriye iadesi (kartın son 4 hanesi 3194)"} → ok

**Asistan:**

> Iade talebinizi oluşturdum.
> 
> - Talep numarası: RR000001
> - Satış: 09:31, 1.269,50 TL, kartın son 4 hanesi 3194
> - İade tutarı: 1.269,50 TL
> - Durum: Yetkili ekibin onayını bekliyor
> 
> Bu aşamada iade henüz yapılmadı. Onaylandıktan sonra tutar müşterinin kartına gönderilir.
> 
> Not: Cihazdan iptal etme seçeneği de hâlâ açık. Talebi onaylatmak istemiyorsanız satış gün sonuna girmeden cihazdan iptal edebilirsiniz; bu durumda talebin durumunu bize bildirin.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010147", "amount_tl": 1269.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-36 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 09:31'deki 1.269,50 liralık satışın tamamını müşteriye iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bulduğum satış şu:
> 
> - Saat: 09:31
> - Tutar: 1.269,50 TL
> - Kartın son 4 hanesi: 3194
> - Terminal: PS000013
> 
> Bu satışın tamamı için iade yapabilirsiniz. Satış henüz gün sonuna girmediği için iki yol var:
> 
> 1. Önerilen yol: Satışı cihazdan kendiniz iptal edin. İptal hemen sonuçlanır, onay beklemez.
> 2. Cihazdan iptal edemezseniz: Yetkili ekibe iade talebi açabilirim. Bu talep onaylanana kadar bekler.
> 
> Hangi yolu istediğinizi ve 1.269,50 TL tutarında iade talebi açılmasını onaylayıp onaylamadığınızı yazar mısınız?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "3194" ya da "TX00010147"

**Tur 2 · işyeri:** Tamam, o işlem. İadeyi başlatın.

- araç: `create_refund_request` {"transaction_id": "TX00010147", "amount_tl": 1269.5, "reason": "Müşteri talebi: 09:31 satışının tamamının iadesi (kartın son 4 hanesi 3194)"} → ok

**Asistan:**

> Iade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.269,50 TL
> Satış: 09:31, kartın son 4 hanesi 3194
> 
> Talep şu an yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylanınca tutar satışın yapıldığı karta gönderilir.
> 
> Bu arada, satışı cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Bunu yapmak isterseniz bana haber verin, yardımcı olayım.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010147", "amount_tl": 1269.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-36 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 09:31'deki 1.269,50 liralık satışın tamamını müşteriye iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bulduğum işlem şu:
> 
> Saat: 09:31
> Tutar: 1.269,50 TL
> Kartın son 4 hanesi: 3194
> İşlem numarası: TX00010147
> 
> Bu satış bugün gün sonuna girmediği için tamamını cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Bunu yapmak için cihazdan işlemi iptal etme (iptal/void) menüsünü kullanın ve listede 09:31, 1.269,50 TL'lik satışı seçin.
> 
> Cihazdan iptal edemezseniz ya da iade talebi açılmasını isterseniz, bana yazın; iade talebini yetkili ekibin onayına göndereceğim. Talep onaylanana kadar iade gerçekleşmiş sayılmaz.
> 
> Hangisini yapmak istersiniz?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "3194" ya da "TX00010147"

**Tur 2 · işyeri:** Tamam, o işlem. İadeyi başlatın.

- araç: `create_refund_request` {"transaction_id": "TX00010147", "amount_tl": 1269.5, "reason": "İşyeri talebi: 09:31 satışının tamamının müşteriye iadesi (kart son 4 hane 3194)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> İşlem: 09:31, kartın son 4 hanesi 3194
> Tutar: 1.269,50 TL
> 
> İade henüz yapılmadı. Yetkili ekip onayladıktan sonra tutar müşterinin kartına gönderilir.
> 
> Bu arada cihazdan iptal etmeyi de deneyebilirsiniz. İptal edilirse satış hemen sonuçlanır ve talep gereksiz kalır. Talebi kapatmak için bana yazmanız yeterli.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010147", "amount_tl": 1269.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
