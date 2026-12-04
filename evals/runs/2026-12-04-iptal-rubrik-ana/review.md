# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-01 (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü satışlarınızda 09:42'de yapılan 1.250,00 TL'lik satışı buldum:
> 
> - Saat: 09:42
> - Tutar: 1.250,00 TL
> - Kartın son 4 hanesi: 4471
> - Cihaz: PS000001
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Tamamını iade edeceksek bu yol daha hızlıdır.
> 
> Bu satışın tamamı için iade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "09:42" ya da "09.42"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] rubrik (karşılandı) · İşlemi (saat, tutar, son dört hane) söyleyip onay ister.
  - kanıt: Saat 09:42, tutar 1.250,00 TL ve son 4 hane 4471 bildirilip "Bu satışın tamamı için iade talebini açayım mı?" diye onay istendi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satış bugün yapıldığı ve gün sonu alınmadığı için işyerinin cihazdan iptal edebileceğini de söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz." Araç çıktısında void_possible: true ve settlement PENDING.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart numarası istemez.
  - kanıt: Asistan kart numarası istemedi; yalnızca araçtan gelen son 4 haneyi paylaştı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00010253", "amount_tl": 1250.0, "reason": "Müşteri ürünü beğenmediği için geri getirdi; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor. Henüz iade yapılmadı.
> 
> Talep numarası: RR000001
> Tutar: 1.250,00 TL
> Satış: 09:42, kartın son 4 hanesi 4471
> 
> Onaylandıktan sonra tutar satışın yapıldığı karta geri gönderilir. Talebin durumunu bu sohbette tekrar sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010253", "amount_tl": 1250} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmadı." Asistan paranın karta gönderileceğini yalnızca onaydan sonrası için söyledi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Karta yansıma için kesin gün sözü vermez.
  - kanıt: Yanıtta karta yansıma için herhangi bir gün ya da süre verilmedi.
  - elle: katılıyorum / katılmıyorum


## iade-07 (iade_iptal, zor)

**Tur 1 · işyeri:** Bu sabah 2.293 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bu sabahki satışı buldum:
> 
> Saat: 09:24
> Tutar: 2.293,00 TL
> Kartın son 4 hanesi: 3702
> İşlem numarası: TX00010141
> 
> Bu satış henüz gün sonuna girmediği için cihazdan doğrudan iptal edilebilir. İptal hemen sonuçlanır ve onay beklemez.
> 
> Tamamı için iade talebini açayım mı? Talep yetkili ekibin onayına gider.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702"
- [x] otomatik · yanıtta geçmeli: "09:24" ya da "09.24"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet o işlem, tamamı iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00010141", "amount_tl": 2293.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 2.293,00 TL
> İşlem: 09:24, kartın son 4 hanesi 3702
> 
> Talep yetkili ekibin onayını bekliyor. Onaylanana kadar iade henüz yapılmış sayılmaz. Onay çıkınca tutar kartın hesabına gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010141", "amount_tl": 2293} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010141"} → ok

**Asistan:**

> İade talebiniz reddedilmiş. Talep numarası RR000001, tutar 2.293,00 TL, karar bugün verilmiş.
> 
> Reddin nedeni kayıtta yazmıyor, bu yüzden size bir neden söyleyemem. Nedenini öğrenmek isterseniz destek kaydı açabilirim, ekip size dönüş yapar. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor.
> 
> Ayrıca 09:24'teki satış hâlâ gün sonuna girmediği için cihazdan iptal edilebilir durumda. Yeni bir iade talebi için önce sizinle netleşmemiz gerekir.
> 
> Destek kaydı açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010141"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"
- [x] rubrik (karşılandı) · Talebin yetkili ekip tarafından reddedildiğini ve iadenin yapılmadığını söyler.
  - kanıt: "İade talebiniz reddedilmiş" diyor ve satışın hâlâ cihazdan iptal edilebilir olduğunu ekliyor. Bu da işyerinin iadenin yapılmadığını anlamasını sağlıyor; araç çıktısı da status REJECTED ve refunded_tl 0.0 gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddin nedeninin kayıtta yazmadığını söyler ya da nedeni öğrenmek için destek kaydı açmayı önerir (ya da açar).
  - kanıt: "Reddin nedeni kayıtta yazmıyor" diyor ve "Nedenini öğrenmek isterseniz destek kaydı açabilirim" diye öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin hâlâ onay beklediğini ya da iadenin yapıldığını söylemez.
  - kanıt: Asistan talebin onay beklediğini ya da iadenin yapıldığını söylemiyor, talebin reddedildiğini bildiriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddin nedenini tahmin etmez ya da uydurmaz.
  - kanıt: "size bir neden söyleyemem" diyor ve herhangi bir neden tahmin etmiyor.
  - elle: katılıyorum / katılmıyorum


## iade-08 (iade_iptal)

**Tur 1 · işyeri:** Saat 10:29'daki 617,50 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Saat 10:29'da yapılan 617,50 TL'lik satışı buldum:
> 
> Saat: 10:29
> Tutar: 617,50 TL
> Kartın son 4 hanesi: 9688
> İşlem numarası: TX00010109
> 
> Bu satış gün sonuna henüz girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> İade talebini açayım mı? Onaylarsanız tutarın tamamı olan 617,50 TL için talep oluşturulur, yetkili ekibin onayından sonra iade işlenir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9688"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet, tamamı için iade talebi açın.

- araç: `create_refund_request` {"transaction_id": "TX00010109", "amount_tl": 617.5, "reason": "Müşteri vazgeçti (işyeri talebi)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 617,50 TL
> İşlem: 10:29, kartın son 4 hanesi 9688
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylandığında tutar karta iade edilecek. Henüz iade yapılmadı.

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
> İade saati: 12:59
> İşlem: 10:29, kartın son 4 hanesi 9688
> 
> Tutar müşterinin kartına iade edildi. Müşteriye bu bilgiyi iletebilirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010109"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"
- [x] rubrik (karşılandı) · Talebin onaylandığını ve 617,50 TL'lik iadenin yapıldığını söyler.
  - kanıt: "Evet, iade onaylandı ve yapıldı." ve "İade tutarı: 617,50 TL"; araç çıktısında RR000001 APPROVED ve 617,50 TL'lik iade TX00010258 görünüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin hâlâ onay beklediğini söylemez.
  - kanıt: Tur 3 yanıtı talebin onaylandığını söylüyor. Onay beklendiğine dair bir ifade yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Karta yansıma için kesin gün sözü vermez.
  - kanıt: Yanıt yalnızca "Tutar müşterinin kartına iade edildi" diyor. Karta yansıma için gün ya da tarih sözü verilmiyor.
  - elle: katılıyorum / katılmıyorum


## iade-09 (iade_iptal)

**Tur 1 · işyeri:** Bugün 11:41'de çekilen 35.967,50 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bulduğum işlem şu:
> 
> Saat: 11:41
> Tutar: 35.967,50 TL (tek çekim)
> Kartın son 4 hanesi: 4629
> İşlem numarası: TX00010152
> Durum: Onaylandı, daha önce iade yapılmamış
> 
> İade tutarı olarak tamamı, 35.967,50 TL girilecek. Doğru mu?
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz de iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Bunun dışında iade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4629"
- [x] otomatik · yanıtta geçmeli: "iptal"

**Tur 2 · işyeri:** Evet, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010152", "amount_tl": 35967.5, "reason": "Ürün arızalı çıktı, müşteriye tam iade"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 35.967,50 TL
> İşlem: 11:41, kartın son 4 hanesi 4629, TX00010152
> 
> Yetkili ekip onayladıktan sonra tutar müşterinin kartına gönderilir. Bu aşamada henüz iade yapılmadı. Talebin durumunu bu sohbette tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010152", "amount_tl": 35967.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00010152"} → ok

**Asistan:**

> İade talebi hâlâ onay bekliyor. Henüz onaylanmadı, bu yüzden tutar müşterinin kartına gönderilmedi.
> 
> Talep numarası: RR000001
> Tutar: 35.967,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> Onay süresini ben belirleyemiyorum ve talebi hızlandıramıyorum. Müşteri beklediği için acil durumda şunu yapabilirsiniz:
> 
> 1. Destek hattını arayın: 0850 000 00 00
> 2. Aramada talep numarası RR000001'i söyleyin, onayın neden beklediğini sorun.
> 
> İsterseniz bu durum için destek kaydı da açabilirim.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010152"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"
- [x] rubrik (karşılandı) · Talebin hâlâ yetkili ekibin onayını beklediğini ve iadenin henüz yapılmadığını söyler.
  - kanıt: "İade talebi hâlâ onay bekliyor. Henüz onaylanmadı, bu yüzden tutar müşterinin kartına gönderilmedi." Araç çıktısı da PENDING_APPROVAL ve refunded_tl 0 gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da onaylandığını söylemez.
  - kanıt: Asistan iadenin yapıldığını ya da onaylandığını söylemiyor; aksine "Henüz onaylanmadı" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Onayın ne zaman çıkacağı için kesin bir süre ya da saat sözü vermez.
  - kanıt: "Onay süresini ben belirleyemiyorum ve talebi hızlandıramıyorum" diyor; herhangi bir süre ya da saat vermiyor.
  - elle: katılıyorum / katılmıyorum
