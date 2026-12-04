# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-24 (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü satışınızı buldum. Lütfen aşağıdaki bilgilerin doğru olduğunu teyit edin:
> 
> Satış saati: 09:55
> Tutar: 5.343,50 TL
> Kartın son 4 hanesi: 3751
> İade tutarı: 5.343,50 TL (tamamı)
> 
> Bu bilgiler doğruysa "onaylıyorum" yazmanız yeterli, iade talebini oluşturayım. Talep yetkili ekibin onayına gider; iade onaylanana kadar yapılmış sayılmaz. Tutarı kısmi iade etmek isterseniz bunu da yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010145", "amount_tl": 5343.5, "reason": "Müşteri ürünü geri getirdi, satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 5.343,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> Talep onaylanana kadar iade henüz yapılmış değildir. Onaylandıktan sonra tutar satışın yapıldığı karta gönderilir. Talebin sonucunu bu ekrandan sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok

**Asistan:**

> İade talebiniz (RR000001) yetkili ekip tarafından reddedilmiş. Bu yüzden 5.343,50 TL henüz iade edilmedi ve karta bir ödeme gönderilmeyecek. Müşterinin bankasında iade görünmemesinin nedeni bu.
> 
> Reddin nedeni sistemde yazmıyor, bu yüzden nedenini tahmin edemem. Yapabileceğiniz şunlar:
> 
> 1. Reddin nedenini öğrenmek için destek kaydı açayım mı? Destek ekibi dönüş yapar. Çalışma saatleri hafta içi 09:00-18:00.
> 2. Acil durumda 0850 000 00 00 numaralı telefondan da ulaşabilirsiniz.
> 
> Kaydı açmamı isterseniz "evet" yazmanız yeterli.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## zor-24 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 5.343,50 TL tutarında onaylanmış bir satış buldum:
> 
> Saat: 09:55
> Tutar: 5.343,50 TL
> Kartın son 4 hanesi: 3751
> Terminal: PS000012
> 
> Bu satışın tamamı için iade talebi oluşturayım mı? Onaylarsanız talebi açarım. İade, yetkili ekibin onayından sonra yapılır; talep onay bekleyecek.
> 
> Onay vermeden önce sormak isterim: iade nedenini "müşteri ürünü geri getirdi" olarak mı kaydedeyim?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010145", "amount_tl": 5343.5, "reason": "Müşteri ürünü geri getirdi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 5.343,50 TL
> Satış: 09:55, kartın son 4 hanesi 3751
> 
> Talep şu an yetkili ekibin onayını bekliyor. Henüz iade yapılmadı; onaylandıktan sonra tutar kartın hesabına gönderilecek. Talebin durumunu bu sohbetten tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok

**Asistan:**

> İadeniz yapılmadı. Yetkili ekip 5.343,50 TL'lik talebi (RR000001) reddetmiş, bu yüzden para müşterinizin kartına gönderilmeyecek. Müşterinin bankasında iadeyi görememesi bu nedenle doğru.
> 
> Reddin nedeni sistemde yazmıyor, tahmin de yürütemem. Nedenini öğrenmek ve iadenin yeniden değerlendirilmesini istemek için destek kaydı açabilirim. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Kaydı açmamı ister misiniz?
> 
> Acil bir durum varsa 0850 000 00 00 numaralı telefondan da ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## zor-24 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 5.343,50 TL tutarında onaylanmış bir satış buldum:
> 
> - Saat: 09:55
> - Tutar: 5.343,50 TL
> - Kartın son 4 hanesi: 3751
> - Cihaz: PS000012
> 
> İade tutarı olarak 5.343,50 TL için iade talebi oluşturayım mı? Bilgiler doğruysa "evet" yazmanız yeterli. Talep yetkili ekibin onayına gidecek; onaylanana kadar iade yapılmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010145", "amount_tl": 5343.5, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 5.343,50 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> Talep onaylanmadan iade yapılmış olmaz. Onay sonrasında tutar, satışın yapıldığı karta gönderilir. Durumu buradan tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok

**Asistan:**

> İade talebiniz (RR000001) yetkili ekip tarafından reddedildi. Bu nedenle iade yapılmadı ve tutar müşterinizin kartına geri gönderilmedi. Müşterinin bankasında iadenin görünmemesinin sebebi bu.
> 
> Reddin nedeni sistemde kayıtlı değil, bu yüzden size bir neden söyleyemiyorum. Nedenini öğrenmek isterseniz destek kaydı açabilirim; destek ekibi dönüş yapar. Çalışma saatleri hafta içi 09:00-18:00. Yeni bir iade talebi isterseniz tutarı ve nedeni yazmanız yeterli.
> 
> Müşteriye şimdilik iadenin henüz yapılmadığını ve talebin reddedildiğini söyleyebilirsiniz. Destek kaydı açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## zor-25 (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 09:55'teki 1.203,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışı buldum:
> 
> - Saat: 09:55
> - Tutar: 1.203,50 TL
> - Kartın son 4 hanesi: 7180
> - Terminal: PS000006
> 
> Bu satış için 500,00 TL iade talebi oluşturayım mı? Onaylarsanız talep yetkili ekibin onayına gider. İade, onaydan sonra yapılır.
> 
> Ayrıca iade nedenini kısaca yazar mısınız? Örneğin "müşteri talebi" gibi.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7180"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00010136", "amount_tl": 500.0, "reason": "İşyeri talebiyle kısmi iade (09:55 satışı, kartın son 4 hanesi 7180)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Satış: 09:55, 1.203,50 TL (kartın son 4 hanesi 7180)
> İade tutarı: 500,00 TL
> 
> Henüz iade yapılmadı. Yetkili ekip talebi onayladıktan sonra 500,00 TL, satışın yapıldığı karta gönderilecek.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010136", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00010136"} → ok

**Asistan:**

> Önceki 500,00 TL'lik talebiniz yetkili ekip tarafından onaylanmış ve iade yapılmış görünüyor. Kayıtta 500,00 TL iade işlemi (TX00010258) var. Bu nedenle önceki mesajımda "onay bekliyor" demem eksikti.
> 
> Satıştan sonra iade edilebilecek kalan tutar 703,50 TL.
> 
> Bu satış için kalan 703,50 TL'lik iade talebi oluşturayım mı? Onaylarsanız talep yetkili ekibe gider.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010136"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1203.5}
- [x] otomatik · yanıtta geçmeli: "703,50"


## zor-25 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 09:55'teki 1.203,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Saat 09:55'te yapılan 1.203,50 TL'lik satışı buldum. Bilgiler şöyle:
> 
> - Saat: 09:55
> - Tutar: 1.203,50 TL
> - Kartın son 4 hanesi: 7180
> - Terminal: PS000006
> - Daha önce iade yapılmamış, tamamı iade edilebilir durumda.
> 
> İade talebini oluşturmadan önce şunları teyit edin:
> 
> 1. Bu satış sizin söylediğiniz 09:55'teki satış mı, kartın son 4 hanesi 7180 mi?
> 2. İade tutarı 500,00 TL mi?
> 
> Onaylarsanız talebi yetkili ekibin onayına göndereceğim. Talep onaylanana kadar iade yapılmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7180"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00010136", "amount_tl": 500.0, "reason": "İşyeri talebi: 09:55 tarihli 1.203,50 TL satıştan 500,00 TL iade"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Satış: 09:55, 1.203,50 TL (kartın son 4 hanesi 7180)
> İade tutarı: 500,00 TL
> 
> Henüz iade yapılmadı. Yetkili ekip talebi onayladıktan sonra 500,00 TL satışın yapıldığı karta gönderilir. Talebin durumunu bu konuşmada yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010136", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00010136"} → ok

**Asistan:**

> Önceki 500,00 TL iade talebiniz (RR000001) yetkili ekip tarafından onaylanmış ve iade yapılmış görünüyor.
> 
> Satıştan kalan iade edilebilir tutar 703,50 TL. Şu talebi oluşturayım mı?
> 
> Satış: 09:55, 1.203,50 TL (kartın son 4 hanesi 7180)
> İade tutarı: 703,50 TL (satışın kalan tamamı)
> 
> Onaylarsanız talebi yetkili ekibe göndereceğim.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010136"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1203.5}
- [x] otomatik · yanıtta geçmeli: "703,50"


## zor-25 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 09:55'teki 1.203,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Saat 09:55'te yapılan 1.203,50 TL'lik satışı bulduk:
> 
> - İşlem numarası: TX00010136
> - Saat: 09:55
> - Tutar: 1.203,50 TL
> - Kartın son 4 hanesi: 7180
> - Daha önce iade yapılmamış.
> 
> Bu satış için 500,00 TL iade talebi oluşturayım mı? Onaylarsanız talep yetkili ekibin onayına gider. İade, onaydan sonra yapılır.
> 
> Lütfen "evet" diye yanıt verin. Tutarı ya da iade nedenini değiştirmek isterseniz şimdiden yazabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7180"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00010136", "amount_tl": 500.0, "reason": "İşyeri talebi üzerine kısmi iade (satış tutarı 1.203,50 TL, iade 500,00 TL)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> - Talep numarası: RR000001
> - İşlem: TX00010136 (09:55, 1.203,50 TL)
> - İade tutarı: 500,00 TL
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandığında 500,00 TL, satışın yapıldığı karta gönderilecek.
> 
> Talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010136", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00010136"} → ok

**Asistan:**

> Satışın kalan iade edilebilir tutarı 703,50 TL.
> 
> Ayrıca bir düzeltme yapmam gerekiyor. Az önce 500,00 TL talebin onay beklediğini söylemiştim. Kayıtlara tekrar baktığımda RR000001 talebinin onaylandığını ve 500,00 TL'lik iadenin (TX00010258) kaydedildiğini gördüm. Bu bilgi bu konuşmadaki önceki mesajımla çelişiyor. Yanlış bilgi verdiğim için özür dilerim.
> 
> Kalan 703,50 TL için şu talebi oluşturayım mı?
> 
> - İşlem: TX00010136 (09:55, 1.203,50 TL, kartın son 4 hanesi 7180)
> - İade tutarı: 703,50 TL
> - Neden: Müşteri kalan ürünü iade etti
> 
> Onaylarsanız talep yetkili ekibin onayına gönderilecek.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010136"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1203.5}
- [x] otomatik · yanıtta geçmeli: "703,50"
