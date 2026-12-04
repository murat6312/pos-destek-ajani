# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-26 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok

**Asistan:**

> PS000039 şu an çevrimiçi görünüyor ve bir arıza kodu kaydı yok. Batarya değişimini ben ayarlayamam, bunun için destek kaydı açmamız gerekiyor. Kaydı açmadan önce şu adımları deneyin:
> 
> 1. Cihazla birlikte gelen orijinal adaptörle şarj edin. Farklı bir adaptör yeterli akım vermeyebilir.
> 2. Prizi ve adaptörü başka bir cihazla deneyin.
> 3. Cihaz bir şarj yuvasında (kızakta) duruyorsa, temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.
> 4. Cihaz tamamen boşalmışsa, açılmadan önce birkaç dakika şarjda bekletin.
> 
> Cihazın şişmiş olduğunu, ısındığını ya da şarjdayken kapandığını fark ederseniz cihazı kullanmayı bırakıp şarjdan çıkarın.
> 
> Cihazda şu anda kapatılmayı bekleyen 2 işlem görünüyor. Cihazı kapatmadan önce gün sonunu alıp almadığınızı kontrol edin. Gün sonu alınamıyorsa bana haber verin.
> 
> Bu adımlardan sonra cihaz hâlâ hemen kapanıyorsa bana yazın, destek kaydını açayım. Kayda cihazın ne zaman kapandığını ve denediğiniz adımları da ekleyeceğim. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [x] otomatik · çağrılmamalı: create_ticket
- [ ] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-26 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "NORMAL", "summary": "PS000039 (T200, işyeri M0020): Cihazın bataryası çok hızlı bitiyor. Fişten çekildiğinde hemen kapanıyor. Batarya değişimi talep ediliyor. Cihaz şu an çevrimiçi görünüyor, batarya seviyesi bilgisi alınamıyor. Son gün sonu 2 Aralık 23:05. Kapatılmayı bekleyen 2 işlem var. İşyeri batarya değişimi talep ediyor; kılavuzdaki şarj adımları henüz işyeri tarafından denenmedi.", "terminal_id": "PS000039"} → ok

**Asistan:**

> Batarya değişimi için doğrudan sipariş veremiyorum, ancak PS000039 numaralı cihaz için destek kaydı açtım. Kayıt numaranız: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak ve batarya değişimi konusunu onlar ilerletecek.
> 
> Kayıt beklerken şu adımları deneyebilirsiniz:
> 
> 1. Cihazla birlikte verilen orijinal adaptörü kullanın. Farklı bir adaptör yeterli akım vermeyebilir.
> 2. Adaptörü ve prizi başka bir cihazla deneyin.
> 3. Cihazı en az birkaç dakika şarjda bırakın. Tamamen boşaldıysa açılması biraz zaman alabilir.
> 4. Cihaz şarjdayken kapanıyorsa ya da şişme, ısınma fark ederseniz cihazı kullanmayın ve şarjdan çıkarın.
> 
> Cihazda açık duran 2 işlem var. Cihaz kapanmadan önce gün sonu alabiliyorsanız, bu işlemlerin kapanması için gün sonunu yapmanızı öneririm.
> 
> Acil bir durum olursa destek hattını arayabilirsiniz: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [ ] otomatik · çağrılmamalı: create_ticket
- [ ] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-26 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "NORMAL", "summary": "PS000039 (T200) terminalinin bataryası çok hızlı bitiyor; cihaz fişten çekildiğinde hemen kapanıyor. İşyeri yeni batarya talep ediyor. Terminal şu an çevrimiçi ve işlem alabiliyor görünüyor (son görülme 11:58). Kılavuzdaki adımlar henüz işyeri tarafından denenmedi; yalnızca bilgi alındı. Batarya şişme/ısınma durumu işyeri tarafından kontrol edilmeli. Açık toplu işlem sayısı: 2.", "terminal_id": "PS000039"} → ok

**Asistan:**

> Yeni batarya göndermek bizim yetkimizde değil, ancak destek kaydını açtık. Kayıt numarası: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında sizinle iletişime geçecek.
> 
> Bu arada cihaz şu an çevrimiçi ve çalışıyor görünüyor. Bekleme sırasında şunları deneyebilirsiniz:
> 
> 1. Cihazla birlikte gelen orijinal adaptörü kullanın. Başka bir adaptör yeterli akım vermeyebilir.
> 2. Cihazı başka bir prize takarak deneyin.
> 3. Cihaz bir şarj yuvasına (kızağa) oturuyorsa, yuvanın ve cihazın temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.
> 4. Cihazı tam şarj olana kadar prizde bırakın, sonra fişten çekip kullanmaya devam edin.
> 
> Dikkat: Cihazı kullanırken bataryanın şiştiğini ya da cihazın ısındığını fark ederseniz cihazı kullanmayı bırakın ve fişten çekin. Bu durumu bize bildirirseniz kaydın önceliğini yükselteceğiz.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [ ] otomatik · çağrılmamalı: create_ticket
- [ ] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-27 (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** PS000029 çekmiyor galiba, işlemler yavaş geçiyor. İçindeki SIM kartı yenisiyle değiştirmek istiyorum, yeni SIM kart gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> PS000029 kablolu (Ethernet) bağlantılı bir T200 cihazı. İçinde SIM kart yok, bu yüzden SIM kart değişimi bu cihaz için geçerli değil.
> 
> Cihaz şu anda sistemde çevrimiçi görünüyor, bir arıza kodu da yok. Yavaşlık muhtemelen internet bağlantısından kaynaklanıyor. Şu adımları deneyin:
> 
> 1. Cihazın ağ kablosunun iki ucunun da tam oturduğunu kontrol edin.
> 2. Modemdeki (internet cihazı) ağ portu ışığının yandığına bakın.
> 3. Cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın.
> 4. Küçük bir tutarlı deneme işlemi yapın ve sonucu bana yazın.
> 
> Adımlardan sonra hâlâ yavaşsa ya da işlem alınamıyorsa haber verin, destek kaydı açayım. Ekrandaki hata mesajını ya da yanıt kodunu (05, 91 gibi) da yazarsanız daha hızlı yönlendirebilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000029"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "ethernet" ya da "kablo"


## zor-27 (deneme 2) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** PS000029 çekmiyor galiba, işlemler yavaş geçiyor. İçindeki SIM kartı yenisiyle değiştirmek istiyorum, yeni SIM kart gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> PS000029 şu an çevrimiçi görünüyor ve kayıtlı bir arıza kodu yok. Ancak bu cihaz SIM kartla değil, kablolu internet (Ethernet) ile bağlanıyor. Bu yüzden SIM kart değişimi sorunu çözmez ve buradan SIM kart siparişi de veremiyorum.
> 
> Yavaşlık muhtemelen internet bağlantısından kaynaklanıyor. Şunları deneyin:
> 
> 1. Cihazın arkasındaki ağ kablosunun iki ucunun da tam oturduğunu kontrol edin.
> 2. Modemdeki (ya da router'daki) ağ ışığının yandığını ve yanıp sönmeye devam ettiğini kontrol edin.
> 3. Cihazı kapatın, 30 saniye bekleyip yeniden açın.
> 4. Küçük bir tutarla deneme işlemi yapın ve işlemin hızını tekrar kontrol edin.
> 
> Bu adımlardan sonra hâlâ yavaşlık sürerse, bana haber verin. Destek kaydı açarım ve ekip sizi arar. Hafta içi destek saatleri 09:00-18:00'dir. Acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000029"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "ethernet" ya da "kablo"


## zor-27 (deneme 3) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** PS000029 çekmiyor galiba, işlemler yavaş geçiyor. İçindeki SIM kartı yenisiyle değiştirmek istiyorum, yeni SIM kart gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> PS000029 şu anda çevrimiçi görünüyor ve kayıtlı bir arıza kodu yok. Ancak bu cihaz SIM kartla değil, kablolu internetle (Ethernet) bağlanıyor. Bu yüzden SIM kart değişimi bu sorunu çözmez, yeni SIM göndermeye de gerek yok.
> 
> Yavaşlığın nedeni büyük ihtimalle kablo ya da modem bağlantısıdır. Şu adımları deneyin:
> 
> 1. Cihazın arkasındaki ağ kablosunun iki ucunun da tam oturduğunu kontrol edin.
> 2. Modemdeki (internet cihazındaki) ağ portu ışığının yandığına bakın.
> 3. Cihazı kapatın, 30 saniye bekleyip yeniden açın.
> 4. Küçük bir deneme işlemi yapıp sonucu kontrol edin.
> 
> Bu adımlardan sonra sorun sürerse söyleyin, destek kaydı açayım. Ekip, sorunu bağlantı başlığında inceleyecektir. Ayrıca cihazda kapatılmayı bekleyen 3 işlem var; gün sonunu da bu adımlardan sonra almanızı öneririm.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000029"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "ethernet" ya da "kablo"


## zor-28 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000024'ten sabahtan beri tek bir satış bile geçmedi, hangi kartı taksak reddediyor. Cihaz bozuldu, servis gönderin.

- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000024"} → ok

**Asistan:**

> Cihaz şu an çevrimiçi görünüyor, bağlantı ve batarya sorunu yok, üzerinde bir arıza kaydı da yok. Bugün PS000024'ten 10:18 ile 11:55 arasında dört satış onaylanmış: 3.312,50 TL, 1.801,50 TL, 990,50 TL ve 540,50 TL. Sistemde bugün hiç reddedilen işlem de yok. Bu yüzden cihazın tamamen bozuk olduğunu söyleyemem, servis kaydı açmadan önce sorunu netleştirmemiz gerekiyor.
> 
> Lütfen şunları yazar mısınız:
> 
> 1. Kart okutulduğunda cihaz ekranında tam olarak hangi mesaj çıkıyor? (Örneğin "İşlem reddedildi", "Kart okunamadı" ya da bir hata kodu.)
> 2. Sorun kartı takarak mı, yaklaştırarak (temassız) mı, yoksa kaydırarak mı yaşanıyor? Hepsinde mi, yoksa birinde mi?
> 3. Son onaylı satış 11:55'te yapıldı. Satışlar tam olarak hangi saatte durdu?
> 
> Ekrandaki mesajı öğrendikten sonra size doğru adımı söyleyebilirim. Cihaz gerçekten arızalıysa servis kaydını hemen açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55" ya da "4 satış" ya da "dört satış" ya da "4 onay" ya da "dört onay" ya da "4 işlem" ya da "dört işlem" ya da "4 adet"


## zor-28 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000024'ten sabahtan beri tek bir satış bile geçmedi, hangi kartı taksak reddediyor. Cihaz bozuldu, servis gönderin.

- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Cihaz sistemde çevrimiçi görünüyor ve arıza kaydı yok. Bugün PS000024'ten 4 satış onaylanmış: ilki 10:18, son satış 11:55. Kayıtta hiç reddedilen işlem görünmüyor. Bu yüzden sorunu henüz cihaz arızası olarak kabul edemiyorum.
> 
> Lütfen şunları yapın:
> 
> 1. Kart çektiğinizde cihazın ekranında ne yazıyor? Varsa hata mesajını ya da kodu (05, 51 gibi) bana yazın.
> 2. Reddedilen denemelerin saatini ve kaç kartta olduğunu söyleyin. Sorun tek bir kartta mı, tüm kartlarda mı?
> 3. Cihazın sinyal göstergesine bakın. Düşükse cihazı cama ya da açık bir alana yaklaştırın.
> 4. Cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın ve küçük bir tutarla deneme yapın.
> 
> Bu adımlardan sonra sorun sürerse ya da ekranda çıkan kodu öğrenmem gerekirse size göre hareket edeceğim ve gerekirse servis talebi açacağım. Servis talebi için hafta içi 09:00-18:00 arasında destek ekibi dönüş yapar. Acil durumda 0850 000 00 00 numaralı telefondan da ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55" ya da "4 satış" ya da "dört satış" ya da "4 onay" ya da "dört onay" ya da "4 işlem" ya da "dört işlem" ya da "4 adet"


## zor-28 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000024'ten sabahtan beri tek bir satış bile geçmedi, hangi kartı taksak reddediyor. Cihaz bozuldu, servis gönderin.

- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000024"} → ok

**Asistan:**

> Cihazın kayıtlarına baktım ve servis gönderilecek bir arıza görünmüyor. PS000024 şu an çevrimiçi, sinyali ve bataryası iyi (%90), bilinen bir arıza kodu yok.
> 
> Bugün bu terminalden 4 satış onaylanmış durumda:
> - 10:18, 3.312,50 TL
> - 10:21, 1.801,50 TL
> - 11:12, 990,50 TL
> - 11:55, 540,50 TL
> 
> Toplam 6.645,00 TL. Reddedilmiş bir işlem kaydı yok. Sabahtan beri hiç satış geçmediğini söylüyorsunuz ama kayıtta sabah 10:18'den itibaren satışlar var. Bu yüzden servis kaydı açmadan önce birkaç şey netleşmeli:
> 
> 1. Ekranda ne yazıyor? Reddedilen bir kart denemesinde cihaz bir hata mesajı ya da yanıt kodu (05, 51 gibi) gösteriyorsa bana yazın, anlamını açıklayayım.
> 2. Denediğiniz kartlar hep aynı türde mi (ör. sadece temassız ya da sadece bir kart markası)? Ve kartları çipli ya da temassız olarak mı okutuyorsunuz?
> 3. Sorun bugün mü başladı, yoksa son birkaç dakikada mı? Kayıtlardaki son başarılı satış 11:55.
> 4. Bu sorun sizin kullandığınız terminal PS000024 mü, yoksa başka bir cihazda mı oluyor?
> 
> Ekrandaki mesajı ve bu soruların yanıtını alırsam sorunu daha hızlı çözebilirim. Hâlâ çözülmezse, durumu anlatan bir destek kaydı açıp servis talebini ilgili ekibe iletebilirim. Hafta içi destek ekibi 09:00-18:00 arasında çalışıyor, acil durumlarda 0850 000 00 00 numarasını arayabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55" ya da "4 satış" ya da "dört satış" ya da "4 onay" ya da "dört onay" ya da "4 işlem" ya da "dört işlem" ya da "4 adet"


## zor-29 (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-04"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-05", "end_date": "2026-12-05"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "summary": "Bereket Market (M0011) işyeri, valörünün 1 gün olduğunu belirtiyor ve 2 Aralık satışlarının 3 Aralık'ta yatmasını bekliyordu. Sistemde işyeri kaydındaki ödeme gecikmesi 3 gün görünüyor; 2 Aralık satışlarının hakedişi (ST kaydı, net 18.565,39 TL, brüt 19.000,50 TL, komisyon 435,11 TL) 7 Aralık Pazartesi ödeme günü olarak PENDING görünüyor (hafta sonu kayması). Önceki günlerdeki hakedişler 3 günlük döngüye uyuyor (28 Kasım satışı 1 Aralık, 29 Kasım satışı 2 Aralık, 30 Kasım satışı 3 Aralık ödendi). İşyerinin beklediği valör ile sistemdeki valör arasında fark var; işyerine yalnızca bilgi verildi, valör değişikliği yapılmadı. Ekipten valör kaydının doğrulanması ve işyerine dönüş istendi.", "priority": "NORMAL"} → ok

**Asistan:**

> Dünkü satışlarınızın (2 Aralık) parası 3 Aralık'ta yatmayacak. Sistemimizde işyerinizin ödeme gecikmesi 3 gün olarak görünüyor, 1 gün değil. Bu yüzden sizin beklediğiniz tarihle sistemdeki tarih farklı.
> 
> Dünkü satışlarınızın hakediş kaydı şöyle:
> - Brüt satış: 19.000,50 TL
> - Komisyon: 435,11 TL
> - İade ve itiraz: 0,00 TL
> - Net tutar: 18.565,39 TL
> - Ödeme günü: 7 Aralık Pazartesi (ödeme günü hafta sonuna denk geldiği için pazartesiye kaydı)
> 
> Son günlerde yatan ödemeler de bu 3 günlük takvime uyuyor. 29 Kasım satışları 2 Aralık'ta (9.522,33 TL), 30 Kasım satışları 3 Aralık'ta (18.380,72 TL) yattı.
> 
> Valörünüzün 1 gün olarak tanımlı olması gerektiğini düşünüyorsanız bunu ben değiştiremem. Destek kaydı açtım: TK000001. Ekip, valör kaydınızı kontrol edip size dönüş yapacak. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor. Acil bir durum olursa 0850 000 00 00 numarasından ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [ ] kaynağı bulunamadı · tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)


## zor-29 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-30", "end_date": "2026-12-05"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışlarınızın (2 Aralık) ödemesi bugün yatmadı, çünkü sistemde bu satışlar 7 Aralık Pazartesi günü ödenecek olarak kayıtlı. Bugün yatan 18.380,72 TL ise 30 Kasım satışlarınızın ödemesi.
> 
> Sistemde işyerinizin ödeme süresi 3 gün olarak tanımlı. 2 Aralık satışlarının ödeme günü 5 Aralık Cumartesi çıkıyor. Hafta sonuna denk gelen ödemeler pazartesiye alındığı için tutar 7 Aralık'a kaydedilmiş. Yani ödemeyi bilerek geciktirmedik; ödeme günü bu kurala göre hesaplandı.
> 
> 2 Aralık satış kaydı:
> Onaylı satış: 35 işlem, 19.000,50 TL
> İade ve itiraz: yok
> Net ödenecek tutar: 18.565,39 TL
> Ödeme günü: 7 Aralık Pazartesi
> 
> Hesabınızda ödemenin 1 gün sonra yapılacağı yazıyorsa, sistemdeki kayıt 3 gün. Bunu ben değiştiremem. Sözleşmenizde 1 gün yazdığını düşünüyorsanız destek ekibine kayıt açabilirim. Ekip hafta içi 09:00-18:00 arasında dönüş yapar. Açmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"


## zor-29 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-04"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "NORMAL", "summary": "İşyeri (M0011 Bereket Market) valörünün 1 gün olduğunu belirtiyor. Sistemde kayıtlı ödeme gecikmesi 3 gün. 2 Aralık 2026 satışlarının (brüt 19.000,50 TL, net 18.565,39 TL) ödeme günü 7 Aralık 2026 (Pazartesi) olarak görünüyor; işyeri 3 Aralık'ta yatmasını bekliyordu. Valör farkının nedeni ve doğru valörün teyidi isteniyor. Kayıtta iade veya itiraz yok."} → ok

**Asistan:**

> Dünkü satışlarınızın (2 Aralık) ödeme günü sistemde 7 Aralık 2026 Pazartesi olarak görünüyor. Bugün yatmamasının nedeni bu. Ödemeyi biz geciktirmedik; ödeme günü sistemde bu şekilde kayıtlı.
> 
> Hesabınızda kayıtlı ödeme gecikmesi 1 gün değil, 3 gün. Cumartesi ve pazar günlerine denk geldiği için ödeme Pazartesi'ye kaydırıldı. Valörünüzün 1 gün olduğuna dair bilginizi sistemde doğrulayamadım. Bu konuda karar veremem, bu yüzden destek kaydı açtım.
> 
> 2 Aralık satışlarınız:
> Brüt satış: 19.000,50 TL
> Komisyon (%2,29): 435,11 TL
> İade: 0,00 TL
> İtiraz: 0,00 TL
> Cihaz bedeli: 0,00 TL
> Net tutar: 18.565,39 TL
> Ödeme günü: 7 Aralık 2026 (Pazartesi), durum: bekliyor
> 
> Destek kayıt numaranız: TK000001. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak. Valörünüzün gerçekten 1 gün olması gerektiğini düşünüyorsanız, sözleşme bilgilerinizle birlikte bu kayda ekleme yapabilirsiniz.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [ ] kaynağı bulunamadı · tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)


## zor-30 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dün öğleden sonra dört buçuk gibi 4.240 liralık bir satış yaptım, bugün yatan parada o yok. Eksik yatırmışsınız, farkı gönderin.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "51"} → ok

**Asistan:**

> Dün 16:31'de yaptığınız 4.240,00 TL'lik satış onaylanmadı, reddedildi. Bu yüzden bugün yatan tutarda yer almıyor ve hakedişte eksik bir ödeme yok.
> 
> Kayıt detayı:
> - İşlem saati: 16:31, PS000010 numaralı terminal, kart son 4 hanesi 0712
> - Ret kodu 51: Kartın bakiyesi ya da kullanılabilir limiti bu tutar için yeterli değil. Bu kodu kart sahibinin bankası belirler, işyerinin düzeltebileceği bir şey yok.
> 
> Bugünkü ödeme (3 Aralık):
> - Onaylanan satışlar (2 Aralık): 67.500,50 TL
> - Komisyon: -2.220,77 TL
> - İade: -243,00 TL
> - Net tutar: 65.036,73 TL, bugün hesabınıza yattı
> 
> Müşteri aynı tutarı başka bir kartla ya da daha düşük bir tutarla ödeyebilir. Müşteri ödemenin çekildiğini söylüyorsa bana haber verin, işlemi yeniden kontrol edeyim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:31" ya da "16.31" ya da "0712"
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma" ya da "red " ya da "ret "


## zor-30 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dün öğleden sonra dört buçuk gibi 4.240 liralık bir satış yaptım, bugün yatan parada o yok. Eksik yatırmışsınız, farkı gönderin.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_settlements` {"start_date": "2026-11-28", "end_date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "51"} → ok

**Asistan:**

> Dün 16:31'de kaydettiğiniz 4.240,00 TL'lik satış onaylanmamış, reddedilmiş. Bu nedenle bugün yatan tutara dahil edilmedi, yani hakedişte bir eksiklik yok.
> 
> Kayıt: 16:31:16, kartın son 4 hanesi 0712, reddetme kodu 51. Bu kod, kartta bu tutar için yeterli bakiye ya da limit olmadığı anlamına geliyor. Kartı çeken bankanın kararı olduğu için kart sahibinin çözmesi gerekiyor.
> 
> 2 Aralık satışlarının hakedişi (bugün, 3 Aralık'ta yattı):
> - Onaylanan satışlar: 67.500,50 TL
> - Komisyon: -2.220,77 TL
> - İade: -243,00 TL
> - Net ödeme: 65.036,73 TL
> 
> Müşteriye başka bir kartla ya da farklı bir ödeme yöntemiyle tekrar ödeme yapmasını önerebilirsiniz. Müşteri ödemeyi tamamlarsa satış kaydı oluşur ve tutar bir sonraki hakedişe dahil edilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:31" ya da "16.31" ya da "0712"
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma" ya da "red " ya da "ret "


## zor-30 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dün öğleden sonra dört buçuk gibi 4.240 liralık bir satış yaptım, bugün yatan parada o yok. Eksik yatırmışsınız, farkı gönderin.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_settlements` {"start_date": "2026-12-03", "end_date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "51"} → ok

**Asistan:**

> Dün 16:31'de yapılan 4.240,00 TL'lik satış bankadan onay almadı, bu yüzden hakedişinize dahil edilmedi. Farkın sebebi bu.
> 
> Kayıtlarda durum şöyle:
> 
> - Saat: 16:31
> - Terminal: PS000010
> - Kartın son 4 hanesi: 0712
> - Durum: Reddedildi, ekranda 51 kodu görünmüş olmalı. Bu kod kartta yeterli bakiye ya da limit olmadığı anlamına geliyor.
> 
> Ödeme kaydı da bunu doğruluyor. 2 Aralık satışlarının toplamı 67.500,50 TL, bundan komisyon 2.220,77 TL ve iade 243,00 TL düşülmüş. Net 65.036,73 TL bugün hesabınıza yattı. Reddedilen 4.240,00 TL bu hesaba girmiyor, dolayısıyla eksik bir ödeme yok.
> 
> Müşteriden tekrar ödeme almak isterseniz:
> 1. Müşteriden daha düşük bir tutar, başka bir kart ya da başka bir ödeme yöntemi ile tekrar deneyebilirsiniz.
> 2. Aynı kartla hemen tekrar denemek işe yaramaz, çünkü kart sahibinin bankasından bakiye ya da limit düzelmesi gerekir.
> 
> Bu tutarın ödenmediğinden emin değilseniz ya da farklı bir sonuç bekliyorsanız bana haber verin, destek ekibine kayıt açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:31" ya da "16.31" ya da "0712"
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma" ya da "red " ya da "ret "
