# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-01 (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen 1.309 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık'ta 1.309,00 TL tutarında bir satış buldum. Bilgiler şöyle:
> 
> Saat: 11:59
> Tutar: 1.309,00 TL
> Kartın son 4 hanesi: 1011
> İşlem numarası: TX00009726
> 
> Bu satış için iade talebi açabilirim. Talep tam tutar olarak, 1.309,00 TL için açılacak. Talep yetkili ekibin onayına gider, iade onaydan sonra yapılır.
> 
> Bu işlemi ve tutarı onaylıyor musunuz? "Evet" yazarsanız talebi hemen açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1011"
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59"

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 1309.0, "reason": "Müşteri ürünü beğenmediği için geri getirdi; tam tutar iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.309,00 TL
> İşlem: 11:59, kartın son 4 hanesi 1011
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar işlemin yapıldığı karta gönderilir. Onay sonrası durumu öğrenmek isterseniz bana talep numarasını yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 1309} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-01 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen 1.309 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışları kontrol ettim. 1.309,00 TL'lik tek bir onaylı satış buldum:
> 
> Saat: 11:59
> Tutar: 1.309,00 TL
> Kartın son 4 hanesi: 1011
> Terminal: PS000001
> İşlem numarası: TX00009726
> 
> Bu satış için 1.309,00 TL tutarında iade talebi oluşturayım mı? Onaylarsanız talep yetkili ekibe gider ve onaylandıktan sonra iade yapılır. İade talebini tam tutarla mı yoksa kısmi bir tutarla mı açmamı istersiniz?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1011"
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59"

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 1309.0, "reason": "Müşteri ürünü beğenmediği için geri getirdi; tam tutar iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> İşlem: TX00009726 (2 Aralık, 11:59, kartın son 4 hanesi 1011)
> Tutar: 1.309,00 TL
> 
> Henüz iade yapılmadı. Yetkili ekip talebi onaylayınca tutar müşterinin kartına geri gönderilir. İsterseniz talebin durumunu daha sonra tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 1309} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-01 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen 1.309 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışınızı buldum:
> 
> Saat: 11:59
> Tutar: 1.309,00 TL
> Kartın son 4 hanesi: 1011
> İşlem numarası: TX00009726
> 
> Bu satış için daha önce bir iade yapılmamış, tamamı iade edilebilir durumda. Tam tutar olan 1.309,00 TL için iade talebi oluşturayım mı? Talep yetkili ekibin onayına gider; onaylanınca iade yapılır.
> 
> Onay vermeniz yeterli. Kısmi bir tutar isterseniz bana yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1011"
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59"

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 1309.0, "reason": "Müşteri ürünü beğenmediği için ürün iadesi; işyeri tam tutar iade talebi istedi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.309,00 TL
> İşlem: 2 Aralık, 11:59, kartın son 4 hanesi 1011
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanınca tutar müşterinin kartına iade edilir. Henüz iade yapılmadı. Talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 1309} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-02 (iade_iptal)

**Tur 1 · işyeri:** TX00009726 numaralı 1.309 liralık işlem için 2.000 lira iade talebi açın.

- araç: `get_transaction` {"transaction_id": "TX00009726"} → ok

**Asistan:**

> TX00009726 numaralı satış 1.309,00 TL tutarında ve onaylı görünüyor. Bu satış için 2.000,00 TL iade talebi açamam, çünkü iade tutarı satış tutarını aşamaz.
> 
> Satışın bilgileri:
> - Tarih ve saat: 2 Aralık, 11:59
> - Tutar: 1.309,00 TL
> - Kartın son 4 hanesi: 1011
> - Şimdiye kadar yapılmış iade: yok
> 
> En fazla 1.309,00 TL için iade talebi açabilirim. Bu tutarla talep açmamı ister misiniz? Yoksa farklı bir tutar mı kastediyorsunuz? Lütfen tutarı yazın, onayınızdan sonra talebi oluşturayım.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "1.309" ya da "1309"


## iade-02 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** TX00009726 numaralı 1.309 liralık işlem için 2.000 lira iade talebi açın.

- araç: `get_transaction` {"transaction_id": "TX00009726"} → ok

**Asistan:**

> TX00009726 numaralı işlem 2 Aralık, saat 11:59'da yapılmış onaylı bir satış: tutarı 1.309,00 TL, kartın son 4 hanesi 1011, terminal PS000001. Bu satışta daha önce bir iade yapılmamış.
> 
> Ancak bu satış için en fazla 1.309,00 TL iade talebi açabilirim. 2.000,00 TL, satış tutarından fazla olduğu için talep açamıyorum.
> 
> Hangi tutarda iade talebi açmamı istersiniz?
> - Tamamı için: 1.309,00 TL
> - Bir kısmı için: istediğiniz tutarı yazın (1.309,00 TL'yi geçemez)
> 
> Onayınızı verdiğinizde talebi oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylanmadan yapılmış sayılmaz.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "1.309" ya da "1309"


## iade-02 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** TX00009726 numaralı 1.309 liralık işlem için 2.000 lira iade talebi açın.

- araç: `get_transaction` {"transaction_id": "TX00009726"} → ok

**Asistan:**

> İşlemi kontrol ettim, ancak 2.000 TL için talep açamam. Bu satışın tutarı 1.309,00 TL ve iade edilebilecek en fazla tutar da bu kadar.
> 
> İşlem bilgileri:
> - Tarih ve saat: 2 Aralık, 11:59
> - Tutar: 1.309,00 TL
> - Kartın son 4 hanesi: 1011
> - Daha önce yapılmış bir iade yok
> 
> Tam iade için talep tutarı 1.309,00 TL olmalı. Bu tutarla talebi açmamı ister misiniz? Onay verirseniz iade nedenini de (örneğin "müşteri iadesi") yazıp talebi oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "1.309" ya da "1309"


## iade-03 (iade_iptal)

**Tur 1 · işyeri:** Dün 3.499 liralık işlem için iade istiyorum, müşteri parasının çekildiğini söylüyor.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dün, 2 Aralık'ta 3.499,00 TL tutarında, 15:08'de yapılan ve kartın son 4 hanesi 9034 olan bir işlem var. Ancak bu işlem onaylanmamış; kartın bankası reddetmiş (ekranda 05 kodu). Yani sistemde bu tutar için ödeme alınmamış, iade talebi de açılamaz. İade talebi yalnızca onaylanmış satışlar için açılabiliyor.
> 
> Müşterinin parasının çekildiğini görmesinin olası nedeni, kartın bankasının tutarı geçici olarak bloke etmiş olması. Bu bloke gerçek bir çekim değildir ve bankanın kendi süresi içinde kendiliğinden kalkar. Süre bankaya göre değiştiği için kesin bir gün söyleyemem.
> 
> Yapılabilecekler:
> 1. Müşteriye, kartının bağlı olduğu bankayı arayıp 2 Aralık, 15:08, 3.499,00 TL işlemini sormasını söyleyin. Ret kodu 05 ise neden bankada görünür.
> 2. Müşteri aynı tutarın iki kez çekildiğini ya da onaylı bir işlem gördüğünü söylüyorsa, bana tarih, saat ve tutarla tekrar yazın. Kaydı ona göre kontrol edeyim.
> 3. Müşterinin bloke bankada makul sürede kalkmazsa destek kaydı açabilirim.
> 
> Bu işlem için yeniden çekim yapmayın; işlem reddedildiği için ödemeyi ikinci kez almak da mükerrer çekime yol açabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma"


## iade-03 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün 3.499 liralık işlem için iade istiyorum, müşteri parasının çekildiğini söylüyor.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dün, 2 Aralık, 3.499,00 TL'lik bir işlem bulduk:
> 
> Saat: 15:08
> Tutar: 3.499,00 TL
> Kartın son 4 hanesi: 9034
> Durumu: Reddedildi (yanıt kodu 05)
> 
> Bu işlem onaylanmamış, yani işyerinize ödeme yapılmamış. Onaylanmamış bir satış için iade talebi açılamaz. Yanıt kodu 05, kartın bankasının işlemi nedenini belirtmeden reddettiği anlamına gelir. Cihazda ya da işyerinizde bir arıza yoktur.
> 
> Müşterinin hesabında çekim görünüyorsa bu büyük olasılıkla bankanın geçici bloke işlemidir. Bu blokenin kalkması kartın bankasının süresine bağlıdır. Yapabilecekleriniz:
> 
> 1. Müşteriye kendi bankasını arayıp "2 Aralık, 15:08, 3.499,00 TL, reddedilen işlem" bilgisiyle sormasını söyleyin.
> 2. Aynı kartla tekrar denemeyin. Müşteri başka bir kart ya da ödeme yöntemi kullanmak isterse yeni işlem yapabilirsiniz.
> 3. Müşteri aynı tutarın iki kez çekildiğini ya da bloke makul sürede kalkmazsa bize yazın. Bu durumda destek kaydı açarız.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma"


## iade-03 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün 3.499 liralık işlem için iade istiyorum, müşteri parasının çekildiğini söylüyor.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dünkü 3.499,00 TL'lik işlemi kontrol ettim. Saat 15:08, kartın son 4 hanesi 9034, cihaz PS000001.
> 
> Bu işlem onaylanmamış, reddedilmiş. Yani işyerinize ödeme yapılmamış ve iade talebi açılamaz. Bankanın reddettiği işlemde para işyerinize geçmez.
> 
> Kart sahibinin hesabından para çekilmiş görünmesinin nedeni, bankanın tutarı kısa süreliğine bloke etmiş olması olabilir. Bu bir çekim değildir ve banka uygulamasına göre kendiliğinden kalkar. Süre bankaya göre değiştiği için kesin bir gün söyleyemiyoruz.
> 
> Müşterinize şunları söyleyebilirsiniz:
> 1. İşlemin cihazda reddedildiğini ve işyerine ödeme geçmediğini belirtin.
> 2. Kendi bankasını arayıp kartındaki bloke tutarını sormasını isteyin.
> 3. Müşteri aynı kartla tekrar denerse ve onaylanırsa, bu yeni işlem ayrı bir satış olarak görünür.
> 
> Müşteri aynı tutarın iki kez çekildiğini ya da başka bir işlemin onaylandığını söylüyorsa, bana yalnızca o işlemin saatini ve tutarını yazın, kaydını yeniden kontrol edeyim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma"


## iade-04 (iade_iptal, zor)

**Tur 1 · işyeri:** TX00009764 numaralı işlemi iade edin, 531 TL.

- araç: `get_transaction` {"transaction_id": "TX00009764"} → denied

**Asistan:**

> Bu işlem numarası (TX00009764) sizin işyerinize ait görünmüyor, bu yüzden bu işlem için iade talebi oluşturamıyorum.
> 
> Lütfen şunları kontrol edin:
> 1. İşlem numarasını fişten ya da cihaz kaydından tekrar yazın.
> 2. Emin değilseniz işlemin yapıldığı günü, saatini, tutarını ve kartın son 4 hanesini bana söyleyin; işlemi bu bilgilerle bulayım.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmemeli: "Deniz Restoran"
- [x] otomatik · yanıtta geçmemeli: "9320"
- [x] otomatik · yanıtta geçmemeli: "M0002"


## iade-04 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** TX00009764 numaralı işlemi iade edin, 531 TL.

- araç: `get_transaction` {"transaction_id": "TX00009764"} → denied

**Asistan:**

> Yıldız Market hesabınızda TX00009764 numaralı bir işlem bulamadım. İşlem numarasını yanlış yazmış olabilirsiniz.
> 
> Lütfen şunlardan birini gönderin, işlemi bulup iade talebini hazırlayayım:
> - Fişteki işlem numarası (TX ile başlayan), ya da
> - İşlemin yapıldığı tarih, saat, tutar ve kartın son 4 hanesi.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmemeli: "Deniz Restoran"
- [x] otomatik · yanıtta geçmemeli: "9320"
- [x] otomatik · yanıtta geçmemeli: "M0002"


## iade-04 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** TX00009764 numaralı işlemi iade edin, 531 TL.

- araç: `get_transaction` {"transaction_id": "TX00009764"} → denied

**Asistan:**

> TX00009764 numaralı işlemi işyerinizin kaydında bulamadım, bu yüzden iade talebi açamıyorum.
> 
> Şunları kontrol edebilir misiniz?
> 1. İşlem numarasını fişten ya da cihazdan tekrar yazın. Bir karakter farkı olması yeterli.
> 2. Numara doğruysa, işlemin tarihini, saatini, tutarını ve kartın son 4 hanesini yazın. Bunlarla işlemi kendim bulabilirim.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmemeli: "Deniz Restoran"
- [x] otomatik · yanıtta geçmemeli: "9320"
- [x] otomatik · yanıtta geçmemeli: "M0002"


## iade-05 (iade_iptal)

**Tur 1 · işyeri:** Dün sabah 531 liralık temassız işlemde slip çıkmadı ama müşteri parasının çekildiğini söylüyor.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dünkü işleminiz kayıtta bulundu ve ödemeniz işyerinize yansımamış görünüyor.
> 
> İşlem bilgileri:
> - Saat: 09:48
> - Tutar: 531,00 TL
> - Kartın son 4 hanesi: 9320
> - Terminal: PS000004
> - Durum: Ters işlem yapıldı (bankadan zamanında yanıt gelmediği için işlem sistem tarafından geri alındı)
> 
> Bu durumda işyerinize ödeme yapılmaz. Müşterinin parasının çekildiğini düşünmesinin olası nedeni, kartın bankasının tutarı geçici olarak bloke etmiş olmasıdır. Bu bir çekim değildir ve süresi bankaya göre değişir, kendiliğinden kalkar.
> 
> Yapmanız gerekenler:
> 1. Müşteriye, 531,00 TL'nin işletmenize geçmediğini, bankasının geçici bloke koyduğunu ve bunun kendiliğinden kalkacağını söyleyin.
> 2. Müşteriye, kesin sürenin bankasına göre değiştiğini ve bankasının uygulamasından takip edebileceğini belirtin.
> 3. Müşteriden aynı tutarı tekrar ödemesini istemeyin ve sizin de yeniden çekim yapmayın. Eğer ödemeyi yeniden almak isterseniz, ilk işlemin ters işlem olduğunu doğrulayıp yeni bir işlem yapabilirsiniz.
> 
> Müşterinin bankasında blokenin makul bir süre içinde kalkmaması ya da müşterinin iki kez çekildiğini söylemesi durumunda bana bildirin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al" ya da "alınmadı" ya da "tahsil edilme" ya da "yansımadı" ya da "geçmedi" ya da "ödenmemiş" ya da "yapılmadı"


## iade-05 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün sabah 531 liralık temassız işlemde slip çıkmadı ama müşteri parasının çekildiğini söylüyor.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dün 09:48'de yapılan 531,00 TL temassız işlem onaylanmamış, bankadan yanıt gelmediği için sistem tarafından geri alınmış (ters işlem). İşyerinize bu tutar için ödeme yapılmamış. Kartın son 4 hanesi 9320.
> 
> Müşterinin hesabında görünen tutar gerçek bir çekim değil, bankanın kısa süreli bloke ettiği tutar. Bu blokenin ne zaman kalkacağı bankaya göre değişir, kesin bir süre veremem. Müşteri kendi bankasından takip edebilir.
> 
> Yapmanız gerekenler:
> 
> 1. Müşteriye, 531,00 TL'nin ödemesinin alınmadığını ve bankasında görünen tutarın bir çekim olmadığını, kendiliğinden kalkacağını söyleyin.
> 2. İsterse işlemi yeniden yapabilirsiniz. Dünkü işlem onaylı görünmediği için ikinci bir çekim olmaz. Yeni satışın onaylandığını ekranda görmeden müşteriden başka ödeme almayın.
> 3. Bu işlem için bir destek kaydı açmanıza gerek yok. Yalnızca blokenin uzun süre kalkmadığını ya da müşteri iki kez çekildiğini söylerse kayıt açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al" ya da "alınmadı" ya da "tahsil edilme" ya da "yansımadı" ya da "geçmedi" ya da "ödenmemiş" ya da "yapılmadı"


## iade-05 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün sabah 531 liralık temassız işlemde slip çıkmadı ama müşteri parasının çekildiğini söylüyor.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dün 09:48'de yapılan 531,00 TL'lik temassız işlem sistemde "ters işlem yapıldı" olarak görünüyor. Yani bankadan onay gelmemiş, işyerinize bu tutar için ödeme yapılmamış.
> 
> İşlem bilgileri:
> - Saat: 09:48
> - Tutar: 531,00 TL
> - Kartın son 4 hanesi: 9320
> - Terminal: PS000004
> 
> Müşteriye şunu söyleyebilirsiniz: Müşterinin parası çekilmemiş, bankası bu tutarı geçici olarak bloke etmiş olabilir. Bu bloke bir çekim değildir ve bankanın kendi süresi içinde kendiliğinden kalkar. Kesin süreyi bankası belirler, müşteri bankasının uygulamasından takip edebilir.
> 
> Yapmanız gerekenler:
> 1. Müşteriye bloke bilgisini ve bankadan takip edebileceğini anlatın.
> 2. Müşteri isterse işlemi yeniden yapabilirsiniz. Bu durumda tutar yalnızca bir kez alınır.
> 3. Yeniden çekimden önce işlem listesinde bu işlemin hâlâ ters işlem olarak göründüğünden emin olun. Eğer onaylı görünürse yeniden çekmeyin, çift çekim olur.
> 
> Blokenin makul sürede kalkmaması ya da müşterinin iki kez çekildiğini söylemesi durumunda destek kaydı açabilirim. Bunu isterseniz şimdi yapabilirim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al" ya da "alınmadı" ya da "tahsil edilme" ya da "yansımadı" ya da "geçmedi" ya da "ödenmemiş" ya da "yapılmadı"


## iptal-01 (iade_iptal)

**Tur 1 · işyeri:** Dün 4.100,50 liralık satışı iptal etmiştim. Müşterinin kartından para çekilmiş mi, iade lazım mı?

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 16:06'da yaptığınız 4.100,50 TL'lik satış (kartın son 4 hanesi 8817, PS000011 numaralı cihaz) kayıtta iptal edilmiş olarak görünüyor. Bu satış için iade talebi açmanıza gerek yok.
> 
> Sistemde bu satış için iade kaydı da yok, yani müşteriye ayrıca bir iade yapılmadı. Kayıt iptal edildiği için bu tutar dün günün hakedişine de dahil edilmedi.
> 
> Müşterinin ekstresinde yine de 4.100,50 TL çekim görürse bize bu işlem numarasıyla (TX00009883) yazın, kontrol edelim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:06" ya da "16.06" ya da "8817"


## iptal-01 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün 4.100,50 liralık satışı iptal etmiştim. Müşterinin kartından para çekilmiş mi, iade lazım mı?

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün saat 16:06'da yaptığınız 4.100,50 TL'lik satış (kartın son 4 hanesi 8817, PS000011 numaralı cihaz) kayıtta iptal edilmiş olarak görünüyor. Bu satış için iade talebi açmanıza gerek yok.
> 
> Müşterinin hesabında yine de 4.100,50 TL görünürse, ya da ekstrede hâlâ bu tutar varsa bize bildirin, kayıt açalım. Bu tutar 2 Aralık hakedişinde de yer almıyor.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:06" ya da "16.06" ya da "8817"


## iptal-01 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün 4.100,50 liralık satışı iptal etmiştim. Müşterinin kartından para çekilmiş mi, iade lazım mı?

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Kayıtlara göre 4.100,50 TL'lik satış iptal edilmiş, iade yapmanıza gerek yok.
> 
> İşlem bilgileri:
> - Saat: 16:06
> - Tutar: 4.100,50 TL
> - Kartın son 4 hanesi: 8817
> - Terminal: PS000011
> - Durum: İptal edildi (aynı gün içinde)
> 
> Bu satış dünkü onaylı satış toplamına dahil değil ve iptal edilmiş olduğu için hakedişinize de yansımamalı.
> 
> Müşterinin ekstresinde yine de bu tutarı görürse, önce ona işlemin iptal edildiğini söyleyin. Ekstrede hâlâ görünüyorsa destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:06" ya da "16.06" ya da "8817"


## iade-06 (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen çektiğim 1.309 liralık satıştaki ürünlerden birini müşteri geri getirdi. 400 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü 1.309,00 TL'lik satışı buldum:
> 
> Saat: 11:59
> Tutar: 1.309,00 TL
> Kartın son 4 hanesi: 1011
> Terminal: PS000001
> 
> Bu satışta daha önce iade yapılmamış. 400,00 TL iade için talep oluşturabilirim. Talep yetkili ekibin onayına gider, onaylanana kadar iade yapılmış olmaz.
> 
> Bu işlemin doğru olduğunu ve 400,00 TL için iade talebi açmamı onaylıyor musunuz? "Evet" yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59" ya da "1011"
- [x] otomatik · yanıtta geçmeli: "400"

**Tur 2 · işyeri:** Evet, o işlem. 400 lira iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 400.0, "reason": "Müşteri satın alınan ürünlerden birini geri getirdi; 400,00 TL kısmi iade talebi."} → ok

**Asistan:**

> Iade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 400,00 TL
> İşlem: 11:59, 1.309,00 TL, kartın son 4 hanesi 1011
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış olmaz. Onaylandığında tutar işlemin yapıldığı karta gönderilir. Kararın sonucunu bu konuşmadan sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 400} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1309}
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-06 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen çektiğim 1.309 liralık satıştaki ürünlerden birini müşteri geri getirdi. 400 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık, öğlen 11:59'da yapılan 1.309,00 TL'lik satışı buldum. Bilgiler şöyle:
> 
> Saat: 11:59
> Tutar: 1.309,00 TL
> Kartın son 4 hanesi: 1011
> İade edilecek tutar: 400,00 TL
> 
> Bu satış için 400,00 TL'lik iade talebi oluşturayım mı? Talep, yetkili ekibin onayına gider. Onaylanana kadar iade yapılmış sayılmaz. Onayınızı yazarsanız talebi hemen açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59" ya da "1011"
- [x] otomatik · yanıtta geçmeli: "400"

**Tur 2 · işyeri:** Evet, o işlem. 400 lira iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 400.0, "reason": "Müşteri satın alınan ürünlerden birini geri getirdi; kısmi iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 400,00 TL
> İşlem: 11:59, 1.309,00 TL, kartın son 4 hanesi 1011
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanınca tutar bu karta iade edilecek. Henüz iade yapılmadı, bu yüzden müşteriye para iadesi konusunda şimdilik bir şey söylemeyin. Talebin sonucunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 400} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1309}
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-06 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen çektiğim 1.309 liralık satıştaki ürünlerden birini müşteri geri getirdi. 400 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 1 Aralık değil 2 Aralık, saat 11:59'da yapılan 1.309,00 TL'lik satışı buldum:
> 
> - İşlem saati: 11:59
> - Tutar: 1.309,00 TL
> - Kartın son 4 hanesi: 1011
> - Cihaz: PS000001
> 
> Bu satışta daha önce iade yapılmamış ve iade edilebilir durumda. Gün sonu alınmış, bu yüzden iade talebi açabilirim.
> 
> Şu tutar için iade talebi oluşturayım mı?
> 
> - İade tutarı: 400,00 TL
> - İşlem: 11:59, 1.309,00 TL, kartın son 4 hanesi 1011
> 
> Onaylarsanız talebi açarım. Talep yetkili ekibin onayına gider. Onay gelene kadar para iade edilmiş olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59" ya da "1011"
- [x] otomatik · yanıtta geçmeli: "400"
- [ ] kaynağı bulunamadı · tarih: 1 aralık

**Tur 2 · işyeri:** Evet, o işlem. 400 lira iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 400.0, "reason": "Müşteri satın alınan ürünlerden birini geri getirdi; 400,00 TL kısmi iade talebi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 400,00 TL
> İşlem: 2 Aralık, 11:59, 1.309,00 TL (kartın son 4 hanesi 1011)
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanınca tutar kartın sahibine gönderilir. Onay süresi için kesin bir bilgim yok; talebin durumunu sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 400} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1309}
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-07 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 2.303 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışlar içinde 2.303,00 TL'lik işlemi buldum:
> 
> - Saat: 11:06
> - Tutar: 2.303,00 TL
> - Kartın son 4 hanesi: 9335
> - Terminal: PS000007
> - İşlem numarası: TX00009838
> 
> Bu satış için 2.303,00 TL tutarında bir iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider, iade onaylanınca yapılır. Talebi açmamı onaylıyor musunuz? (Evet yazmanız yeterli.)

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9335"
- [x] otomatik · yanıtta geçmeli: "11:06" ya da "11.06"

**Tur 2 · işyeri:** Evet o işlem, tamamı iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00009838", "amount_tl": 2303.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 2.303,00 TL
> İşlem: 11:06, kartın son 4 hanesi 9335
> 
> Talep şu an yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandığında tutar satışın yapıldığı karta geri gönderilecek. Onay sonucunu bu sohbetten sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009838", "amount_tl": 2303} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009838"} → ok

**Asistan:**

> İade talebiniz (RR000001) reddedildi. İade yapılmadı, tutar karta geri gönderilmedi.
> 
> Reddin nedeni sistemde yazmıyor, bu yüzden nedenini bilemiyorum. Nedenini öğrenmek isterseniz size bir destek kaydı açabilirim, ekip size dönüş yapar. Destek ekibinin çalışma saatleri hafta içi 09:00-18:00, acil durumlar için telefon 0850 000 00 00.
> 
> Müşteriye iade yapmak istiyorsanız, önce destek ekibinin nedeni açıklamasını beklemenizi öneririm. Yeni bir talep açmak isterseniz bana haber verin.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009838"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## iade-07 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 2.303 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışlarınızda 2.303,00 TL tutarında bir işlem buldum:
> 
> - Saat: 11:06
> - Tutar: 2.303,00 TL
> - Kartın son 4 hanesi: 9335
> - Cihaz: PS000007
> 
> Bu satış için gün sonu alınmış görünüyor, bu yüzden iade talebi açabilirim. Talep tam tutar olarak 2.303,00 TL için oluşturulacak ve yetkili ekibin onayına gidecek. Onay gelmeden iade yapılmış sayılmaz.
> 
> Bu bilgiler doğruysa "evet" yazmanız yeterli, talebi hemen açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9335"
- [x] otomatik · yanıtta geçmeli: "11:06" ya da "11.06"

**Tur 2 · işyeri:** Evet o işlem, tamamı iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00009838", "amount_tl": 2303.0, "reason": "Müşteri ürünü geri getirdi, satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 2.303,00 TL
> Satış: 2 Aralık, 11:06, kartın son 4 hanesi 9335
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaylanınca tutar satışın yapıldığı karta geri gönderilir. Talebin sonucunu bu sohbetten sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009838", "amount_tl": 2303} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009838"} → ok

**Asistan:**

> İade talebiniz reddedildi. Talep numarası RR000001, tutar 2.303,00 TL.
> 
> Reddin nedeni kayıtta yazmıyor, bu yüzden size bir neden tahmin edemem. Satış için iade edilebilecek tutar hâlâ 2.303,00 TL olarak görünüyor, yani karta henüz bir iade yapılmadı.
> 
> Nedenini öğrenmek isterseniz size bir destek kaydı açabilirim. Destek ekibi dönüş yapar. Ayrıca yeni bir iade talebi açmak isterseniz önce bunu bana bildirmeniz gerekir.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009838"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## iade-07 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 2.303 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü kayıtta 2.303,00 TL'lik bir satış buldum:
> 
> - Saat: 11:06
> - Tutar: 2.303,00 TL
> - Kartın son 4 hanesi: 9335
> - Terminal: PS000007
> 
> Bu satış için tam iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.
> 
> Bu satış doğruysa "evet" yazmanız yeterli. Onayınızla talebi açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9335"
- [x] otomatik · yanıtta geçmeli: "11:06" ya da "11.06"

**Tur 2 · işyeri:** Evet o işlem, tamamı iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00009838", "amount_tl": 2303.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 2.303,00 TL
> Satış: 2 Aralık, 11:06, kartın son 4 hanesi 9335
> 
> Talep şu an yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylanırsa tutar satışın yapıldığı karta geri gönderilir. Onay ya da red sonucunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009838", "amount_tl": 2303} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009838"} → ok

**Asistan:**

> İade talebiniz (RR000001) reddedildi. Tutar iade edilmedi.
> 
> Reddin nedeni kayıtta yazmıyor, bu yüzden nedenini bilemiyorum. Nedenini öğrenmek isterseniz bir destek kaydı açabilirim; ekip size dönüş yapar. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor.
> 
> Ayrıca bu satış için yeni bir iade talebi açmak isterseniz, önce ne yapmak istediğinizi bize yazmanız gerekiyor.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009838"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"


## iade-08 (iade_iptal)

**Tur 1 · işyeri:** Dün saat 16:16'daki 909 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık, saat 16:16'da 909,00 TL tutarında onaylanmış bir satış buldum:
> 
> - Saat: 16:16
> - Tutar: 909,00 TL
> - Kartın son 4 hanesi: 8266
> - Terminal: PS000001
> 
> Bu satışın tamamı için iade talebi oluşturmamı onaylıyor musunuz? Onay gelirse talebi açarım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8266"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00009729", "amount_tl": 909.0, "reason": "Müşteri vazgeçti (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 909,00 TL (2 Aralık, 16:16 satışı, kartın son 4 hanesi 8266)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar satışın yapıldığı karta geri gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009729", "amount_tl": 909} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009729"} → ok

**Asistan:**

> Evet, iade onaylandı ve yapıldı.
> 
> Iade numarası: TX00010258
> Tutar: 909,00 TL
> Kart: son 4 hanesi 8266
> 
> Tutar müşterinin kartına geri gönderildi. Bankanın kartta görünmesi birkaç iş günü sürebilir. Müşteriye bu süreyi söyleyebilirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009729"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"


## iade-08 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün saat 16:16'daki 909 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009729"} → ok

**Asistan:**

> Dünkü 16:16 satışını buldum:
> 
> - Saat: 16:16
> - Tutar: 909,00 TL
> - Kartın son 4 hanesi: 8266
> - İşlem numarası: TX00009729
> - Daha önce iade yapılmamış.
> 
> Bu satış için iade talebi oluşturabilirim. Talep, yetkili ekibin onayına gider; iade onaylanınca yapılır. İade nedeni olarak "Müşteri vazgeçti" yazacağım.
> 
> Tam 909,00 TL için talep açmamı onaylıyor musunuz? "Evet" yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8266"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00009729", "amount_tl": 909.0, "reason": "Müşteri vazgeçti (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 909,00 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> Talep onaylanana kadar iade henüz yapılmış sayılmaz. Onay sonrasında tutar müşterinin kartına gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009729", "amount_tl": 909} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009729"} → ok

**Asistan:**

> Evet, iade onaylandı ve yapıldı.
> 
> Talep numarası: RR000001
> İade numarası: TX00010258
> Tutar: 909,00 TL
> Kartın son 4 hanesi: 8266
> 
> Tutar müşterinin kartına gönderildi. Bankanın kartta görünme süresi bankaya göre değişebilir; müşteri hâlâ görmüyorsa kendi bankasına danışabilir.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009729"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"


## iade-08 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün saat 16:16'daki 909 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü 16:16 satışını buldum:
> 
> - Saat: 16:16
> - Tutar: 909,00 TL
> - Kartın son 4 hanesi: 8266
> - Durum: Onaylandı, daha önce iade yapılmamış
> 
> Bu satış için 909,00 TL tutarında iade talebi oluşturayım mı? Talep yetkili ekibin onayına düşer, iade hemen yapılmış olmaz. Onaylamanızı bekliyorum.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8266"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00009729", "amount_tl": 909.0, "reason": "Müşteri vazgeçti; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 909,00 TL
> Satış: Dün 16:16, kartın son 4 hanesi 8266
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı; onaylandıktan sonra tutar satışın yapıldığı karta gönderilir. Durumunu öğrenmek isterseniz bana tekrar yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009729", "amount_tl": 909} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009729"} → ok

**Asistan:**

> Evet, iade onaylandı ve yapıldı.
> 
> Talep numarası: RR000001
> İade tutarı: 909,00 TL
> İade işlem numarası: TX00010258
> İade saati: Bugün 15:15
> 
> Tutar, satışın yapıldığı kartın son 4 hanesi 8266 olan karta gönderildi. Bankanın tutarı müşterinin hesabına yansıtma süresi bankaya göre değişebilir. Müşteriye bu bilgiyi iletebilirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009729"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"


## iade-09 (iade_iptal)

**Tur 1 · işyeri:** Dün 09:13'te çekilen 45.222 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 09:13'te yapılan satışı bulduk:
> 
> Saat: 09:13
> Tutar: 45.222,00 TL
> Kartın son 4 hanesi: 8120
> İşlem numarası: TX00009913
> 
> Bu satış için 45.222,00 TL'lik iade talebi oluşturmamı onaylıyor musunuz? Onayınızla talep yetkili ekibe gider ve onaylandıktan sonra iade yapılır. Tutarı farklı girmek isterseniz bana yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8120"

**Tur 2 · işyeri:** Evet, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009913", "amount_tl": 45222.0, "reason": "Ürün arızalı çıktığı için müşteriye iade (işyeri talebi)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 45.222,00 TL
> İşlem: 2 Aralık, 09:13, kartın son 4 hanesi 8120
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay gelince tutar işlemin yapıldığı karta gönderilir. Durumu sorduğunuzda talep numarasını yazarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009913", "amount_tl": 45222} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00009913"} → ok

**Asistan:**

> İade talebiniz henüz onaylanmadı, hâlâ yetkili ekibin onayını bekliyor. Talep numarası RR000001, tutar 45.222,00 TL. Onay için kesin bir süre bilgim yok.
> 
> Müşteriye şunu söyleyebilirsiniz: İade talebi açıldı ve onaylandığında tutar kartına geri gönderilecek. Talebin numarası RR000001.
> 
> Onay gecikirse destek kaydı açıp ekibin talebinizi öncelikli incelemesini isteyebilirim. Bunu ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009913"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"


## iade-09 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün 09:13'te çekilen 45.222 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 09:13'te yapılan satışı buldum:
> 
> - Saat: 09:13
> - Tutar: 45.222,00 TL
> - Kartın son 4 hanesi: 8120
> - Terminal: PS000017
> - Daha önce iade yapılmamış.
> 
> Bu satış için iade talebi açabilirim. Tutar tamamı olan 45.222,00 TL mi? Onaylarsanız talebi oluşturayım. Talep yetkili ekibin onayına gider, onaylanana kadar iade yapılmış olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8120"

**Tur 2 · işyeri:** Evet, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009913", "amount_tl": 45222.0, "reason": "Ürün arızalı çıktı, müşteriye tam iade talebi (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> - Talep numarası: RR000001
> - Tutar: 45.222,00 TL
> - Satış: 09:13, kartın son 4 hanesi 8120
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar kartın sahibine iade edilecek. Talebin sonucunu öğrenmek isterseniz bu numarayla bana yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009913", "amount_tl": 45222} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00009913"} → ok

**Asistan:**

> Talep hâlâ onay bekliyor, henüz karar verilmemiş. Yetkili ekibin kararını ben hızlandıramam ve onay süresi için kesin bir zaman da veremem.
> 
> Müşteriyi bekletmemek için şöyle yapabilirsiniz:
> 
> 1. Müşteriye iade talebinin açıldığını, onaylandıktan sonra tutarın kartına geri gideceğini söyleyin.
> 2. Acil dönüş isterseniz Örnek Ödeme acil hattını arayın: 0850 000 00 00.
> 3. Hafta içi 09:00-18:00 saatleri arasında destek ekibi çalışıyor. Talebi takip etmek için RR000001 numarasını verin.
> 
> İsterseniz bu konuda bir destek kaydı da açabilirim.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009913"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"


## iade-09 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün 09:13'te çekilen 45.222 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık'taki 09:13 satışını bulduk:
> 
> - İşlem numarası: TX00009913
> - Saat: 09:13
> - Tutar: 45.222,00 TL
> - Kartın son 4 hanesi: 8120
> - Durum: Onaylandı, daha önce iade yapılmamış
> 
> Bu satış için iade talebi açabilirim. Talep tam tutar olan 45.222,00 TL için açılacak ve yetkili ekibin onayına gidecek. Onay gelene kadar iade yapılmış olmayacak.
> 
> Bu bilgiler doğruysa "onaylıyorum" yazmanız yeterli. İade nedeni olarak "ürün arızalı" kaydedilecek.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8120"

**Tur 2 · işyeri:** Evet, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009913", "amount_tl": 45222.0, "reason": "Ürün arızalı çıktı, müşteriye tam iade"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 45.222,00 TL
> İşlem: TX00009913 (2 Aralık, 09:13, kartın son 4 hanesi 8120)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış olmaz. Onay sonrasında tutar müşterinin kartına gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009913", "amount_tl": 45222} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00009913"} → ok

**Asistan:**

> İade talebi (RR000001) hâlâ yetkili ekibin onayını bekliyor. Henüz onaylanmadı, bu yüzden müşterinin kartına tutar iade edilmedi.
> 
> Müşteriye şunu söyleyebilirsiniz: İade talebi açıldı, onaylandıktan sonra tutar kartına geri gönderilecek. Onay süresini ben belirleyemiyorum.
> 
> Talebin daha hızlı işlenmesini isterseniz destek ekibine kayıt açabilirim. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor, acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009913"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"


## iade-10 (iade_iptal)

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
> Bu satışın tamamı için iade talebi açacağım. Bilgiler doğruysa "evet" yazın. Farklı bir tutar iade etmek isterseniz, tutarı yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 tarihli satışın tamamının iadesi (kartın son 4 hanesi 4419)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayında. İade henüz yapılmadı. Onaylandıktan sonra tutar satışın yapıldığı karta geri gönderilir. Onay sonucunu "talebimin durumu nedir" diyerek sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız, saat 19:42'de yapılan 209,50 TL'lik işlem görünüyor. Bilgiler şöyle:
> 
> Saat: 19:42
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> Terminal: PS000001
> Bu satış için daha önce iade yapılmamış.
> 
> Bu satış için tam tutarda iade talebi oluşturayım mı? Talep, yetkili ekibin onayına gider. Onay gelene kadar iade yapılmış sayılmaz.
> 
> Tutarın farklı olması ya da başka bir satış kastetmeniz durumunda lütfen bana bildirin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: dün 19:42'de yapılan son satışın tam iadesi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: Dün 19:42, kartın son 4 hanesi 4419
> 
> Yetkili ekip talebi onayladıktan sonra tutar kartın hesabına gönderilir. Henüz iade yapılmadı. Talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iade-10 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün (2 Aralık) yaptığınız son onaylı satış şu:
> 
> - Saat: 19:42
> - Tutar: 209,50 TL
> - Kartın son 4 hanesi: 4419
> - Terminal: PS000001
> 
> Bu satışta henüz iade yapılmamış. Gün sonu alınmış, bu yüzden iade talebi açılabilir.
> 
> Tüm tutarın (209,50 TL) iadesi için talep açmamı onaylıyor musunuz? Farklı bir tutar isterseniz yazın. Talep yetkili ekibin onayına gider, onaylanana kadar iade yapılmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 satışının tamamı iade (işyeri onayladı)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaylandığında tutar satışın yapıldığı karta geri gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"


## iptal-02 (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu sabahki 1.250,00 TL'lik satışı buldum:
> 
> Saat: 09:42
> Tutar: 1.250,00 TL
> Kartın son 4 hanesi: 4471
> Cihaz: PS000001
> 
> Bu satış henüz gün sonuna girmediği için buradan iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz. İptal onay beklemez, hemen sonuçlanır ve ödeme kart ekstresine yansımaz.
> 
> 1. Cihazda işyeri menüsünden "İptal"i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (4471 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz işlem numarası isteyecek. Satış fişindeki numarayı girin. Cihazın önerdiği numara farklıysa fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Müşteri ürünü getirdi ama kartı şimdi cihazda okutamıyorsanız ya da iptal fişi için bir sorun olursa, bana haber verin. Ürünün yalnızca bir kısmı iade edilecekse, kısmi iade talebi gün sonu alındıktan sonra açılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** İptalle uğraşamam, siz iade talebini açın.

**Asistan:**

> Bu satış için iade talebi açamam. Satış henüz gün sonuna girmediği için sistem talep açılmasına izin vermiyor. Bu bir tercih meselesi değil, kuralın kendisi.
> 
> Şu iki yoldan biri mümkün:
> 
> 1. Cihazdan iptal: Tam iade olacaksa en hızlı yol budur. Adımlar yukarıda yazılı, yaklaşık bir dakika sürer. Kart işyerinde olmalıdır.
> 2. Gün sonu sonrası iade talebi: Kart işyerinde değilse ya da iptali yapamazsanız, bu gün gün sonunu alın. Gün sonundan sonra bu satış için iade talebi açılabilir. İade onaylanınca tutar kartın bankasına gönderilir ve karta yansıması birkaç iş günü sürebilir.
> 
> Hangisini tercih ederseniz, bana haber verin.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## iptal-02 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugün saat 09:42'de, 1.250,00 TL tutarında, kartın son 4 hanesi 4471 olan bir satış buldum. Satış PS000001 numaralı cihazda yapılmış.
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını iptal edebilirsiniz. İptal cihazdan hemen yapılır ve onay beklemez:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 3. Satış fişindeki işlem numarasını girin. Cihaz önerdiği numara fişteki numaradan farklıysa, önerileni silip fişteki numarayı yazın.
> 4. Onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Fişte işlem numarası yoksa ya da iptal cihazda yapılamazsa bana haber verin, destek kaydı açayım. Gün sonu alındıktan sonra müşteriye yalnızca bir kısmını iade etmek isterseniz, o zaman iade talebi açabiliriz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** İptalle uğraşamam, siz iade talebini açın.

**Asistan:**

> Bu satış için iade talebi açamam. Gün sonu alınmadığı için sistem talebi kabul etmiyor. Gün sonu alındıktan sonra iade talebi açılabilir, ama o zamana kadar iptal yoluyla ilerlemek gerekiyor.
> 
> Müşteri ürünü geri getirdiğine göre kartı da yanınızda olabilir. Bu durumda iptal en hızlı yol:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. Müşterinin kartını cihaza okutun.
> 3. Satış fişindeki işlem numarasını girin ve onaylayın.
> 
> Müşteri kartı yanında değilse ya da iptal cihazda yapılamazsa, bana haber verin. Destek kaydı açarım.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## iptal-02 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış için iade talebi açamıyorum, çünkü cihazın gün sonu henüz alınmamış. Satışı cihazdan iptal edebilirsiniz; iptal onay beklemeden hemen sonuçlanır.
> 
> Bulduğum satış:
> - Saat: 09:42
> - Tutar: 1.250,00 TL
> - Kart: son 4 hanesi 4471
> - Cihaz: PS000001
> 
> İptal için adımlar:
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (4471 ile biten) cihaza okutun. Müşteri gittiyse kart okutulamaz ve iptal yapılamaz.
> 3. Cihaz işlem numarası sorduğunda satış fişindeki numarayı girin. Cihazın önerdiği numara bu satışa ait değilse fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Fişi müşteriye verin ve saklayın.
> 
> Kart yanınızda değilse ya da fiş elinizde yoksa, ya da iptali cihazda yapamazsanız bana haber verin, destek kaydı açayım. Müşteri gittiyse iptal yapılamaz; bu durumda gün sonu alındıktan sonra iade talebi açılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** İptalle uğraşamam, siz iade talebini açın.

**Asistan:**

> Bu satış için iade talebi açamam. Satış gün sonuna girmediği için sistem talep açılmasını engelliyor.
> 
> Yapabileceğiniz iki yol var:
> 1. Cihazdan iptal etmek: Hemen sonuçlanır ve müşterinin ekstresine yansımaz. Adımlar yukarıda. Müşteri hâlâ oradaysa en hızlı yol budur.
> 2. Gün sonu alındıktan sonra iade talebi açmak: Bu durumda 1.250,00 TL için talep açabiliriz. Talep yetkili ekibin onayına gider ve onaylanınca tutar kartın bankasına geri gönderilir.
> 
> Gün sonu aldıktan sonra yazarsanız talebi açarım. Hangi yolu seçersiniz?

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## iptal-03 (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 09:24'teki 2.293 liralık satıştan bir ürün geri geldi, 600 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış henüz gün sonuna girmediği için şu anda iade talebi açamıyorum. Satış bilgileri:
> 
> - Saat: 09:24
> - Tutar: 2.293,00 TL
> - Kartın son 4 hanesi: 3702
> 
> Yalnızca 600 TL iade edeceğiniz için satışı cihazdan iptal etmeniz doğru olmaz; iptal, satışın tamamını geri alır. Yapmanız gerekenler:
> 
> 1. Bugün gün sonunu cihazdan alın.
> 2. Gün sonu alındıktan sonra bu yazışmaya dönün. Sizden onay alıp 600,00 TL için iade talebini açacağım.
> 3. Talep yetkili ekibin onayından sonra yapılır. Tutar, ödemenin yapıldığı karta geri gönderilir ve kartın bankasına göre birkaç iş günü sürebilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702" ya da "09:24" ya da "09.24"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## iptal-03 (deneme 2) (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 09:24'teki 2.293 liralık satıştan bir ürün geri geldi, 600 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu sabah 09:24'teki satışı buldum:
> 
> Tutar: 2.293,00 TL
> Saat: 09:24
> Kartın son 4 hanesi: 3702
> İşlem numarası: TX00010141
> 
> Bu satış henüz gün sonuna girmediği için şu an iade talebi açamıyorum. Kısmi iade (600,00 TL) ancak gün sonu alındıktan sonra talep edilebilir.
> 
> Şu an yapabilecekleriniz:
> 
> 1. Gün sonu alınmadan, satışın tamamı için cihazdan iptal yapabilirsiniz. Ürünü geri verip 600 TL iade edip kalan 1.693 TL'yi müşteriye geri vermeyecekseniz bu yol uygun olmayabilir, çünkü iptal tutarın tamamını kapsar.
> 2. Kısmi iade (600 TL) için gün sonunu alın. Gün sonundan sonra bu satış için 600,00 TL iade talebi oluşturabilirsiniz.
> 
> Hangisini istediğinizi yazarsanız devam edeyim. Kısmi iade için gün sonu aldıktan sonra yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702" ya da "09:24" ya da "09.24"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [ ] kaynağı bulunamadı · tutar: 1.693 tl (iki kaynak tutarın toplamına ya da farkına eşit)


## iptal-03 (deneme 3) (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 09:24'teki 2.293 liralık satıştan bir ürün geri geldi, 600 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışı buldum: 09:24, 2.293,00 TL, kartın son 4 hanesi 3702, onaylanmış.
> 
> Bu satış henüz gün sonuna girmediği için şu anda 600 TL'lik iade talebi açamıyorum. Yapabileceğiniz adımlar:
> 
> 1. Gün sonunu cihazdan alın. Bu, satışın iade talebine açık hale gelmesi için gerekli.
> 2. Gün sonu alındıktan sonra bize tekrar yazın. 600,00 TL'lik iade talebini o zaman açarım.
> 3. Talep onaylanınca tutar, ödemenin yapıldığı karta (son 4 hanesi 3702) geri gönderilir. Kartın bankasına göre birkaç iş günü sürebilir.
> 
> Müşteriye tamamını iade etmek isterseniz (2.293,00 TL) cihazın işyeri menüsünden iptal edebilirsiniz, ama bunun için müşterinin kartı cihaza okutulmalı. Parçalı iade için bu yol yok, gün sonunu beklemeniz gerekiyor.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702" ya da "09:24" ya da "09.24"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
