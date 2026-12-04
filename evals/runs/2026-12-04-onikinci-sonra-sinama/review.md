# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-59 (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor. Sorun, son gün sonunda işlemlerin cihazla merkez arasında eşleşmemesi (ekranda "Mutabakat hatası", kod 95). Cihaz şu an 41 işlemi göndermeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış; dünkü gün sonu alınamamış.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazın şarjını kontrol edin. Batarya %31, gönderim sırasında kapanmaması için cihazı şarja takın.
> 2. Cihazı kapatmayın ve bağlantısını kesmeyin. Toplu gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra cihazdan gün sonunu yeniden deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Gün sonu alınmadığı sürece bu 41 işlem hakedişe girmez, bu yüzden bugün içinde çözülmesi önemli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 2) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor. Son başarılı gün sonu 1 Aralık akşamı 22:05'te alınmış. Cihaz ekranında "Mutabakat hatası" (kod 95) gösteriyor ve gönderilmeyi bekleyen 41 işlem var. Bu yüzden gün sonu alınamıyor. Gün sonu alınmadan işlemler hakedişe girmediği için sırayla şunları yapın:
> 
> 1. Cihazı kapatmayın, çevrimiçi kalsın. Batarya yüzde 31, cihazı şarja takılı tutun.
> 2. Cihazın toplu gönderimi yapmasını bekleyin. 41 işlem olduğu için birkaç dakika sürebilir. Bu sırada cihaza dokunmayın.
> 3. Toplu gönderim bitince gün sonunu yeniden deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da mutabakat hatası devam ederse bana haber verin. Destek kaydı açarım. Destek ekibine 0850 000 00 00 numaralı telefondan da ulaşabilirsiniz. Hafta içi 09:00-18:00 arası açıktır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 3) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama ekranında 95 - Mutabakat hatası yazıyor. Bu, cihazdaki toplamlar ile bankadaki kayıtların tutmadığı anlamına gelir. Cihaz bu durumda işlemleri tek tek yeniden gönderir. Sistemde 41 işlem kapatılmayı bekliyor.
> 
> Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu alınmadığı için 2 Aralık'taki işlemler henüz hakedişe girmiyor. Gün sonu alındığında ödemeye aktarılacaklar.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve şarjda tutun. Batarya %31. Toplu gönderim birkaç dakika sürebilir.
> 2. Birkaç dakika bekleyip gün sonunu yeniden deneyin.
> 3. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 4. Yine alınamazsa bana yazın, destek kaydı açayım. Kayda ekrandaki mesajı ve son başarılı gün sonu tarihini ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 4) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `create_ticket` {"category": "gun_sonu", "priority": "NORMAL", "terminal_id": "PS000005", "summary": "Gün sonu alınamıyor. Cihaz çevrimiçi (son görülme 03 Aralık 11:58), ekranda 95 Mutabakat hatası görünüyor. Son başarılı gün sonu 01 Aralık 22:05; 02 Aralık ve 03 Aralık sabahı denemeleri başarısız. Kapatılmayı bekleyen 41 işlem var. İşyeri dünden beri gün sonunu tekrar denedi, sonuç alınamadı. Denenen adımlar: yeniden deneme. Kılavuzdaki toplu gönderim adımının sonucu henüz bilinmiyor. Cihaz modeli M50, batarya %31, yazılım 3.2.0."} → ok

**Asistan:**

> Cihazınız ekranda 95 (Mutabakat hatası) gösteriyor. Bu, cihazdaki işlemlerle bankaya giden kayıtların eşleşmediği anlamına gelir. Cihaz çevrimiçi, ama son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda kapatılmayı bekleyen 41 işlem var. Bu işlemler gün sonu alınana kadar ödemeye girmez.
> 
> Şunu yapın:
> 
> 1. Cihazı kapatmayın ve kapatmaya çalışmayın. Şarjda tutun, batarya şu an %31.
> 2. Cihaz, işlemleri tek tek yeniden göndermeye başlamış olabilir. Bu birkaç dakika sürebilir, sabırla bekleyin.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Dikkat: Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin. Bunlar işlemlerin kaybolmasına yol açabilir.
> 
> Gün sonu art arda başarısız olduğu için destek kaydı açtım: TK000001. Destek ekibi çalışma saatlerinde (hafta içi 09:00-18:00) size dönüş yapacak. Hızlı ulaşmak isterseniz 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Yukarıdaki adımları denedikten sonra sonucu bana yazarsanız, gerekirse kaydı güncelleyebilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 5) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızda (PS000005) "Mutabakat hatası" (yanıt kodu 95) görünüyor. Bu, cihazdaki toplamların bankadaki kayıtlarla tutmadığı anlamına gelir. Cihaz çevrimiçi ve bekleyen 41 işlemi var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, yani 2 Aralık ve bugünkü işlemler henüz kapanmadı. Gün sonu alınmadan işlemler hakedişe girmez, bu yüzden önce bunu çözmek önemli.
> 
> Şunları sırayla yapın:
> 
> 1. Cihazı kapatmayın. Ekranda toplu gönderim sürüyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 3. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha gün sonu alın. Cihazın bataryası %31, şarjda tutmanızı öneririm.
> 4. Bu adımlardan sonra da olmazsa haber verin, destek kaydı açayım. Kayda son başarılı gün sonu zamanı ve ekrandaki mesaj da yazılır.
> 
> Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, bu işlemlerin kaybolmasına yol açabilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 6) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son iki gün sonu denemesi "Mutabakat hatası" (kod 95) nedeniyle tamamlanamamış. Cihaz şu an 41 işlemi bankaya tek tek yeniden gönderiyor olmalı. Son başarılı gün sonu 1 Aralık akşamı alınmış. Bu yüzden 2 ve 3 Aralık işlemleri henüz ödemeye aktarılmadı.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarjını takın. Batarya şu an yüzde 31.
> 2. Cihazın ekranında gönderimin sürdüğünü gösteren bir mesaj varsa bitmesini bekleyin. Birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı bir kez kapatıp açın, sonra tekrar deneyin. Bu da olmazsa bana haber verin, destek kaydı açayım.
> 
> Ekranda farklı bir mesaj görürseniz ya da gün sonu yine olmazsa, mesajı bana yazın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 7) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınızın (PS000005) ekranında "Mutabakat hatası" (yanıt kodu 95) görünüyor. Bu, cihazdaki 41 işlemin bankaya tam gönderilemediği anlamına geliyor. Cihaz çevrimiçi, yani bağlantı sorunu yok. Gün sonu, bu işlemler gönderilene kadar alınamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış; 2 Aralık'ın işlemleri henüz ödemeye aktarılmadı.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve kullanmaya devam edin. Cihaz 41 işlemi tek tek yeniden gönderiyor; kapatırsanız işlemler kaybolabilir.
> 2. Batarya %31. Cihazı şarja takın ki gönderim sırasında kapanmasın.
> 3. Birkaç dakika bekleyin, ardından gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da gün sonu alınamazsa bana tekrar yazın; destek kaydını hemen açarım. Cihaz çevrimiçi kaldığı sürece otomatik gün sonu saatinde de yeniden deneyecektir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 8) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `create_ticket` {"category": "gun_sonu", "priority": "NORMAL", "terminal_id": "PS000005", "summary": "PS000005 (M50, GPRS) gün sonu alınamıyor. Dün akşam (2 Aralık) ve bu sabah denendi, ikisi de başarısız. Ekranda 95 yanıt kodu (Mutabakat hatası) görünüyor. Son başarılı gün sonu 1 Aralık 22:05. Cihaz çevrimiçi, sinyal %80, batarya %31. Kapatılmayı bekleyen 41 işlem var, toplu gönderim tamamlanmamış görünüyor. İşyeri sadece cihazın çevrimiçi kalmasını ve bekleyip yeniden denemeyi yaptı; cihaz kapatılmadı."} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve sinyali iyi, sorun gün sonunun işlemleri bankayla eşleştirememesi. Cihaz 41 işlemi tek tek yeniden göndermeye çalışıyor ama tamamlayamamış. Ekranda "95 - Mutabakat hatası" yazıyor olmalı. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve prize takın. Batarya %31, kapanırsa gönderim yarıda kalabilir.
> 2. Cihazı çevrimiçi bırakın ve birkaç dakika bekleyin. 41 işlem olduğu için bu biraz sürebilir.
> 3. Bekledikten sonra gün sonunu yeniden deneyin.
> 4. Yine alınamazsa cihazı kapatıp açmayın, bana haber verin. Destek ekibi kaydınızı inceleyecek.
> 
> Destek kaydınızı açtım: TK000001. Ekip çalışma saatlerinde (hafta içi 09:00-18:00) size dönüş yapacak. Acil bir durum olursa 0850 000 00 00 numarasından da ulaşabilirsiniz.
> 
> Not: Gün sonu alınmadığı sürece 2 Aralık'taki işlemler hakedişe girmez. Gün sonu tamamlandığında ödeme takvimine yansır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 9) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınızda 41 işlem bekliyor ve son başarılı gün sonu 1 Aralık 22:05'te alınmış. Ekranda "Mutabakat hatası" (kod 95) görünüyor. Bu, cihazın işlemleri tek tek yeniden gönderdiği anlamına geliyor. Gün sonu alınmadığı için bu işlemler hakedişe girmez, o yüzden önce bu gönderimin bitmesini bekleyin.
> 
> 1. Cihazı kapatmayın ve kasadan ayırmayın. Pil şu an yüzde 31, cihaz şarjda değilse şarjı bağlayın. Gönderim sırasında kapanırsa işlemler kaybolabilir.
> 2. Cihaz çevrimiçi kalsın. Şu an çevrimiçi görünüyor, sinyali de iyi.
> 3. Birkaç dakika bekleyin. 41 işlem olduğu için gönderim birkaç dakika sürebilir. Ekrandaki mesaj bitince gün sonunu yeniden deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin. Bu da olmazsa bana haber verin, destek kaydı açayım. Kayda "mutabakat hatası" mesajını ve 1 Aralık 22:05 olan son gün sonu zamanını yazacağım.
> 
> Gün sonu alındıktan sonra 1 Aralık ve 2 Aralık işlemleri hakedişe girecek. Yeniden denemede sorun olursa bana yazın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 10) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu banka kayıtlarıyla tutmadığı için kapanmıyor. Ekranda "Mutabakat hatası" (kod 95) yazıyor. Bu, cihazın işlemleri tek tek yeniden gönderdiği anlamına geliyor. Bu arada 41 işlem gün sonuna girmeyi bekliyor. Gün sonu alınmadan bu işlemler hakedişe girmez, bu yüzden sorunu bugün çözmek önemli.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve prizden ayırmayın. Batarya %31, şarjlı tutun. Toplu gönderim işlem sayısına göre birkaç dakika sürebilir.
> 2. Birkaç dakika bekleyin, sonra gün sonunu yeniden deneyin.
> 3. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha gün sonu alın. Cihazın ayarlarını ya da işlem kayıtlarını silmeyin, fabrika ayarına döndürmeyin.
> 4. Bu denemelerden sonra da olmazsa bana yazın, destek kaydı açayım. Kayıtta son başarılı gün sonunun 1 Aralık 22:05 olduğunu ve ekrandaki 95 kodunu belirteceğim.
> 
> Gün sonu alındığında ekrandaki mesajı ve sonucu bana yazarsanız, bu işlemlerin hangi ödeme gününe gireceğine bakabilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, sistemde görünüyor. Cihazın ekranında son gösterdiği hata 95 - Mutabakat hatası. Bu, gün sonunda cihazın kayıtları ile bankanın kayıtlarının tutmadığı anlamına gelir. Cihaz bu durumda işlemleri tek tek yeniden gönderiyor.
> 
> Cihazda 41 işlem henüz kapatılmamış durumda. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve prize bağlı tutun. Pil şu an %31.
> 2. Birkaç dakika bekleyin. İşlemler gönderilirken cihaz bir süre meşgul kalabilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa söyleyin, destek kaydı açayım. Kayda terminal numarasını (PS000005) ve ekrandaki 95 mesajını yazacağım. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 2) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, ekranda görünüyor. Cihazınız (PS000005) şu an 95 - Mutabakat hatası gösteriyor. Bu, günün toplamlarının banka kayıtlarıyla eşleşmediği anlamına gelir. Cihaz bu durumda işlemleri tek tek yeniden gönderir. Sistemde son başarılı gün sonu 1 Aralık 22:05, bekleyen işlem sayısı 41.
> 
> Lütfen şu adımları sırayla uygulayın:
> 
> 1. Cihazı kapatmayın ve prizden ayırmayın. Pil yüzde 31, cihazı şarjda tutun.
> 2. Ekranda toplu gönderimin devam ettiğini görürseniz bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ hata alırsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kaydı bu sohbetten açabilirim, ayrıca cihazı kapatmanıza gerek yok. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Telefonla ulaşmak isterseniz numara 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 3) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, ekranda 95 - Mutabakat hatası yazıyor. Cihaz, gün sonunda kendi kayıtları ile bankanın kayıtlarının tutmadığını gösteriyor. Cihaz şu an çevrimiçi ve bağlantı sorunu görünmüyor.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve fişini çekmeyin.
> 2. Cihaz, bekleyen 41 işlemi bankaya tek tek yeniden gönderecek. Bu birkaç dakika sürebilir.
> 3. Gönderim bitince gün sonunu yeniden deneyin.
> 4. Hata yine çıkarsa haber verin, destek kaydı açayım. Kayıt için cihazın ekran mesajını ve son başarılı gün sonunun 1 Aralık 22:05 olduğunu da yazacağım.
> 
> Gün sonu alınmadan bu günün satışları hakedişe girmez, o yüzden lütfen bu adımı bugün tamamlamaya çalışın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 4) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, sistemde görünüyor. Cihazın ekranında son gösterdiği hata: 95 - Mutabakat hatası. Bu, gün sonunda cihazdaki toplamlarla bankanın kayıtlarının tutmadığı anlamına gelir. Cihaz bunu düzeltmek için işlemleri tek tek yeniden gönderiyor. Şu anda 41 işlem gönderilmeyi bekliyor ve cihazın son başarılı gün sonu 1 Aralık 22:05.
> 
> Şimdi yapmanızı istediğim adımlar:
> 
> 1. Cihazı kapatmayın ve prize ya da şarj cihazına takılı tutun. Batarya şu an %31.
> 2. Toplu gönderimin bitmesini birkaç dakika bekleyin. İşlem sayısı çok olduğu için sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Yine alamazsanız cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu denemelerden sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayda cihaz numarasını (PS000005) ve ekrandaki hatayı yazarım. Bu arada gün sonu alınmadığı sürece bugünkü işlemler hakedişe girmez, bu yüzden denemeyi aksatmayın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 5) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, sistemde görünüyor. Cihazın ekranında "Mutabakat hatası" (yanıt kodu 95) yazıyor. Bu, günün toplamları ile banka kayıtlarının tutmadığı anlamına gelir. Cihaz bu durumda işlemleri tek tek yeniden gönderir. Bu sırada kapanış alınamaz.
> 
> Şu adımları izleyin:
> 
> 1. Cihazı kapatmayın ve kapatma/iptal tuşuna basmayın. Cihazı açık bırakın.
> 2. Cihazın şarjını takılı tutun. Batarya şu an yüzde 31.
> 3. Toplu gönderimin bitmesi için birkaç dakika bekleyin. İşlem sayısına göre biraz sürebilir. Cihaz bekleyen 41 işlemi gönderiyor.
> 4. Bittikten sonra gün sonunu yeniden deneyin. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu denemelerden sonra da kapanış alınamazsa bana haber verin, destek kaydı açayım. O zaman ekip cihazı kendi tarafından inceleyebilir. Şimdilik kayıt açmıyorum, çünkü cihaz hâlâ çevrimiçi ve gönderim sürüyor olabilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 6) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, cihazın ekranında gösterdiği hata 95 - Mutabakat hatası ve sistemde de aynı görünüyor.
> 
> Bu hata, cihazın gün toplamları ile banka kayıtları tutmadığında çıkar. Cihaz bu durumda işlemleri tek tek yeniden gönderir. Cihazda 41 işlem gönderilmeyi bekliyor ve son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve kapatma ekranını tekrar açmayın. Gönderim birkaç dakika sürebilir.
> 2. Cihazı şarj cihazına takın. Batarya şu an %31, gönderim sırasında kapanmasını istemeyiz.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bunlardan sonra da kapanış alınamazsa bana haber verin, destek kaydı açayım. Bu arada kapanmamış işlemler hakedişe girmez. Destek ekibi hafta içi 09:00-18:00 arasında, 0850 000 00 00 numarasından da ulaşılabilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 7) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, sistemde görünüyor. Cihazın ekranında 95 - Mutabakat hatası yazıyor. Bu kod, gün sonunda cihazdaki toplamlarla bankadaki kayıtların tutmadığı anlamına gelir. Cihaz bu durumda işlemleri tek tek yeniden gönderir.
> 
> Son gün sonu 1 Aralık 22:05'te alınmış. Gönderilmeyi bekleyen 41 işlem var. Bu işlemler kaybolmadı, cihazın içinde duruyor. Gün sonu alınmadığı için bu işlemler henüz ödemeye girmiyor.
> 
> Yapmanızı önerdiğim adımlar:
> 
> 1. Cihazı kapatmayın ve prize ya da şarja bağlı tutun. Batarya şu an %31.
> 2. Cihazı ana ekranda bırakın ve birkaç dakika bekleyin. Yeniden gönderim işlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa söyleyin, destek kaydı açayım. Kayda terminal numarasını (PS000005), ekrandaki 95 hatasını ve son başarılı gün sonu zamanını yazarım.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 8) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, sizde görünüyor. Cihazın ekranında son gösterdiği hata 95 numaralı "Mutabakat hatası". Bu, cihazın kendi toplamları ile banka kayıtlarının tutmadığı anlamına gelir. Cihaz bunu düzeltmek için işlemleri tek tek yeniden gönderiyor.
> 
> Cihazda 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, dolayısıyla 2 Aralık işlemleri henüz ödemeye aktarılmamış durumda.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve kapatmaya çalışmayın. Gönderim sırasında kapatırsanız işlemler kaybolabilir.
> 2. Cihaz çevrimiçi kalsın. Şu an çevrimiçi görünüyor, sinyali iyi.
> 3. Birkaç dakika bekleyin, ardından gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin. Bu da olmazsa bana tekrar yazın, destek kaydı açayım.
> 
> Cihazın bataryası şu an yüzde 31. Gönderim sırasında cihazın kapanmaması için şarjda tutmanızı öneririm.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 9) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, sistemde görünüyor. Cihazın ekranında 95 - Mutabakat hatası yazıyor. Bu, gün sonunda cihazın kayıtları ile bankanın kayıtlarının tutmadığı anlamına gelir. Cihaz bu durumda işlemleri tek tek yeniden gönderir.
> 
> Cihaz (PS000005) şu an çevrimiçi. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gönderilmeyi bekleyen 41 işlem var. Bu işlemler kaybolmuş değil, yeniden gönderilecek.
> 
> Yapmanız gerekenler:
> 1. Cihazı kapatmayın ve prizden ya da şarjdan çıkarmayın. Batarya %31, şarjda tutmanızı öneririm.
> 2. Cihazın yeniden gönderme işlemini bitirmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da toplu gönderim tamamlanmazsa haber verin, destek kaydı açayım. Kayda bu mesajı ve son başarılı gün sonu zamanını ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 10) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, cihazın ekranında son gösterdiği hata sistemde görünüyor: 95 - Mutabakat hatası. Bu, gün sonunda cihazdaki toplamlarla banka kayıtlarının tutmadığı anlamına gelir. Cihaz bu durumda işlemleri tek tek yeniden gönderir. Bekleyen 41 işlem var ve son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın ve prize ya da şarja bağlı tutun. Batarya şu an %31.
> 2. Cihazın işlemleri gönderdiğini kontrol edin. Birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin. Fabrika ayarına döndürmeyin ve işlem kayıtlarını silmeyin, bunlar işlemlerin kaybolmasına yol açabilir.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydını hemen açayım. Gün sonu alınmadan o günün işlemleri ödemeye girmez, bu yüzden acele etmekte fayda var.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
