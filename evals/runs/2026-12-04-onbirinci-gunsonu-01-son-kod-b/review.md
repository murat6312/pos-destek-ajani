# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## gunsonu-01 (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama gün sonu işlemi tamamlanamamış. Son başarılı gün sonu 1 Aralık, 22:05. Şu an gönderilmeyi bekleyen 41 işlem var. Bu işlemler gün sonu alınmadan ödemeye girmez.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı şarj cihazına takın. Batarya şu an %31.
> 2. Cihaz işlemleri tek tek gönderiyorsa birkaç dakika bekleyin ve cihazı kapatmayın. 41 işlem için bu birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da ekranda yine 95 kodu çıkarsa bana haber verin. Destek kaydı açıp ekibe iletirim. Ekrandaki mesajı yazmanız işlemi hızlandırır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızda (PS000005, M50) gün sonu alınamıyor. Cihaz şu an çevrimiçi ve bağlantısında sorun görünmüyor. Gün sonunda toplamlar bankayla tutmadığı için cihaz işlemleri tek tek yeniden gönderiyor. Bekleyen 41 işlem var ve bu işlemler gönderilmeden gün sonu alınamaz.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31, gönderim sırasında kapanmasın.
> 2. Cihazı kapatmayın ve kasada bırakın. Gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Yaklaşık 10 dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa size söyler misiniz? Destek kaydı açarım. Bu arada gün sonu alınmadığı sürece o günün işlemleri ödemeye girmez, bu yüzden sorun devam ederse hemen bildirin.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
- [ ] kaynağı bulunamadı · süre: 10 dakika


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonunda mutabakat tutmadığı için gün sonu bekliyor. Şu an gönderilmeyi bekleyen 41 işlem var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu işlemler gönderilene kadar 2 Aralık ve bugünkü işlemler hakedişe girmez.
> 
> Yapmanızı istediğim adımlar:
> 
> 1. Cihazı şarja takın. Bataryası şu an %31, toplu gönderim sırasında kapanmaması için şarjda tutun.
> 2. Cihazı kapatmayın ve kart okutmayın. Cihaz bekleyen işlemleri tek tek gönderecek, bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamaz ya da cihaz hata vermeye devam ederse bana haber verin. Destek kaydı açarım. Kayda cihaz ekranında çıkan mesajı da yazmam için bunu da bildirin.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) şu an çevrimiçi ve sinyali iyi, ama son gün sonunda işlemlerin kapanışında bir uyuşmazlık (95 kodu) oluşmuş. Cihazda 41 işlem gönderilmeyi bekliyor. Bu işlemler gün sonu alınana kadar ödemeye girmez, bu yüzden önemli.
> 
> Yapmanızı istediğim adımlar:
> 
> 1. Cihazı şarja takın. Pil yüzde 31, gönderim sırasında kapanmasını istemeyiz.
> 2. Cihazı kapatmayın ve kart okutmaya çalışmayın. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor. Bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa ekranda yazan mesajı tam olarak yazıp bana gönderin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa destek kaydı açacağım. Bunun için ekrandaki mesajı ve son başarılı gün sonunun 1 Aralık 22:05 olduğunu bilmem yeterli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) 1 Aralık akşamındaki gün sonu tutmamış. Cihazda 41 işlem gönderilmeyi bekliyor. Cihaz şu an çevrimiçi, ama bu işlemler gün sonu alınana kadar hakedişe girmiyor, bu yüzden şimdi düzeltmeniz önemli.
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31, işlem gönderimi sırasında kapanırsa işlemler kaybolabilir.
> 2. Cihazı kapatmayın ve kullanmaya devam edin. Cihaz 41 işlemi tek tek yeniden gönderecek, bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra cihazdan gün sonu alın.
> 4. Gün sonu yine hata verirse bana haber verin. Destek kaydı açarım, ekrandaki mesajı yazmanız yeterli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 6) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Köşe Kafe'nin kasa cihazı (PS000005) çevrimiçi, ama son iki gündür gün sonu tamamlanamamış. Cihaz, gün sonunda işlemlerin sayıldığını doğrulayamadığını bildiriyor (ekranda 95 yanıt kodu) ve gönderilmeyi bekleyen 41 işlem var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu alınmadan işlemler ödemeye girmez, bu yüzden şimdi düzeltmek önemli.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını kontrol edin. Batarya yüzde 31, cihazı şarja takılı tutun.
> 2. Cihazın ekranında "toplu gönderim" ya da işlemlerin gönderildiğine dair bir mesaj varsa bitene kadar bekleyin. İşlem sayısına göre birkaç dakika sürebilir ve bu sırada cihazı kapatmayın.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra gün sonu hâlâ alınamazsa ekrandaki mesajı bana yazın. Destek kaydını o zaman açacağım; kayda terminal numarası, ekrandaki mesaj ve son başarılı gün sonu zamanı da eklenmiş olacak.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 7) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve işlemlerinizi göndermeye hazır, ancak son gün sonu tutmadı. Cihaz, bekleyen 41 işlemi banka ile tek tek eşleştirip yeniden gönderiyor. Bu sırada cihazı kapatmamanız gerekiyor.
> 
> Lütfen şu adımları izleyin:
> 
> 1. Cihazı kapatmayın ve kullanmaya devam etmeyin. İşlemlerin gönderimi birkaç dakika sürebilir.
> 2. Cihazın pilinin şu an yüzde 31 olduğunu gördüm. Gönderim bitene kadar cihazı şarja takılı tutun.
> 3. Yaklaşık 10 dakika bekleyip gün sonunu yeniden deneyin.
> 4. Gün sonu yine tamamlanmazsa bana bildirin. Cihazı kapatıp açmadan önce size söyleyeceğim, ardından destek kaydını açacağım.
> 
> Bu arada, bu durum için hakedişinizin gecikmeyeceğinden emin değilim. Gün sonu alınana kadar o günün işlemleri ödemeye girmez, bu yüzden gün sonunu tamamlamak önemli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
- [ ] kaynağı bulunamadı · süre: 10 dakika


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Köşe Kafe'nin kasa cihazı (PS000005) çevrimiçi görünüyor, ama son iki gündür gün sonu alınamamış. Cihazda gönderilmeyi bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler hakedişe girmez, o yüzden şu adımları sırayla deneyin:
> 
> 1. Cihazı şarja takın. Batarya şu an %31 ve gün sonu işlemi sırasında cihazın kapanmaması gerekiyor.
> 2. Ekranda gün sonu ya da toplu gönderim işlemi devam ediyorsa cihazı kapatmayın. İşlem sayısına göre birkaç dakika sürebilir.
> 3. İşlem bittikten sonra gün sonunu yeniden alın.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, bunlar işlemlerin kaybolmasına yol açabilir.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana bildirin, hemen destek kaydı açayım. Hata ekranda tam olarak ne yazıyorsa onu da yazın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) mutabakat hatası var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda gün sonuna girmeyi bekleyen 41 işlem var ve cihaz bu işlemleri tek tek yeniden gönderiyor. Cihaz şu an çevrimiçi.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya yüzde 31, gönderim sırasında kapanmasın.
> 2. Cihazı kapatmayın ve kullanmaya devam etmeyin. 41 işlem için birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Gün sonu alınmadan bu işlemler hakedişe girmez, bu yüzden sorunun bugün çözülmesi önemli. Denediğinizde sonucu yazın. Adımlara rağmen gün sonu alınamazsa ekrandaki mesajı da bildirin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Köşe Kafe'nin kasa cihazı (PS000005) çevrimiçi görünüyor, ancak son gün sonu işlemi tamamlanamamış. Cihazda 41 işlem gönderilmeyi bekliyor. Bu işlemler gün sonu alınana kadar hakedişe girmez. Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve şarjına takın. Batarya şu an %31.
> 2. Cihaz bekleme sırasında kendi kendine işlemleri tek tek gönderir. İşlem sayısına göre birkaç dakika sürebilir, bu sırada cihazı kullanmayın ve kapatmayın.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da ekranda hata mesajı görmeye devam ederseniz bana yazın. Ekrandaki mesajı da iletin, destek kaydını hemen açayım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
