# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## gunsonu-01 (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlantısı var, ama son gün sonu başarılı olmamış. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu alınmadığı için 41 işlem henüz kapanmamış durumda ve bu işlemler hakedişe girmiyor. Sebep, cihazın işlemleri merkeze gönderirken bir uyuşmazlık (95 hatası) bulması. Cihaz bu işlemleri tek tek yeniden göndermeye çalışıyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve elektriğe bağlı tutun. Batarya şu an yüzde 31, cihazın şarjda kalması önemli.
> 2. Cihazın ekranında işlem gönderiliyor ya da bekleme mesajı varsa bitene kadar bekleyin. Birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hata yine çıkarsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, bana ekrandaki mesajı yazın. Gerekirse destek kaydı açacağım. Kayıt için şu bilgileri ekleyeceğim: terminal numarası, ekrandaki mesaj ve son başarılı gün sonu zamanı. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Acil durumlarda 0850 000 00 00 numaralı telefonu arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlantısı iyi görünüyor. Sorun, son gün sonunda işlemlerin eşleşmemesi (mutabakat hatası, yanıt kodu 95). Cihaz 41 işlemi bankaya tek tek yeniden göndermeye çalışıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarj cihazına takın. Batarya şu an %31 ve toplu gönderim sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın ve kullanmayın. Gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın, bir kez daha deneyin.
> 
> Gün sonu alınmadığı sürece bu günün işlemleri ödemeye girmez, bu yüzden acele edin. Denediğinizde hâlâ hata alırsanız ekrandaki mesajı bana yazın, hemen destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu mutabakat hatası veriyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. O tarihten sonraki 41 işlem cihazda gönderilmeyi bekliyor. Bu işlemler gün sonu alınana kadar ödemeye girmez.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Bataryası şu an yüzde 31, gün sonu sırasında kapanmaması için şarjda tutun.
> 2. Cihazı kapatmayın ve kart okutmayın. Cihaz bekleyen işlemleri tek tek yeniden gönderecek. Bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 4. Hata yine devam ederse bana cihazın ekranda gösterdiği mesajı yazın. Sizin için destek kaydı açayım.
> 
> Bu adımları denedikten sonra sonucu bana yazabilir misiniz?

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu mutabakat hatası verdi ve gönderilmeyi bekleyen 41 işlem var. Bu işlemler gün sonu alınana kadar ödemeye girmiyor. Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Bataryası şu an yaklaşık yüzde 31.
> 2. Cihazı kapatmadan en az birkaç dakika bekleyin. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor. Bu sırada kapatmayın.
> 3. Bekledikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, ekrandaki mesajı yazıp bana bildirin. Bu durumda destek kaydı açacağım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu işlemi mutabakat hatası nedeniyle tamamlanamamış. Cihazda gönderilmeyi bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler hakedişe girmez, bu yüzden şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Bataryası şu an yüzde 31, toplu gönderim sırasında kapanmaması gerekiyor.
> 2. Cihazı kapatmayın. Cihaz işlemleri tek tek yeniden gönderiyor. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin. Fabrika ayarına döndürmeyin ve işlem kayıtlarını silmeyin, bunlar kayıp yaratabilir.
> 
> Bu adımları denedikten sonra sonucu bana yazın. Hata devam ederse destek kaydı açacağım. Ekranda yazan mesajı da bana iletirseniz kayda ekleyebilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 6) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu işlemi tamamlanamamış. Cihaz, 41 işlemi merkeze gönderemediği için bir "mutabakat hatası" bildiriyor. Bu işlemler gün sonu alınana kadar hakedişe girmez, o yüzden önemli.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve elektriğe takın. Batarya şu an %31, kapanırsa gönderim yarıda kalabilir.
> 2. Cihazı çevrimiçi tutun ve birkaç dakika bekleyin. Cihaz bekleyen işlemleri tek tek gönderiyor; işlem sayısına göre birkaç dakika sürebilir.
> 3. Bekledikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, cihazın ekranında yazan mesajı bana yazın. Bu durumda destek kaydı açacağım. Gün sonu almasanız da cihaz çevrimiçi kaldığı sürece otomatik gün sonu saatinde tekrar deneyebilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 7) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihaz, gönderilmeyi bekleyen 41 işlem olduğunu ve önceki denemede mutabakat hatası (95) verdiğini bildiriyor. Yani cihaz işlemleri tek tek yeniden gönderiyor olabilir.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın, fişini çekmeyin ve kapatmayın. Ekranda gönderim sürüyorsa bitmesini bekleyin. 41 işlem birkaç dakika sürebilir.
> 2. Cihazın şarjını takın. Batarya şu an %31.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Ekranda gördüğünüz mesajı da yazarsanız kayda ekleyeyim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınızda (PS000005) gün sonu alınamıyor. Cihaz çevrimiçi, ama önceki gün sonunda işlem kayıtları tutmadığı için gönderilmeyi bekleyen toplu gönderim var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, o tarihten beri kapatılmayı bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden şimdi yapmanız gereken şu:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31, gönderim sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın ve kapatmaya zorlamayın. Gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamazsa cihazı kapatıp bir kez açın ve yeniden deneyin. Fabrika ayarına döndürmeyin ve işlem kayıtlarını silmeyin, bu işlemlerin kaybolmasına yol açar.
> 
> Gönderim tamamlanmaz ya da deneme yine başarısız olursa bana haber verin, destek kaydı açayım. Kayda son başarılı gün sonu zamanını ve cihaz ekranındaki mesajı yazmak işe yarar, o yüzden ekranda ne yazdığına da bakın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu başarısız olmuş. Cihaz, gönderilmeyi bekleyen 41 işlemi işyerinize aktaramadığı için son başarılı gün sonu 1 Aralık 22:05'te. Yani 2 Aralık'ın işlemleri henüz kapanmadı ve hakedişe girmedi.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve elektrik kablosuna takın. Batarya şu an %31.
> 2. Cihazın toplu gönderim yapmasını bekleyin. İşlem sayısına göre birkaç dakika sürebilir. Ekranda ilerleme görünüyorsa kapanana kadar bekleyin.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da ekranda hata mesajı değişmeden kalırsa bana haber verin. Hata mesajını yazarsanız destek kaydını hemen açarım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızı kontrol ettim (PS000005). Cihaz çevrimiçi, yani bağlantısında sorun yok. Son başarılı gün sonu 2 Aralık 22:05'te alınmış. Bu tarihten beri 41 işlem gönderilmeyi bekliyor. Son denemede "mutabakat tutmadı" (95) hatası çıkmış. Bu durumda cihaz işlemleri tek tek yeniden gönderir.
> 
> Şu adımları izleyin:
> 
> 1. Cihazı kapatmayın. Ekranda hata varsa bu mesajı kapatmayın, cihaz gönderime devam ediyor olabilir.
> 2. Birkaç dakika bekleyin. 41 işlem olduğu için birkaç dakika sürebilir.
> 3. Sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın, pilini de şarja takın (şu an %31), sonra bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ekrandaki mesajı bana yazın. Destek kaydı açarım. Bu arada gün sonu alınmadığı sürece bugünkü ve dünkü satışlar hakedişe girmez.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
