# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## gunsonu-01 (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor ama gün sonunu kapatamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda gönderilmeyi bekleyen 41 işlem var ve bu işlemler henüz ödemeye aktarılmadı. Gün sonu alınmadan işlemler hakedişe girmez, bu yüzden aşağıdaki adımları sırayla deneyin:
> 
> 1. Cihazı şarj cihazına takın. Batarya şu an %31.
> 2. Cihazı kapatmadan birkaç dakika bekleyin. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor. Bu sırada cihazı kapatmayın.
> 3. Bekleme bittikten sonra gün sonunu yeniden alın.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, cihazın ekranında yazan mesajı bana yazın. Destek kaydını o bilgiyle açacağım. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız çevrimiçi ve bağlantısında sorun görünmüyor. Gün sonu, "mutabakat tutmadı" (95) hatası nedeniyle alınamıyor. Cihazda bekleyen 41 işlem var ve bunları sisteme göndermesi gerekiyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, yani 2 Aralık'ın işlemleri henüz kapanmamış.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31, işlem gönderirken cihazın kapanmaması için şarjda olması önemli.
> 2. Cihazı kapatmayın ve kasada ekranı açık bırakın. Cihaz bekleyen işlemleri tek tek gönderecek; 41 işlem için birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin. Bu sırada fabrika ayarına döndürmeyin ve işlem kaydı silmeyin.
> 
> Bunları denedikten sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Cihazın ekranında gördüğünüz mesajı da yazarsanız kayda ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu 1 Aralık 22:05'te alınmış. Bu tarihten sonraki 41 işlem henüz kapatılmamış. Cihaz, gün sonunda işlemleri karşılaştıramadığı için "mutabakat hatası" (95) veriyor. Bu durum genellikle cihazın işlemleri tek tek yeniden göndermesiyle düzelir.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31 ve gönderim sırasında kapanmasını istemeyiz.
> 2. Cihazı kapatmayın ve kullanmaya devam edin. Ekranda gönderim ya da yeniden deneme mesajı görürseniz bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayıtta ekrandaki mesajı ve son başarılı gün sonu tarihini (1 Aralık, 22:05) de yazacağım. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor; acil durumda 0850 000 00 00 numarasını arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu denemesinde mutabakat tutmadı (ekranda 95 kodu) ve 41 işlem gönderilmeyi bekliyor. Bu işlemler gün sonu tamamlanana kadar ödemeye girmez.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31.
> 2. Cihazı kapatmayın. Toplu gönderim işlem sayısına göre birkaç dakika sürebilir. Bu sırada cihaz kendi kendine işlemleri tekrar gönderecektir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana yazın. Hata ekranda ne yazdığını da iletin, destek kaydını hemen açarım. Ayrıca gün sonu alınamadan cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin; bunlar işlemlerin kaybolmasına neden olabilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu alınamamış ve 41 işlem gönderilmeyi bekliyor. Gün sonu alınmadan işlemler ödemeye girmez, bu yüzden hemen şu adımları yapın:
> 
> 1. Cihazın şarjını takın. Pil yüzde 31, işlemler gönderilirken cihazın kapanmaması önemli.
> 2. Cihazı kapatmayın. Ekranda "toplu gönderim" ya da benzeri bir mesaj varsa işlem sayısına göre birkaç dakika bekleyin.
> 3. Mesaj bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ekranda yazan mesajı bana yazın, destek kaydını hemen açayım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 6) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızı (PS000005) kontrol ettim. Cihaz çevrimiçi, ancak son gün sonu tam tamamlanmamış. Ekranda "mutabakat hatası" (95) çıkıyor; bu, cihazdaki toplamlarla bankadaki kayıtların tutmadığı anlamına gelir. Cihaz bu durumda işlemleri tek tek yeniden gönderiyor. Şu anda bekleyen 41 işlem var. Gün sonu alınmadan işlemler hakedişe girmediği için bu adımı şimdi tamamlamanız önemli.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın. Ekranda gönderim sürüyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Pil şu an %31. Cihazı şarj kablosuna takarak bu sırada güç kesintisi olmamasını sağlayın.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Gün sonu yine tamamlanmazsa ya da 95 kodu tekrar çıkarsa bana haber verin. Bu durumda destek kaydı açacağım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 7) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu mutabakatı tutmadığı için 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu işlemler kapatılana kadar hakedişe girmez, bu yüzden şu adımları sırayla yapın:
> 
> 1. Cihazı kapatmayın ve şarja takın. Batarya şu an %31.
> 2. Cihazın toplu gönderimi kendiliğinden yapmasını bekleyin. 41 işlem olduğu için birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ almıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Cihaz fabrika ayarlarına döndürülmemeli ve işlem kayıtları silinmemelidir.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Ekrandaki mesajı da yazarsanız kayda ekleyebilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama gün sonu bir mutabakat hatası nedeniyle tamamlanamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gönderilmeyi bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden işlemi önemli.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazın şarjını takın. Batarya şu an %31, gün sonu sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın ve elle yeni bir işlem yapmaya çalışmayın. Cihaz bekleyen 41 işlemi tek tek yeniden gönderiyor. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana ekrandaki mesajı yazın, destek kaydı açayım.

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

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonunu kapatamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. O tarihten bu yana gönderilmeyi bekleyen 41 işlem var. Cihaz, gün sonunda bankayla toplamların tutmadığını (95 "mutabakat hatası") bildirdi. Bu durumda cihaz işlemleri tek tek yeniden gönderiyor. Bu bir cihaz arızası değil, normal bir yeniden gönderim süreci.
> 
> Lütfen şu adımları izleyin:
> 
> 1. Cihazı kapatmayın ve prize takılı tutun. Batarya şu an %31.
> 2. Cihazın ekranında toplu gönderim sürüyorsa bitmesini bekleyin. 41 işlem için birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız bana haber verin, destek kaydı açayım.
> 
> Gün sonu alınmadan günün işlemleri ödemeye girmez, bu yüzden bu sorunu bugün çözmeniz önemli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu alınamamış. Cihaz, bekleyen 41 işlemi bankaya tekrar göndermeye çalışıyor. Bu işlemler gün sonu alınana kadar ödemeye girmiyor, bu yüzden şimdi düzeltmek önemli.
> 
> Lütfen şu adımları izleyin:
> 
> 1. Cihazın pili %31. Cihazı şarj cihazına takın ve kapatmayın.
> 2. Cihazı açık bırakın ve birkaç dakika bekleyin. İşlemler gönderilirken cihazı kapatmayın.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamazsanız bana yazın, destek kaydı açayım. Ekrandaki mesajı da (95 gibi bir kod görünüyorsa onu) yazarsanız kayda eklerim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
