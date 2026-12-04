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

> Cihazınızda (PS000005, M50) gün sonu hatası görünüyor. Cihaz çevrimiçi, ama son gün sonu 1 Aralık 22:05'te alınmış. Dünkü (2 Aralık) işlemleriniz henüz kapatılmamış. Bekleyen 41 işlem var. Bu işlemler gün sonu alınmadan ödemeye girmez, bu yüzden önce gün sonunu tamamlamanız önemli.
> 
> Şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31, gönderim sırasında kapanmasın.
> 2. Cihazı kapatmayın ve kapatmaya çalışmayın. Cihaz kendi başına işlemleri tek tek yeniden gönderiyor (mutabakat hatası, yanıt kodu 95). Bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunların hiçbiri işe yaramazsa bana haber verin, destek kaydı açayım. Kayıt numarasını ve ekipten dönüşü size bildiririm. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor. Acil durumda 0850 000 00 00'ı arayabilirsiniz.
> 
> Denemeden sonra ekranda yazan mesajı bana yazabilir misiniz?

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlantısı iyi görünüyor. Sorun, bekleyen 41 işlemin toplu gönderiminde. Gün sonu alınmadığı için bu işlemler henüz hakedişe girmiyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazın şarj cihazına takılı olduğundan emin olun. Batarya şu an yüzde 31.
> 2. Cihazı kapatmayın ve kasada bekletin. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor. Bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana sonucu yazın, destek kaydı açayım. Hatanın ekranda ne yazdığını da söylerseniz kayda ekleyeyim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu mutabakatı tutmadığı için işlemleri toplu gönderemiyor. Şu an cihazda gönderilmeyi bekleyen 41 işlem var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve elektrik bağlantısını kesmeyin. Batarya %31, o yüzden şarjlı kalmasına dikkat edin.
> 2. Cihazın "toplu gönderim" ya da gün sonu işlemini bitirmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da ekrandaki hata aynı şekilde devam ederse bana haber verin, destek kaydı açayım. Kayda ekrandaki mesajı da yazmam gerekecek, lütfen hata mesajını bana iletin.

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

> Cihazınızda (PS000005, M50) gün sonu alınamamasının nedeni, gün sonu toplamlarının bankayla eşleşmemesi (mutabakat hatası, kod 95). Cihaz şu an çevrimiçi ve bağlantısı sorun değil. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, o tarihten beri kapatılmamış 41 işlem bekliyor. Cihaz bu işlemleri tek tek yeniden göndermeye çalışıyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve kullanmaya devam edin. İşlemler gönderilirken cihazın açık kalması gerekiyor.
> 2. Cihazı şarja takın. Batarya şu an yüzde 31.
> 3. Birkaç dakika (işlem sayısına göre daha uzun sürebilir) bekleyin, sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata alırsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa size bildirin, destek kaydı açayım. Kayıt numarasını ve destek ekibinin dönüş saatini de paylaşırım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlantısı çalışıyor. Sorun, cihazın işlemleri kapatamaması: son gün sonunda mutabakat hatası (95) oluşmuş ve 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın. Batarya %31, şarj cihazına takın ve açık bırakın.
> 2. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor. Bu birkaç dakika sürebilir, bu sırada cihazı kapatmayın.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, bekleyen işlemler kaybolabilir.
> 
> Denediğinizde ekranda ne yazdığını bana yazar mısınız? Adımlardan sonra hâlâ alamazsanız teknik ekibe destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 6) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Köşe Kafe'nin kasasındaki cihaz (PS000005) çevrimiçi görünüyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda 41 işlem gönderilmeyi bekliyor ve "mutabakat tutmadı (95)" hatası var. Bu yüzden gün sonu tamamlanamıyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31, gönderim sırasında kapanmasını istemeyiz.
> 2. Cihazı kapatmayın. Gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, bana haber verin. Destek kaydı açıp ekibe ayrıntıları ileteceğim. Bu arada kart işlemlerinizin kaybolmaması için cihazda işlem kaydını silmeyin ve cihazı fabrika ayarlarına döndürmeyin.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 7) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu bekleyen 41 işlem var ve son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihaz, işlemleri tek tek yeniden gönderemediği için gün sonunu tamamlayamıyor. Şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarj aletine takın. Batarya %31, işlemler gönderilirken cihazın kapanması işlemleri bozabilir.
> 2. Cihazı kapatmayın ve kasada kullanmayın. Cihaz işlemleri tek tek yeniden gönderiyor. 41 işlem için birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ekranda yazan mesajı bana yazın, destek kaydı açayım. Mesajı yazarken cihazın ekranındaki yazıyı aynen iletin.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor ama gün sonu bir mutabakat hatası veriyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, şu an gün sonunu bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler hakedişe girmez, bu yüzden sorunu şimdi çözmek önemli.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31.
> 2. Cihazı kapatmayın. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor, bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra gün sonu hâlâ alınamazsa, cihazın ekranında yazan mesajı bana yazın. Bunu destek ekibine iletmek üzere kayıt açacağım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) şu an çevrimiçi ve bağlantısı var. Gün sonu, önceki mutabakat hatası nedeniyle gönderilmeyi bekleyen 41 işlem yüzünden alınamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu işlemler gün sonu alınana kadar hakedişe girmez, bu yüzden sorunu bugün çözmek önemli.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya %31, gönderim sırasında kapanmaması için şarjda tutun.
> 2. Cihazın ekranında işlemlerin gönderildiğini gösteren bir ekran varsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir. Bu sırada cihazı kapatmayın.
> 3. Bitince gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da gönderim tamamlanmazsa bana bildirin, destek kaydı açayım. Ekranda gördüğünüz mesajı da yazarsanız kayda ekleyebilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama dünkü gün sonu (1 Aralık, 22:05'te alınmış) son başarılı gün sonunuz. Bundan sonraki işlemler toplu gönderilmeyi bekliyor. Ekrandaki hata, cihazla bankanın kayıtları arasında bir uyuşmazlık olduğunu gösteriyor (yanıt kodu 95). Bu durumda cihaz işlemleri tek tek yeniden gönderir. Bekleyen 41 işlem var.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı prize takın ya da şarjını doldurun. Şu an batarya %31.
> 2. Cihazı kapatmayın ve kart okutmayın. Toplu gönderim, işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın, bir kez daha deneyin.
> 
> Bunlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Kayda terminal numarasını ve ekrandaki mesajı ekleyeceğim. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Acil durumlarda 0850 000 00 00 numaralı hattı arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
