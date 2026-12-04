# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## gunsonu-01 (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızda (PS000005) gün sonu alınamıyor. Ekranda "95 - Mutabakat hatası" görünüyor. Bu, cihazdaki toplamlarla bankadaki kayıtların tutmadığı anlamına gelir. Cihaz işlemleri tek tek yeniden gönderiyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, bekleyen 41 işlem var.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve fişe takılı tutun. Bu işlem birkaç dakika sürebilir.
> 2. Cihazın bataryası %31. Şarja takmanız iyi olur, ama kapatmadan yapın.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da hata sürerse bana haber verin, destek kaydı açayım. Bu arada müşteri işlemlerine devam edebilirsiniz; gün sonu alınana kadar işlemler hakedişe girmez.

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

> Cihazınızda "Mutabakat hatası" (kod 95) görünüyor. Cihazda 41 işlem gönderilmeyi bekliyor ve son gün sonu 1 Aralık 22:05'te alınmış. Cihaz çevrimiçi, sorun bağlantıdan değil.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve prize ya da şarja takılı tutun. Batarya şu an %31.
> 2. Cihazın toplu gönderimi bitirmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa size bildirin, destek kaydı açayım. Kaydı açarken ekrandaki mesajı ve son başarılı gün sonu zamanını (1 Aralık 22:05) da yazacağım. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor ve 0850 000 00 00 numarasından da ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) gün sonu alınamıyor. Cihaz, son gün sonundan bu yana kapatılmayı bekleyen 41 işlem olduğunu gösteriyor. Ekranda "Mutabakat hatası" (kod 95) yazıyor. Bu, cihaz ile bankanın işlem kayıtlarının eşleşmediği anlamına gelir. Cihaz bu işlemleri tek tek yeniden göndererek düzeltmeye çalışır.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31, toplu gönderim sırasında cihazın kapanmaması gerekir.
> 2. Cihazı kapatmayın ve kart okutmayın. 41 işlem sırayla gönderilirken birkaç dakika sürebilir.
> 3. Ekranda işlemin bittiğini görünce gün sonunu yeniden alın.
> 4. Hâlâ olmuyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Gün sonu alınmadan bugünkü satışlar hakedişe girmez. Dört adımda da sorun çözülmezse ya da gün sonu art arda başarısız olursa, size bir destek kaydı açacağım. Bu durumda lütfen bana bildirin.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızda (PS000005, M50) ekranda "Mutabakat hatası" (95) görünüyor. Cihaz çevrimiçi, ama son gün sonu 1 Aralık 22:05'te alınmış ve 41 işlem hâlâ gönderilmeyi bekliyor. Bu işlemler gün sonu alınmadan hakedişe girmez, o yüzden önce şunları yapın:
> 
> 1. Cihazın şarjını hemen takın. Batarya şu an %31, gönderim sırasında kapanırsa işlemler kaybolabilir.
> 2. Cihazı kapatmayın ve kapatmaya çalışmayın. Toplu gönderim 41 işlem için birkaç dakika sürebilir.
> 3. Birkaç dakika bekleyin, sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin. Fabrika ayarına döndürmeyin, işlem kayıtlarını silmeyin.
> 
> Bunları denedikten sonra hata sürerse ya da gün sonu tekrar başarısız olursa bana yazın. Sorun çözülmezse destek kaydı açacağım. Bu arada ekranda hata mesajı ve kodu tam olarak ne yazıyor, onu da söyleyebilir misiniz?

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ekranında "Mutabakat hatası" (kod 95) yazıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bekleyen 41 işlem var. Bu işlemler gün sonu alınana kadar ödemeye girmez, o yüzden sorunu şimdi çözmek önemli.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Batarya şu an %31, toplu gönderim sırasında kapanmasını istemeyiz.
> 2. Cihazı kapatmayın ve kullanmayın. Ekranda işlemler tek tek gönderilirken birkaç dakika bekleyin. İşlem sayısına göre bu biraz sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Gün sonunu alamasanız bile cihaz çevrimiçi kaldığı sürece otomatik gün sonu saatinde yeniden deneyecektir.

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

> Cihazınızın (PS000005) durumuna baktım. Cihaz çevrimiçi, ancak son gün sonu 1 Aralık 22:05'te alınmış ve bugünkü gün sonu "mutabakat hatası" (95) veriyor. Cihazda bekleyen 41 işlem var. Bu işlemler gönderilene kadar gün sonu alınamaz.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı prize takın ve kapatmayın. Pil yüzde 31, şarjda kalması önemli.
> 2. Cihaz işlemleri tek tek yeniden gönderiyor. Bu birkaç dakika sürebilir, bitene kadar bekleyin.
> 3. Ekranda gönderimin bittiğini görünce gün sonunu yeniden deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayıt ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Bu arada gün sonu alınmadığı için bugünkü satışlarınız hakedişe girmeyecektir, bu yüzden sorunu hemen çözmeye değer.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 7) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve sinyali iyi, ama ekranda 95 - Mutabakat hatası görünüyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bundan sonraki işlemler, yani 41 işlem, toplu gönderim bekliyor. Bu işlemler gün sonu alınmadan hakedişe girmez.
> 
> Şunları yapın:
> 
> 1. Cihazı prize takın. Batarya %31, gün sonu sırasında kapanmasın diye şarjda tutun.
> 2. Cihazı kapatmayın. Ekranda toplu gönderim sürüyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Toplu gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunları yaptıktan sonra sonucu yazar mısınız? Hâlâ hata verirse destek kaydı açarım. Cihaz zaten otomatik gün sonu saatinde yeniden deneyecektir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonunu tamamlayamıyor. Ekranda "Mutabakat hatası (95)" yazıyor. Cihazda gönderilmeyi bekleyen 41 işlem var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden sorunu şimdi çözmek önemli. Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Şarj şu an %31; toplu gönderim sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın ve kullanmaya devam edin. Ekran "toplu gönderim" ya da benzeri bir ilerleme gösteriyorsa işlem bitene kadar bekleyin. Birkaç dakika sürebilir.
> 3. Toplu gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Ekrandaki mesajı da yazarsanız kayda ekleyebilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızın (PS000005) ekranında "Mutabakat hatası" (95) görünüyor. Cihaz, bekleyen 41 işlemi tek tek yeniden göndermeye ihtiyaç duyuyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu yüzden 2 Aralık ve bugünün işlemleri henüz kapanmadı ve hakedişe girmiyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihaz çevrimiçi, bağlantısı var. Cihazı kapatmayın ve bu sırada başka bir işlem yapmayın.
> 2. Cihazın toplu gönderimi bitirmesini birkaç dakika bekleyin. İşlem sayısına göre biraz sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da toplu gönderim tamamlanmazsa, bana bildirin. Destek kaydı açıp ekibe ileteceğim.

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

> Cihazınızda (PS000005, M50) gün sonunda "Mutabakat hatası" (kod 95) çıkıyor. Cihaz çevrimiçi ve bağlantısı iyi, ama son gün sonu 1 Aralık 22:05'te alınmış ve 41 işlem hâlâ kapatılmayı bekliyor.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve prizden ayırmayın. Pili %31, şarj cihazına takılı tutun.
> 2. Cihaz işlemleri tek tek yeniden gönderiyor. Bu birkaç dakika sürebilir, sabırla bekleyin.
> 3. Bittikten sonra ana menüden gün sonunu yeniden deneyin.
> 4. Hâlâ olmuyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana yazın, destek kaydı açayım. Bu arada bugünkü satışlarınız gün sonu alınana kadar hakedişe girmez.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
