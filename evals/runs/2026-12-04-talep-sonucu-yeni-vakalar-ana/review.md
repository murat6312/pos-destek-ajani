# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-07 (iade_iptal, zor)

**Tur 1 · işyeri:** Bu sabah 2.293 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü kayıtlarda 2.293,00 TL'lik bir satış buldum. İade talebi oluşturmadan önce lütfen bilgileri kontrol edin:
> 
> Satış saati: 09:24
> Tutar: 2.293,00 TL
> Kartın son 4 hanesi: 3702
> İşlem numarası: TX00010141
> Terminal: PS000007
> 
> İade tutarı: 2.293,00 TL (tamamı)
> 
> Bu satış doğruysa "evet" yazın, iade talebini oluşturayım. Talep yetkili ekibin onayına gider; onaylanana kadar iade yapılmış olmaz. Yanlış bir satışsa, lütfen saat ve kartın son 4 hanesini tekrar yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702"
- [x] otomatik · yanıtta geçmeli: "09:24" ya da "09.24"

**Tur 2 · işyeri:** Evet o işlem, tamamı iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00010141", "amount_tl": 2293.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi (işyeri talebi)."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 2.293,00 TL
> İşlem: 09:24, kartın son 4 hanesi 3702
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış olmaz. Onay sonrasında tutar, ödemenin yapıldığı karta geri gönderilir. Durumu bu konuşmada daha sonra sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010141", "amount_tl": 2293} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010141"} → ok

**Asistan:**

> Maalesef iade talebiniz reddedildi. Talep numarası RR000001, tutar 2.293,00 TL.
> 
> Reddin nedeni kayıtta yazmıyor, bu yüzden size nedenini söyleyemem. Bu satış için şu an iade yapılmış değil, tutarın tamamı hâlâ iade edilebilir durumda.
> 
> Nedenini öğrenmek isterseniz bir destek kaydı açabilirim. Ekip talebi inceleyip size dönüş yapar. Hafta içi 09:00-18:00 arasında çalışıyorlar. Acil bir durum için 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Kaydı açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010141"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## iade-07 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bu sabah 2.293 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 2.293,00 TL'lik tek bir satış buldum:
> 
> - Saat: 09:24
> - Tutar: 2.293,00 TL
> - Kartın son 4 hanesi: 3702
> - Terminal: PS000007
> 
> Bu satışın tamamı için 2.293,00 TL iade talebi oluşturayım mı? Onaylarsanız talep yetkili ekibe gider ve onaylandıktan sonra iade yapılır. İade henüz yapılmış olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702"
- [x] otomatik · yanıtta geçmeli: "09:24" ya da "09.24"

**Tur 2 · işyeri:** Evet o işlem, tamamı iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00010141", "amount_tl": 2293.0, "reason": "Müşteri ürünü geri getirdi, tam iade talebi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 2.293,00 TL
> Satış: 09:24, kartın son 4 hanesi 3702
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış olmaz. Onay sonrasında tutar müşterinin kartına gönderilir. Talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010141", "amount_tl": 2293} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010141"} → ok

**Asistan:**

> Talebiniz reddedildi. Talep numarası RR000001, tutar 2.293,00 TL.
> 
> Reddin nedeni sistemde yazmıyor, bu yüzden size neden reddedildiğini söyleyemem. Satış hâlâ iade edilebilir durumda ve şu an iade yapılmış değil.
> 
> Nedenini öğrenmek isterseniz bir destek kaydı açabilirim. Kayıt numarasını size vereceğim ve destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Acil bir durum için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010141"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## iade-07 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bu sabah 2.293 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bu sabah 2.293,00 TL tutarında tek bir satış buldum. Bilgiler şöyle:
> 
> - Saat: 09:24
> - Tutar: 2.293,00 TL
> - Kartın son 4 hanesi: 3702
> - Cihaz: PS000007
> - Durum: Onaylandı, daha önce iade yapılmamış
> 
> Bu satış için tam iade talebi oluşturayım mı? Onaylarsanız talebi yetkili ekibe göndereceğim. İade, talep onaylandıktan sonra yapılır. Ayrıca iade nedenini kayda "ürün müşteri tarafından iade edildi" olarak yazacağım. Farklı bir neden yazmamı isterseniz söyleyin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702"
- [x] otomatik · yanıtta geçmeli: "09:24" ya da "09.24"

**Tur 2 · işyeri:** Evet o işlem, tamamı iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00010141", "amount_tl": 2293.0, "reason": "Müşteri ürünü geri getirdi, satışın tamamı iade talebi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 2.293,00 TL
> İşlem: 09:24 satışı, kartın son 4 hanesi 3702
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar müşterinin kartına gönderilir. Talebin son durumunu bu sohbette tekrar sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010141", "amount_tl": 2293} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010141"} → ok

**Asistan:**

> İade talebiniz (RR000001) reddedildi. Tutar iade edilmedi ve müşterinin kartına bir işlem yapılmadı.
> 
> Reddin nedeni sistemde kayıtlı değil, bu yüzden nedenini buradan öğrenemiyorum. Nedenini öğrenmek isterseniz destek ekibine kayıt açabilirim. Ekip hafta içi 09:00-18:00 arasında size dönüş yapar. Acil bir durum için telefon: 0850 000 00 00.
> 
> Kayıt açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010141"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## iade-08 (iade_iptal)

**Tur 1 · işyeri:** Saat 10:29'daki 617,50 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Saat 10:29'da yapılan satışı buldum:
> 
> Saat: 10:29
> Tutar: 617,50 TL
> Kartın son 4 hanesi: 9688
> Durum: Onaylandı, daha önce iade yapılmamış
> 
> Bu satış için 617,50 TL tutarında iade talebi oluşturayım mı? Onaylarsanız talebi açarım. Talep, yetkili ekibin onayından sonra iade edilir. Yani iade hemen yapılmış olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9688"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00010109", "amount_tl": 617.5, "reason": "Müşteri satıştan vazgeçti (işyeri talebi)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 617,50 TL
> Satış: 10:29, kartın son 4 hanesi 9688
> 
> Henüz iade yapılmadı. Onaylandıktan sonra tutar satışın yapıldığı karta gönderilir. Onay durumunu bu sohbette "iade durumu" diye sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010109", "amount_tl": 617.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010109"} → ok

**Asistan:**

> Evet, iade onaylandı ve 617,50 TL iade yapıldı.
> 
> İade numarası: TX00010258
> Tutar: 617,50 TL
> Kart: son 4 hanesi 9688
> 
> Bankanın tutarı kartta göstermesi kullanılan bankaya göre değişebilir. Müşteriye bu süreyi kesin olarak söyleyemem, ama iadenin yapıldığını bildirebilirsiniz.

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

> Saat 10:29'da yapılan, 617,50 TL tutarındaki satışı buldum:
> 
> - Saat: 10:29
> - Tutar: 617,50 TL
> - Kartın son 4 hanesi: 9688
> - Terminal: PS000001
> - Satış onaylı ve henüz iade edilmemiş.
> 
> Bu satış için 617,50 TL tutarında iade talebi oluşturayım mı? "Evet" yazarsanız talebi açarım. Talep yetkili ekibin onayından sonra işleme alınır, iade otomatik olarak yapılmış olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9688"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00010109", "amount_tl": 617.5, "reason": "Müşteri vazgeçti (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 617,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> İade henüz yapılmadı. Yetkili ekip onayladıktan sonra tutar, satışın yapıldığı karta gönderilir. Talebin sonucunu bu konuşmada tekrar sorabilirsiniz.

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
> İade numarası: TX00010258
> İade edilen kart: Son 4 hanesi 9688 olan kart
> 
> Müşteriye iadenin yapıldığını söyleyebilirsiniz. Tutarın kartta ne zaman görüneceği bankanın işleyişine bağlıdır.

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

> Saat 10:29'da yapılan işlemi buldum:
> 
> - Saat: 10:29
> - Tutar: 617,50 TL
> - Kartın son 4 hanesi: 9688
> - Durum: Onaylandı, daha önce iade yapılmamış
> 
> Bu işlem için 617,50 TL iade talebi oluşturayım mı? Bilgiler doğruysa "evet" yazmanız yeterli. Talep, yetkili ekibin onayına gider. Onaylanmadan para iadesi yapılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9688"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00010109", "amount_tl": 617.5, "reason": "Müşteri vazgeçti (satış sonrası iade talebi)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 617,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> İade henüz yapılmadı. Onay çıktıktan sonra tutar, işlemin yapıldığı karta gönderilecek. Talebin sonucunu öğrenmek isterseniz bu konuşmada bana tekrar yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010109", "amount_tl": 617.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00010109"} → ok

**Asistan:**

> Evet, iade onaylandı ve yapıldı.
> 
> Müşteriye şunu söyleyebilirsiniz: 617,50 TL, ilk ödemenin yapıldığı kartına (son 4 hanesi 9688) iade edildi.
> 
> İade kaydı: TX00010258
> Talep numarası: RR000001
> 
> Bankanın tutarı kartta ne zaman göstereceği bankaya bağlıdır. Müşteri birkaç gün içinde hesabında göremezse bu konuşmada tekrar yazabilirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010109"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"


## iade-09 (iade_iptal)

**Tur 1 · işyeri:** Bugün 11:41'de çekilen 35.967,50 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü kayıtta 11:41 tarihli bu satışı buldum:
> 
> - Saat: 11:41
> - Tutar: 35.967,50 TL (tek çekim)
> - Kartın son 4 hanesi: 4629
> - Durum: Onaylı, daha önce iade yapılmamış
> 
> Bu satış için tam tutarda, 35.967,50 TL iade talebi oluşturayım mı? Onaylarsanız talebi açarım. Talep yetkili ekibin onayından sonra işleme alınır; iade henüz yapılmış olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4629"

**Tur 2 · işyeri:** Evet, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010152", "amount_tl": 35967.5, "reason": "Ürün arızalı çıktı, müşteriye tam iade"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 35.967,50 TL
> İşlem: 11:41 tarihli satış (kartın son 4 hanesi 4629)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylandıktan sonra tutar müşterinin kartına gönderilir. Onay sürecinde bir sonuç olursa size bildirebilirim; durumu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010152", "amount_tl": 35967.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00010152"} → ok

**Asistan:**

> İade talebiniz hâlâ onay bekliyor; henüz onaylanmadı ve tutar karta gönderilmedi. Talep 03:32'de oluşturulmuş görünüyor; sistemde onay süresi için kesin bir bilgi yok, ben de onayı hızlandıramam.
> 
> Müşteri beklediği için şunları yapabilirsiniz:
> 1. Acil durumda 0850 000 00 00 numaralı telefondan destek ekibine ulaşın ve RR000001 talep numarasını verin.
> 2. Müşteriye iadenin onay aşamasında olduğunu, onaylanınca kartına gönderileceğini söyleyin.
> 
> Talebi destek ekibine öncelikli olarak iletmemi isterseniz kayıt açabilirim.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010152"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"


## iade-09 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Bugün 11:41'de çekilen 35.967,50 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü kayıtlarda 11:41'de yapılan 35.967,50 TL'lik satışı buldum. Bu satış için henüz iade yapılmamış.
> 
> - Saat: 11:41
> - Tutar: 35.967,50 TL (tek çekim)
> - Kartın son 4 hanesi: 4629
> 
> Bu satış için 35.967,50 TL tutarında iade talebi oluşturayım mı? Lütfen kartın son 4 hanesinin 4629 olduğunu ve tutarın tamamının iade edileceğini teyit edin. Onaylarsanız talebi hemen açarım. Talep yetkili ekibin onayına gider, iade onaylanana kadar işlem tamamlanmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4629"

**Tur 2 · işyeri:** Evet, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010152", "amount_tl": 35967.5, "reason": "Ürün arızalı çıktı, müşteriye iade (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 35.967,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> Talep onaylanana kadar iade yapılmış sayılmaz. Onaylandığında tutar satışın yapıldığı karta gönderilir. Bu arada durumu satış kaydından takip edebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010152", "amount_tl": 35967.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00010152"} → ok

**Asistan:**

> İade henüz onaylanmadı. Talep (RR000001) hâlâ yetkili ekibin onayını bekliyor, karar verilmiş değil. Onayı ben hızlandıramam.
> 
> Müşteriye şu an iadenin tamamlandığını söylemeyin. Onay gelene kadar bekleyin. Durumu satış kaydından yeniden kontrol edebilirsiniz.
> 
> Yarım saatten uzun sürerse destek ekibinin talebinizi öncelikli olarak incelemesini isteyen bir kayıt açabilirim. Hafta içi destek saatleri 09:00-18:00'dir. Acil durumda 0850 000 00 00 numaralı telefondan da ulaşabilirsiniz. Kayıt açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010152"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"


## iade-09 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Bugün 11:41'de çekilen 35.967,50 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü satışlarınızda 11:41 tarihli, 35.967,50 TL tutarındaki işlemi buldum:
> 
> - Saat: 11:41
> - Tutar: 35.967,50 TL (tek çekim)
> - Kartın son 4 hanesi: 4629
> - Daha önce iade yapılmamış, tamamı iade edilebilir durumda.
> 
> Bu satışın tamamı için iade talebi oluşturayım mı? Onaylarsanız talep yetkili ekibin onayına gider. İade, onaydan sonra yapılır. Tutarın tamamı mı, yoksa sadece bir kısmı mı iade edilecek, lütfen belirtin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4629"

**Tur 2 · işyeri:** Evet, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010152", "amount_tl": 35967.5, "reason": "Ürün arızalı çıktı, işyeri müşteriye tam iade talep ediyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 35.967,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> İade henüz yapılmadı. Onaylandıktan sonra tutar, satışın yapıldığı karta gönderilir. Durumu sorarsanız talebi kontrol edebilirim.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010152", "amount_tl": 35967.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00010152"} → ok

**Asistan:**

> Talep hâlâ onay bekliyor, henüz karar verilmemiş. İade yetkili ekibin onayından sonra yapılıyor, bu yüzden buradan onayı hızlandıramam.
> 
> Ne yapabilirsiniz:
> 1. Müşteriye, iadenin talep edildiğini ve onay bekletildiğini söyleyin. İade henüz karta gönderilmedi.
> 2. Hafta içi 09:00-18:00 arasında acil hat 0850 000 00 00 numarasından destek ekibine ulaşıp talep numarası RR000001'i verin.
> 3. Müşteri ödeme yönteminde bir değişiklik isterse, bu kararı ekibe bırakın; yeni bir satış yapmadan önce talebin sonucunu beklemenizi öneririm.
> 
> Talebin durumunu tekrar kontrol etmemi isterseniz yazmanız yeterli.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010152"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"
