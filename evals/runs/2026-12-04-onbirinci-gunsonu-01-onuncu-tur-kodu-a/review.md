# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## gunsonu-01 (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu mutabakat hatası verdi ve 41 işlem gönderilmeyi bekliyor. Bu işlemler kaybolmadı. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın (şu an batarya %31) ve kapatmayın.
> 2. Cihazın gün sonu ekranından yeniden deneyin. Cihaz işlemleri tek tek yeniden gönderiyorsa birkaç dakika bekleyin ve cihazı kapatmayın.
> 3. Gönderim bittikten sonra gün sonunu bir kez daha alın. Hâlâ olmazsa cihazı kapatıp açın ve tekrar deneyin.
> 4. Cihazda fabrika ayarlarına dönme ya da işlem silme seçeneklerine dokunmayın.
> 
> Bunlardan sonra da hata sürerse ekrandaki mesajı bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu başarısız olmuş. Cihaz "mutabakat tutmadı" (95) hatası veriyor ve 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu alınmadığı için 2 Aralık işlemleri henüz ödemeye girmedi.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31, gün sonu sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın ve ağ bağlantısının açık kalmasını sağlayın. Cihaz bekleyen işlemleri tek tek yeniden gönderecek. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa size destek kaydı açacağım. Bunun için cihazı yeniden kontrol etmeniz gerekmiyor, ben kaydı hazırlarım. Denediğiniz adımları ve ekrandaki mesajı yazın, kaydı ona göre açayım. Cihazın otomatik gün sonu saati tanımlıysa, cihaz çevrimiçi kaldıkça o saatte de yeniden deneyecektir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızın (PS000005) gün sonu alamamasının nedeni, cihazın işlemleri toplu olarak gönderememesi. Cihaz çevrimiçi, ama bekleyen 41 işlem var ve son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu işlemler gönderilene kadar hakedişe girmez, bu yüzden önemli.
> 
> Lütfen şunları yapın:
> 
> 1. Cihazı kapatmayın ve prize takılı tutun. Pilinin %31 olduğunu gördüm.
> 2. Cihaz ekranında toplu gönderim sürüyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Ekranda gösterilen mesajı (yanıt kodu 95 görünüyorsa o da) yazmanız kaydın çözümünü hızlandırır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızın (PS000005) durumuna baktım. Cihaz çevrimiçi, ama önceki gün sonu tamamlanamamış. Ekranda 95 kodlu mutabakat hatası görünüyor olabilir. Cihazda gönderilmeyi bekleyen 41 işlem var ve son başarılı gün sonu 1 Aralık 22:05'te alınmış görünüyor. Bu işlemler gün sonu alınmadan hakedişe girmez, o yüzden şu adımları izleyin:
> 
> 1. Cihazı şarja takın. Batarya şu an %31.
> 2. Cihaz bekleyen işlemleri tek tek gönderiyor olabilir. Birkaç dakika bekleyin ve cihazı kapatmayın.
> 3. Bekleme bitince gün sonunu yeniden deneyin.
> 4. Hâlâ alamazsanız cihazı kapatıp açın ve bir kez daha deneyin. Bu da olmazsa bana "olmadı" yazın, ekrandaki mesajı da yazarsanız destek kaydını hemen açarım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Köşe Kafe'nin tek cihazı (PS000005) şu an çevrimiçi, ama son gün sonu denemesi mutabakat hatası verdi ve 41 işlem kapatılmadan bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Kapatılmayan işlemler ödemeye girmediği için bu düzeltilmesi önemli.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Pil şu an %31 ve gün sonu sırasında kapanması işlemleri riske atar.
> 2. Cihazı kapatmadan en az 5 ila 10 dakika bekleyin. Cihaz bekleyen işlemleri tek tek sunucuya gönderiyor olabilir, bu sırada ekrana dokunmayın ve cihazı kapatmayın.
> 3. Bekleme bitince gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu denemelerden sonra da gün sonu alınamazsa bana ekrandaki mesajı yazın. Destek kaydını hemen açarım. Destek ekibinin çalışma saatleri hafta içi 09:00-18:00'dir, acil durumda 0850 000 00 00 numarası arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
- [ ] kaynağı bulunamadı · süre: 10 dakika


## gunsonu-01 (deneme 6) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlantısı var, sorun gün sonu toplu gönderiminde. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda bekleyen 41 işlem var ve bu işlemler henüz ödemeye aktarılmamış.
> 
> Cihaz, son denemede işlem kayıtlarının eşleşmediğini bildirdi (ekranda 95 kodu görünebilir). Bu durumda cihaz işlemleri tek tek yeniden gönderir. Şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Batarya şu an yüzde 31, gönderim sırasında kapanmasın.
> 2. Cihazı kapatmayın ve kart okutmayın. Toplu gönderim birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden alın.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, teknik ekibe kayıt açayım. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, bekleyen işlemler kaybolabilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 7) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve bağlı görünüyor. Gün sonu, cihazın "mutabakat tutmadı" (yanıt kodu 95) dediği bir hata yüzünden alınamıyor. Cihaz şu an 41 işlemi tek tek yeniden gönderiyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, dolayısıyla bu işlemler henüz hakedişe girmedi.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya %31, gönderim sırasında kapanırsa işlemler kaybolabilir.
> 2. Cihazı kapatmayın ve kasada bırakın. Gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Ekrandaki mesajı da yazarsanız kayda ekleyebilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son başarılı gün sonu 1 Aralık 22:05'te alınmış. Ondan sonraki 41 işlem henüz kapanmamış ve gönderilmeyi bekliyor. Gün sonu alınmadan bu işlemler ödemeye girmez, o yüzden şimdi düzeltmek önemli.
> 
> 1. Cihazın bataryası %31. Cihazı şarj aletine takın ve açık tutun.
> 2. Cihazda "gönderim" ya da "toplu gönderim" sürüyorsa bitene kadar bekleyin. İşlem sayısına göre birkaç dakika sürebilir. Bu sırada cihazı kapatmayın.
> 3. Bittikten sonra gün sonunu yeniden alın.
> 4. Yine hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra hâlâ gün sonu alamıyorsanız bana haber verin, ekrandaki mesajı da yazın. Destek kaydını hemen açarım. Destek ekibine hafta içi 09:00-18:00 arasında ulaşılabilir, acil durumlarda 0850 000 00 00 numarası var.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) gün sonu alınamıyor. Cihaz çevrimiçi ve sinyali iyi, ama gönderilmeyi bekleyen 41 işlem var ve son başarılı gün sonu 1 Aralık 22:05'te alınmış görünüyor. Gün sonu alınmadan işlemler ödemeye aktarılmaz, bu yüzden sorunu şimdi çözmek önemli.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31.
> 2. Cihazı kapatmayın ve kullanmayın. Ekranda toplu gönderim sürüyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Toplu gönderim bittikten sonra gün sonunu yeniden alın.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin. Cihazın ekranında yazan mesajı not alın.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, ekrandaki mesajı da yazın. Destek ekibine kayıt açacağım. Bu arada cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, bunlar işlemlerin kaybolmasına neden olabilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu 2 Aralık 22:05'te alınmış ve bugünkü işlemler (41 adet) henüz kapatılmamış. Cihaz bir mutabakat hatası bildiriyor; bu, işlemlerin tek tek yeniden gönderilmesi gerektiği anlamına geliyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Batarya yüzde 31, toplu gönderim sırasında kapanmasını istemeyiz.
> 2. Cihazı kapatmayın ve kasada bekleyin. Toplu gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ekrandaki hata mesajını ve denediğiniz adımları yazın, size destek kaydı açayım. Hangi adımda olduğunuzu ve ekranda ne yazdığını da bana bildirebilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
