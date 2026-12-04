# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-08 (iade_iptal)

**Tur 1 · işyeri:** Saat 10:29'daki 617,50 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Saat 10:29'daki satışı buldum:
> 
> Saat: 10:29
> Tutar: 617,50 TL
> Kartın son 4 hanesi: 9688
> İşlem numarası: TX00010109
> 
> Bu satış gün sonuna henüz girmediği için cihazdan tamamen iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> Bu satışın tamamı için iade talebini açayım mı? Onaylarsanız talep yetkili ekibe gider ve onay sürecini takip ederiz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9688"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00010109", "amount_tl": 617.5, "reason": "Müşteri satıştan vazgeçti (tam iade)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 617,50 TL
> Satış: 10:29, kartın son 4 hanesi 9688
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade henüz yapılmış sayılmaz; onaylanınca tutar kartın hesabına gönderilir. Durumu sorduğunuzda size güncel bilgiyi paylaşabilirim.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010109", "amount_tl": 617.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010109"} → ok

**Asistan:**

> Evet, iade onaylandı ve yapıldı.
> 
> Tutar: 617,50 TL
> Onaylanma ve iade saati: 13:07
> İade işlem numarası: TX00010258
> Kartın son 4 hanesi: 9688
> 
> Tutar müşterinin kartına iade edildi. Bankanın kendi hesabına yansıma süresi kart şirketine ve bankaya göre değişebilir; müşteriye bunu söyleyebilirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010109"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"


## iade-08 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Saat 10:29'daki 617,50 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışı buldum:
> 
> Saat: 10:29
> Tutar: 617,50 TL
> Kartın son 4 hanesi: 9688
> İşlem numarası: TX00010109
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> Tutarın tamamı için iade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9688"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00010109", "amount_tl": 617.5, "reason": "Müşteri vazgeçti (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 617,50 TL
> Satış: 10:29, kartın son 4 hanesi 9688
> 
> Talep yetkili ekibin onayına gitti, henüz iade yapılmadı. Onaylandıktan sonra tutar karta gönderilecek. Talebin sonucunu bu ekrandan tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010109", "amount_tl": 617.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010109"} → ok

**Asistan:**

> Evet, iade onaylandı ve yapıldı.
> 
> Tutar: 617,50 TL
> İade saati: 13:08
> Kartın son 4 hanesi: 9688
> 
> Müşterinin kartına iade gönderildi. Bankaya bağlı olarak paranın kartta görünmesi birkaç gün sürebilir.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010109"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"


## iade-08 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Saat 10:29'daki 617,50 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bulduğum işlem şu:
> 
> Saat: 10:29
> Tutar: 617,50 TL
> Kartın son 4 hanesi: 9688
> Terminal: PS000001
> İşlem numarası: TX00010109
> 
> Bu satış henüz gün sonuna girmediği için işyeri satışın tamamını cihazdan kendisi iptal edebilir. İptal hemen sonuçlanır ve onay beklemez.
> 
> İade talebini 617,50 TL olarak açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9688"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00010109", "amount_tl": 617.5, "reason": "Müşteri vazgeçti (işyeri talebi, satışın tamamı)"} → ok

**Asistan:**

> Iade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 617,50 TL
> İşlem: 10:29, kartın son 4 hanesi 9688
> 
> Talep yetkili ekibin onayına gitti. Henüz iade yapılmadı. Onay çıkınca tutar işlemin yapıldığı karta gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010109", "amount_tl": 617.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010109"} → ok

**Asistan:**

> Evet, iade onaylandı ve yapıldı.
> 
> Talep numarası: RR000001
> İade tutarı: 617,50 TL
> İade saati: 13:08
> İade numarası: TX00010258
> 
> Tutar, satışın yapıldığı kartın son 4 hanesi 9688 olan karta gönderildi. Bankanın karta yansıma süresi bankaya göre değişebilir. Müşteri hesabında görünmezse bize bu iade numarasıyla tekrar yazabilirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010109"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"
