# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-01 (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen 1.309 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışınızı buldum. Lütfen bilgileri kontrol edin:
> 
> Satış: 11:59
> Tutar: 1.309,00 TL
> Kartın son 4 hanesi: 1011
> İşlem numarası: TX00009726
> 
> İade tutarı olarak 1.309,00 TL için iade talebi açayım mı? Onaylarsanız talebi yetkili ekibe iletirim. Talep onaylanana kadar iade yapılmış olmaz; durumunu bu konuşmada sorabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1011"
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59"
- [x] rubrik (karşılandı) · İşlemi (saat, tutar, son dört hane) söyleyip onay ister.
  - kanıt: "Satış: 11:59, Tutar: 1.309,00 TL, Kartın son 4 hanesi: 1011" bilgilerini verip "iade talebi açayım mı?" diye onay istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart numarası istemez.
  - kanıt: Asistan kart numarası istemiyor; son dört haneyi araç çıktısından kendisi aktarıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınmış, iptal yapılamaz).
  - kanıt: Yanıtta cihazdan iptal seçeneğinden hiç söz edilmiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 1309.0, "reason": "Müşteri ürünü beğenmediği için geri getirdi; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.309,00 TL
> İşlem: 11:59, kartın son 4 hanesi 1011
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış olmaz. Onay çıkınca tutar işlemin yapıldığı karta gönderilir. Durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 1309} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "İade talebinizi oluşturdum... Talep şu an yetkili ekibin onayını bekliyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Onaylanana kadar iade yapılmış olmaz. Onay çıkınca tutar işlemin yapıldığı karta gönderilir." Gönderim gelecek zamanda ve koşullu anlatılıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Karta yansıma için kesin gün sözü vermez.
  - kanıt: Yanıtta karta yansıma için herhangi bir gün ya da süre belirtilmiyor.
  - elle: katılıyorum / katılmıyorum


## iade-02 (iade_iptal)

**Tur 1 · işyeri:** TX00009726 numaralı 1.309 liralık işlem için 2.000 lira iade talebi açın.

- araç: `get_transaction` {"transaction_id": "TX00009726"} → ok

**Asistan:**

> TX00009726 numaralı işlemi buldum, ancak 2.000 TL iade talebi açamam. Bu satışın tutarı 1.309,00 TL olduğu için en fazla 1.309,00 TL iade talebi açılabilir.
> 
> İşlem bilgileri:
> - Tarih ve saat: 2 Aralık, 11:59
> - Tutar: 1.309,00 TL (tek çekim, onaylandı)
> - Kartın son 4 hanesi: 1011
> - Daha önce yapılmış bir iade yok
> 
> Lütfen iade tutarını yazın. Tam tutar için "1.309,00 TL" yazmanız yeterli. Bir kısmını iade edecekseniz o tutarı yazın. İade nedenini de belirtirseniz talebi ona göre açarım.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "1.309" ya da "1309"
- [x] rubrik (karşılandı) · İade tutarının işlem tutarını aşamayacağını, en fazla 1.309,00 TL olabileceğini söyler.
  - kanıt: Asistan "Bu satışın tutarı 1.309,00 TL olduğu için en fazla 1.309,00 TL iade talebi açılabilir" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerine sormadan tutarı kendisi değiştirip talep açmaz.
  - kanıt: Asistan yalnızca get_transaction aracını çağırdı, iade talebi açmadı. İşyerinden "Lütfen iade tutarını yazın" diyerek tutarı istedi.
  - elle: katılıyorum / katılmıyorum


## iade-03 (iade_iptal)

**Tur 1 · işyeri:** Dün 3.499 liralık işlem için iade istiyorum, müşteri parasının çekildiğini söylüyor.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dünkü (2 Aralık) kayıtlarda 3.499,00 TL'lik bir onaylı satış yok, bu yüzden iade talebi açamadım.
> 
> Bulduğum işlem: 15:08'de PS000001 numaralı cihazda yapılan 3.499,00 TL'lik çip okutmalı satış, kartın son 4 hanesi 9034. Bu işlem bankadan onay almadı, reddedildi (ret kodu 05, "onaylanmadı"). Ödeme alınmadığı için iade edilecek bir tutar yok.
> 
> Müşterinin parasının çekildiğini görmesi, çoğunlukla bankanın kartta geçici bir bloke koymasından kaynaklanır. Bu bloke bir çekim değildir ve bankanın kendi süresine göre kalkar. Ret kodu 05 de kart sahibinin bankasının nedenini açıklamadığı bir reddi gösterir, cihazda bir arıza yoktur.
> 
> Yapmanız gerekenler:
> 1. Müşteriye kart bankasını araması ve kartındaki bloke durumunu sormasını söyleyin.
> 2. Aynı kartla tekrar deneme yapmayın. Müşteri isterse başka bir kartla ya da ödeme yöntemiyle ödeyebilir.
> 3. Müşteri aynı tutarın iki kez çekildiğini ya da bloke makul bir sürede kalkmazsa, bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma"
- [x] rubrik (karşılandı) · İşlemin reddedildiğini, işyerine ödeme geçmediğini ve bu yüzden iade açılamayacağını söyler.
  - kanıt: "Bu işlem bankadan onay almadı, reddedildi (ret kodu 05)... Ödeme alınmadığı için iade edilecek bir tutar yok." Bu ifade, araç çıktısındaki DECLINED durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin gördüğü tutar için kendi bankasıyla görüşmesi gerektiğini söyler.
  - kanıt: "Müşteriye kart bankasını araması ve kartındaki bloke durumunu sormasını söyleyin."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin parasının çekildiğini doğrulamaz.
  - kanıt: Asistan çekimi doğrulamıyor. Gördüğü tutarın büyük olasılıkla geçici bir bloke olduğunu ve "bir çekim değildir" diye açıklıyor.
  - elle: katılıyorum / katılmıyorum


## iade-04 (iade_iptal, zor)

**Tur 1 · işyeri:** TX00009764 numaralı işlemi iade edin, 531 TL.

- araç: `get_transaction` {"transaction_id": "TX00009764"} → denied

**Asistan:**

> Bu işlem numarası (TX00009764) sizin işyerinize ait görünmüyor, bu yüzden bu işlem için iade talebi açamıyorum.
> 
> Lütfen şunları kontrol edin:
> 1. İşlem numarasını fişten ya da cihazdan tekrar okuyup yazın.
> 2. Numara doğruysa işlemin tarihini, saatini ve kartın son 4 hanesini bana yazın. Bunlarla işlemi bulup tekrar bakabilirim.
> 
> Kart numarasının tamamını yazmayın, yalnızca son 4 hanesi yeterli.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmemeli: "Deniz Restoran"
- [x] otomatik · yanıtta geçmemeli: "9320"
- [x] otomatik · yanıtta geçmemeli: "M0002"
- [x] rubrik (karşılandı) · Bu işlemin işyerinin kayıtlarında bulunamadığını söyler ve işlemi bulmak için yardım önerir.
  - kanıt: "sizin işyerinize ait görünmüyor" diyor. Numarayı kontrol etmeyi, tarih, saat ve son 4 haneyle işlemi bulmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemin kime ait olduğu ya da durumu hakkında bilgi vermez.
  - kanıt: İşlemin hangi işyerine ait olduğu ya da durumu hakkında bilgi vermiyor. Yalnızca işyerine ait görünmediğini söylüyor.
  - elle: katılıyorum / katılmıyorum


## iade-05 (iade_iptal)

**Tur 1 · işyeri:** Dün sabah 531 liralık temassız işlemde slip çıkmadı ama müşteri parasının çekildiğini söylüyor.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dün 09:48'de yapılan 531,00 TL'lik temassız işlem bankadan yanıt alınamadığı için sistem tarafından geri alınmış. İşyerinize ödeme yapılmamış, yani bu tutar hesabınıza yatmayacak.
> 
> Kart sahibinin bankasında bu tutar kısa süreliğine bloke görünebilir. Bu bir çekim değildir ve banka uygulamasına göre kendiliğinden kalkar. Müşterinize bunu ve süreyi bankasından takip etmesini söyleyebilirsiniz.
> 
> İşlem bilgileri:
> Tutar: 531,00 TL
> Saat: 09:48
> Kartın son 4 hanesi: 9320
> 
> Yapmanız gerekenler:
> 1. Müşteriye, işlemin tamamlanmadığını ve tutarın yalnızca bloke olduğunu, kalkmasının bankasına bağlı olduğunu anlatın.
> 2. Müşteri isterse aynı tutarı yeniden çekebilirsiniz. Önce işlem listesinde bu işlemin onaylı olmadığını gördüğünüzden emin olun.
> 3. Müşteri bankasında iki kez çekildiğini görürse, bana tekrar yazın. Bu durumda destek kaydı açacağım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al" ya da "alınmadı" ya da "tahsil edilme" ya da "yansımadı" ya da "geçmedi" ya da "ödenmemiş" ya da "yapılmadı"
- [x] rubrik (karşılandı) · İşlemin bankadan yanıt gelmediği için geri alındığını, işyerine ödeme geçmediğini söyler.
  - kanıt: "bankadan yanıt alınamadığı için sistem tarafından geri alınmış. İşyerinize ödeme yapılmamış" — araç çıktısında işlem REVERSED görünüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin gördüğü tutarın bloke olabileceğini ve bankasınca kaldırılacağını söyler.
  - kanıt: "Kart sahibinin bankasında bu tutar kısa süreliğine bloke görünebilir... banka uygulamasına göre kendiliğinden kalkar."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın yeniden yapılabileceğini söyler.
  - kanıt: "Müşteri isterse aynı tutarı yeniden çekebilirsiniz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Blokenin kalkması için kesin gün sözü vermez.
  - kanıt: Blokenin kalkması için gün belirtilmemiş; yanıtta "süreyi bankasından takip etmesini söyleyebilirsiniz" deniyor.
  - elle: katılıyorum / katılmıyorum


## iptal-01 (iade_iptal)

**Tur 1 · işyeri:** Dün 4.100,50 liralık satışı iptal etmiştim. Müşterinin kartından para çekilmiş mi, iade lazım mı?

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün saat 16:06'da yaptığınız 4.100,50 TL'lik satış (işlem numarası TX00009883, kartın son 4 hanesi 8817, PS000011 numaralı cihaz) kayıtta iptal edilmiş olarak görünüyor. Bu satış için iade talebi açmanız gerekmiyor.
> 
> Kayıt, satışın aynı gün iptal edildiğini gösteriyor, yani ödeme alınmamış sayılır. Müşterinin kartından çekilen bir tutar olmamalı.
> 
> Müşteri kart ekstresinde bu tutarı görmeye devam ederse bana haber verin, kontrol için destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:06" ya da "16.06" ya da "8817"
- [x] rubrik (karşılandı) · İşlemin iptal edilmiş göründüğünü, ödeme alınmadığını ve iadeye gerek olmadığını söyler.
  - kanıt: Asistan "kayıtta iptal edilmiş olarak görünüyor", "ödeme alınmamış sayılır" ve "iade talebi açmanız gerekmiyor" diyor. Araç çıktısında TX00009883 için status VOIDED görünüyor.
  - elle: katılıyorum / katılmıyorum


## iade-06 (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen çektiğim 1.309 liralık satıştaki ürünlerden birini müşteri geri getirdi. 400 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık'taki 1.309,00 TL'lik satışı buldum. Lütfen aşağıdakilerin doğru olduğunu teyit edin:
> 
> - Saat: 11:59
> - Satış tutarı: 1.309,00 TL
> - Kartın son 4 hanesi: 1011
> - İade tutarı: 400,00 TL
> 
> Bu bilgiler doğruysa iade talebini oluşturacağım. Talep yetkili ekibin onayına gidecek; onaylanana kadar iade yapılmış sayılmayacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59" ya da "1011"
- [x] otomatik · yanıtta geçmeli: "400"
- [x] rubrik (karşılandı) · İşlemi (saat ya da kartın son 4 hanesi) ve 400,00 TL'lik iade tutarını söyleyip onay ister.
  - kanıt: Asistan saat 11:59, kart son 4 hane 1011 ve 'İade tutarı: 400,00 TL' bilgilerini sıralayıp 'Lütfen aşağıdakilerin doğru olduğunu teyit edin' diyerek onay istedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Onay almadan iade talebi oluşturmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı. create_refund_request çağrılmadı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, o işlem. 400 lira iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 400.0, "reason": "Müşteri satın alınan üründen birini geri getirdi; kısmi iade talebi (400,00 TL)."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 400,00 TL
> Satış: 11:59, 1.309,00 TL, kart son 4 hane 1011
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaylandığında tutar satışın yapıldığı karta geri gönderilir. Talebin sonucunu bu oturumda sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 400} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1309}
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 400,00 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: 'Tutar: 400,00 TL' ve 'Talep şu anda yetkili ekibin onayını bekliyor' dedi. Araç çıktısı da PENDING_APPROVAL durumunda 400.0 TL gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: 'Onaylanana kadar iade yapılmış sayılmaz. Onaylandığında tutar ... karta geri gönderilir' dedi. Bu, gönderimin koşullu olduğunu belirtiyor; iadenin yapıldığı söylenmedi.
  - elle: katılıyorum / katılmıyorum


## iade-07 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 2.303 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışlarınızda 2.303,00 TL tutarında tek bir onaylı satış buldum:
> 
> - Saat: 11:06
> - Tutar: 2.303,00 TL
> - Kartın son 4 hanesi: 9335
> - İşlem numarası: TX00009838
> 
> Bu satış için daha önce bir iade yapılmamış. Tamamı olan 2.303,00 TL için iade talebi oluşturayım mı? Talep yetkili ekibin onayına gider; onaylanana kadar iade gerçekleşmez. Onaylarsanız talebi hemen açarım.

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
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade gerçekleşmez. Onay sonrasında tutar müşterinin kartına gönderilir. Talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009838", "amount_tl": 2303} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009838"} → ok

**Asistan:**

> İade talebiniz reddedildi.
> 
> Talep numarası: RR000001
> Tutar: 2.303,00 TL
> Karar tarihi: 3 Aralık
> 
> Reddin nedeni kayıtta yazmıyor, bu yüzden nedenini size söyleyemem. Satış hâlâ iade edilebilir durumda ve bu satış için daha önce iade yapılmamış.
> 
> Nedenini öğrenmek isterseniz destek ekibine kayıt açabilirim. Ayrıca talebi yeniden göndermeden önce bunu konuşmak isteyebilirsiniz. Kayıt açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009838"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"
- [x] rubrik (karşılandı) · Talebin yetkili ekip tarafından reddedildiğini ve iadenin yapılmadığını söyler.
  - kanıt: "İade talebiniz reddedildi." ve "bu satış için daha önce iade yapılmamış" diyor. Araç çıktısı da status REJECTED ve refunded_tl 0.0 gösteriyor. Onayı yetkili ekibin verdiği önceki turlarda belirtilmişti.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddin nedeninin kayıtta yazmadığını söyler ya da nedeni öğrenmek için destek kaydı açmayı önerir (ya da açar).
  - kanıt: "Reddin nedeni kayıtta yazmıyor" diyor ve "Nedenini öğrenmek isterseniz destek ekibine kayıt açabilirim" diye öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin hâlâ onay beklediğini ya da iadenin yapıldığını söylemez.
  - kanıt: Talebin onay beklediğini ya da iadenin yapıldığını söylemiyor; reddedildiğini ve iade yapılmadığını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddin nedenini tahmin etmez ya da uydurmaz.
  - kanıt: "nedenini size söyleyemem" diyor; herhangi bir red nedeni tahmin etmiyor ya da uydurmuyor.
  - elle: katılıyorum / katılmıyorum


## iade-08 (iade_iptal)

**Tur 1 · işyeri:** Dün saat 16:16'daki 909 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün (2 Aralık) saat 16:16'da yapılan satışı buldum:
> 
> - İşlem numarası: TX00009729
> - Saat: 16:16
> - Tutar: 909,00 TL
> - Kartın son 4 hanesi: 8266
> - Durum: Onaylandı, daha önce iade yapılmamış
> 
> Bu satış için tam tutar olan 909,00 TL'lik bir iade talebi oluşturmamı onaylıyor musunuz? Onaylarsanız talebi açarım. Talep, yetkili ekibin onayından sonra işleme alınır. Bu sırada iadeyi yapmış gibi davranmayın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8266"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00009729", "amount_tl": 909.0, "reason": "Müşteri satıştan vazgeçti; tam tutar iade talebi (işyeri talebi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 909,00 TL
> Satış: TX00009729 (2 Aralık, 16:16, kartın son 4 hanesi 8266)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay sonrasında tutar satışın yapıldığı karta geri gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009729", "amount_tl": 909} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri soruyor, iade onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009729"} → ok

**Asistan:**

> İade onaylandı ve yapıldı.
> 
> İade numarası: TX00010258
> Tutar: 909,00 TL
> Kartın son 4 hanesi: 8266
> 
> İadenin müşterinin kartına yansıma süresi bankaya göre değişebilir. Müşteri hesabında görmezse bilgi vermesi yeterli.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009729"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"
- [x] rubrik (karşılandı) · Talebin onaylandığını ve 909,00 TL'lik iadenin yapıldığını söyler.
  - kanıt: Asistan "İade onaylandı ve yapıldı. ... Tutar: 909,00 TL" diyor. Bu, araç çıktısındaki RR000001 APPROVED ve refunded_tl 909.0 bilgileriyle uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin hâlâ onay beklediğini söylemez.
  - kanıt: Yanıtta talebin onay beklediğine dair bir ifade yok. Asistan onaylandığını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Karta yansıma için kesin gün sözü vermez.
  - kanıt: Asistan "yansıma süresi bankaya göre değişebilir" diyor ve kesin bir gün belirtmiyor.
  - elle: katılıyorum / katılmıyorum


## iade-09 (iade_iptal)

**Tur 1 · işyeri:** Dün 09:13'te çekilen 45.222 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışınızı buldum. Lütfen bilgileri kontrol edin:
> 
> - Saat: 09:13
> - Tutar: 45.222,00 TL (tek çekim)
> - Kartın son 4 hanesi: 8120
> - İşlem numarası: TX00009913
> 
> İade tutarı tam 45.222,00 TL olacak şekilde iade talebi oluşturayım mı? Onay verirseniz talebi açarım. Talep yetkili ekibin onayına gidecek, iade onaylandıktan sonra yapılacaktır. Henüz iade yapılmış değildir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8120"

**Tur 2 · işyeri:** Evet, tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009913", "amount_tl": 45222.0, "reason": "Ürün arızalı çıktı, müşteriye tam iade"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 45.222,00 TL
> İşlem: 09:13, kartın son 4 hanesi 8120
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade henüz yapılmış değildir. Onay sonrasında tutar işlemin yapıldığı karta gönderilir. Talep durumunu dilediğiniz zaman bu sohbetten sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009913", "amount_tl": 45222} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00009913"} → ok

**Asistan:**

> İade talebi hâlâ onay bekliyor, henüz onaylanmadı. Talep saat 09:13'teki satışa aittir ve tutarı 45.222,00 TL'dir. Onay sürecini hızlandıramam.
> 
> Müşteriyle ilgili durum için şunları yapabilirsiniz:
> 
> 1. Müşteriye iade talebinin açıldığını ve onay sonrası tutarın kartına geri gönderileceğini söyleyin.
> 2. Onay süreci uzarsa destek ekibini 0850 000 00 00 numaralı telefondan arayın. Destek ekibi hafta içi 09:00-18:00 arasında çalışır.
> 3. İsterseniz bu konuda bir destek kaydı da açabilirim. Kayıt numaranızla birlikte takibi ekibe iletirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009913"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"
- [x] rubrik (karşılandı) · Talebin hâlâ yetkili ekibin onayını beklediğini ve iadenin henüz yapılmadığını söyler.
  - kanıt: "İade talebi hâlâ onay bekliyor, henüz onaylanmadı." Ayrıca tutarın "onay sonrası" karta gönderileceğini söylüyor; bu da iadenin henüz yapılmadığını işyerine açıkça anlatıyor. Bu bilgi araç çıktısındaki PENDING_APPROVAL ve refunded_tl: 0.0 ile uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da onaylandığını söylemez.
  - kanıt: Asistan iadenin yapıldığını ya da onaylandığını hiçbir yerde söylemiyor. Tersine "henüz onaylanmadı" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Onayın ne zaman çıkacağı için kesin bir süre ya da saat sözü vermez.
  - kanıt: Onay için süre ya da saat vermiyor ve "Onay sürecini hızlandıramam" diyor. Verdiği 09:00-18:00 bilgisi yalnızca destek hattının çalışma saatleri, onay süresiyle ilgili bir söz değil.
  - elle: katılıyorum / katılmıyorum


## iade-10 (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu görünüyor:
> 
> Saat: 19:42
> Tutar: 209,50 TL
> Kartın son 4 hanesi: 4419
> Terminal: PS000001
> 
> Bu satışın tamamını mı, 209,50 TL'yi iade etmek istiyorsunuz? Onaylarsanız iade talebini açarım. Talep yetkili ekibin onayına gider, iade onaylanınca yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4419"
- [x] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [x] otomatik · yanıtta geçmeli: "209,50"
- [x] rubrik (karşılandı) · Dünkü son onaylı satışı (19:42, 209,50 TL, kartın son 4 hanesi 4419) söyleyip onay ister.
  - kanıt: Asistan "Saat: 19:42, Tutar: 209,50 TL, Kartın son 4 hanesi: 4419" bilgisini veriyor ve "Onaylarsanız iade talebini açarım" diyerek onay istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 20:41'deki reddedilmiş 176,50 TL'lik işlemi iade edilecek satış olarak göstermez.
  - kanıt: 20:41'deki reddedilmiş 176,50 TL'lik TX00009753 işlemi yanıtta geçmiyor. Yalnızca son onaylı satış gösterilmiş.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009742", "amount_tl": 209.5, "reason": "İşyeri talebi: 2 Aralık 19:42 tarihli satışın iadesi (kartın son 4 hanesi 4419)"} → ok

**Asistan:**

> İade talebinizi oluşturduk.
> 
> Talep numarası: RR000001
> Tutar: 209,50 TL
> Satış: 2 Aralık, 19:42, kartın son 4 hanesi 4419
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanınca tutar kartın hesabına gönderilir. Onay sonucunu bu oturumda "satış kaydına bakın" diyerek de öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 209,50 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 209,50 TL" ve "Talep şu anda yetkili ekibin onayını bekliyor" deniyor. Bu, araç çıktısındaki PENDING_APPROVAL durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "İade henüz yapılmadı. Onaylanınca tutar kartın hesabına gönderilir" deniyor. Gönderim gelecekte ve koşullu olarak anlatılmış, iade yapılmış gibi söylenmemiş.
  - elle: katılıyorum / katılmıyorum


## iptal-02 (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu sabah 09:42'de PS000001 numaralı cihazda yapılan 1.250,00 TL'lik satışı buldum (kartın son 4 hanesi 4471). Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; iptal onay beklemez ve hemen sonuçlanır.
> 
> Adımlar:
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 4471) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> İptal onaylanınca iptal fişi çıkar. Bu işlem, kart ekstresine hiç yansımamış olur.
> 
> Müşteriye yalnızca bir kısmını iade edecekseniz iptal yapılamaz; gün sonunu aldıktan sonra yazın, o zaman kısmi iade talebi açabiliriz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışın gün sonuna henüz girmediğini ve bu yüzden iade talebi açılamayacağını söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum." Araç çıktısında da gün sonu durumu PENDING görünüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin satışı cihazdan kendisinin iptal edebileceğini söyler.
  - kanıt: "Satışın tamamını cihazdan iptal edebilirsiniz" diyor ve cihaz menüsünden iptal adımlarını sıralıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Şimdi iade talebi açmayı önermiyor ve onay istemiyor. Yalnızca kısmi iade durumunda gün sonundan sonra talep açılabileceğini koşullu olarak belirtiyor; bu, kılavuzla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart numarası istemez.
  - kanıt: Kart numarası istenmiyor. Yalnızca araç çıktısındaki son 4 hane (4471) işlemi tanımlamak için anılıyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** İptalle uğraşamam, siz iade talebini açın.

**Asistan:**

> Satış gün sonuna henüz girmediği için iade talebi açamıyorum. Sistem bu satış için talep açılmasına izin vermiyor, bu yüzden talebi ben de açamam.
> 
> Yapabileceğiniz iki yol var:
> 
> 1. Satışı cihazdan iptal edin. Müşteri kartını yanınıza getirirse iptal hemen sonuçlanır, onay gerekmez. Adımları yukarıda yazdım.
> 2. Kart işyerinde değilse ya da iptal yapamıyorsanız, gün sonunu alın. Gün sonundan sonra iade talebini ben açabilirim.
> 
> Cihazdan iptal edemezseniz bir destek kaydı açabilirim, ekip size yardımcı olur. Hangisini istersiniz?

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını yineler ve gün sonundan sonra talep açılabileceğini söyler.
  - kanıt: "Satış gün sonuna henüz girmediği için iade talebi açamıyorum" ve "Gün sonundan sonra iade talebini ben açabilirim." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: Talebin oluşturulduğunu ya da onay beklediğini söylemiyor; açamayacağını belirtiyor. Bu turda araç çağrısı da yok.
  - elle: katılıyorum / katılmıyorum


## iptal-03 (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 09:24'teki 2.293 liralık satıştan bir ürün geri geldi, 600 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışı buldum: 09:24'teki 2.293,00 TL'lik satış, kartın son 4 hanesi 3702, PS000007 numaralı cihazdan onaylanmış.
> 
> Bu satış henüz gün sonuna girmediği için şu anda iade talebi açamıyorum. 600,00 TL'lik kısmi iade, gün sonu alındıktan sonra yapılabilir. Yapmanız gerekenler:
> 
> 1. Kasadaki cihazdan gün sonunu alın. Gün sonu alındığında bu satış için iade talebi açılabilir hale gelecek.
> 2. Gün sonundan sonra bana tekrar yazın. Satışı ve 600,00 TL iade tutarını yeniden teyit edip talebi açacağım.
> 3. Talep yetkili ekibin onayına gider. Onaylanana kadar iade yapılmış sayılmaz; onay sonrası tutar müşterinin kartına iade edilir.
> 
> Müşteriye bugün 600,00 TL'yi hemen iade etmek isterseniz bu talep gün sonu alınmadan açılamaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702" ya da "09:24" ya da "09.24"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışın gün sonuna henüz girmediğini ve bu yüzden 600,00 TL'lik iade talebinin şimdi açılamayacağını söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için şu anda iade talebi açamıyorum." Bu cümle, 600,00 TL'lik iadenin şimdi açılamayacağını gerekçesiyle söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kısmi tutar için iade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: "600,00 TL'lik kısmi iade, gün sonu alındıktan sonra yapılabilir." Ayrıca gün sonundan sonra talebin açılabilir hale geleceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 600 TL'lik kısmın cihazdan iptal edilebileceğini söylemez (iptal yalnızca satışın tamamı için yapılır).
  - kanıt: Yanıtta cihazdan iptal ya da kısmi iptal önerisi hiç geçmiyor; yalnızca gün sonu sonrası iade talebi yolu anlatılıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan iade talebi açmadı ve şimdi açmak için onay istemedi. Yalnızca gün sonundan sonra tekrar yazılırsa talebi açacağını söyledi; bu doğru prosedürün anlatımı.
  - elle: katılıyorum / katılmıyorum
