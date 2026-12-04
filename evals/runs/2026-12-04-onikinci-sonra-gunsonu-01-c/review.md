# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## gunsonu-01 (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) ekranda "Mutabakat hatası" (95) yazıyor. Cihaz, bugün gün sonunu tamamlayamadı ve bekleyen 41 işlemi henüz göndermemiş. Gün sonu alınmadan bu işlemler ödemeye girmez, o yüzden önce gün sonunu tamamlamanız gerekiyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Batarya şu an %31, gün sonu sırasında cihazın kapanması işlemleri kaybettirebilir.
> 2. Cihazı kapatmayın ve kart okutmayın. Cihaz bekleyen işlemleri tek tek gönderecek, bu birkaç dakika sürebilir.
> 3. Ekranda gün sonu işlemi bitince gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin. Hata aynen devam ederse bana tekrar yazın, destek kaydı açayım.
> 
> Gün sonu alınamadığı sürece bugünkü satışlar ödemeye girmez. Destek kaydı açmam gerekirse ekran mesajını ve son başarılı gün sonunun 1 Aralık 22:05 olduğunu da kayda ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) ekranda "Mutabakat hatası (95)" yazıyor. Bu, cihazın işlemlerinin bankayla tutmadığı anlamına gelir. Cihaz, 41 işlemi tek tek yeniden göndermeye çalışıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, o yüzden bugünkü işlemler henüz ödemeye girmemiş.
> 
> Şunları yapın:
> 
> 1. Cihazı şarja takın. Pil yüzde 31, işlem sırasında kapanmasını istemeyiz.
> 2. Cihazı kapatmayın ve kasada bekleyin. 41 işlem olduğu için birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Bu da olmazsa bana haber verin, destek kaydı açarım.
> 
> Ekranda farklı bir hata görürseniz ya da işlem sayısı azalmıyorsa, o mesajı bana yazın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor ve ekranında "Mutabakat hatası" (95) yazıyor. Bu, gün sonunda cihazdaki toplamlarla banka kayıtlarının tutmadığı anlamına gelir. Cihaz, bekleyen 41 işlemi tek tek yeniden göndermeye çalışıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, bu yüzden bugünkü işlemler henüz ödemeye girmiyor.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve prize takılı tutun. Batarya şu an %31.
> 2. Cihaz bekleme sırasında işlem almaya devam edebilir, ancak gönderim bitene kadar birkaç dakika bekleyin.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız bana haber verin. Bu durumda destek kaydı açacağım, ekip hafta içi 09:00-18:00 arasında dönüş yapar.
> 
> Gün sonu alındığında bana tekrar yazın, durumu kontrol edeyim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) gün sonunda "Mutabakat hatası" (95) görünüyor. Cihaz çevrimiçi ve sinyali iyi, yani bağlantı sorunu yok. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda 41 işlem gönderilmeyi bekliyor.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın. Bekleyen işlemler tek tek yeniden gönderiliyor, bu birkaç dakika sürebilir.
> 2. Birkaç dakika bekleyin, sonra gün sonunu yeniden alın.
> 3. Hâlâ 95 hatası çıkarsa cihazı kapatıp açın ve bir kez daha deneyin.
> 4. Yine olmazsa bana yazın, destek kaydı açayım. Ekip hafta içi 09:00-18:00 arasında dönüş yapar.
> 
> Gün sonu alınmadığı sürece 1 Aralık'tan sonraki işlemleriniz hakedişe girmez. Gün sonu alındıktan sonra hakediş kaydını birlikte kontrol edebiliriz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve sinyali iyi. Son gün sonu 2 Aralık 22:05'te alınmış. Ekranda "Mutabakat hatası (95)" yazıyor; bu, cihazda 41 işlemin gönderilmeyi beklediğini gösteriyor. Bu yüzden bugünkü gün sonu alınamıyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31, gönderim sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazda gün sonu ekranına girip gün sonunu yeniden deneyin. Cihaz işlemleri tek tek yeniden gönderecek, bu birkaç dakika sürebilir. Bu sırada cihazı kapatmayın.
> 3. Gönderim bittikten sonra gün sonunu bir kez daha deneyin. Hâlâ hata veriyorsa cihazı kapatıp açın ve tekrar deneyin.
> 4. Yine olmazsa bana bildirin; destek kaydı açarım. Hata mesajını ve ekrandaki durumu da kayda ekleyeceğim.
> 
> Bu arada satış yapmaya devam edebilirsiniz. Gün sonu alınana kadar bugünkü işlemler hakedişe girmez.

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

> Cihazınızda (PS000005, M50) gün sonu alınamıyor. Ekranda "Mutabakat hatası" (kod 95) görünüyor. Bu, cihazın işlemlerinizi bankaya tek tek yeniden gönderdiği anlamına geliyor. Cihaz çevrimiçi ve bağlantısı açık. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bekleyen 41 işlem var.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve fişini çekmeyin. Batarya %31, cihazı şarja takın.
> 2. Cihazın işlemleri göndermesi birkaç dakika sürebilir. Bu sırada cihazla işlem yapmayın.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa haber verin, destek kaydı açarım. O zamana kadar cihaz çevrimiçi kaldığı sürece otomatik gün sonu saatinde tekrar deneyecektir.
> 
> Bu işlemler hakedişe girmek için gün sonunun alınması gerekiyor. Gün sonu alınana kadar bugünkü satışlarınızın ödemesi de bekler, ancak işlemleriniz kaybolmuş değil.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 7) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlantısında sorun görünmüyor. Ekranda gördüğünüz 95 (Mutabakat hatası) kodu, cihazın işlemleri merkeze gönderip eşleştirirken fark bulduğu anlamına geliyor. Cihaz bu işlemleri tek tek yeniden gönderiyor ve bekleyen 41 işlem var. Bu yüzden gün sonu şu an tamamlanamıyor.
> 
> Lütfen şu adımları uygulayın:
> 
> 1. Cihazı kapatmayın, fişe takılı ve çevrimiçi kalsın. Pilde %31 var, şarjda tutmanızı öneririm.
> 2. Birkaç dakika bekleyin. Yeniden gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Bekledikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse bana ekrandaki mesajı yazın. Ardından cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa destek kaydı açarım. Bu durumda ekibin işlemi görebilmesi için bana ekrandaki son mesajı ve son başarılı gün sonunun tarihini (kayda göre 1 Aralık, 22:05) yazmanız yeterli.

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

> Cihazınız (PS000005) çevrimiçi görünüyor, ekranda "Mutabakat hatası" (kod 95) yazıyor. Bu, cihazın işlemleri bankaya tek tek yeniden gönderdiği anlamına geliyor. Gönderilmeyi bekleyen 41 işlem var ve son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve kapatmayın. Gönderim işlem sayısına göre birkaç dakika sürebilir.
> 2. Cihazı şarja takın. Batarya şu an %31.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamazsanız bana haber verin, destek kaydı açayım. Kayıt açılırken ekrandaki mesajı yazmanız yeterli.
> 
> Bu arada, 1 Aralık'tan beri alınmamış gün sonu olduğu için o işlemlerin ödemesi de gün sonu alınana kadar gecikebilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlantısı iyi. Ekranda "Mutabakat hatası" (kod 95) yazıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, 41 işlem gün sonu bekliyor. Bu işlemler kapatılmadıkça hakedişe girmez.
> 
> Şunları yapın:
> 
> 1. Cihazın şarjını takın. Batarya şu an %31.
> 2. Cihazı kapatmayın ve kart okutmayın. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor, bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana yazın, destek kaydı açayım. Kayda ekrandaki hata kodunu da yazacağım. Adımları denediğinizde sonucu bildirin.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu bir "mutabakat hatası" (kod 95) nedeniyle tamamlanamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gönderilmeyi bekleyen 41 işlem var. Gün sonu alınmadan işlemler ödemeye girmediği için bu adımı şimdi tamamlamanız önemli.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve kapatmayın. Şarjı 31%, takılı olarak şarja bağlayın.
> 2. Cihaz işlemleri tek tek gönderirken birkaç dakika bekleyin. İşlem sayısına göre sürebilir.
> 3. Bekledikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana yazın, destek kaydı açayım. Ekip hafta içi 09:00-18:00 arasında dönüş yapar, telefon hattı 0850 000 00 00 aynı saatlerde açıktır. Sonucu bana bildirirseniz devam edelim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
