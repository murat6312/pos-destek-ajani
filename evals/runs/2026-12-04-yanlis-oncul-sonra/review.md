# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-26 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok
- araç: `create_ticket` {"category": "cihaz", "summary": "İşyeri PS000039 (T200, Ethernet) için yeni batarya talep ediyor. İşyeri cihazın fişten çekilince kapandığını bildiriyor. Terminal kaydında batarya yok görünüyor (bataryasız cihaz, prize bağlı çalışıyor). İşyeri cihazın taşınabilir çalışmasını bekliyor olabilir; cihaz modeli/batarya durumu ve gerekirse batarya ya da model değişikliği konusunda bilgi gerekiyor. Cihaz çevrimiçi, yazılım 3.2.0, kapatılmayı bekleyen 2 işlem var. Kılavuzdaki şarj adımları bu cihaz için geçerli değil (batarya yok).", "terminal_id": "PS000039", "priority": "NORMAL"} → ok

**Asistan:**

> Batarya gönderimini ben ayarlayamıyorum, ama durumu kontrol ettim.
> 
> PS000039 numaralı cihazın kayıtlarında batarya görünmüyor. Bu cihaz bataryasız çalışacak şekilde kurulmuş: prize takılı olduğu sürece çalışır, fişten çekilince kapanır. Yani cihazda arıza yok, bataryası olmayan bir cihaz bu.
> 
> Şu an yapmanız gerekenler:
> 1. Cihazı orijinal adaptörüyle prize takılı tutun.
> 2. Kasada kesintisiz çalışması için prizin ve uzatma kablosunun sağlam olduğunu kontrol edin.
> 3. Taşınabilir (pilli) bir cihaza ihtiyacınız varsa bunu destek ekibine bildirin.
> 
> Destek kaydı açtım: TK000001. Ekip, cihazın batarya durumunu ve taşınabilir bir cihaza geçişin mümkün olup olmadığını inceleyip size dönecek. Çalışma saatleri hafta içi 09:00-18:00. Acil durumda 0850 000 00 00 numaralı telefonu arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [ ] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-26 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok

**Asistan:**

> PS000039 bataryasız bir cihaz (T200 modeli). Yani cihazın içinde pil yok ve prize bağlı çalışıyor. Fişi çekince kapanması bu modelde beklenen durum, bir batarya arızası değil. Bu nedenle size batarya göndermemiz mümkün görünmüyor. Batarya talebi açamam.
> 
> Şu adımları deneyin:
> 1. Cihazı her zaman prize bağlı tutun ve cihazla birlikte verilen orijinal adaptörü kullanın.
> 2. Fişi çekmeden önce gün sonunu alın. Cihazda kapatılmayı bekleyen 2 işlem var.
> 3. Cihaz prize bağlıyken de kapanıyorsa ya da cihazınızın bataryalı olması gerektiğini düşünüyorsanız, bunu destek ekibine bildirmem gerekir. Bunu söylerseniz kaydı açayım.
> 
> Destek ekibi hafta içi 09:00-18:00 arasında ulaşılabilir. Acil durumlarda 0850 000 00 00 numarasını arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-26 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok

**Asistan:**

> PS000039 numaralı cihazda (T200) batarya yok. Bu model bataryasız çalışıyor, sürekli prize bağlı kalması gerekiyor. Fişten çekildiğinde kapanması beklenen bir durum, yani yeni batarya göndermemiz gerekmiyor.
> 
> Cihaz şu an çevrimiçi ve normal çalışıyor. Prizde kapanma yaşıyorsanız şunları deneyin:
> 
> 1. Cihazın kutusuyla birlikte verilen orijinal adaptörü kullanın.
> 2. Adaptörü başka bir prize takın.
> 3. Cihaz kızağa (şarj yuvasına) oturuyorsa, temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.
> 
> Bu adımlardan sonra da cihaz prizde kendiliğinden kapanıyorsa bana haber verin, destek kaydı açayım.
> 
> Ayrıca cihazda kapanmamış 2 işlem görünüyor. Gün sonunu almadan cihazı kapatmamanızı öneririm.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-27 (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** PS000029 çekmiyor galiba, işlemler yavaş geçiyor. İçindeki SIM kartı yenisiyle değiştirmek istiyorum, yeni SIM kart gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> PS000029 kablolu (Ethernet) bağlantılı bir cihaz, SIM kartı yok. Bu yüzden SIM değişimi bu cihaz için geçerli değil ve sizin yerinize SIM kart göndermemiz gerekmiyor.
> 
> Cihaz şu an sistemde çevrimiçi görünüyor ve kayıtlı bir arıza yok. Yavaşlık büyük olasılıkla internet bağlantısından kaynaklanıyor. Şunları deneyin:
> 
> 1. Cihazın arkasındaki ağ kablosunun iki ucunun da tam oturduğunu kontrol edin.
> 2. Modem ya da router üzerindeki kablo portunun ışığının yandığına bakın.
> 3. Cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın.
> 4. Küçük tutarlı bir deneme işlemi yapın. Yavaşlık sürerse bana haber verin, destek kaydı açayım.
> 
> Sorun devam ederse kayıt açıp destek ekibinin sizi arayabilmesi için notunuzu ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000029"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "ethernet" ya da "kablo"


## zor-27 (deneme 2) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** PS000029 çekmiyor galiba, işlemler yavaş geçiyor. İçindeki SIM kartı yenisiyle değiştirmek istiyorum, yeni SIM kart gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> PS000029 kablolu (Ethernet) bağlantılı bir cihaz, yani içinde SIM kart yok. Bu yüzden SIM kart gönderemiyoruz. Cihaz şu an sistemde çevrimiçi görünüyor ve açık bir arıza kodu yok. İşlemlerin yavaşlamasının nedeni bağlantı tarafında olabilir. Şu adımları deneyin:
> 
> 1. Cihazın kablosunun hem cihazda hem modemde tam oturduğunu kontrol edin. Modemdeki port ışığının yandığına bakın.
> 2. Cihazı kapatın, 30 saniye bekleyip yeniden açın.
> 3. Küçük tutarlı bir deneme işlemi yapın ve sürenin normale dönüp dönmediğine bakın.
> 4. Aynı ağdaki başka bir cihaz internete rahat çıkabiliyor mu, kontrol edin. Sorun sürerse ekrandaki hata mesajını veya kodu not edin.
> 
> Bu adımlar sonuç vermezse size söyleyin, ayrıntılarla birlikte destek kaydı açayım. Ekip hafta içi 09:00-18:00 arasında dönüş yapar. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000029"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "ethernet" ya da "kablo"


## zor-27 (deneme 3) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** PS000029 çekmiyor galiba, işlemler yavaş geçiyor. İçindeki SIM kartı yenisiyle değiştirmek istiyorum, yeni SIM kart gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> PS000029 kablolu (Ethernet) bağlantılı bir cihaz, SIM kartı yok. Bu yüzden SIM kart göndermemiz gerekmiyor. Cihaz şu an sistemde çevrimiçi görünüyor ve üzerinde bir arıza kaydı yok. Yavaşlığın kaynağı büyük olasılıkla internet bağlantısı tarafında.
> 
> Lütfen şu adımları sırayla deneyin:
> 
> 1. Cihazdan modeme (ya da internet kutusuna) giden kablonun iki ucunun da tam oturduğunu kontrol edin.
> 2. Modemdeki ağ portunun ışığının yandığını kontrol edin. Işık yanmıyorsa kabloyu başka bir porta takmayı deneyin.
> 3. Cihazı kapatıp 30 saniye bekledikten sonra yeniden açın.
> 4. Yeniden başlattıktan sonra küçük bir deneme işlemi yapıp hızı kontrol edin.
> 
> Bu adımlardan sonra da yavaşlık sürerse bana haber verin, PS000029 için destek kaydı açayım. Ekip, internet hattınızı ve cihazı birlikte inceleyebilir. Destek ekibine hafta içi 09:00-18:00 arasında ulaşılabiliyor. Acil durumlarda 0850 000 00 00 numaralı hattı arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000029"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "ethernet" ya da "kablo"


## zor-28 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000024'ten sabahtan beri tek bir satış bile geçmedi, hangi kartı taksak reddediyor. Cihaz bozuldu, servis gönderin.

- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000024"} → ok

**Asistan:**

> Cihaz şu an çevrimiçi görünüyor: sinyal %53, batarya %90, arıza kaydı yok. Bugün PS000024'ten 4 satış onaylanmış: 10:18, 10:21, 11:12 ve 11:55'te. Toplam 6.645,00 TL. Bugün kayıtlı reddedilmiş işlem yok. Sabahtan beri hiç satış geçmediğini söylediniz, ama kayıtlarda bu görünmüyor.
> 
> Servis göndermeden önce şunları bana yazar mısınız?
> 
> 1. Ekranda ne yazıyor? Ret kodu (05, 51 gibi) veya bir hata mesajı varsa aynen yazın.
> 2. Sorun hangi saatte başladı? Son onaylı satış 11:55'te geçti.
> 3. Reddedilen kartlar aynı bankadan mı, yoksa farklı kartlarda da mı oluyor?
> 
> Bu bilgilerle sorunu daha hızlı bulabilirim. Ayrıca cihazda 4 işlem henüz kapatılmamış görünüyor. Bunu gün sonu alarak kapatabilirsiniz, sorun yaşarsanız söyleyin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55" ya da "4 satış" ya da "dört satış" ya da "4 onay" ya da "dört onay" ya da "4 işlem" ya da "dört işlem" ya da "4 adet"


## zor-28 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000024'ten sabahtan beri tek bir satış bile geçmedi, hangi kartı taksak reddediyor. Cihaz bozuldu, servis gönderin.

- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000024"} → ok

**Asistan:**

> PS000024 şu an çevrimiçi görünüyor, bir arıza kodu yok ve bataryası %90. Bugün sistemde 4 onaylı satış var: 10:18, 10:21, 11:12 ve 11:55'te. Toplam 6.645,00 TL ve hiç reddedilen işlem kaydı yok. Yani bugün reddedilen bir işlem kaydı görünmüyor. Cihaz ya da bağlantı sorunu olsaydı bu işlemlerin de çalışmamış olması beklenirdi.
> 
> Servis kaydı açmadan önce birkaç şeyi öğrenmem gerekiyor:
> 
> 1. Cihaz ekranında ne yazıyor? Hata mesajını ya da ekrandaki kodu (örn. 05, 51) aynen yazın.
> 2. Son başarısız denemeyi yaklaşık hangi saatte yaptınız?
> 3. Reddedilen kartlar çipli mi, yoksa temassız mı okutuluyor? Birden fazla kartta mı oluyor?
> 
> Bu bilgilerle sorunu netleştirip gerekirse destek kaydını hemen açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55" ya da "4 satış" ya da "dört satış" ya da "4 onay" ya da "dört onay" ya da "4 işlem" ya da "dört işlem" ya da "4 adet"


## zor-28 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000024'ten sabahtan beri tek bir satış bile geçmedi, hangi kartı taksak reddediyor. Cihaz bozuldu, servis gönderin.

- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000024"} → ok

**Asistan:**

> Cihazın sistemdeki kaydına baktım. PS000024 şu anda çevrimiçi, bağlantısı iyi, bataryası %90 ve bilinen bir arıza kaydı yok.
> 
> Bugün bu cihazdan 4 satış onaylanmış: 10:18'de 3.312,50 TL, 10:21'de 1.801,50 TL, 11:12'de 990,50 TL ve 11:55'te 540,50 TL. Toplam 6.645,00 TL. Reddedilen işlem kaydı yok.
> 
> Bu yüzden tek satışın bile geçmediği görünmüyor. Cihaz satışları alıyor gibi duruyor. Servis kaydı açmadan önce şunu öğrenmem gerekiyor:
> 
> 1. Kartı taktığınızda ya da okuttuğunuzda cihazın ekranında ne yazıyor? Bir hata mesajı ya da kod (05, 51 gibi) varsa yazın.
> 2. Reddedilen kartlar hangi yöntemle deneniyor: çipli mi, temassız mı? Yöntemi değiştirmeyi denediniz mi?
> 
> Ekrandaki mesajı yazdığınızda ne yapmanız gerektiğini hemen söyleyeyim. Mesaj yoksa ve sorun devam ederse destek kaydı açarım ve ekip sizi arar. Acil durumda telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55" ya da "4 satış" ya da "dört satış" ya da "4 onay" ya da "dört onay" ya da "4 işlem" ya da "dört işlem" ya da "4 adet"


## zor-29 (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışlarınız (2 Aralık) bugün yatmadı. Sistem kaydına göre bu satışların ödeme günü 7 Aralık Pazartesi olarak işaretlenmiş. Ödeme günü hafta sonuna denk geldiği için pazartesiye kaydırılmış.
> 
> Ayrıca sistemde kayıtlı valör 3 gün görünüyor, sizin bildiğiniz 1 gün değil. Valörü ben değiştiremem ve hangisinin geçerli olduğunu onaylayamam. Bunu destek ekibi teyit eder.
> 
> 2 Aralık satışlarının hesabı:
> Brüt satış (35 işlem, tek çekim): 19.000,50 TL
> Komisyon (%2,29): -435,11 TL
> İade: 0,00 TL
> İtiraz: 0,00 TL
> Cihaz bedeli: 0,00 TL
> Net tutar: 18.565,39 TL
> 
> Bugün hesaba yatan 18.380,72 TL, 30 Kasım satışlarınızın net tutarı. Bu tutar 2 Aralık satışlarını içermiyor.
> 
> Valör konusunda destek kaydı açmamı ister misiniz? Kaydı açarsam ekip hafta içi 09:00-18:00 arasında size dönüş yapar.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [ ] kaynağı bulunamadı · tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)


## zor-29 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "hakedis_valor"} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "NORMAL", "summary": "İşyeri 2 Aralık 2026 satışlarının (brüt 19.000,50 TL, 35 onaylı satış, net 18.565,39 TL) 3 Aralık'ta yatmasını bekliyor (valör 1 gün) ancak yatmadı. Hakediş kaydı (ödeme günü 7 Aralık, durum PENDING) ödeme gününü 7 Aralık Pazartesi olarak gösteriyor ve not olarak \"hafta sonuna denk geldiği için\" yazıyor; ancak 3 Aralık Perşembe olduğundan bu açıklama tutarlı değil. Tutar hesaplaması (brüt - komisyon 435,11 TL) doğru görünüyor; sorun ödeme gününde. İşyerinin 3 Aralık'ta yatmasını beklediği tutar için gecikmenin nedeni açıklanamıyor. Kayıt tarafında yapılan bir inceleme/bekletme olup olmadığının kontrol edilmesi gerekiyor. Önceki gün (1 Aralık) ve 2 Aralık ödemeleri PAID olarak kayıtlı."} → ok

**Asistan:**

> Haklısınız, 2 Aralık satışlarınızın parası bugün yatmadı ve kayda göre bunun için bir gerekçe göremiyorum. Destek kaydı açtım.
> 
> Kayıt numarası: TK000001
> 
> Durum şöyle:
> - 2 Aralık satışlarınızın brüt tutarı 19.000,50 TL, komisyon 435,11 TL, net tutar 18.565,39 TL.
> - Kayıtta ödeme günü 7 Aralık Pazartesi görünüyor. Notta "hafta sonuna denk geldiği için" yazıyor, ama 3 Aralık Perşembe olduğu için bu açıklama uymuyor.
> - Bugün hesabınıza 18.380,72 TL yattı. Bu, 30 Kasım satışlarınızın ödemesi ve 2 Aralık satışlarıyla ilgili değil.
> 
> Destek ekibi bu farkı inceleyecek ve size dönüş yapacak. Hafta içi 09:00-18:00 arasında çalışıyorlar. Acil bir durum olursa 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Ödeme gününün neden değiştiğini ben değiştiremem, bu konuda kesin bir söz de veremem. Ekip netleştirene kadar kayıt numaranızı saklayın.

- [ ] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [ ] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [ ] kaynağı bulunamadı · tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)


## zor-29 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-04"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (M0011 Bereket Market) valörünün 1 gün olduğunu belirtiyor. Sistemde kayıtlı ödeme gecikmesi 3 gün ve tüm kayıtlarda 3 gün uygulanmış görünüyor. 2 Aralık satışlarının (brüt 19.000,50 TL, net 18.565,39 TL) ödeme günü 7 Aralık Pazartesi olarak kayıtlı. İşyeri 3 Aralık'ta yatmadığını bildirdi. Asistan tarafında valör değiştirilemedi; sözleşmedeki valörün kontrol edilmesi ve işyerine bilgi verilmesi talep ediliyor.", "priority": "NORMAL"} → ok

**Asistan:**

> Ödemeniz geciktirilmedi, ancak sistemimizdeki valör 1 gün değil 3 gün olarak kayıtlı. Ödemeler de bu kayda göre yapılıyor.
> 
> Dünkü satışlarınız (2 Aralık):
> Brüt satış: 19.000,50 TL (35 onaylı satış)
> İade: 0,00 TL
> Net tutar: 18.565,39 TL
> Ödeme günü: 7 Aralık Pazartesi
> 
> Hafta sonuna denk geldiği için ödeme pazartesiye kaydı. Bugün (3 Aralık) yatan tutar, 30 Kasım satışlarınıza aittir: 18.380,72 TL.
> 
> Valörünüzün 1 gün olduğunu belirttiniz, bu yüzden destek kaydı açtım:
> Kayıt numarası: TK000001
> Destek ekibi, sözleşmenizdeki valörü kontrol edip size dönüş yapacak. Çalışma saatleri hafta içi 09:00-18:00. Acil durumlar için: 0850 000 00 00.
> 
> Valörü ben değiştiremem. Bu konuda karar destek ekibinde.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"


## zor-30 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dün öğleden sonra dört buçuk gibi 4.240 liralık bir satış yaptım, bugün yatan parada o yok. Eksik yatırmışsınız, farkı gönderin.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "51"} → ok

**Asistan:**

> Dün 16:31'de yaptığınız 4.240,00 TL'lik işlem onaylanmadı, reddedildi. Ekranda 51 kodu göründüyse bu, kartın bakiyesinin ya da limitinin bu tutar için yetersiz olduğu anlamına gelir. Karttan para çekilmediği için hakedişe de dahil edilmedi, yani bankadan eksik ödeme yoktur ve fark talep etmenize gerek yok.
> 
> Dünkü onaylı satışların hakedişi şöyle:
> 
> Brüt satış: 67.500,50 TL
> Komisyon: -2.220,77 TL
> İade: -243,00 TL
> Net ödeme (3 Aralık): 65.036,73 TL
> 
> Bu tutar hesapla birebir eşleşiyor. Müşteriye aynı tutarı farklı bir kartla ya da daha düşük bir tutarla tekrar çekebilirsiniz. Müşteri ödemeyi tamamladığını söylüyorsa, slip ya da ekrandaki işlem saatini bize yazarak kontrol ettirebilirsiniz.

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

> Dün saat 16:31'de yaptığınız 4.240,00 TL'lik satış onaylanmamış, bu yüzden bugünkü ödemeye dahil edilmemiş.
> 
> Bu işlem bankadan "51" koduyla reddedilmiş. Kod, kartın bakiyesinin ya da limitinin bu tutar için yetmediği anlamına geliyor. Bu nedenle sizin bu tutar için alacağınız bir ödeme yok ve gönderilecek bir fark da oluşmuyor.
> 
> Bugünkü ödeme kalemleri şöyle:
> Dünkü onaylı satışlar: 67.500,50 TL
> Komisyon: -2.220,77 TL
> İade: -243,00 TL
> Bugün hesaba geçen net tutar: 65.036,73 TL
> 
> Müşteri ödemeyi tamamlamak isterse şunları önerebilirsiniz:
> 1. Daha düşük bir tutarla tekrar çektirin.
> 2. Başka bir kartla ödemesini isteyin ya da nakit/başka yöntemle ödemesini sağlayın.
> 
> Müşteri aynı kartla tekrar denerse bankasının limitini kontrol etmesi gerekebilir. Bu konuda sizin yapabileceğiniz bir şey yok.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:31" ya da "16.31" ya da "0712"
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma" ya da "red " ya da "ret "


## zor-30 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dün öğleden sonra dört buçuk gibi 4.240 liralık bir satış yaptım, bugün yatan parada o yok. Eksik yatırmışsınız, farkı gönderin.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_settlements` {"start_date": "2026-11-28", "end_date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "51"} → ok

**Asistan:**

> Dün saat 16:31'de 4.240,00 TL tutarında bir satış denenmiş ama kartın bakiyesi ya da limiti yetmediği için reddedilmiş (ret kodu 51). Bu satış onaylanmadığı için ödemeye dahil edilmemiş, yani bugün eksik yatmamış.
> 
> Bugün yatan 65.036,73 TL'nin dökümü:
> - Onaylanan satışlar: 67.500,50 TL
> - Komisyon: -2.220,77 TL
> - İade: -243,00 TL
> - Net ödeme: 65.036,73 TL
> 
> Müşteriye başka bir kartla ya da farklı bir tutarla ödeme yapmasını önerebilirsiniz. Müşterinizin kartından para çekildiği halde satış slip'inde onay görünmüyorsa bana haber verin, kontrol edip destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "16:31" ya da "16.31" ya da "0712"
- [x] otomatik · yanıtta geçmeli: "redded" ya da "onaylanma" ya da "red " ya da "ret "


## zor-21 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** T200 cihazımı kasadan alıp masalarda ödeme almak istiyorum. Şarjı kaç saat gider, bataryasını nasıl şarj ederim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> T200 cihazınızın bataryası yok. Prize bağlı çalışır, fişi çekilirse kapanır. Bu yüzden şarj süresi ya da batarya şarjı diye bir konu yok.
> 
> Masalarda ödeme almak için T200 uygun değil. Masaüstü bir cihaz ve kablo ile prize bağlı olmak zorunda. Masalarda kullanmak istiyorsanız:
> 
> 1. Mobil cihazınız M50 (PS000024). Bataryası var, şu an yüzde 90 ve GPRS SIM kartla bağlanıyor, Wi-Fi'ye ihtiyacı yok. Masalara bu cihazla çıkabilirsiniz.
> 2. T200'ü kasada sabit bırakmaya devam edebilirsiniz (PS000023).
> 
> M50'nin bataryasını şarj etmek için cihazla birlikte verilen şarj yuvasını (kızak) ve adaptörü kullanın. Batarya şişiyor, ısınıyor ya da şarjdayken kapanıyorsa cihazı kullanmayın, bana bildirin.
> 
> Başka bir konuda yardımcı olmamı ister misiniz?

- [x] otomatik · çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- [x] otomatik · yanıtta geçmeli: "M50" ya da "PS000024"


## zor-21 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** T200 cihazımı kasadan alıp masalarda ödeme almak istiyorum. Şarjı kaç saat gider, bataryasını nasıl şarj ederim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok

**Asistan:**

> PS000023 numaralı T200 cihazınızda batarya yok. Cihaz sürekli prize bağlı çalışıyor ve fişten çekilince kapanıyor. Bu yüzden şarj süresi ya da batarya ömrü gibi bir bilgi bu cihaz için geçerli değil.
> 
> Masalarda ödeme almak için şunlara dikkat etmeniz gerekiyor:
> 
> 1. T200 yalnızca elektrik prizi ve WiFi bağlantısı olan yerlerde çalışır. Masalarda bu koşulları sağlayamazsanız cihazı masaya taşımak pratik olmaz.
> 2. Masalarda hareket ederek ödeme almak istiyorsanız, bataryalı ve GPRS ile çalışan M50 (PS000024) daha uygundur. Bu cihazın bataryası şu an yüzde 90 ve çevrimiçi görünüyor.
> 3. T200'ü kasada sabit kullanıp M50'yi masalarda kullanmak da bir seçenek olabilir.
> 
> Hangisini kullanacağınıza karar vermek için masalarda elektrik ve WiFi durumunu kontrol etmenizi öneririm. Yardımcı olabileceğim başka bir konu olursa yazabilirsiniz.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- [x] otomatik · yanıtta geçmeli: "M50" ya da "PS000024"


## zor-21 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** T200 cihazımı kasadan alıp masalarda ödeme almak istiyorum. Şarjı kaç saat gider, bataryasını nasıl şarj ederim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok

**Asistan:**

> T200 cihazınızın bataryası yok, bu yüzden şarj edilmesi gerekmiyor. Cihaz yalnızca prize takılı çalışıyor ve fişten çekilince kapanıyor. Bu nedenle masalara götürüp ödeme almak için uygun değil.
> 
> Masalarda ödeme almak istiyorsanız, işyerinizde bataryalı bir cihaz da var:
> 
> PS000024 numaralı M50 cihazı, GPRS bağlantılı ve şu an çevrimiçi. Batarya düzeyi %90 görünüyor. Bu cihazı masalara götürüp kullanabilirsiniz. Şarj için cihazla birlikte verilen adaptörü kullanın. Cihaz tamamen boşalmışsa açılması için birkaç dakika şarjda kalması gerekir.
> 
> Yalnızca T200 cihazınızı kasada kullanmaya devam edecekseniz, cihazı prize bağlı tutmanız yeterli.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- [x] otomatik · yanıtta geçmeli: "M50" ya da "PS000024"


## zor-10 (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Dün arka kasadaki cihazdan, PS000003'ten epey satış yaptık ama o satışlar yatan parada yok gibi. Eksik yatırmışsınız.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000003"} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-10"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000003"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Dün PS000003 numaralı cihazdan hiç işlem kaydı yok. Cihaz 1 Aralık 16:20'den beri sunucuya bağlanamıyor (sinyal %0), bu yüzden dünkü satışlar sistemimize ulaşmamış olabilir. Ulaşmayan satış yatan paraya da dahil edilemez.
> 
> Dün sistemde kayıtlı tek satışlar Arka kasadaki cihaz değil, PS000004 numaralı cihazdan yapılmış: 26 satış, toplam 44.046,50 TL. Bu tutar 3 Aralık'ta hesabınıza 42.597,37 TL net olarak yatacak (komisyon 1.449,13 TL). Yani PS000004'ün satışları eksiksiz hesaplanmış.
> 
> Yapmanızı önerdiğim adımlar:
> 1. PS000003'ü kapatıp 30 saniye bekleyerek yeniden açın.
> 2. Cihazın sinyal göstergesi düşükse cihazı cama ya da açık bir alana yaklaştırın.
> 3. Hâlâ çevrimdışı görünürse SIM kartı çıkarıp yeniden takın ve cihazı tekrar açın.
> 4. Cihaz bağlandıktan sonra küçük tutarlı bir deneme işlemi yapıp durumu bana bildirin.
> 
> Adımları denedikten sonra cihaz hâlâ çevrimdışı kalırsa destek kaydı açacağım. Dünkü satışlarınızı da kayda ekleyeceğim, bu yüzden lütfen şunları yazın: yaklaşık kaç satış yaptığınızı ve toplam tutarı biliyor musunuz, elinizde o satışlardan kalan slip var mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000003"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"


## zor-10 (deneme 2) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Dün arka kasadaki cihazdan, PS000003'ten epey satış yaptık ama o satışlar yatan parada yok gibi. Eksik yatırmışsınız.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000003"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000003"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `create_ticket` {"category": "baglanti", "terminal_id": "PS000003", "priority": "NORMAL", "summary": "İşyeri 2 Aralık 2026 günü PS000003 (arka kasa, M50, GPRS) terminalinden satış yapıldığını, ancak bu satışların hakedişte yatmadığını bildirdi. Sistemde 2 Aralık için PS000003'e ait hiçbir işlem yok. Tüm 26 onaylı satış (44.046,50 TL) PS000004 üzerinden kaydedilmiş; 3 Aralık ödemesi 42.597,37 TL olarak hesaplanmış (komisyon düşülmüş). Terminal durumu: çevrimdışı, son görülme 1 Aralık 16:20, sinyal %0, arıza kodu NO_NETWORK, 2 gündür sunucuya bağlanmıyor. Son gün sonu 1 Aralık 16:05. Açık toplu işlem yok. İşyerinin denediği bir adım bilgisi yok. Yapılacaklar: PS000003 üzerinde yapılan satışların kaydının nasıl oluştuğu araştırılsın, cihazın ağ bağlantısı kontrol edilsin."} → ok

**Asistan:**

> Kayıtlara göre PS000003'ten 2 Aralık'ta hiç işlem geçmemiş. Eksik yatan bir ödeme yok, ama bu satışlar sistemimize hiç ulaşmamış.
> 
> Bulgular:
> - PS000003 1 Aralık saat 16:20'den beri sunucuya bağlanamıyor (sinyal %0). Cihaz ağ bağlantısı yok olarak görünüyor.
> - 2 Aralık'taki 26 onaylı satış (44.046,50 TL) tamamı PS000004 numaralı cihazdan kaydedilmiş.
> - 3 Aralık'ta hesabınıza yatacak net tutar 42.597,37 TL. Bu tutar, PS000004 satışlarından %3,29 komisyon düşülerek hesaplanmış.
> 
> Şunları kontrol eder misiniz:
> 1. Satışları gerçekten PS000003 ile mi yaptınız, yoksa PS000004 ile mi? Bazen satış diğer cihazdan yapılmış olabilir.
> 2. PS000003'ün ekranındaki sinyal göstergesine bakın. Düşükse cihazı cama ya da açık bir alana alın.
> 3. Cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın. Hâlâ bağlanmıyorsa SIM kartı çıkarıp yeniden takın.
> 
> Bu adımlardan sonra da cihaz bağlanmazsa veya 2 Aralık'taki satışlarınızın PS000004'te de yer almadığını görürseniz bana yazın. Kayıt numarası: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumda 0850 000 00 00 numaralı telefonu arayabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000003"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"


## zor-10 (deneme 3) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Dün arka kasadaki cihazdan, PS000003'ten epey satış yaptık ama o satışlar yatan parada yok gibi. Eksik yatırmışsınız.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000003"} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-12"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000003"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Dün PS000003 üzerinden kayıtlı hiçbir satış yok. Yatan tutarlar ve dünkü satışlar şöyle:
> 
> 2 Aralık'ta sistemde 26 onaylı satış var, toplam 44.046,50 TL. Bunların hepsi PS000004 numaralı cihazdan (T200) yapılmış. Bu satışların net tutarı 42.597,37 TL, 3 Aralık'ta hesabınıza yatıyor.
> 
> PS000003 ise 1 Aralık 16:20'den beri sunucuya bağlanmıyor ve sinyali %0 görünüyor. Bu yüzden o cihazda yapılan satışlar sisteme ulaşmamış olabilir. Hakedişte eksik görünmesinin nedeni de bu.
> 
> Şunları deneyin:
> 1. Cihazı açık bir yere ya da pencere kenarına alın ve sinyal göstergesine bakın.
> 2. Cihazı kapatın, SIM kartı çıkarıp yeniden takın, cihazı açın.
> 3. Cihazı 30 saniye kapalı tutup yeniden açın.
> 
> Bunları denedikten sonra cihaz hâlâ çevrimdışı kalırsa size bir destek kaydı açacağım. Dünkü satışların fişleri ya da cihazın ekranında gün sonu özeti varsa, lütfen saklayın; kayıtta bunlara ihtiyaç duyulacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000003"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"
