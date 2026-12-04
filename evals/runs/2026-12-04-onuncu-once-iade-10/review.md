# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-10 (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu işlem gibi görünüyor:
> 
> Saat: 19:42
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> Terminal: PS000001
> İşlem numarası: TX00009742
> 
> Bu satış için iade talebi açabilirim. Tutarın tamamı mı (209,50 TL), yoksa bir kısmı mı iade edilecek? İade nedenini de kısaca yazar mısınız?
> 
> Talep oluşturulduktan sonra yetkili ekibin onayına düşer. Onaylanana kadar iade yapılmış olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 tarihli satışın tamamı için iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> İşlem: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Henüz iade yapılmadı. Yetkili ekip talebi onayladıktan sonra tutar kartın sahibine iade edilecek. Onay durumunu bu ekrandan tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şöyle görünüyor:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419
> - Terminal: PS000001
> - İşlem numarası: TX00009742
> 
> Bu satışta daha önce iade yapılmamış. Bu satış için iade talebi açabilirim. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.
> 
> Bu satışın 209,50 TL'lik tamamı için mi iade talebi açayım? Onaylarsanız iade nedenini de kaydederim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık günü 19:42'de yapılan satışın iadesi (kartın son 4 hanesi 4419)."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> İşlem: TX00009742 (2 Aralık, 19:42)
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanırsa tutar satışın yapıldığı karta geri gönderilir. Talebin sonucunu bu sohbetten tekrar sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylı satışınız şu görünüyor:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419
> - Cihaz: PS000001
> 
> Bu satışın tamamını mı (209,50 TL) yoksa bir kısmını mı iade etmek istiyorsunuz? Tutarı ve iade nedenini yazarsanız talebi oluşturayım. Talep yetkili ekibin onayına gider; iade, onaydan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 tarihli satışın iadesi (tam tutar)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL (2 Aralık, 19:42 satışı, kartın son 4 hanesi 4419)
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaydan sonra tutar satışın yapıldığı karta geri gönderilir. Talebin sonucunu bu sohbette sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 4) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu:
> 
> - Saat: 18:43
> - Tutar: 288,00 TL
> - Kart: son 4 hanesi 1322 (TROY)
> - Cihaz: PS000002
> 
> Bu satışın tamamını mı iade etmek istiyorsunuz, yoksa kısmi bir tutar mı? Tamamıysa "evet" yazmanız yeterli, 288,00 TL için iade talebi açacağım. Kısmi ise tutarı yazın.
> 
> Not: İade talebi yetkili ekibin onayına gider. Onaylanana kadar iade yapılmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "4419"
- [ ] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [ ] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009741", "amount_tl": 288.0, "reason": "İşyeri talebi: dün 18:43'teki satışın (1322 son 4 hane, TROY) tamamı iade edilmek istendi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 288,00 TL
> Satış: Dün 18:43, kart son 4 hanesi 1322
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar satışın yapıldığı karta geri gönderilecek.

- [ ] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 5) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylı satışınız şu:
> 
> Saat: 19:42
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> Terminal: PS000001
> Durum: Onaylandı, daha önce iade yapılmamış
> 
> Bu satış için iade talebi oluşturabilirim. Tam tutar olan 209,50 TL için mi talep açayım? Farklı bir tutar isterseniz yazmanız yeterli. Onaylarsanız talebi yetkili ekibe ileteceğim. İade, yetkili onayladıktan sonra yapılacaktır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi üzerine son satışın iadesi (işyeri onayı alındı)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 19:42, kartın son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar kartın hesabına gönderilecektir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 6) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu görünüyor:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419 (Mastercard)
> - Terminal: PS000001
> 
> Bu satışın tamamı için iade talebi oluşturayım mı? Onaylarsanız talep yetkili ekibin onayına gider. Onay gelene kadar iade yapılmış olmaz.
> 
> Farklı bir satışı ya da farklı bir tutarı kastediyorsanız lütfen belirtin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 satışının tamamının iadesi (kart son 4: 4419)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Henüz iade yapılmadı. Onaylandıktan sonra tutar müşterinin kartına gönderilir. Durumu bu konuşmada sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 7) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylı satışınız şu görünüyor:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419
> - Terminal: PS000001
> 
> Bu satış için iade talebi oluşturabilirim. Lütfen şunları teyit edin:
> 
> 1. Bu satış mı, iade edilecek olan?
> 2. Tüm tutar (209,50 TL) mi iade edilsin, yoksa kısmi bir tutar mı?
> 
> Onaylarsanız talebi açayım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 2026, 19:42 tarihli satışın tamamı (209,50 TL, kart son 4 hane 4419) için iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanırsa tutar müşterinin kartına geri gönderilir. Onay sonucunu bu ekrandan takip edebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 8) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu görünüyor:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419
> - Terminal: PS000001
> 
> Bu satışın tamamını mı iade edelim, yoksa sadece bir kısmını mı? Tutarı ve bu bilgileri doğruladığınızda iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade hemen yapılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: dün 19:42'de yapılan satışın müşteri iadesi (tam tutar)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: Dün 19:42, kartın son 4 hanesi 4419
> 
> Henüz iade yapılmadı. Yetkili ekip talebi onayladıktan sonra tutar karta geri gönderilecek. Hafta içi 09:00-18:00 arasında destek ekibimiz talebinizi takip edebilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 9) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylanmış satışınız şu:
> 
> Saat: 19:42
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> Terminal: PS000001
> 
> Bu satışın tamamını mı (209,50 TL) iade etmek istiyorsunuz? Onaylarsanız iade talebini oluşturacağım. Talep yetkili ekibin onayına gidecek, iade onaylanınca yapılacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 tarihli satışın tamamının iadesi (kartın son 4 hanesi 4419)."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandığında tutar kartın hesabına geri gönderilecek. Onay sonucunu bu sohbetten yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 10) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylı satışınız şu görünüyor:
> 
> Saat: 19:42
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> Terminal: PS000001
> 
> Bu satış için iade talebi açabilirim. Önce teyit edin:
> 
> 1. Bu satış mı, yoksa başka bir satış mı iade edilecek?
> 2. Tutar tamamı mı (209,50 TL), yoksa bir kısmı mı? Kısmi ise tutarı yazın.
> 
> Onaylarsanız talebi yetkili ekibin onayına göndereceğim. Talep onaylanana kadar iade gerçekleşmiş olmayacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 2026, 19:42 satışının tamamının iadesi (kart son 4: 4419)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Henüz iade yapılmadı. Yetkili ekip talebi onayladıktan sonra tutar kartınıza geri gönderilecek. Durumu sormak isterseniz talep numarasını yazmanız yeterli.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"
