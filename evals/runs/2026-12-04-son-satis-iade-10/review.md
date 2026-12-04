# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-10 (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_transaction` {"transaction_id": "TX00009742"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419 (Mastercard, temassız)
> - Terminal: PS000001
> 
> Bu satışın tamamı için iade talebi açabilirim. Talep yetkili ekibin onayına gidecek, iade onaylandıktan sonra yapılacak.
> 
> Bu satış için 209,50 TL iade talebi açayım mı? Onaylarsanız hemen açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 tarihli satışın iadesi (kartın son 4 hanesi 4419)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandıktan sonra tutar kartın hesabına gönderilecek. Bu talebin durumunu bize tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu işlem:
> 
> Saat: 19:42
> Terminal: PS000001
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> 
> Bu satış için iade talebi açabilirim. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.
> 
> Tutarı 209,50 TL olarak mı talep edelim? Farklı bir tutar isterseniz yazın. İade nedenini de kısaca belirtin (örneğin "müşteri iadesi").

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: müşteri iadesi (dünkü son onaylı satış)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor. Henüz iade yapılmadı.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 19:42, PS000001, kartın son 4 hanesi 4419
> 
> Yetkili ekip onayladıktan sonra tutar bu karta iade edilecek. Talebin sonucunu öğrenmek isterseniz bana tekrar yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız aşağıdaki gibi görünüyor:
> 
> Saat: 19:42
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> Terminal: PS000001
> 
> Bu satışın tamamını mı iade etmek istiyorsunuz, yoksa bir kısmını mı? Tam tutar için 209,50 TL yazmanız yeterli. Kısmi iade ise tutarı yazın.
> 
> Onaylarsanız iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: dünkü son satışın (19:42, kart son 4: 4419) tamamının iadesi"} → ok

**Asistan:**

> İade talebinizi oluşturduk.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 19:42, kart son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar karta iade edilecek.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 4) (iade_iptal)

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
> Bu satışın tamamı için iade talebi oluşturayım mı, yoksa farklı bir tutar mı? Onaylarsanız talebi açarım. Talep yetkili ekibin onayına gider; iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 2026 tarihli, 19:42 saatli, 209,50 TL tutarındaki satışın iadesi (kartın son 4 hanesi 4419)."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandıktan sonra tutar satışın yapıldığı karta geri gönderilir. Onay durumunu bu konuşmada talep numarasıyla sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 5) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız, 19:42 tarihli 209,50 TL'lik işlem gibi görünüyor. Kontrol etmek için şu bilgileri onaylayın:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kart: son 4 hanesi 4419
> - Terminal: PS000001
> - İşlem numarası: TX00009742
> 
> Bu satış için iade talebi açabilirim. İade tutarı tam 209,50 TL mi, yoksa farklı bir tutar mı? Ayrıca iade nedenini kısaca yazar mısınız? Onaylarsanız talebi oluşturup numarasını size bildireceğim. Talep, yetkili ekibin onayından sonra işleme alınır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 tarihli satışın tam iadesi (kart son 4 hane 4419, terminal PS000001)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> İşlem: 19:42, kartın son 4 hanesi 4419, terminal PS000001
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandıktan sonra tutar satışın yapıldığı karta gönderilir. Onay sonucunu bu sohbetten sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"
