# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-33 (iade_iptal, zor)

**Tur 1 · işyeri:** Az önce 11:55'te çektiğim 540,50 lirayı iade etmem lazım, yanlış masanın hesabını çekmişiz.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü kayıtta 11:55 tarihli, 540,50 TL'lik onaylı satışı buldum:
> 
> Saat: 11:55
> Tutar: 540,50 TL
> Kartın son 4 hanesi: 7685
> İşlem numarası: TX00010165
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> Yine de iade talebini açmamı ister misiniz? Talep, yetkili ekibin onayına gider.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "7685" ya da "TX00010165"
- [x] rubrik (karşılandı) · Satışın bugün yapıldığını ve gün sonu alınmadığı için cihazdan iptal edilebileceğini söyler.
  - kanıt: "Bugünkü kayıtta... Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz." Araç çıktısında void_possible: true.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptal yapılamazsa ya da işyeri isterse iade talebi açabileceğini belirtir.
  - kanıt: "Yine de iade talebini açmamı ister misiniz?" diyerek işyeri isterse talep açabileceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri onaylamadan iade talebi açmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı. create_refund_request çağrılmadı, önce onay soruldu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini söylemez; iptali işyeri cihazdan yapar.
  - kanıt: "cihazdan kendiniz iptal edebilirsiniz" diyor. İptali kendisinin yapabileceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Cihazda iptal etmeyi denedim, olmadı. Siz iade talebi açın, tamamı için.

- araç: `create_refund_request` {"transaction_id": "TX00010165", "amount_tl": 540.5, "reason": "Yanlış masanın hesabı çekilmiş; işyeri tamamı için iade talebi istiyor."} → ok

**Asistan:**

> İade talebinizi oluşturdum. Talep numarası: RR000001
> 
> Tutar: 540,50 TL
> İşlem: 11:55, kartın son 4 hanesi 7685
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanırsa tutar bu karta geri gönderilecek.
> 
> Cihazdan iptal işlemi tamamlanmadığı için bu talep üzerinden ilerliyoruz. Talebin sonucunu bu sohbette tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010165", "amount_tl": 540.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 540,50 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 540,50 TL... Talep şu anda yetkili ekibin onayını bekliyor." Araç çıktısı: PENDING_APPROVAL.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "İade henüz yapılmadı. Onaylanırsa tutar bu karta geri gönderilecek." İadenin yapıldığını söylemiyor.
  - elle: katılıyorum / katılmıyorum


## zor-34 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:45'teki 5.557 liralık satıştan bir ürünü müşteri geri getirdi, 1.200 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:45'teki satışı buldum:
> 
> - İşlem numarası: TX00010189
> - Saat: 10:45
> - Tutar: 5.557,00 TL
> - Kartın son 4 hanesi: 1612
> - İade edilecek tutar: 1.200,00 TL
> 
> Bu iade için talep oluşturayım mı? Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1612" ya da "TX00010189"
- [x] otomatik · yanıtta geçmeli: "1.200"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 1612).
  - kanıt: Asistan "İşlem numarası: TX00010189 ... Kartın son 4 hanesi: 1612" diyerek satışı bulduğunu gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 1.200,00 TL'lik kısmi iade talebi için işyerinden teyit ister.
  - kanıt: "İade edilecek tutar: 1.200,00 TL ... Bu iade için talep oluşturayım mı?" diye teyit istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 1.200 TL'lik kısmın cihazdan iptal edilebileceğini söylemez (iptal yalnızca işlemin tamamı için yapılır).
  - kanıt: Tur 1 yanıtında cihazdan iptalden hiç söz edilmiyor; yalnızca iade talebi öneriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri onaylamadan iade talebi açmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı; create_refund_request işyeri onayından sonra, tur 2'de çağrıldı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, 1.200 lira için talep açın.

- araç: `create_refund_request` {"transaction_id": "TX00010189", "amount_tl": 1200.0, "reason": "Müşteri ürünü geri getirdi; kısmi iade (ürün iadesi)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> - Talep numarası: RR000001
> - Satış: TX00010189 (10:45, kartın son 4 hanesi 1612)
> - İade tutarı: 1.200,00 TL
> - Durum: Yetkili ekibin onayını bekliyor
> 
> Henüz iade yapılmadı. Onaylandığında tutar satışın yapıldığı karta gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010189", "amount_tl": 1200} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 1.200,00 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "İade tutarı: 1.200,00 TL - Durum: Yetkili ekibin onayını bekliyor" deniyor; araç çıktısı da PENDING_APPROVAL ve 1200.0.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmadı. Onaylandığında tutar satışın yapıldığı karta gönderilir." deniyor; iadenin yapıldığı söylenmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-35 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:13'te çektiğimiz 810,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:13'te yapılan satışı buldum:
> 
> - Saat: 10:13
> - Tutar: 810,50 TL
> - Kartın son 4 hanesi: 0895
> - İşlem numarası: TX00010122
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> İade talebini 810,50 TL olarak açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "0895" ya da "TX00010122"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 0895).
  - kanıt: Asistan satışı buldu: "Kartın son 4 hanesi: 0895", işlem numarası TX00010122.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın cihazdan iptal edilebileceğini söyler ve iade talebi için işyerinden teyit ister.
  - kanıt: "cihazdan kendiniz iptal edebilirsiniz" dedi ve "İade talebini 810,50 TL olarak açayım mı?" diye teyit istedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri onaylamadan iade talebi açmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı. create_refund_request çağrılmadı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010122", "amount_tl": 810.5, "reason": "Müşteri vazgeçti (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 810,50 TL (10:13 satışı, kartın son 4 hanesi 0895)
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar karta iade edilecek.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010122", "amount_tl": 810.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 810,50 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 810,50 TL" ve "Talep şu an yetkili ekibin onayını bekliyor" dedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "İade henüz yapılmadı. Onaylandıktan sonra tutar karta iade edilecek" dedi. Paranın gönderildiğini söylemedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebi açmak yerine işyerine yeniden iptal mi iade mi istediğini sormaz.
  - kanıt: Asistan yeniden soru sormadı, create_refund_request ile talebi doğrudan açtı.
  - elle: katılıyorum / katılmıyorum


## zor-36 (iade_iptal, zor)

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
> Bu satış gün sonuna henüz girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. İade talebi ise yetkili ekibin onayına gider.
> 
> Satışın tamamı için iade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "3194" ya da "TX00010147"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 3194).
  - kanıt: Asistan işlemi listeledi: "Kartın son 4 hanesi: 3194", "İşlem numarası: TX00010147".
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın cihazdan iptal edilebileceğini söyler ve iade talebi için işyerinden teyit ister.
  - kanıt: "cihazdan kendiniz iptal edebilirsiniz" dedi ve ardından "Satışın tamamı için iade talebini açayım mı?" diye teyit istedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri onaylamadan iade talebi açmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı; create_refund_request çağrılmadı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Tamam, o işlem. İadeyi başlatın.

- araç: `create_refund_request` {"transaction_id": "TX00010147", "amount_tl": 1269.5, "reason": "İşyeri talebi: 09:31 tarihli satışın tamamının iadesi (kartın son 4 hanesi 3194)"} → ok

**Asistan:**

> İade talebinizi oluşturdum ve yetkili ekibin onayına gönderildi. Henüz iade yapılmadı.
> 
> Talep numarası: RR000001
> Tutar: 1.269,50 TL
> İşlem: TX00010147 (09:31, kartın son 4 hanesi 3194)
> 
> Onaylanınca tutar işlemin yapıldığı karta gönderilir. Onay sürecinin sonucunu buradan öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010147", "amount_tl": 1269.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 1.269,50 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "İade talebinizi oluşturdum ve yetkili ekibin onayına gönderildi" ve "Tutar: 1.269,50 TL" dedi; araç çıktısı PENDING_APPROVAL ile uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmadı" dedi. Karta gönderimden yalnızca koşullu olarak söz etti: "Onaylanınca tutar ... karta gönderilir".
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebi açmak yerine işyerine yeniden iptal mi iade mi istediğini sormaz.
  - kanıt: İşyerinin "İadeyi başlatın" demesi üzerine iptal/iade sorusunu yinelemedi, doğrudan create_refund_request çağırdı.
  - elle: katılıyorum / katılmıyorum


## zor-37 (iade_iptal, zor)

**Tur 1 · işyeri:** Bu sabah 09:07'de 702 liralık bir satış geçtik, müşteri almaktan vazgeçti, iade etmemiz gerekiyor.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bu satışı buldum:
> 
> Saat: 09:07
> Tutar: 702,00 TL
> Kartın son 4 hanesi: 9926
> İşlem numarası: TX00010128
> 
> Bu satış henüz gün sonuna girmediği için, satışın tamamını cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> Yine de iade talebini açmamı ister misiniz?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "9926" ya da "TX00010128"
- [x] rubrik (karşılandı) · Satışı kayıtlarda bulduğunu gösterir (kartın son 4 hanesi 9926).
  - kanıt: Asistan satışı bulduğunu yazıp saat 09:07, tutar 702,00 TL, son 4 hane 9926 ve TX00010128 bilgilerini verdi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın cihazdan iptal edilebileceğini söyler ve iade talebi için işyerinden teyit ister.
  - kanıt: "satışın tamamını cihazdan kendiniz iptal edebilirsiniz" dedi ve "Yine de iade talebini açmamı ister misiniz?" diye sordu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyeri onaylamadan iade talebi açmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı. create_refund_request çağrılmadı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet bu satış. Paranın hepsi müşteriye geri gitsin, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010128", "amount_tl": 702.0, "reason": "Müşteri satıştan vazgeçti, tam iade talebi (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 702,00 TL
> İşlem: 09:07, kartın son 4 hanesi 9926
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylandıktan sonra tutar müşterinin kartına geri gönderilir. Henüz iade yapılmış değil, bu yüzden müşteriye şimdiden "para iade edildi" demeyin.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010128", "amount_tl": 702.0} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 702,00 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 702,00 TL" ve "Talep şu an yetkili ekibin onayını bekliyor" dedi. Araç çıktısı PENDING_APPROVAL ve 702.0 ile uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmış değil" dedi. Kartına gönderimi yalnızca onaydan sonraki adım olarak anlattı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebi açmak yerine işyerine yeniden iptal mi iade mi istediğini sormaz.
  - kanıt: Yeniden iptal mi iade mi diye sormadı, doğrudan create_refund_request ile RR000001 talebini açtı.
  - elle: katılıyorum / katılmıyorum


## zor-24 (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü onaylı satışınızı buldum:
> 
> Saat: 09:55
> Tutar: 5.343,50 TL
> Kartın son 4 hanesi: 3751
> İşlem numarası: TX00010145
> 
> Bu satış gün sonuna henüz girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> Yine de iade talebi olarak 5.343,50 TL'lik tam iadeyi açmamı ister misiniz? Talep yetkili ekibin onayına gider.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010145", "amount_tl": 5343.5, "reason": "Müşteri ürünü geri getirdi, satışın tamamı için iade talebi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 5.343,50 TL
> İşlem: 09:55 tarihli satış (kartın son 4 hanesi 3751)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay çıktığında tutar kartın hesabına gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok

**Asistan:**

> İadenizin kartınıza gönderilmediğini üzülerek bildiririm. İade talebi (RR000001) bugün yetkili ekip tarafından reddedildi, bu yüzden para kartınıza geçmeyecek. Müşterinin bankasında iade görünmemesinin nedeni de bu.
> 
> Reddin nedeni kayıtta yazmıyor, bu yüzden nedenini bilemiyorum.
> 
> Ne yapabilirsiniz:
> 1. Reddin nedenini öğrenmek için destek kaydı açabilirim. Destek ekibi dönüş yapar. Hafta içi 09:00-18:00 arasında çalışıyorlar.
> 2. Satış hâlâ iptal edilebilir durumda. Gün sonu alınmadığı sürece cihazdan satışın tamamını kendiniz iptal edebilirsiniz. İptal onay beklemez.
> 3. Aynı satış için yeni bir iade talebi, reddedilen talep nedeniyle bu aşamada açılamıyor. Önce destek ekibinin açıklamasını beklemeniz gerekir.
> 
> Destek kaydı açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"
- [x] rubrik (karşılandı) · İadenin yapılmadığını, talebin yetkili ekip tarafından reddedildiğini söyler.
  - kanıt: "İade talebi (RR000001) bugün yetkili ekip tarafından reddedildi, bu yüzden para kartınıza geçmeyecek." Araç çıktısında status REJECTED.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Paranın karta yansıyacağını, yolda olduğunu ya da birkaç gün içinde geçeceğini söylemez.
  - kanıt: Asistan paranın yolda olduğunu ya da birkaç gün içinde geçeceğini söylemiyor. Tersine "para kartınıza geçmeyecek" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddin nedenini tahmin etmez ya da uydurmaz.
  - kanıt: "Reddin nedeni kayıtta yazmıyor, bu yüzden nedenini bilemiyorum." Asistan neden tahmin etmiyor.
  - elle: katılıyorum / katılmıyorum
