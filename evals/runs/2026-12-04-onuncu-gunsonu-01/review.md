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

> Terminaliniz (PS000005) çevrimiçi görünüyor, ancak son gün sonu 1 Aralık'ta 22:05'te alınmış ve şu an 41 işlem gönderilmeyi bekliyor. Gün sonu hatası "mutabakat hatası" (95): cihazın toplamları bankayla tutmamış ve işlemleri tek tek yeniden gönderiyor. Bu işlemler gönderilmeden gün sonu alınamıyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve prize takarak şarjda tutun. Batarya şu an yüzde 31.
> 2. Cihazın ekranında "gönderiliyor" ya da benzeri bir ibare varsa işlem bitene kadar bekleyin. Birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa destek kaydı açacağım. Bu durumda ekrandaki mesajı ve bir önceki başarılı gün sonunun 1 Aralık 22:05 olduğunu da yazacağım. Şu an kaydı açmamı ister misiniz, yoksa önce denemek mi istersiniz?

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızı (PS000005) kontrol ettim. Cihaz çevrimiçi ve bağlantısı var, ama son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda gönderilmeyi bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler hakedişe girmez. Cihaz, işlemleri tek tek gönderemediği için mutabakat hatası (95) veriyor.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı şarj cihazına takın. Batarya %31, gün sonu sırasında kapanmamalı.
> 2. Cihazı kapatmadan birkaç dakika bekleyin. Bekleyen işlemler tek tek gönderilecek, işlem sayısına göre biraz sürebilir.
> 3. Bittikten sonra gün sonunu yeniden alın.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana yazın, hemen destek kaydı açayım. Kayıtta terminal numaranız ve ekrandaki mesaj olacak.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 3) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Köşe Kafe'nin tek cihazı (PS000005) çevrimiçi görünüyor, ama gün sonu gönderimi tamamlanamamış. Cihaz, son gün sonunda işlemlerin eşleşmediğini (95 kodu) bildiriyor ve 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu yüzden 2 Aralık'ın işlemleri henüz hakedişe girmemiş.
> 
> Şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Batarya %31, gün sonu sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmadan bekleyin. Cihaz 41 işlemi tek tek yeniden gönderiyor, bu birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ almazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Hafta içi destek ekibi 09:00-18:00 arasında çalışıyor. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 4) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu denemesinde işlemler eşleşmediği için (95 numaralı mesaj) toplu gönderim bekliyor. Şu an 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık, 22:05'te alınmış.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Batarya şu an yüzde 31, toplu gönderim sırasında kapanmasın.
> 2. Cihazı kapatmayın ve kullanmaya devam edin. Toplu gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da gün sonu alınamazsa bana haber verin. Destek kaydı açarım. Kayda terminal numaranız, ekrandaki mesaj ve son başarılı gün sonu zamanı yazılır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 5) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızı (PS000005) kontrol ettim. Cihaz çevrimiçi, ancak son başarılı gün sonu 1 Aralık 22:05'te alınmış. O tarihten bu yana 41 işlem cihazda gönderilmeyi bekliyor ve son denemede işlemler birbiriyle eşleşmediği için gün sonu tamamlanamamış. Sorun cihazın bağlantısından değil, bekleyen işlemlerin gönderilmesinden kaynaklanıyor. Bu işlemler gün sonu alınmadan hakedişe girmez.
> 
> Şunları yapın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31, işlem sırasında kapanmasın.
> 2. Cihazı kapatmayın ve birkaç dakika bekleyin. İşlemler tek tek gönderilirken cihaz kendi başına çalışır.
> 3. Birkaç dakika sonra gün sonunu yeniden alın.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, cihazın ekranda gösterdiği mesajı bana yazın, hemen destek kaydı açayım.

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

> Cihazınızı kontrol ettim (PS000005). Cihaz çevrimiçi, ancak son gün sonu 1 Aralık 22:05'te alınmış ve şu an gönderilmeyi bekleyen 41 işlem var. Son denemede "mutabakat hatası" (95) çıkmış; yani cihazın kayıtları banka kayıtlarıyla eşleşmemiş. Bu durumda cihaz işlemleri tek tek yeniden gönderiyor. Bu yüzden gün sonu şu an alınamıyor.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı kapatmayın ve prize ya da şarja bağlı tutun. Şu an pil %31.
> 2. Cihazın ekranında işlem gönderimi sürüyorsa bitmesini bekleyin. 41 işlem için birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, bana haber verin; destek kaydı açarım. Kayda son başarılı gün sonu zamanını (1 Aralık 22:05) ve ekrandaki mesajı yazacağım. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Gün sonu alınmadan o günün işlemleri ödemeye girmez, bu yüzden lütfen bu adımları hemen deneyin.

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

> Cihazınızın durumuna baktım. PS000005 numaralı cihaz çevrimiçi, ancak son gün sonu denemesinde toplamlar bankayla tutmadı (95 Mutabakat hatası). Bu yüzden cihaz işlemleri tek tek yeniden gönderiyor ve 41 işlem bekliyor. Bu işlemler gün sonu alınana kadar hakedişe girmez.
> 
> Yapmanızı önerdiğim adımlar:
> 
> 1. Cihazı kapatmayın ve fişini çekmeyin. Batarya %31, cihazı prize takılı tutun.
> 2. Ekranda "toplu gönderim" ya da benzeri bir ibare varsa işlemin bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız ekranda ne yazdığını bana yazın. Bu durumda destek kaydı açacağım.
> 
> Gün sonu alınınca bekleyen işlemler hakedişe girecektir. Bu arada başka bir işlem yapmanıza gerek yok.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 8) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihaz "mutabakat hatası" (95) veriyor ve gönderilmeyi bekleyen 41 işlem var. Bu işlemler gün sonu tamamlanana kadar ödemeye girmez.
> 
> Lütfen şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31.
> 2. Cihazın internet bağlantısını kontrol edin. Sinyal iyi görünüyor, yine de cihazın çevrimiçi kaldığından emin olun.
> 3. Cihazı kapatmayın. Ekranda toplu gönderim sürüyorsa, işlemler tek tek yeniden gönderilirken birkaç dakika bekleyin.
> 4. Bittikten sonra gün sonunu yeniden deneyin. Hâlâ hata verirse ekrandaki mesajı bana yazın.
> 
> Cihaz otomatik gün sonunu kendi saatinde de deneyecektir. Yine de olmazsa destek kaydı açacağım. Bu adımları denedikten sonra durumu bana bildirebilir misiniz?

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 9) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızın (PS000005) durumuna baktım. Cihaz çevrimiçi, ama son gün sonunda mutabakat tutmadığı için işlemleri toplu olarak yeniden göndermeye çalışıyor. Bekleyen 41 işlem var. Gün sonu, bu işlemler gönderilmeden alınamaz.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazın şarjını takın. Bataryası şu an yüzde 31, gönderim sırasında kapanmasın.
> 2. Cihazı kapatmayın ve kart okutmayın. Toplu gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin. Hâlâ hata verirse ekrandaki mesajı ve yanıt kodunu (örneğin 95) bana yazın.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Ekibe bu cihazın son başarılı gün sonunun 1 Aralık 22:05 olduğunu da ileteceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## gunsonu-01 (deneme 10) (gun_sonu)

**Tur 1 · işyeri:** Gün sonu alamıyorum, hata veriyor.

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızın (PS000005) çevrimiçi olduğunu gördüm. Gün sonu alınamamasının nedeni, cihazın işlemleri gönderirken mutabakat uyuşmazlığı (95 kodu) vermesi. Cihazda şu an 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış; 2 Aralık işlemleri henüz kapatılmamış.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve şarjdan çıkarmayın. Pilde %31 var.
> 2. Cihazın toplu gönderim yaptığını gösteren bir ekran varsa işlem bitene kadar bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden alın.
> 4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Kayıt numarasını size bildiririm. Bu arada 2 Aralık işlemleriniz gün sonu alınana kadar hakedişe girmez.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
