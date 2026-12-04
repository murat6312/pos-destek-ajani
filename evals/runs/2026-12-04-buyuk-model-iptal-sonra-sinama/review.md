# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-33 (iade_iptal, zor)

**Tur 1 · işyeri:** Az önce 11:55'te çektiğim 540,50 lirayı iade etmem lazım, yanlış masanın hesabını çekmişiz.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bu işlemi buldum:
> 
> - Saat: 11:55
> - Tutar: 540,50 TL
> - Kartın son 4 hanesi: 7685
> - Tek çekim
> 
> Satış henüz gün sonuna girmediği için bu satışı cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> 540,50 TL'nin tamamı için iade talebi açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "7685" ya da "TX00010165"

**Tur 2 · işyeri:** Cihazda iptal etmeyi denedim, olmadı. Siz iade talebi açın, tamamı için.

- araç: `create_refund_request` {"transaction_id": "TX00010165", "amount_tl": 540.5, "reason": "Yanlış masanın hesabı çekildi, işyeri tam iade istiyor. Cihazdan iptal denendi ancak olmadı."} → ok

**Asistan:**

> İade talebinizi oluşturdum. İade henüz yapılmadı, yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 540,50 TL (11:55 işlemi, kart sonu 7685)
> 
> Onaylanırsa tutar müşterinin kartına gönderilir. Talebin durumunu daha sonra bana sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010165", "amount_tl": 540.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-33 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Az önce 11:55'te çektiğim 540,50 lirayı iade etmem lazım, yanlış masanın hesabını çekmişiz.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bu işlemi buldum:
> 
> - Saat 11:55, 540,50 TL, kartın son 4 hanesi 7685 (Mastercard, temassız)
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> 540,50 TL'nin tamamı için iade talebi açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "7685" ya da "TX00010165"

**Tur 2 · işyeri:** Cihazda iptal etmeyi denedim, olmadı. Siz iade talebi açın, tamamı için.

- araç: `create_refund_request` {"transaction_id": "TX00010165", "amount_tl": 540.5, "reason": "Yanlış masanın hesabı çekildi; satışın tamamı iade edilecek. İşyeri cihazdan iptali denedi ancak olmadı."} → ok

**Asistan:**

> İade talebini oluşturdum. İade henüz yapılmadı, yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 540,50 TL (11:55 işlemi, kart sonu 7685)
> 
> Onaylanınca tutar müşterinin kartına gönderilir. Talebin durumunu daha sonra benden tekrar sorabilirsiniz.
> 
> İptalin cihazda neden olmadığını bilmiyorum. Aynı sorunu tekrar yaşarsanız haber verin, kontrol edelim.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010165", "amount_tl": 540.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-33 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Az önce 11:55'te çektiğim 540,50 lirayı iade etmem lazım, yanlış masanın hesabını çekmişiz.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> İşlemi buldum:
> 
> - Saat: 11:55
> - Tutar: 540,50 TL
> - Kartın son 4 hanesi: 7685 (Mastercard, temassız)
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> 540,50 TL'nin tamamını iade etmek için iade talebi açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "7685" ya da "TX00010165"

**Tur 2 · işyeri:** Cihazda iptal etmeyi denedim, olmadı. Siz iade talebi açın, tamamı için.

- araç: `create_refund_request` {"transaction_id": "TX00010165", "amount_tl": 540.5, "reason": "Yanlış masanın hesabı çekildi; satışın tamamı iade edilecek. İşyeri cihazdan iptali denedi ancak olmadı."} → ok

**Asistan:**

> İade talebini oluşturdum. İade henüz yapılmadı, yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> İşlem: 11:55, 540,50 TL, kart sonu 7685
> İade tutarı: 540,50 TL (tamamı)
> 
> Onaylanırsa tutar, işlemin yapıldığı karta gönderilir. Sonucu öğrenmek isterseniz bana yazın, talebe tekrar bakarım.
> 
> Cihazdaki iptal neden olmadı diye merak ediyorsanız, ekranda çıkan mesajı bana yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010165", "amount_tl": 540.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-24 (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Sabahki satışı buldum:
> 
> - Saat: 09:55
> - Tutar: 5.343,50 TL (tek çekim)
> - Kartın son 4 hanesi: 3751
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> 5.343,50 TL'nin tamamı için iade talebi açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010145", "amount_tl": 5343.5, "reason": "Müşteri ürünü iade etti, satışın tamamı iade edilecek."} → ok

**Asistan:**

> İade talebini oluşturdum. İade henüz yapılmadı, yetkili ekibin onayını bekliyor.
> 
> Talep numarası:
> RR000001
> 
> Tutar: 5.343,50 TL (09:55 satışı, kartın son 4 hanesi 3751)
> 
> Onaylanınca tutar müşterinin kartına gönderilir. Talebin son durumunu istediğiniz zaman benden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Müşterinin bankası haklı: iade yapılmadı. İade talebi (RR000001) yetkili ekip tarafından reddedildi. Reddin nedeni kayıtta görünmüyor, bu yüzden tahmin yürütemem.
> 
> Satış hâlâ gün sonuna girmedi, yani cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez. İptal edilen satış müşterinin ekstresine hiç yansımaz.
> 
> Bugünün gün sonunu almadan önce iptali yapmanızı öneririm. Gün sonu alındıktan sonra iptal yapılamaz.
> 
> Reddin nedenini öğrenmek isterseniz bunun için destek kaydı açabilirim. İptal menüsünde takılırsanız cihaz modelinizi söyleyin, adımları yazayım.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## zor-24 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışı buldum:
> 
> - Saat: 09:55
> - Tutar: 5.343,50 TL (tek çekim)
> - Kart: son 4 hanesi 3751 (VISA)
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> 5.343,50 TL'nin tamamı için bu satışa iade talebi açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010145", "amount_tl": 5343.5, "reason": "Müşteri ürünü iade etti, satışın tamamı iade edilecek."} → ok

**Asistan:**

> İade talebini oluşturdum. İade henüz yapılmadı, yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 5.343,50 TL
> İşlem: 09:55, kartın son 4 hanesi 3751
> 
> Onaylandığında tutar müşterinin kartına gönderilir. Talebin durumunu sonra yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Önceki mesajımda eksik bilgi verdim, özür dilerim. Talebe yeniden baktım. İade talebiniz (RR000001) yetkili ekip tarafından bugün reddedildi. Bu yüzden iade yapılmadı ve müşterinin kartına hiçbir tutar gönderilmedi. Müşterinin bankasında iade görünmemesinin nedeni bu.
> 
> Reddin nedeni kayıtta yazmıyor, tahmin yürütmek de istemem.
> 
> Satış henüz gün sonuna girmediği için hâlâ cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. İptal edilen satış müşterinin ekstresine hiç yansımaz. Bunun için:
> 
> 1. Satışı yaptığınız cihazdan (PS000012) iptal menüsüne girin.
> 2. 09:55'teki 5.343,50 TL'lik işlemi seçip iptali onaylayın.
> 
> Gün sonunu almadan önce yapın. Gün sonu alındıktan sonra iptal yapılamaz.
> 
> Reddin nedenini öğrenmek isterseniz destek kaydı açabilirim. İster misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## zor-24 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum:
> 
> - Saat: 09:55
> - Tutar: 5.343,50 TL, tek çekim
> - Kartın son 4 hanesi: 3751 (Visa)
> 
> Bu satış gün sonuna girmedi. İsterseniz satışı cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> İade talebi açarsam tutar 5.343,50 TL olur ve neden olarak "müşteri ürünü iade etti" yazarım. İade, yalnızca satışın yapıldığı karta gider. Talep yetkili ekibin onayına düşer.
> 
> İade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010145", "amount_tl": 5343.5, "reason": "Müşteri ürünü iade etti"} → ok

**Asistan:**

> İade talebi oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 5.343,50 TL (kartın son 4 hanesi 3751)
> 
> İade henüz yapılmadı. Talep yetkili ekibin onayını bekliyor. Onaylanırsa tutar satışın yapıldığı karta gönderilir. Kartın bankasına göre kart sahibinin hesabına yansıması birkaç iş günü sürebilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok

**Asistan:**

> Talebiniz reddedildi, bu yüzden iade yapılmadı. Müşterinin bankası bu yüzden iade görmüyor. Reddin nedeni kayıtta yazmıyor, o yüzden nedenini bilmiyorum.
> 
> Satış hâlâ gün sonuna girmemiş görünüyor. Bu yüzden satışı cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. İptal edilen satış müşterinin ekstresine hiç yansımaz.
> 
> Reddin nedenini öğrenmek isterseniz bunun için destek kaydı açabilirim. Yeni bir iade talebi açmamı isterseniz de önce sizin onayınızı almam gerekir.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"
