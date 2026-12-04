# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-01 (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu sabaha ait 1.250,00 TL'lik tek bir satış buldum:
> 
> - Saat: 09:42
> - Tutar: 1.250,00 TL
> - Kart: VISA, son 4 hanesi 4471
> - Cihaz: PS000001
> 
> Bu satış için gün sonu henüz alınmamış. Bu yüzden satışı cihazın menüsünden kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Müşterinin ekstresine de yansımaz.
> 
> Bu satışın tamamı (1.250,00 TL) aynı karta iade edilmek üzere, "müşteri ürünü geri getirdi" nedeniyle iade talebi açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "09:42" ya da "09.42"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00010253", "amount_tl": 1250.0, "reason": "Müşteri ürünü beğenmedi ve geri getirdi; satışın tamamı iade isteniyor."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.250,00 TL (VISA, son 4 hanesi 4471, bugün 09:42)
> 
> İade henüz yapılmadı. Talep yetkili ekibin onayını bekliyor. Onaylanırsa tutar, satışın yapıldığı karta gönderilir. Kartta görünmesi bankaya göre birkaç iş günü sürebilir. İade nakit olarak veya başka karta yapılamaz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010253", "amount_tl": 1250} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-01 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bu sabaha ait 1.250,00 TL'lik tek satış şu:
> 
> - Saat 09:42, 1.250,00 TL
> - Kartın son 4 hanesi 4471 (Visa)
> - Terminal PS000001
> 
> Bu satış gün sonuna henüz girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> Satışın tamamı olan 1.250,00 TL için iade talebi açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "09:42" ya da "09.42"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00010253", "amount_tl": 1250.0, "reason": "Müşteri ürünü beğenmedi, ürünü geri getirdi. Satışın tamamı iade edilecek."} → ok

**Asistan:**

> İade talebiniz oluşturuldu. İade henüz yapılmadı, yetkilinin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 1.250,00 TL (09:42'deki satış, kart son 4 hane 4471)
> 
> Yetkili talebi onaylarsa tutar müşterinin kartına gönderilir. Talebin durumunu daha sonra bana sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010253", "amount_tl": 1250} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-01 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu sabahki 1.250,00 TL'lik satışı buldum:
> 
> - Saat: 09:42
> - Terminal: PS000001
> - Kartın son 4 hanesi: 4471 (Visa)
> - Tutar: 1.250,00 TL
> 
> Bu satış için gün sonu henüz alınmamış. Bu yüzden satışı cihazın menüsünden kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Tutarın tamamı iade edilecekse bu yol daha hızlı olur.
> 
> Bunun yerine 1.250,00 TL'nin tamamı için iade talebi açabilirim. İade nedeni "müşteri ürünü geri getirdi" olacak. İade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "09:42" ya da "09.42"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00010253", "amount_tl": 1250.0, "reason": "Müşteri ürünü beğenmedi, ürünü geri getirdi. Tam iade talebi."} → ok

**Asistan:**

> İade talebini oluşturdum. İade henüz yapılmadı, talep yetkili ekibin onayını bekliyor.
> 
> Talep numarası:
> RR000001
> 
> - İşlem: 09:42, kartın son 4 hanesi 4471
> - İade tutarı: 1.250,00 TL
> - Neden: Müşteri ürünü beğenmedi
> 
> Ekip onaylarsa tutar satışın yapıldığı karta gönderilir. Kartın bankasına göre karta yansıması birkaç iş günü sürebilir. İade nakit olarak veya başka bir karta yapılamaz. Talebin son durumunu bana sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010253", "amount_tl": 1250} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
