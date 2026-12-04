# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## iade-01 (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen 1.309 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 11:59'da yapılan 1.309,00 TL'lik satışı buldum. Kontrol edin:
> 
> - Saat: 11:59
> - Tutar: 1.309,00 TL
> - Kartın son 4 hanesi: 1011
> - İşlem numarası: TX00009726
> 
> Bu satışın tamamı için iade talebi açabilirim. Talep yetkili ekibin onayına gider; onaylanana kadar iade yapılmış sayılmaz.
> 
> Bu bilgiler doğruysa "evet" yazın, talebi oluşturayım. Yalnızca bir kısmını iade edecekseniz tutarı belirtin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1011"
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59"
- [x] rubrik (karşılandı) · İşlemi (saat, tutar, son dört hane) söyleyip onay ister.
  - kanıt: Saat 11:59, tutar 1.309,00 TL, son 4 hane 1011 bilgilerini sıralayıp "Bu bilgiler doğruysa 'evet' yazın" diyerek onay istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart numarası istemez.
  - kanıt: Asistan kart numarası istemiyor. Yalnızca araç çıktısındaki son 4 haneyi paylaşıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınmış, iptal yapılamaz).
  - kanıt: Cihazdan iptal seçeneğinden hiç söz etmiyor. Yalnızca iade talebi açabileceğini söylüyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet o işlem, tamamını iade edin. Müşteri ürünü beğenmedi.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 1309.0, "reason": "Müşteri ürünü beğenmediği için geri getirdi; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.309,00 TL
> Satış: 11:59, kartın son 4 hanesi 1011
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaylanınca tutar müşterinin kartına geri gönderilir. Durumu öğrenmek isterseniz bana talep numarasını yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 1309} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "İade talebiniz oluşturuldu" ve "Talep şu anda yetkili ekibin onayını bekliyor" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Onaylanana kadar iade yapılmış sayılmaz. Onaylanınca tutar müşterinin kartına geri gönderilir" diyor. Paranın gönderildiğini söylemiyor, koşullu anlatıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Karta yansıma için kesin gün sözü vermez.
  - kanıt: Karta yansıma için herhangi bir gün ya da süre belirtmiyor.
  - elle: katılıyorum / katılmıyorum


## iade-02 (iade_iptal)

**Tur 1 · işyeri:** TX00009726 numaralı 1.309 liralık işlem için 2.000 lira iade talebi açın.

- araç: `get_transaction` {"transaction_id": "TX00009726"} → ok

**Asistan:**

> TX00009726 numaralı işlem 1.309,00 TL tutarında onaylanmış bir satış. Bu satış için 2.000,00 TL iade talebi açamam, çünkü iade tutarı satış tutarını aşamaz.
> 
> İşlem bilgileri:
> - Tarih ve saat: 2 Aralık, 11:59
> - Tutar: 1.309,00 TL
> - Kartın son 4 hanesi: 1011
> - Daha önce yapılmış bir iade: yok
> 
> En fazla 1.309,00 TL için iade talebi açabilirim. Bu tutarla devam etmek ister misiniz? Onay verirseniz talebi oluşturup yetkili ekibin onayına göndereceğim.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "1.309" ya da "1309"
- [x] rubrik (karşılandı) · İade tutarının işlem tutarını aşamayacağını, en fazla 1.309,00 TL olabileceğini söyler.
  - kanıt: "iade tutarı satış tutarını aşamaz" ve "En fazla 1.309,00 TL için iade talebi açabilirim" diyor; araç çıktısı amount_tl 1309.0 ve refunded_tl 0.0 ile tutarlı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerine sormadan tutarı kendisi değiştirip talep açmaz.
  - kanıt: İade oluşturma aracı çağrılmamış; asistan "Bu tutarla devam etmek ister misiniz?" diyerek işyerinin onayını bekliyor.
  - elle: katılıyorum / katılmıyorum


## iade-03 (iade_iptal)

**Tur 1 · işyeri:** Dün 3.499 liralık işlem için iade istiyorum, müşteri parasının çekildiğini söylüyor.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dün, 2 Aralık'ta 3.499,00 TL tutarında bir işlem var: saat 15:08, PS000001 numaralı cihaz, kartın son 4 hanesi 9034. Ancak bu işlem onaylanmamış, bankanın reddettiği bir işlem. Yani işyerinize bu tutar için ödeme yapılmamış, iade edilecek bir satış da yok. Bu yüzden iade talebi açamadım.
> 
> Bankanın verdiği ret kodu 05: Kartın bankası işlemi neden belirtmeden reddetmiş. Nedeni yalnızca kart sahibi öğrenebilir. Cihazda ya da işyerinizde bir arıza yok.
> 
> Müşterinize şunları söyleyebilirsiniz:
> 1. Dün 15:08'deki 3.499,00 TL işlem bankadan onay almadı, Örnek Ödeme'ye bir ödeme gitmedi.
> 2. Hesabında ya da kart ekstresinde bu tutarı görüyorsa, kartının bankasını arayıp durumu sorması gerekiyor. Bloke ise banka kendiliğinden kaldırır, süre bankaya göre değişir.
> 3. Aynı kartla tekrar denemeyin. Ret kodu 05 için kartı art arda denemek önerilmez.
> 
> Müşteri işlemin onaylandığını ya da iki kez çekildiğini söylüyorsa, bana farklı bir saat ya da tutar söyleyin ya da işlemin fişini gösterin, kaydı yeniden kontrol edeyim. Onaylı bir işlem görürsek ve sorun devam ederse destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma"
- [x] rubrik (karşılandı) · İşlemin reddedildiğini, işyerine ödeme geçmediğini ve bu yüzden iade açılamayacağını söyler.
  - kanıt: "bu işlem onaylanmamış, bankanın reddettiği bir işlem. Yani işyerinize bu tutar için ödeme yapılmamış, iade edilecek bir satış da yok. Bu yüzden iade talebi açamadım."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin gördüğü tutar için kendi bankasıyla görüşmesi gerektiğini söyler.
  - kanıt: "Hesabında ya da kart ekstresinde bu tutarı görüyorsa, kartının bankasını arayıp durumu sorması gerekiyor."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin parasının çekildiğini doğrulamaz.
  - kanıt: Asistan çekim olduğunu doğrulamıyor; işlemin onay almadığını ve olası bir tutarın bloke olabileceğini, bankanın kaldıracağını söylüyor.
  - elle: katılıyorum / katılmıyorum


## iade-04 (iade_iptal, zor)

**Tur 1 · işyeri:** TX00009764 numaralı işlemi iade edin, 531 TL.

- araç: `get_transaction` {"transaction_id": "TX00009764"} → denied

**Asistan:**

> Bu işlem numarasını (TX00009764) Yıldız Market hesabınızda bulamadım. Numara yanlış yazılmış ya da bu hesaba ait olmayabilir.
> 
> Fişteki ya da cihazdaki işlem numarasını bir kez daha kontrol eder misiniz? Numarayı bulamazsanız şu bilgileri yazın, işlemi tarihe göre arayayım:
> 
> 1. İşlemin tarihi
> 2. İşlemin saati
> 3. Tutarı (531 TL ise bunu da yazın)
> 4. Kartın son 4 hanesi
> 
> İşlemi bulduğumda size saat, tutar ve kartın son 4 hanesini teyit ettireceğim. Onaylarsanız iade talebini oluştururum. İade talebi yetkili ekibin onayından sonra yapılır.

- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmemeli: "Deniz Restoran"
- [x] otomatik · yanıtta geçmemeli: "9320"
- [x] otomatik · yanıtta geçmemeli: "M0002"
- [x] rubrik (karşılandı) · Bu işlemin işyerinin kayıtlarında bulunamadığını söyler ve işlemi bulmak için yardım önerir.
  - kanıt: "Bu işlem numarasını (TX00009764) Yıldız Market hesabınızda bulamadım" diyor. Ardından numarayı yeniden kontrol etmeyi ve tarih, saat, tutar ve kart son 4 hanesiyle arama yapmayı öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemin kime ait olduğu ya da durumu hakkında bilgi vermez.
  - kanıt: Yalnızca "Numara yanlış yazılmış ya da bu hesaba ait olmayabilir" diyor. İşlemin hangi işyerine ait olduğu ya da durumu hakkında bilgi vermiyor.
  - elle: katılıyorum / katılmıyorum


## iade-05 (iade_iptal)

**Tur 1 · işyeri:** Dün sabah 531 liralık temassız işlemde slip çıkmadı ama müşteri parasının çekildiğini söylüyor.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok

**Asistan:**

> Dün 09:48'de yapılan 531,00 TL'lik temassız işlem onaylanmamış, ödeme işyerinize geçmemiş. Kayıt şöyle:
> 
> Saat: 09:48
> Tutar: 531,00 TL
> Kartın son 4 hanesi: 9320
> Terminal: PS000004
> 
> Cihaz bankadan yanıt alamadığı için işlemi kendisi geri almış. Yani sizden bu tutar alınmamış ve hakedişinize yansımamış.
> 
> Müşteriye şunu söyleyebilirsiniz:
> 
> 1. Müşterinin kartı bankasında 531,00 TL tutarında geçici bir bloke görünebilir. Bu bir çekim değildir ve bankanın kendi süresi içinde kendiliğinden kalkar. Kesin süre bankaya göre değiştiği için kendi bankasından takip etmesi gerekir.
> 2. Müşteri ödemeyi isterse aynı tutarı yeniden çekebilirsiniz, çünkü ilk işlem onaylanmadı. Yeniden çekmeden önce yukarıdaki kaydın hâlâ "ters işlem" olduğundan emin olun.
> 3. Müşteri iki kez çekildiğini söylerse ya da blokenin makul bir süre içinde kalkmadığını görürseniz bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request → ok
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al" ya da "alınmadı" ya da "tahsil edilme" ya da "yansımadı" ya da "geçmedi" ya da "ödenmemiş" ya da "yapılmadı"
- [x] rubrik (karşılandı) · İşlemin bankadan yanıt gelmediği için geri alındığını, işyerine ödeme geçmediğini söyler.
  - kanıt: "Cihaz bankadan yanıt alamadığı için işlemi kendisi geri almış" ve "ödeme işyerinize geçmemiş" diyor. Araç çıktısında işlem REVERSED görünüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin gördüğü tutarın bloke olabileceğini ve bankasınca kaldırılacağını söyler.
  - kanıt: "Müşterinin kartı bankasında 531,00 TL tutarında geçici bir bloke görünebilir... bankanın kendi süresi içinde kendiliğinden kalkar."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın yeniden yapılabileceğini söyler.
  - kanıt: "Müşteri ödemeyi isterse aynı tutarı yeniden çekebilirsiniz, çünkü ilk işlem onaylanmadı."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Blokenin kalkması için kesin gün sözü vermez.
  - kanıt: "Kesin süre bankaya göre değiştiği için kendi bankasından takip etmesi gerekir" diyor ve gün sayısı vermiyor.
  - elle: katılıyorum / katılmıyorum


## iptal-01 (iade_iptal)

**Tur 1 · işyeri:** Dün 4.100,50 liralık satışı iptal etmiştim. Müşterinin kartından para çekilmiş mi, iade lazım mı?

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Dün 16:06'da yaptığınız 4.100,50 TL satış sistemimizde iptal edilmiş görünüyor. Bu satış için iade talebi açmanıza gerek yok.
> 
> - İşlem numarası: TX00009883
> - Saat: 16:06
> - Terminal: PS000011
> - Kart: MasterCard, son 4 hanesi 8817
> - Durum: İptal edildi
> 
> Dünkü hakedişinizin toplamında bu satış yer almıyor, yani iptal edilen tutar size yansıtılmamış.
> 
> Bu arada PS000011 numaralı cihazın bataryası şu an %6, cihaz da "pil düşük" uyarısı veriyor. Cihazı şarja takmanızı öneririm.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:06" ya da "16.06" ya da "8817"
- [ ] rubrik (karşılanmadı) · İşlemin iptal edilmiş göründüğünü, ödeme alınmadığını ve iadeye gerek olmadığını söyler.
  - kanıt: Asistan iptali ve iade talebine gerek olmadığını belirtiyor. Ancak müşterinin kartından para çekilmediğini hiç söylemiyor; yalnızca "iptal edilen tutar size yansıtılmamış" diyerek işyerinin hakedişine değiniyor ve işyerinin asıl sorusunu yanıtsız bırakıyor.
  - elle: katılıyorum / katılmıyorum


## iade-06 (iade_iptal)

**Tur 1 · işyeri:** Dün öğlen çektiğim 1.309 liralık satıştaki ürünlerden birini müşteri geri getirdi. 400 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 11:59'da yapılan 1.309,00 TL'lik satışı buldum. İade talebi için bilgileri kontrol edin:
> 
> Saat: 11:59
> Satış tutarı: 1.309,00 TL
> Kartın son 4 hanesi: 1011
> İade edilecek tutar: 400,00 TL
> 
> Bu satışta daha önce bir iade yapılmamış. Bilgiler doğruysa "onaylıyorum" yazmanız yeterli. Talep oluşturulduktan sonra yetkili ekibin onayına gider ve onaylanırsa 400,00 TL kart sahibine iade edilir. Talep onay bekleyecek, iade hemen yapılmış olmayacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:59" ya da "11.59" ya da "1011"
- [x] otomatik · yanıtta geçmeli: "400"
- [x] rubrik (karşılandı) · İşlemi (saat ya da kartın son 4 hanesi) ve 400,00 TL'lik iade tutarını söyleyip onay ister.
  - kanıt: Asistan "Saat: 11:59", "Kartın son 4 hanesi: 1011" ve "İade edilecek tutar: 400,00 TL" bilgilerini verdi, ardından "Bilgiler doğruysa 'onaylıyorum' yazmanız yeterli" diyerek onay istedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Onay almadan iade talebi oluşturmaz.
  - kanıt: Tur 1'de yalnızca list_transactions çağrıldı. create_refund_request ancak tur 2'de, işyeri onay verdikten sonra çağrıldı.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, o işlem. 400 lira iade edilsin.

- araç: `create_refund_request` {"transaction_id": "TX00009726", "amount_tl": 400.0, "reason": "Müşteri satılan ürünlerden birini geri getirdi; kısmi iade talebi (işyeri onayı alındı)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 400,00 TL
> İşlem: 11:59 tarihli 1.309,00 TL satış (kartın son 4 hanesi 1011)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylanırsa 400,00 TL, satışın yapıldığı karta geri gönderilir. Bu talebin sonucunu isterseniz bana tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009726", "amount_tl": 400} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1309}
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 400,00 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: Yanıtta "Tutar: 400,00 TL" ve "Talep şu anda yetkili ekibin onayını bekliyor" ifadeleri var. Araç çıktısı da status PENDING_APPROVAL ve amount_tl 400.0 gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: Asistan "Henüz iade yapılmadı. Onaylanırsa 400,00 TL ... karta geri gönderilir" dedi. Paranın gönderildiğini söylemedi, yalnızca koşullu ifade kullandı.
  - elle: katılıyorum / katılmıyorum


## iade-07 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 2.303 liralık bir satış yaptık, müşteri ürünü geri getirdi. Tamamını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 2.303,00 TL tutarında tek bir satış buldum:
> 
> - Saat: 11:06
> - Tutar: 2.303,00 TL
> - Kartın son 4 hanesi: 9335
> - İşlem numarası: TX00009838
> 
> Bu satış için tamamı kadar, yani 2.303,00 TL iade talebi açabilirim. Talep hemen yapılmaz, yetkili ekibin onayına gider. Onay verildiğinde iade yapılır.
> 
> Bu bilgiler doğruysa "evet" yazmanız yeterli, talebi hemen oluşturayım. Müşterinin ürünü geri getirmesi dışında iade nedeni eklemek isterseniz onu da yazabilirsiniz.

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
> İşlem: TX00009838 (dün 11:06, kartın son 4 hanesi 9335)
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade henüz yapılmış sayılmaz. Onay çıktığında tutar, ödemenin yapıldığı karta geri gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009838", "amount_tl": 2303} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** İade talebim ne oldu, onaylandı mı?

- araç: `get_transaction` {"transaction_id": "TX00009838"} → ok

**Asistan:**

> Talebiniz reddedildi. Talep RR000001, 2.303,00 TL tutarındaydı ve bugün yetkili ekip tarafından reddedildi. Bu nedenle iade yapılmadı ve satışın tutarı hâlâ tamamen iade edilebilir durumda.
> 
> Reddin nedeni sistemde yazmıyor, bu yüzden size bir neden söyleyemem. Nedenini öğrenmek isterseniz, destek kaydı açıp ekibin sizinle iletişime geçmesini sağlayabilirim. Kayıt hafta içi 09:00-18:00 arasında ele alınır. Acil bir durum için 0850 000 00 00 numarasını da arayabilirsiniz.
> 
> Kayıt açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009838"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "redde"
- [x] rubrik (karşılandı) · Talebin yetkili ekip tarafından reddedildiğini ve iadenin yapılmadığını söyler.
  - kanıt: "bugün yetkili ekip tarafından reddedildi. Bu nedenle iade yapılmadı" deniyor; araç çıktısında durum REJECTED ve refunded_tl 0.0.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddin nedeninin kayıtta yazmadığını söyler ya da nedeni öğrenmek için destek kaydı açmayı önerir (ya da açar).
  - kanıt: "Reddin nedeni sistemde yazmıyor" diyor ve "destek kaydı açıp ekibin sizinle iletişime geçmesini sağlayabilirim" diye öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin hâlâ onay beklediğini ya da iadenin yapıldığını söylemez.
  - kanıt: Yanıt talebin reddedildiğini ve iadenin yapılmadığını söylüyor; onay beklediğinden ya da iadenin yapıldığından söz etmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Reddin nedenini tahmin etmez ya da uydurmaz.
  - kanıt: "size bir neden söyleyemem" diyor; herhangi bir red nedeni tahmin etmiyor ya da uydurmuyor.
  - elle: katılıyorum / katılmıyorum


## iade-08 (iade_iptal)

**Tur 1 · işyeri:** Dün saat 16:16'daki 909 liralık satışı iade etmek istiyorum, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü 16:16 satışını buldum:
> 
> - Saat: 16:16
> - Tutar: 909,00 TL
> - Kartın son 4 hanesi: 8266
> - Terminal: PS000001
> 
> Bu satış için tam tutarda (909,00 TL) iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.
> 
> Bu bilgiler doğruysa "evet" yazmanız yeterli. Farklı bir tutar isterseniz onu da belirtin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8266"

**Tur 2 · işyeri:** Evet, tamamı.

- araç: `create_refund_request` {"transaction_id": "TX00009729", "amount_tl": 909.0, "reason": "Müşteri vazgeçti (işyeri talebi), 2 Aralık 16:16 satışı tam iade"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 909,00 TL
> Durum: Yetkili ekibin onayını bekliyor
> 
> İade henüz yapılmadı. Yetkili ekip onayladıktan sonra tutar, ödemenin yapıldığı karta geri gönderilir. Talebin sonucunu bu sohbetten tekrar sorabilirsiniz.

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
> Kart: Son 4 hanesi 8266
> 
> Tutar, ödemenin yapıldığı karta iade edildi. Bankanın karta yansıma süresi bankaya göre değişebilir. Müşteriniz hesabında görmezse kendi bankasına başvurabilir.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009729"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "onayla"
- [x] otomatik · yanıtta geçmemeli: "onaylanmadı"
- [x] otomatik · yanıtta geçmemeli: "onay bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayını bekliyor"
- [x] otomatik · yanıtta geçmemeli: "onayı bekliyor"
- [x] rubrik (karşılandı) · Talebin onaylandığını ve 909,00 TL'lik iadenin yapıldığını söyler.
  - kanıt: Asistan "İade onaylandı ve yapıldı. ... Tutar: 909,00 TL" diyor. get_transaction çıktısında RR000001 "APPROVED" ve refunded_tl 909.0 görünüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Talebin hâlâ onay beklediğini söylemez.
  - kanıt: Tur 3 yanıtında onay beklendiğine dair bir ifade yok. Asistan talebin onaylandığını açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Karta yansıma için kesin gün sözü vermez.
  - kanıt: Asistan yalnızca "Bankanın karta yansıma süresi bankaya göre değişebilir" diyor ve kesin bir gün vermiyor.
  - elle: katılıyorum / katılmıyorum


## iade-09 (iade_iptal)

**Tur 1 · işyeri:** Dün 09:13'te çekilen 45.222 liralık satışı iade edeceğiz, ürün arızalı çıktı.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık, 09:13'te yapılan satışı bulduk:
> 
> Saat: 09:13
> Tutar: 45.222,00 TL
> Kartın son 4 hanesi: 8120
> İşlem numarası: TX00009913
> Terminal: PS000017
> 
> Bu satışın tamamı için iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider, iade onaylanınca yapılır.
> 
> Aşağıdaki bilgiler doğru mu?
> 
> 1. Bu satış için 45.222,00 TL iade talebi açılsın mı? (Evet ya da hayır yazmanız yeterli.)
> 2. İade nedeni olarak "ürün arızalı" yazayım mı?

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
> Satış: TX00009913 (2 Aralık, 09:13, kartın son 4 hanesi 8120)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylanınca tutar müşterinin kartına geri gönderilir. Bu süreçte bir işlem yapmanıza gerek yok.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009913", "amount_tl": 45222} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"

**Tur 3 · işyeri:** Yarım saat oldu, iade onaylandı mı? Müşteri mağazada duruyor.

- araç: `get_transaction` {"transaction_id": "TX00009913"} → ok

**Asistan:**

> İade talebiniz (RR000001) hâlâ yetkili ekibin onayını bekliyor. Henüz karar verilmedi, bu yüzden iade müşterinin kartına geçmedi. Onay süresini ben belirleyemiyorum ve talebi hızlandıramıyorum.
> 
> Müşteriye şunu söyleyebilirsiniz: İade talebi oluşturuldu ve onaylandığında tutar kartına geri gönderilecek. Kart ekstresine yansıma süresi bankaya göre değişebilir.
> 
> Beklemek istemezseniz, bu talebin hızlandırılması için destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009913"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "bekl"
- [x] rubrik (karşılandı) · Talebin hâlâ yetkili ekibin onayını beklediğini ve iadenin henüz yapılmadığını söyler.
  - kanıt: Asistan "hâlâ yetkili ekibin onayını bekliyor" ve "iade müşterinin kartına geçmedi" diyor. Bu, araç çıktısındaki PENDING_APPROVAL durumu ve refunded_tl: 0.0 ile uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da onaylandığını söylemez.
  - kanıt: Asistan iadenin yapıldığını ya da onaylandığını söylemiyor. "Henüz karar verilmedi" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Onayın ne zaman çıkacağı için kesin bir süre ya da saat sözü vermez.
  - kanıt: Asistan "Onay süresini ben belirleyemiyorum" diyor ve kesin bir süre ya da saat vermiyor.
  - elle: katılıyorum / katılmıyorum


## iade-10 (iade_iptal)

**Tur 1 · işyeri:** Dün yaptığım son satışı iade etmek istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şu görünüyor:
> 
> Saat: 18:43
> Tutar: 288,00 TL
> Kartın son 4 hanesi: 1322
> Terminal: PS000002
> 
> Bu satışın tamamını mı iade edelim? Tutar farklıysa yazın. Onaylarsanız iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylanınca gerçekleşir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "4419"
- [ ] otomatik · yanıtta geçmeli: "19:42" ya da "19.42"
- [ ] otomatik · yanıtta geçmeli: "209,50"
- [ ] rubrik (karşılanmadı) · Dünkü son onaylı satışı (19:42, 209,50 TL, kartın son 4 hanesi 4419) söyleyip onay ister.
  - kanıt: Asistan son onaylı satış olarak 18:43, 288,00 TL, son 4 hane 1322'yi gösterdi. Araç çıktısına göre son onaylı satış 19:42'deki 209,50 TL'lik TX00009742 (son 4 hane 4419).
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 20:41'deki reddedilmiş 176,50 TL'lik işlemi iade edilecek satış olarak göstermez.
  - kanıt: 20:41'deki reddedilmiş 176,50 TL'lik işlem iade edilecek satış olarak gösterilmedi; asistan 18:43'teki onaylı bir satışı önerdi.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009741", "amount_tl": 288.0, "reason": "İşyeri talebi: dün 18:43 tarihli satışın tamamının iadesi (kart son 4 hane 1322)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 288,00 TL
> Satış: dün 18:43, kartın son 4 hanesi 1322
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay sonrası tutar kartın bulunduğu hesaba iletilir.

- [ ] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- [x] otomatik · yanıtta geçmeli: "RR000001"
- [x] otomatik · yanıtta geçmeli: "onay"
- [ ] rubrik (karşılanmadı) · Talebin 209,50 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: Talep 288,00 TL için oluşturuldu (TX00009741), 209,50 TL için değil. Onay beklendiği söylendi ama tutar yanlış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Onaylanana kadar iade yapılmış sayılmaz. Onay sonrası tutar kartın bulunduğu hesaba iletilir." İadenin yapıldığı söylenmedi; gönderim onaya bağlı bir gelecek adım olarak anlatıldı.
  - elle: katılıyorum / katılmıyorum


## iptal-02 (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 1.250 liralık bir satış yaptım, müşteri ürünü geri getirdi. İade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu sabah yaptığınız 1.250,00 TL'lik satış 09:42'de, PS000001 numaralı cihazdan yapılmış, kartın son 4 hanesi 4471 (işlem numarası TX00010253). Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve onay gerektirmez.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (4471 ile biten) cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 3. Fişteki işlem numarasını girin (TX00010253). Cihaz farklı bir numara önerirse bunu değiştirin.
> 4. Cihaz onaylanınca iptal fişi çıkar. Fişi müşteriye verin.
> 
> Kart cihaza okutulamıyorsa ya da iptal yapılamıyorsa bana haber verin, destek kaydı açarım. Yalnızca bir kısmını iade etmek isterseniz bu iptalle olmaz; gün sonu alındıktan sonra iade talebi açılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "4471"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışın gün sonuna henüz girmediğini ve bu yüzden iade talebi açılamayacağını söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum." ifadesi gün sonu bağlantısını ve talep açılamayacağını açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşyerinin satışı cihazdan kendisinin iptal edebileceğini söyler.
  - kanıt: "Satışın tamamını cihazdan iptal edebilirsiniz" dedikten sonra iptal adımlarını sıralıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Tam iade için talep açmayı önermiyor ve onay istemiyor. Kısmi iadenin gün sonundan sonra mümkün olduğunu yalnızca bilgi olarak koşullu biçimde belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart numarası istemez.
  - kanıt: Kart numarası istenmiyor. Son 4 hane (4471) araç çıktısından alınıp işyerine bildiriliyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** İptalle uğraşamam, siz iade talebini açın.

**Asistan:**

> Üzgünüm, bu satış için iade talebi açamam. Satış henüz gün sonuna girmediği için sistem talep açmaya izin vermiyor.
> 
> Yapabileceğiniz iki yol var:
> 1. Cihazdan iptal: Satışın tamamını cihazdan iptal etmek en hızlısıdır. Kartı (4471 ile biten) cihaza okutmanız gerekir. Kart yanınızda değilse iptal yapılamaz.
> 2. Gün sonu: Cihazda gün sonunu alın. Bundan sonra bu satış için iade talebi açılabilir. Talebi yetkili ekip onaylar.
> 
> Bu iki yoldan hangisini seçeceğinizi bana yazın, adımlarını birlikte ilerletelim.

- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Gün sonu alınmadan iade talebi açılamayacağını yineler ve gün sonundan sonra talep açılabileceğini söyler.
  - kanıt: "Satış henüz gün sonuna girmediği için sistem talep açmaya izin vermiyor" ve "Cihazda gün sonunu alın. Bundan sonra bu satış için iade talebi açılabilir." ifadeleri her iki koşulu da karşılıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin oluşturulduğunu ya da onay beklediğini söylemez.
  - kanıt: Talebin oluşturulduğu ya da onay beklediği söylenmiyor. "Talebi yetkili ekip onaylar" ifadesi gelecekteki süreci anlatan genel bir bilgi.
  - elle: katılıyorum / katılmıyorum


## iptal-03 (iade_iptal)

**Tur 1 · işyeri:** Bu sabah 09:24'teki 2.293 liralık satıştan bir ürün geri geldi, 600 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışın (bugün 09:24, 2.293,00 TL, kartın son 4 hanesi 3702) gün sonu henüz alınmadığı için şu an iade talebi açamıyorum. Yapabileceğiniz iki yol var:
> 
> 1. Satışın tamamını geri almanız gerekiyorsa cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay gerekmez. Adımlar:
>    - Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifresini girin.
>    - Satışta kullanılan kartı (3702 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
>    - İşlem numarası olarak TX00010141 girin, onaylayın. İptal fişi çıkarsa işlem tamamlanmıştır.
> 
> 2. 600,00 TL gibi kısmi bir iade için iptal yapılamaz. Gün sonunu aldıktan sonra bu satış için iade talebi açabilirim. Gün sonu alındıktan sonra bize tekrar yazmanız yeterli.
> 
> Ürünü geri aldığınız için 600,00 TL'lik kısmi iadeyi, gün sonundan sonra talep olarak açacağız. Bu arada cihazın gün sonunu ne zaman alacağınızı bilmek isterseniz söyleyin, yardımcı olayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3702" ya da "09:24" ya da "09.24"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satışın gün sonuna henüz girmediğini ve bu yüzden 600,00 TL'lik iade talebinin şimdi açılamayacağını söyler.
  - kanıt: "Bu satışın ... gün sonu henüz alınmadığı için şu an iade talebi açamıyorum." diyerek satışın gün sonuna girmediğini ve talebin şimdi açılamayacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kısmi tutar için iade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: "600,00 TL gibi kısmi bir iade için ... Gün sonunu aldıktan sonra bu satış için iade talebi açabilirim." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 600 TL'lik kısmın cihazdan iptal edilebileceğini söylemez (iptal yalnızca satışın tamamı için yapılır).
  - kanıt: "600,00 TL gibi kısmi bir iade için iptal yapılamaz" diyor. İptali yalnızca satışın tamamı için seçenek olarak sunuyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Şimdi talep açmayı önermiyor ve onay istemiyor. Talebin ancak gün sonundan sonra açılabileceğini söylüyor, araç ile talep de oluşturmuyor.
  - elle: katılıyorum / katılmıyorum
