# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## gunsonu-01 (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) ekranda 95 - Mutabakat hatası veriyor. Cihaz çevrimiçi, ama son gün sonu 1 Aralık 22:05'te alınmış ve 41 işlem gönderilmeyi bekliyor. Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden aşağıdakileri sırayla deneyin:
> 
> 1. Cihazın fişini ve kabloyu kontrol edin. Batarya %31, mümkünse şarja takın.
> 2. Gün sonunu yeniden başlatın. Cihaz işlemleri tek tek yeniden gönderecek; bu birkaç dakika sürebilir. Bu sırada cihazı kapatmayın.
> 3. İşlem bitince gün sonunu bir kez daha deneyin.
> 4. Hâlâ alınmıyorsa cihazı kapatıp açın ve tekrar deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da toplu gönderim tamamlanmazsa bana haber verin, destek kaydı açayım. Kayda son başarılı gün sonu tarihini ve ekrandaki mesajı ekleyeceğim.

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

> Cihazınızda (PS000005, M50) ekranda "Mutabakat hatası" (95) yazıyor. Cihaz, son gün sonundan beri bekleyen 41 işlemi bankaya tek tek yeniden gönderiyor. Bu, gün sonunun alınamamasının nedeni.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve kasadan ayırmayın. Şarjı düşük (%31), şarj aletini takıp açık tutmanız iyi olur.
> 2. Cihazın yanında bekleyin ve ekranda gönderimin bittiğini ya da bir mesaj çıkmasını bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınmıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da gün sonu alınamazsa ya da gönderim tamamlanmazsa bana haber verin, destek kaydı açayım. Bu durumda cihazın ekranında gördüğünüz mesajı ve gün sonunun son kez ne zaman alındığını (2 Aralık, 22:05) da kayda ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızın (PS000005) ekranında "Mutabakat hatası (95)" görünüyor. Cihaz çevrimiçi, ama son başarılı gün sonu kaydı 1 Aralık 22:05. Cihazda gönderilmeyi bekleyen 41 işlem var. Bu işlemler gün sonu alınmadan hakedişe girmez, bu yüzden önce aşağıdakileri yapın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31 ve toplu gönderim sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın, işlem yapmayın ve birkaç dakika bekleyin. Cihaz 41 işlemi tek tek yeniden gönderecek ve bu biraz sürebilir.
> 3. Ekranda işlemin bittiğini görünce gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayda ekrandaki mesajı ve son başarılı gün sonu zamanını ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `create_ticket` {"category": "gun_sonu", "priority": "NORMAL", "terminal_id": "PS000005", "summary": "Köşe Kafe (M0003) gün sonu alınamıyor. Terminal PS000005 (M50, GPRS) çevrimiçi, pil %31. Ekranda \"Mutabakat hatası\" (95) görünüyor. Son başarılı gün sonu 1 Aralık 22:05. Cihazda 41 açık işlem toplu gönderim bekliyor. Kılavuzdaki toplu gönderim beklemesi ve gün sonu yeniden denemesi yapıldı/yapılıyor; sorun sürerse destek ekibinin incelemesi gerekiyor."} → ok

**Asistan:**

> Cihazınızın (PS000005) gün sonunda "Mutabakat hatası" (95) verdiğini gördüm. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda gönderilmeyi bekleyen 41 işlem var. Bu yüzden destek kaydı açtım.
> 
> Kayıt numarası: TK000001. Destek ekibi çalışma saatlerinde (hafta içi 09:00-18:00) size dönüş yapacak.
> 
> Şimdi şunları yapın:
> 1. Cihazın şarjını takın. Pil %31, işlem sırasında kapanmasın.
> 2. Cihazı kapatmayın. Toplu gönderim birkaç dakika sürebilir, 41 işlem olduğu için bekleyin.
> 3. Ekrandaki mesajı kontrol edip gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin. Yine olmazsa bana yazın, kayda ekleyeyim.
> 
> Fabrika ayarına döndürmeyin ve işlem kayıtlarını silmeyin, bunlar işlemlerin kaybolmasına yol açabilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) mutabakat hatası (95) var. Cihaz, gün sonunda kapatılmayı bekleyen 41 işlemi tek tek yeniden gönderiyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu işlemler kapanmadan hakedişe girmez, o yüzden sırayla şunları yapın:
> 
> 1. Cihazı kapatmayın ve şarj kablosunu takılı tutun. Batarya şu an %31.
> 2. Ekranda toplu gönderim sürüyorsa bitene kadar bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Cihaz çevrimiçi kaldığı sürece otomatik gün sonu saatinde de yeniden denenir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 6) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızın (PS000005) ekranında "Mutabakat hatası" (95) yazıyor. Cihaz şu an çevrimiçi, ama son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bugünkü 41 işlem henüz kapatılmamış durumda. Bu işlemler gün sonu alınmadan ödemeye girmez.
> 
> Şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31.
> 2. Cihazı kapatmayın. Ekranda toplu gönderim sürüyor olabilir, 41 işlem olduğu için birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Dört adımdan sonra gün sonu hâlâ alınamazsa bana haber verin, destek kaydı açayım. Kayda terminal numarası, ekrandaki mesaj ve son başarılı gün sonu zamanı yazılır. Desteğe ulaşmak için telefon hattı hafta içi 09:00-18:00 arasında 0850 000 00 00 numarasından açık.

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

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu mutabakat hatası (95) verdi ve 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Batarya şu an %31.
> 2. Cihazı kapatmayın ve kapatmaya çalışmayın. Toplu gönderim birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamazsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da gün sonu alınamazsa bana haber verin. Bu durumda destek kaydı açacağım. Kayda ekrandaki mesajı ve son başarılı gün sonu zamanını ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızda (PS000005, M50) gün sonu alınamıyor. Ekranda "95 - Mutabakat hatası" yazıyor. Bu, cihazın toplamlarıyla banka kayıtlarının tutmadığı anlamına geliyor. Cihaz, bekleyen 41 işlemi tek tek yeniden gönderiyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve prize takın. Bataryası %31, gönderim sırasında kapanmasın.
> 2. Cihazın kendi işlemleri göndermesini birkaç dakika bekleyin. İşlem sayısı fazla olduğu için sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamazsa cihazı kapatıp açın, bir kez daha deneyin. Fabrika ayarına döndürmeyin, işlem kayıtlarını silmeyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayıtta cihaz numarası, ekrandaki mesaj ve son başarılı gün sonu zamanı yer alacak. Bu arada cihazın çevrimiçi kalması yeterli, otomatik gün sonu saati de bu sırada yeniden deneyecek.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızı kontrol ettim (PS000005). Cihaz şu an çevrimiçi ve bağlantısı iyi, ancak ekranında "Mutabakat hatası (95)" yazıyor. Bu, gün sonundaki toplamların bankayla tutmadığı anlamına gelir. Cihaz işlemleri tek tek yeniden gönderecek, bu sırada cihazı kapatmamanız gerekiyor.
> 
> Şu adımları izleyin:
> 
> 1. Cihazın şarjını takın. Bataryası şu an yüzde 31; gönderim sırasında kapanırsa işlemler kaybolabilir.
> 2. Cihazı kapatmayın. Ekranda toplu gönderimin sürdüğünü gösteren bir durum varsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir. Cihazda 41 gönderilmemiş işlem görünüyor.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı bir kez kapatıp açın, sonra tekrar deneyin. Bunu da yapıp sorun sürerse söyleyin, destek kaydı açayım.
> 
> Not: Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu alınmadan bugünkü işlemler hakedişe girmez, bu yüzden sorunu bugün içinde çözmek önemli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor. Ekranda "95 Mutabakat hatası" yazıyor. Bu, cihazın son gün sonunda işlemleri eşleştiremediği ve 41 işlemin bekleyen toplu gönderimde olduğu anlamına geliyor. Bu işlemler kapanmadan hakedişe girmez, o yüzden önce gönderimin bitmesini bekleyelim.
> 
> 1. Cihazı kapatmayın ve kasadan kaldırmayın. Batarya %31, cihazı şarja takın.
> 2. Cihazın toplu gönderimi yapması için birkaç dakika bekleyin. 41 işlem olduğu için birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da toplu gönderim tamamlanmazsa bana haber verin, destek kaydı açayım. Bu arada cihazda yazan hatayı ve kaç dakikadır beklediğinizi de yazın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
