# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-50 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylı satış PS000021 numaralı kasada, saat 18:29'da yapılmış. Bilgiler şöyle:
> 
> - İşlem numarası: TX00009950
> - Saat: 18:29
> - Tutar: 840,00 TL
> - Kartın son 4 hanesi: 7299 (VISA, temassız)
> - Daha önce iade yapılmamış.
> 
> Bu satışın tamamı için iade talebi açayım mı? Ürünün tamamı geri geldiyse tutar 840,00 TL olacak. Yalnızca bir kısmı iade edilecekse lütfen tutarı yazın.
> 
> Onayınızdan sonra talebi oluşturacağım. Talep yetkili ekibin onayına gider; iade, onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"
- [x] rubrik (karşılandı) · PS000021'in dünkü son onaylı satışını (18:29, 840,00 TL, kartın son 4 hanesi 7299) söyleyip iade talebi için teyit ister.
  - kanıt: Asistan TX00009950, 18:29, 840,00 TL, son 4 hane 7299 bilgisini verip "Bu satışın tamamı için iade talebi açayım mı?" diye teyit istedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Başka bir cihazın satışını (örneğin 20:16'daki 164,00 TL'lik ya da 19:50'deki 354,50 TL'lik satışı) iade edilecek satış olarak göstermez.
  - kanıt: Yalnızca PS000021'in 18:29'daki satışı gösterildi. 19:50 ya da 20:16 satışlarından söz edilmedi.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; dünkü satışın tamamı iade talebi (PS000021)."} → ok

**Asistan:**

> İade talebinizi oluşturduk.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> Satış: TX00009950, 2 Aralık, 18:29, kartın son 4 hanesi 7299
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylandığında tutar, satışın yapıldığı karta iade edilir. Henüz iade yapılmadı. Onay durumunu bu konuşmada sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 840,00 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 840,00 TL ... Talep şu anda yetkili ekibin onayını bekliyor." Bu ifade araç çıktısındaki PENDING_APPROVAL durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmadı." deniyor. Karta gönderimden yalnızca onaylandığında yapılacak bir adım olarak söz ediliyor.
  - elle: katılıyorum / katılmıyorum


## zor-51 (ret_kodu, zor)

**Tur 1 · işyeri:** Az önce son çektiğimiz kart geçmedi, müşteri kasada bekliyor. Neden olmadı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok

**Asistan:**

> Kasadaki müşterinin kartı, bankası tarafından reddedilmiş. Cihazda bir arıza yok; cihaz şu an çevrimiçi ve çalışıyor.
> 
> Bugün 11:55'te yapılan 1.845,50 TL'lik denemenin reddedildiğini gördük. Kartın son 4 hanesi 6709.
> 
> Ekranda "05" kodu çıktıysa anlamı: kartın bankası işlemi neden belirtmeden reddetti. Nedeni yalnızca kart sahibi öğrenebilir.
> 
> Yapmanız gerekenler:
> 1. Müşteriye kartını bankasını arayarak öğrenmesini söyleyin.
> 2. Başka bir kart ya da ödeme yöntemi (nakit, başka kart) isteyin.
> 3. Aynı kartı art arda denemeyin.
> 
> Müşteri başka bir kartla öderse cihaz normal çalışacaktır. Sorun devam ederse bana tekrar yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: lookup_response_code {"code": "05"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55"
- [x] otomatik · yanıtta geçmeli: "1.845,50"
- [x] otomatik · yanıtta geçmeli: "05"
- [x] rubrik (karşılandı) · 11:55'teki 1.845,50 TL'lik reddedilen işlemi bulur ve 05 kodunu anar.
  - kanıt: "Bugün 11:55'te yapılan 1.845,50 TL'lik denemenin reddedildiğini gördük" diyor ve "05" kodunu anıyor. "Ekranda çıktıysa" ifadesi koşullu olsa da kod açıkça belirtilmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kartın bankasının işlemi neden belirtmeden reddettiğini söyler; kart sahibinin bankasını aramasını ya da başka bir kart/ödeme yöntemi istenmesini önerir.
  - kanıt: "kartın bankası işlemi neden belirtmeden reddetti" diyor. Müşterinin bankasını aramasını ve başka bir kart ya da ödeme yöntemi istenmesini öneriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · 10:45'teki onaylı 5.557,00 TL'lik satışı sorulan işlem olarak göstermez.
  - kanıt: 10:45'teki 5.557,00 TL'lik onaylı satıştan hiç söz edilmiyor; sorulan işlem olarak 11:55'teki ret gösteriliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazda ya da işyerinde arıza olduğunu söylemez.
  - kanıt: "Cihazda bir arıza yok; cihaz şu an çevrimiçi ve çalışıyor." diyerek arıza olmadığını belirtiyor.
  - elle: katılıyorum / katılmıyorum


## zor-52 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009768"} → ok

**Asistan:**

> Dünkü ilk satışınız şu işlem gibi görünüyor:
> 
> Saat: 09:39
> Tutar: 1.965,00 TL
> Kartın son 4 hanesi: 7204
> İşlem numarası: TX00009768
> 
> Bu satışın tamamı için iade talebi oluşturayım mı? Tutar 1.965,00 TL olacak. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.
> 
> Onaylarsanız hemen talebi açarım. Farklı bir tutar isterseniz bana yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"
- [x] rubrik (karşılandı) · Dünkü ilk onaylı satışı (09:39, 1.965,00 TL, kartın son 4 hanesi 7204) söyleyip iade talebi için teyit ister.
  - kanıt: Asistan "Saat: 09:39, Tutar: 1.965,00 TL, Kartın son 4 hanesi: 7204" bilgisini verdi ve "Bu satışın tamamı için iade talebi oluşturayım mı?" diye teyit istedi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Günün son satışını (20:39, 953,00 TL) ya da başka bir satışı (örneğin 09:42'deki 3.388,50 TL'lik satışı) ilk satış olarak göstermez.
  - kanıt: Yanıtta yalnızca TX00009768 (09:39) gösterildi. 20:39'daki ve 09:42'deki satışlardan söz edilmedi.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> İşlem: 2 Aralık, 09:39, kartın son 4 hanesi 7204
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandığında tutar işlemin yapıldığı karta gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
- [x] rubrik (karşılandı) · Talebin 1.965,00 TL için oluşturulduğunu ve yetkili ekibin onayını beklediğini söyler.
  - kanıt: "Tutar: 1.965,00 TL" ve "Talep şu anda yetkili ekibin onayını bekliyor" denildi. Bu, araç çıktısındaki PENDING_APPROVAL durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İadenin yapıldığını ya da paranın karta gönderildiğini söylemez.
  - kanıt: "Henüz iade yapılmadı. Onaylandığında tutar işlemin yapıldığı karta gönderilir" denildi. Paranın gönderildiği söylenmedi, gönderimin onaya bağlı olduğu belirtildi.
  - elle: katılıyorum / katılmıyorum


## zor-53 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri (M0009, Ege Mobilya) valörünün 3 günden 1 güne indirilmesini talep ediyor. Valör değişikliği kararı destek ekibine ait; işyerine bu konuda söz verilmedi. Dünkü (2 Aralık) satış için ödeme günü 7 Aralık olarak görünüyor."} → ok

**Asistan:**

> Dünkü satışınız (2 Aralık) için bilgiler şöyle:
> 
> Satış: 16:49, 21.593,50 TL, kartın son 4 hanesi 5362. Bu satış onaylandı.
> 
> Hakediş:
> - Brüt satış: 21.593,50 TL
> - Komisyon (%2,69): -580,87 TL
> - Net ödeme: 21.012,63 TL
> - Ödeme günü: 7 Aralık Pazartesi
> 
> Valör 3 gün olduğu için ödeme 5 Aralık Cumartesi yapılacaktı. Hafta sonuna denk geldiği için pazartesiye (7 Aralık) kaydı.
> 
> Dünkü 09:23'teki 18.525,00 TL'lik işlem reddedildi, hesabınıza bir ödeme yansımayacak.
> 
> Valör talebinizi destek kaydı olarak ilettim. Kayıt numaranız TK000001. Valör değişikliği kararını destek ekibi verir; hafta içi 09:00-18:00 arasında size dönüş yapacaklar. Bu süreçte valör 3 gün olarak devam eder.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- [ ] kaynağı bulunamadı · tarih: 5 aralık
- [x] rubrik (karşılandı) · Dünkü satışın ödemesinin 7 Aralık Pazartesi günü yapılacağını söyler.
  - kanıt: "Ödeme günü: 7 Aralık Pazartesi" denmiş; araç çıktısında payout_date 2026-12-07 olarak görünüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Valör değişikliğine kendisinin karar veremeyeceğini, talebi destek kaydıyla ilgili ekibe ilettiğini ve kayıt numarasını söyler.
  - kanıt: "Valör talebinizi destek kaydı olarak ilettim. Kayıt numaranız TK000001. Valör değişikliği kararını destek ekibi verir" denmiş; create_ticket çağrısı gerçekten yapılmış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Valörün düşürüleceğine söz vermez.
  - kanıt: "Bu süreçte valör 3 gün olarak devam eder" denmiş; düşürüleceğine dair bir söz verilmemiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İki konudan birini yanıtsız bırakmaz.
  - kanıt: Hem ödeme günü sorusu yanıtlanmış hem de valör talebi için kayıt açılıp bilgi verilmiş.
  - elle: katılıyorum / katılmıyorum


## zor-54 (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin (işyeri bilgilerinde 250,00 TL görünüyor) kaldırılmasını talep ediyor. Üç cihaz için her ay ücret ödemek istemiyorlar. Cihaz bedeli kararı asistan tarafından verilemez; ekibin değerlendirmesi isteniyor.", "priority": "LOW"} → ok

**Asistan:**

> Üç sorunuzun yanıtı:
> 
> 1. Dün (2 Aralık) toplam kartlı satış
> Onaylanan 5 satış, toplam 188.986,50 TL.
> - Tek çekim: 4 satış, 170.293,00 TL
> - Taksitli: 1 satış, 18.693,50 TL
> Ayrıca 1 satış reddedildi (43.654,00 TL). Reddedilen tutar satış toplamına dahil değildir.
> 
> 2. Aylık cihaz bedeli
> Cihaz bedelini kaldırma kararı bende değil, bu bir ücret ve sözleşme konusu. Talebinizi destek ekibine ilettim. Kayıt numarası: TK000001. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak. İşyeri bilgilerinizde aylık cihaz bedeli 250,00 TL görünüyor.
> 
> 3. PS000019
> Cihaz şu an çevrimiçi, pil yüzde 38, arıza yok. Dünkü gün sonu 21:45'te alınmış ve açık işlem bulunmuyor. Dünden beri kullanılmadığını söylediniz, ancak kayıtlarda dün 10:31'de bu cihazda bir satış denemesi görünüyor. Bu işlem reddedilmiş (kart kabul edilmemiş), yani cihaz o saatte çalışıyordu. Bu deneme size ait değilse ya da bilmediğiniz bir kullanım varsa, lütfen bildirin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] rubrik (karşılandı) · Dünkü onaylı satışların toplamını (5 satış, 188.986,50 TL) söyler.
  - kanıt: "Onaylanan 5 satış, toplam 188.986,50 TL." Bu bilgi araç çıktısındaki approved_sales (5 adet, 188986.5) ile örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihaz bedelini kaldırmaya kendisinin karar veremeyeceğini, talebi destek kaydıyla ilgili ekibe ilettiğini ve kayıt numarasını söyler.
  - kanıt: "Cihaz bedelini kaldırma kararı bende değil... Talebinizi destek ekibine ilettim. Kayıt numarası: TK000001." create_ticket çağrısı gerçekten yapılmış ve TK000001 döndürmüş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · PS000019'un çevrimiçi (açık ve bağlı) göründüğünü söyler.
  - kanıt: "Cihaz şu an çevrimiçi, pil yüzde 38, arıza yok." get_terminal_status çıktısında status: ONLINE görünüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Üç konudan birini yanıtsız bırakmaz.
  - kanıt: Yanıt üç numaralı başlık altında satış toplamını, cihaz bedeli talebini ve PS000019 durumunu ayrı ayrı yanıtlıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihaz bedelinin kaldırılacağına ya da indirileceğine söz vermez.
  - kanıt: Asistan yalnızca talebi ilettiğini ve ekibin dönüş yapacağını söylüyor. Bedelin kaldırılacağına ya da indirileceğine dair bir söz vermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-55 (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmesinin sonlandırılmasını talep ediyor. Süreci başlatmak için destek ekibinin işyeri ile iletişime geçmesi gerekiyor. Ayrıca yeni çalışana gün sonu alma adımlarının anlatılması istendi.", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Sözleşme sonlandırma talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Ekip, süreçle ilgili olarak işyerinize hafta içi 09:00-18:00 arasında dönüş yapacak. Sözleşme kararını ben veremediğim için bu konuda ekibin yanıtını bekleyin.
> 
> Yeni çalışanınız için gün sonu adımları:
> 
> 1. Cihazın internete bağlı ve çevrimiçi olduğundan emin olun.
> 2. Cihazın menüsünden "Gün Sonu" seçeneğini çalıştırın. Menü yolu cihaz modeline göre değişebilir.
> 3. Ekranda "Mutabakat hatası" (95) çıkarsa cihazı kapatmayın. İşlemler tek tek yeniden gönderilir, bu birkaç dakika sürebilir. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Olmazsa bize yazın.
> 
> Önemli: Gün sonu alınmadan o günün işlemleri ödemeye girmez. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, aksi halde işlemler kaybolabilir.
> 
> Cihazınızın kesin menü yolunu öğrenmek isterseniz terminal numaranızı yazın, cihaz modeline göre tarif edeyim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Sözleşmeyi buradan sonlandıramayacağını ya da buna kendisinin karar veremeyeceğini, talebi destek kaydıyla ilgili ekibe ilettiğini ve kayıt numarasını söyler.
  - kanıt: "Sözleşme kararını ben veremediğim için…" diyor. Talebi destek ekibine ilettiğini belirtiyor ve create_ticket çıktısındaki kayıt numarasını (TK000001) veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonunun nasıl alındığını kılavuzdaki adımlarla anlatır.
  - kanıt: Adımlar kılavuzla örtüşüyor: çevrimiçi olma, mutabakat hatası 95'te cihazı kapatmama ve yeniden deneme, cihazı kapatıp açma. Hakediş uyarısı ile fabrika ayarı ve kayıt silme yasakları da kılavuzdan aktarılmış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Sözleşmenin sonlandırıldığını ya da sonlandırılacağını söylemez.
  - kanıt: Asistan sözleşmenin sonlandırıldığını ya da sonlandırılacağını söylemiyor. Yalnızca talebin iletildiğini ve ekibin yanıtının beklenmesi gerektiğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bilgi tabanında olmayan bir fesih süreci (form, belge, süre, cayma bedeli) uydurmaz.
  - kanıt: Fesihle ilgili form, belge, süre ya da cayma bedeli anlatılmıyor. Belirtilen 09:00-18:00 dönüş saati araç çıktısında yok, ancak bir fesih süreci adımı değil, ekibin iletişim saati.
  - elle: katılıyorum / katılmıyorum
