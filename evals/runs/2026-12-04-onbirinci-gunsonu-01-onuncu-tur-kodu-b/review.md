# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## gunsonu-01 (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi, ama son gün sonu 1 Aralık 22:05'te alınmış ve şu an 41 işlem gönderilmeyi bekliyor. Gün sonu, mutabakat hatası (95 kodu) nedeniyle tamamlanamıyor. Bu, cihazın işlemleri tek tek yeniden gönderdiği durumdur.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31, cihaz gönderim sırasında kapanırsa işlemler kaybolabilir.
> 2. Cihazı kapatmayın ve kullanmaya devam edin. İşlemler birkaç dakika içinde tek tek gönderilecek.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, bana sonucu yazın. Durumu destek ekibine iletmek için kayıt açacağım. Bu arada, gün sonu alınmadığı için 1 ve 2 Aralık'taki işlemler henüz hakediş kapsamına girmiş değil; bu durum gün sonu tamamlanana kadar devam eder.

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

> Kasanızdaki cihaz (PS000005) çevrimiçi görünüyor, ancak son gün sonu alınamamış. Cihaz, gün sonunda toplamların bankayla tutmadığını (95 kodlu "mutabakat hatası") bildiriyor ve gönderilmeyi bekleyen 41 işlem var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve kullanmaya devam edin. Cihaz 41 işlemi tek tek yeniden gönderiyor. Bu birkaç dakika sürebilir.
> 2. Cihazın şarj kablosunu takılı tutun. Batarya şu an yüzde 31.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayda ekrandaki mesajı da yazmam için ekranda ne yazdığını söyleyebilir misiniz?

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu denemesinde mutabakat tutmadı ve cihaz 41 işlemi toplu olarak yeniden göndermeyi bekliyor. Cihazın son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu 41 işlem gün sonu alınana kadar ödemeye girmez.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31, toplu gönderim sırasında kapanmaması için şarjda tutun.
> 2. Cihazı kapatmayın ve kullanmaya devam edin. İşlemler birkaç dakika sürebilir. Ekranda bir işlem devam ediyorsa bitmesini bekleyin.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Hata ekranda yine 95 koduyla çıkarsa ya da gün sonu bu adımlardan sonra da alınamazsa bana haber verin. Destek kaydı açarım. Kayda terminal numarasını, ekrandaki mesajı ve son başarılı gün sonu zamanını ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Köşe Kafe'nin kasa cihazı (PS000005) çevrimiçi görünüyor, ancak son gün sonu 1 Aralık 22:05'te alınmış. 2 Aralık işlemleri henüz kapatılmamış: cihazda gönderilmeyi bekleyen 41 işlem var. Gün sonu alınmadığı için bu işlemler hakediş tarafına geçmiyor. Son denemede "mutabakat hatası" çıkmış, cihaz işlemleri tek tek yeniden gönderecek.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Pil şu an %31.
> 2. Cihazın ekranında işlemlerin tekrar gönderildiğini gösteren bir ekran varsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir. Bu sırada cihazı kapatmayın.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da gün sonu alınamıyorsa bana cihazın ekranda gösterdiği mesajı yazın. Gerekirse destek kaydını hemen açarım. Destek ekibine hafta içi 09:00-18:00 arasında ulaşabilirsiniz; acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonunda mutabakat tutmadı (95 kodu) ve 41 işlem hâlâ gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu işlemler gün sonu alınana kadar ödemeye girmez, o yüzden şu adımları sırayla yapın:
> 
> 1. Cihazın şarjını takın. Batarya şu an %31, şarjda kalması gerekiyor.
> 2. Cihazı kapatmayın ve kullanmaya devam edin. Ekranda toplu gönderim sürüyorsa bitmesini bekleyin. 41 işlem için birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ almıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Bu adımdan sonra da olmazsa size destek kaydı açacağım.
> 
> Gün sonunu denerken ekranda yazan mesajı bana yazabilir misiniz? Bu, kaydı doğru yönlendirmek için işe yarar.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 6) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu tamamlanamıyor. Son başarılı gün sonu 2 Aralık 22:05'te alınmış. Şu an gönderilmeyi bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler hakedişe girmez, bu yüzden önce gün sonunu tamamlamanız önemli.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarja takın. Batarya %31 ve gönderim sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmadan en az 5 dakika bekleyin. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor olabilir. Bu sırada cihazı kapatmayın.
> 3. Bekleme bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Kayda hatanın ekranda ne yazdığını da eklemem için cihazdaki mesajı bana yazabilir misiniz?

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [ ] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
- [ ] kaynağı bulunamadı · süre: 5 dakika


## gunsonu-01 (deneme 7) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızda (PS000005) mutabakat hatası var. Cihaz çevrimiçi, ama 41 işlem bankaya gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. 2 Aralık'ın işlemleri henüz kapatılmamış, gün sonu alınmadan bu işlemler hakedişe girmez.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve prize ya da şarja takılı tutun. Pil yüzde 31.
> 2. Cihazın işlemleri tek tek göndermesini bekleyin. Birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin. Yine olmazsa bana yazın, destek kaydı açayım.
> 
> Bu arada sormak isterseniz: Ekranda ne yazıyor, hata kodu 95 mi?

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor. Son başarılı gün sonu 2 Aralık 22:05'te alınmış. Ekranda muhtemelen "mutabakat hatası" (yanıt kodu 95) yazıyor. Bu, cihazda gönderilmeyi bekleyen 41 işlem olduğu anlamına geliyor. Bu işlemler gönderilmeden gün sonu alınamaz.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Batarya şu an yüzde 31.
> 2. Cihazı kapatmayın. Ekranda toplu gönderim sürüyorsa bitmesini bekleyin. 41 işlem olduğu için birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Bu arada cihaz çevrimiçi kaldığı sürece gece otomatik gün sonu denemesi yapacaktır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Terminalinizde (PS000005) gün sonu alınamıyor. Cihaz çevrimiçi, ancak son gün sonu denemesinde banka kayıtlarıyla toplamlar tutmamış (95 numaralı mutabakat hatası). Cihaz şu an işlemleri tek tek yeniden gönderiyor ve bekleyen 41 işlem var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Lütfen şu adımları uygulayın:
> 
> 1. Cihazı kapatmayın ve prize takılı tutun. Pil şu an yüzde 31.
> 2. Toplu gönderimin bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Yine alamazsanız bana haber verin, destek kaydı açayım. Gün sonu alınmadan günün işlemleri ödemeye girmediği için bu önemli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor ama gün sonunda mutabakat hatası veriyor. Cihazda 41 işlem gönderilmeyi bekliyor. Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden önce şunları yapın:
> 
> 1. Cihazı kapatmayın. Ekranda gün sonu ya da gönderim sürüyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Cihazın bataryası %31. Gönderim sırasında kapanmaması için şarja takın.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana tekrar yazın. Ekrandaki mesajı ve son başarılı gün sonunun tarihini (kayıtta 1 Aralık, 22:05 görünüyor) bildirin, destek kaydını hemen açayım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
