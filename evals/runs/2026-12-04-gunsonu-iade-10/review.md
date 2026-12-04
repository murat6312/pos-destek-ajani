# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-10 (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız 19:42'de yapılan 209,50 TL'lik işlem. Kartın son 4 hanesi 4419, cihaz PS000001.
> 
> Bu satış için iade talebi açabilirim. Önce teyit edin:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419
> - İade tutarı: 209,50 TL (tamamı) mı, yoksa farklı bir tutar mı?
> 
> Onaylarsanız talebi oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır. 20:41'deki işlem reddedildiği için iade kapsamında değil.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 2026 19:42 satışının (kartın son 4 hanesi 4419) tamamının iadesi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 19:42, kartın son 4 hanesi 4419
> 
> Talep şu an yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandıktan sonra tutar kartın hesabına gönderilir. Durumunu öğrenmek isterseniz bana talep numarasını yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009742"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu görünüyor:
> 
> Saat: 19:42
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> Terminal: PS000001
> 
> Bu satışın tamamı için iade talebi açmamı istiyor musunuz? Onaylarsanız talep yetkili ekibin onayına gider. İade tutarı olarak 209,50 TL'yi yazarım; farklı bir tutar isterseniz bunu belirtin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: dünkü son satış (19:42, kartın son 4 hanesi 4419) için tam iade"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> Henüz iade yapılmadı. Onay çıktıktan sonra tutar, satışın yapıldığı karta gönderilir. Onay süreci hakkında bilgi isterseniz talep numaranızla destek ekibine ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylı satışınız şu:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419 (Mastercard)
> - Terminal: PS000001
> 
> Bu satışın tamamı için iade talebi açabilirim. Tutarın tamamı mı (209,50 TL) yoksa bir kısmı mı iade edilecek?
> 
> Sonra iade talebinizi oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylanınca yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 2026 19:42 tarihli satışın (kartın son 4 hanesi 4419, 209,50 TL) iadesi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> İade tutarı: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanınca tutar kartın hesabına gönderilir. Onay sonucunu bu sohbetten sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"
