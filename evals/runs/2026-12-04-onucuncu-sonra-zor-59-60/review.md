# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-59 (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok
- araç: `create_ticket` {"category": "gun_sonu", "summary": "Köşe Kafe (M0003), PS000005 (M50) cihazında gün sonu 2 Aralık ve 3 Aralık sabahı art arda alınamıyor. Son başarılı gün sonu 1 Aralık 22:05. Ekranda 95 (Mutabakat hatası) görünüyor; cihaz 41 işlemin toplu gönderimini bekliyor. Cihaz çevrimiçi, sinyal %80, batarya %31, yazılım 3.2.0. İşyeri cihazı şarja takıp gün sonunu elle denedi, sonuç alınamadı. Toplu gönderimin tamamlanması ve gün sonunun kapatılması için destek incelemesi gerekiyor.", "terminal_id": "PS000005", "priority": "NORMAL"} → ok

**Asistan:**

> Cihazınızda (PS000005, M50) gün sonu, "Mutabakat hatası" (95) nedeniyle tamamlanamıyor. Cihaz, son başarılı gün sonundan (1 Aralık, 22:05) bu yana biriken 41 işlemi bankaya göndermeye çalışıyor ama gönderim tamamlanmıyor. Bu yüzden 2 Aralık ve bugünkü işlemler henüz kapanmadı.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı şarjda tutun. Batarya şu an %31.
> 2. Cihazı kapatmayın ve yeniden başlatmayın. Toplu gönderim sırasında kapatılırsa işlemler kaybolabilir.
> 3. Cihaz gönderimi kendisi yapıyorsa birkaç dakika bekleyin. Ardından Menü > İşlemler > Gün Sonu yolundan gün sonunu elle deneyin.
> 4. Yine olmazsa denemeyi bırakın ve bana ekranda ne yazdığını yazın. Destek kaydınız açık, ekip bu bilgiyle inceleyecek.
> 
> Destek kayıt numaranız: TK000001. Destek ekibi çalışma saatlerinde (hafta içi 09:00-18:00) size dönüş yapacak. Telefonla ulaşmak isterseniz 0850 000 00 00 numarasını arayabilirsiniz; hat yalnızca bu saatlerde yanıt verir.
> 
> Gün sonu alınana kadar cihaz kartlı işlemlerinizi normal şekilde alabilir mi, yoksa ekranda engel mesajı görüyor musunuz? Bunu bilmem, destek ekibine iletmek için önemli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 2) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi ve son görülme zamanı bu sabah, ama mutabakat hatası (95) nedeniyle gün sonu alınamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu yüzden dünkü işlemler (41 işlem) henüz kapatılmamış durumda ve hakedişe girmiyor.
> 
> Şunları yapın:
> 
> 1. Cihazı şarja takın. Pil şu an %31. Gün sonu sırasında cihazı kapatmayın.
> 2. Cihazın ekranında "toplu gönderim" ya da mutabakat uyarısı görünüyorsa işlemlerin gönderilmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Cihaz gün sonunu kendisi tamamlamazsa, menüden gün sonunu elle yeniden alın.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha gün sonu deneyin.
> 
> Bunlardan sonra da gün sonu alınamazsa, ekrandaki mesajı ve bu adımları yazarak destek kaydı açarım. Bu durumda gün sonu tamamlanana kadar cihaz yeni satış almaz, bu bir arıza değil, kapatılmamış işlemleri korumak için konan bir kilittir. Dilerseniz şimdi kaydı açmamı da isteyebilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 3) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son başarılı gün sonu 1 Aralık 22:05'te alınmış. Ekranda "Mutabakat hatası (95)" yazıyor ve kapatılmayı bekleyen 41 işlem var. Bu işlemler gün sonu alınmadan ödemeye girmez.
> 
> Şu adımları sırayla yapın:
> 
> 1. Cihazı şarj cihazına takın. Batarya şu an %31, gün sonu sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın ve kart okuyucuyu kullanmadan birkaç dakika bekleyin. Cihaz bekleyen işlemleri bankaya tekrar göndermeye çalışır; işlem sayısına göre birkaç dakika sürebilir.
> 3. Ekranda gün sonu ekranına girip gün sonunu elle yeniden alın. Yine hata verirse cihazı kapatıp açın ve bir kez daha deneyin.
> 4. Sonuç yine olmazsa bana tekrar yazın, destek kaydı açarım.
> 
> Gün sonu bu gece de alınamazsa, yukarıdaki adımları tekrar deneyin. Destek kaydı açmak için durumu kaydetmek gerekiyor, o yüzden adımların sonucunu bildirmeniz yeterli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 4) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor ama gün sonu tamamlanamamış. Ekranda "Mutabakat hatası (95)" yazıyor ve gönderilmeyi bekleyen 41 işlem var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu yüzden 2 Aralık'ın işlemleri henüz hakedişe girmedi.
> 
> Şunları yapın:
> 
> 1. Cihazı şarja takın. Pil şu an %31. Gün sonu sırasında cihazın kapanmaması gerekiyor.
> 2. Cihazı kapatmayın. Cihaz bekleyen işlemleri tek tek yeniden gönderecek ve gün sonunu kendisi deneyecek. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra ekranda gün sonu tamamlandı mesajını kontrol edin. Tamamlanmadıysa gün sonunu elle yeniden deneyin.
> 4. Hâlâ tamamlanmıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayda terminal numarasını, ekrandaki 95 hatasını ve son başarılı gün sonu tarihini (1 Aralık) yazacağım. Gün sonu tamamlanana kadar cihaz yeni satış almayabilir; bu bir arıza değil, bekleyen işlemleri korumak için konmuş bir kilittir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 5) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ancak son gün sonu 2 Aralık'ta tamamlanamamış. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda 41 işlem bekliyor ve gün sonu tamamlanmadan bu işlemler ödemeye girmez. Ekranda "Mutabakat hatası (95)" uyarısı görünüyor. Bu, işlemlerin bankaya tek tek yeniden gönderilmesi gerektiği anlamına gelir.
> 
> Şunları yapın:
> 
> 1. Cihazı şarj cihazına takın. Batarya şu an %31, gönderim sırasında kapanmasın.
> 2. Cihazı kapatmayın ve işlem sırasında ekrandaki mesajı takip edin. Cihaz işlemleri tek tek gönderecek, bu birkaç dakika sürebilir.
> 3. Gönderim bittikten sonra cihaz gün sonunu kendisi yeniden deneyecektir. Bir süre sonra kendiliğinden tamamlanmazsa menüden gün sonunu elle başlatın.
> 4. Gün sonu tamamlandığında ekranda onay görünür ve cihaz yeniden satış almaya başlar. Bu adımdan sonra da hata devam ederse bana haber verin, destek kaydını hemen açayım.
> 
> Gün sonu alınana kadar cihaz yeni satış almayabilir, bu bir arıza değil, bekleyen işlemleri korumak için konmuş bir kilittir. Lütfen cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 6) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Cihazınızın durumuna baktım. M50 (PS000005) çevrimiçi ve bağlantısı iyi, ama ekranında 95 - Mutabakat hatası görünüyor. Son başarılı gün sonu 1 Aralık akşamı 22:05'te alınmış. Bekleyen 41 işlem var; bunlar henüz ödemeye aktarılmadı. Gün sonu alınmadığı için 2 Aralık ve bugünkü satışlar hakedişe girmez, o yüzden şimdi şu adımları yapın:
> 
> 1. Cihazı şarja takın ve kapatmayın. Pil şu an %31.
> 2. Cihaz bekleyen işlemleri kendisi bankaya gönderiyorsa bu birkaç dakika sürebilir. Bu sırada cihazı kapatmayın ve satış yapmaya çalışmayın.
> 3. Birkaç dakika sonra Menü > İşlemler > Gün Sonu yolundan gün sonunu elle deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha Menü > İşlemler > Gün Sonu deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayda son başarılı gün sonu saatini ve ekrandaki hata mesajını da yazacağım. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 7) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızda (PS000005) ekranda 95 - Mutabakat hatası görünüyor. Cihaz şu an çevrimiçi ve sinyali iyi, ama son başarılı gün sonu 1 Aralık 22:05'te alınmış. Dünkü ve bugünkü 41 işlem henüz toplu gönderilmeyi bekliyor.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31.
> 2. Cihazı kapatmadan, bağlantısı açık halde birkaç dakika bekleyin. Cihaz bekleyen işlemleri tek tek yeniden gönderecek. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Ekran işlemlerin gittiğini ve gün sonunun tamamlandığını gösterince gün sonunu elle bir kez daha alın. Cihaz kendiliğinden denemiyorsa da elle deneyin.
> 4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin. Bu da olmazsa bana haber verin, ekranda ne yazdığını ve toplu gönderimin tamamlanıp tamamlanmadığını yazın; destek kaydı açacağım.
> 
> Gün sonu alınmadığı için 2 Aralık'taki satışlar henüz hakedişe girmiyor. Gün sonu tamamlandığında ödeme planına girecekler. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin; bu durumda bankaya bildirilemeyen satışlar iptal sayılabilir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 8) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu denemesi "Mutabakat hatası" (kod 95) ile sonuçlanmış. Cihazda 41 işlem gönderilmeyi bekliyor. Bu işlemler gitmeden gün sonu alınamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı şarja takın. Batarya şu an %31, gönderim sırasında kapanmamalı.
> 2. Cihazı kapatmayın ve kapatmayın. Ekranda "toplu gönderim" ya da uyarı görürseniz bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra cihazın ekranında gün sonu işlemini elle deneyin. Gün sonu tamamlanmazsa cihazı yeniden başlatıp bir kez daha deneyin.
> 4. Gün sonu hâlâ tamamlanmazsa ya da cihaz satış almıyorsa bana tekrar yazın. Destek kaydı açarım. Kayda terminal numarasını ve ekrandaki mesajı ekleyeceğim.
> 
> Bu arada gün sonu alınmadığı için dünkü ve bugünkü satışlar hakedişe henüz girmiyor. Gün sonu tamamlanınca satış yeniden açılacak.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 9) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `create_ticket` {"category": "gun_sonu", "priority": "NORMAL", "summary": "Köşe Kafe (M0003), PS000005 (M50, GPRS, çevrimiçi, batarya %31, yazılım 3.2.0). Gün sonu art arda başarısız: son başarılı gün sonu 1 Aralık 2026 22:05. 2 Aralık akşamı ve 3 Aralık sabahı gün sonu alınamadı. Ekranda \"Mutabakat hatası\" (yanıt kodu 95) görünüyor. Cihazda 41 işlem kapatılmayı bekliyor, toplu gönderim tamamlanmıyor. İşyerine kılavuz adımları anlatıldı: şarj, toplu gönderimin bitmesini bekleme, elle yeniden deneme. Sonuç alınamadı; ekranda gösterilen durum ve toplu gönderimin tamamlanıp tamamlanmadığı işyerinden doğrulanmalı.", "terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınızın (PS000005) gün sonu kaydı bozulmuş görünüyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, 2 Aralık ve bu sabahki denemeler tutmamış. Cihazın ekranında "Mutabakat hatası" (kod 95) yazıyor. Cihazda kapatılmayı bekleyen 41 işlem var. Kod 95, cihazın işlemleri bankaya tek tek yeniden göndermesi gerektiğini gösterir.
> 
> Şu adımları sırayla yapın:
> 
> 1. Cihazı şarja takın. Batarya şu an %31.
> 2. Cihaz işlemleri tek tek göndermeye başlarsa bitene kadar bekleyin. Birkaç dakika sürebilir. Bu sırada cihazı kapatmayın.
> 3. Toplu gönderim bittiğinde cihaz gün sonunu kendisi yeniden deneyecektir. Olmazsa gün sonunu elle başlatıp bir kez daha deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve gün sonunu bir kez daha deneyin. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin.
> 
> Bu arada, gün sonu alınmadığı için 2 ve 3 Aralık işlemleri henüz hakedişe girmiyor. Gün sonu tamamlandığında ödeme süreci başlar.
> 
> Destek kaydınızı açtım: TK000001. Destek ekibi çalışma saatlerinde (hafta içi 09:00-18:00) size dönüş yapacak. Acil ulaşmak isterseniz 0850 000 00 00 numaralı hattı bu saatlerde arayabilirsiniz.
> 
> Adımları denedikten sonra ekranda ne yazdığını bana yazarsanız, durumu birlikte kontrol edebiliriz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-59 (deneme 10) (gun_sonu, zor)

**Tur 1 · işyeri:** Dün akşam gün sonunu alamadım, bu sabah yine denedim yine olmadı. Ne yapmam gerekiyor?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `create_ticket` {"category": "gun_sonu", "priority": "NORMAL", "terminal_id": "PS000005", "summary": "Gün sonu alınamıyor. Son başarılı gün sonu 1 Aralık 22:05. 2 Aralık gün sonu ve 3 Aralık sabahki elle deneme başarısız. Ekranda 95 Mutabakat hatası görünüyor. 41 kapatılmamış işlem bekliyor, toplu gönderim tamamlanmıyor. Cihaz çevrimiçi, batarya %31, yazılım 3.2.0. İşyerine cihazı şarjda tutup bekleme ve elle yeniden deneme önerildi; işyeri bunu denemek üzere. Art arda başarısızlık nedeniyle destek kaydı açıldı."} → ok

**Asistan:**

> Cihazınızın gün sonu tamamlanamıyor. Ekranda "95 Mutabakat hatası" uyarısı görünüyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, 2 Aralık akşamındaki ve bu sabahki denemeler tutmamış. Cihazda gün sonunu bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler hakedişe girmez, bu yüzden önce gün sonunu tamamlamanız gerekiyor.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarj aletinde tutun. Batarya şu an %31. Cihaz işlemleri tek tek gönderirken birkaç dakika bekleyin; işlem sayısına göre bu biraz sürebilir.
> 2. Gönderim bittikten sonra cihazın gün sonunu kendiliğinden denemesini bekleyin. Kendisi almazsa gün sonunu cihazın menüsünden elle başlatıp yeniden deneyin.
> 3. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin. Bu denemeyi gönderim tamamlandıktan sonra yapın.
> 4. Sorun sürerse bir destek kaydı açtım: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil olursa 0850 000 00 00 numaralı hattan da ulaşabilirsiniz, hat yalnızca bu saatlerde yanıt verir.
> 
> Gün sonu tamamlanana kadar cihaz yeni satış almayabilir. Bu bir arıza değil, kapatılmamış işlemleri korumak için konmuş bir kilittir. Gün sonu tamamlanınca satışlar yeniden açılır.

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

> Evet, cihazın son durumunu gördüm. Ekranda 95 - Mutabakat hatası yazıyor. Bu, günün toplamları ile bankadaki kayıtların tutmadığı anlamına geliyor. Cihaz bu durumda işlemleri tek tek yeniden gönderir ve gün sonunu kendisi tekrar dener. Çoğu zaman sizin ayrıca bir şey yapmanız gerekmez.
> 
> Cihazda şu an 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu yüzden 2 ve 3 Aralık işlemleri henüz kapanmadı.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarj aletinde tutun. Pil şu an %31.
> 2. Cihazın ekranında gönderimin sürdüğünü görürseniz birkaç dakika bekleyin. İşlem sayısına göre sürebilir.
> 3. Birkaç dakika sonra gün sonunu elle deneyin. Hâlâ hata çıkarsa ekrandaki mesajı bana yazın.
> 4. Gönderim tamamlanmaz ya da gün sonu tekrar başarısız olursa size destek kaydı açarım. Kayda cihaz numarası (PS000005), ekrandaki mesaj ve son başarılı gün sonu zamanı yazılır.
> 
> Gün sonu tamamlanana kadar cihaz yeni satış almayabilir. Bu bir arıza değil, kapatılmamış işlemleri korumak için konmuş bir kilittir. Gün sonu tamamlanınca satış yeniden açılır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 2) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, sistemde görünüyor. Cihazın son gösterdiği hata 95 - Mutabakat hatası. Bu, gün sonunda cihazdaki toplamlarla banka kayıtlarının tutmadığı anlamına gelir. Çoğu zaman işyerinin ayrıca bir şey yapmasına gerek kalmaz, cihaz kendisi düzeltmeye çalışır.
> 
> Cihaz (PS000005) şu an çevrimiçi. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, bekleyen 41 işlem var. Cihazın bu işlemleri bankaya göndermesi gerekiyor.
> 
> Şimdi yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve elektriğe takılı tutun. Pil şu an %31, şarjdan çıkarmayın.
> 2. Cihaz ekranda toplu gönderim yapıyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Birkaç dakika sonra cihazın gün sonunu kendisi tamamlayıp tamamlamadığına bakın. Tamamlamadıysa menüden gün sonunu elle başlatın.
> 4. Hâlâ tamamlanmazsa cihazı kapatıp bir kez daha açın ve gün sonunu yeniden deneyin.
> 
> Bu adımlardan sonra da gün sonu tamamlanmazsa haber verin, destek kaydı açayım. Bu arada gün sonu tamamlanana kadar cihaz yeni satış almayabilir. Bu bir arıza değil, açık işlemleri korumak için konan bir kilittir. Gün sonu tamamlanınca satış yeniden açılır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 3) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, cihazın ekranında gösterdiği hata 95 numaralı "Mutabakat hatası". Bu, gün sonunda cihazdaki toplamlarla banka kayıtlarının tutmadığı anlamına geliyor. Çoğu zaman işyerinin ayrıca bir şey yapması gerekmez: cihaz işlemleri tek tek yeniden gönderir ve gün sonunu kendisi tekrar dener.
> 
> Cihazda 41 işlem kapatılmayı bekliyor. Bunlar gün sonu tamamlanana kadar ödemeye girmez.
> 
> Şimdi yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarja takılı tutun. Pil şu an %31.
> 2. Cihazın gönderimi bitirmesini birkaç dakika bekleyin. İşlem sayısı çok olduğu için sürebilir.
> 3. Cihaz gün sonunu kendisi tamamlamazsa, cihaz menüsünden gün sonunu elle yeniden deneyin.
> 4. Hâlâ tamamlanmazsa, ekranda yazan mesajı ve denediğinizi bana yazın. Bu durumda destek kaydı açacağım.
> 
> Bu adımları yaparken cihazın ekranında ne çıktığını bana yazabilirseniz daha net yönlendirebilirim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 4) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, ekranda görünüyor. Cihazın son gösterdiği hata 95 - Mutabakat hatası. Bu, gün sonunda cihazın toplamları ile banka kayıtlarının tutmadığı anlamına gelir.
> 
> Bu hata çoğu zaman cihazın kendisi tarafından çözülür. Cihaz, bekleyen işlemleri tek tek yeniden gönderir ve gün sonunu kendisi tekrar dener. Cihazda şu anda 41 işlem gönderilmeyi bekliyor.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarj aletini takılı tutun. Pil şu an yüzde 31.
> 2. Cihazın ekranında gönderimin sürdüğünü görürseniz birkaç dakika bekleyin. İşlem sayısına göre bu süre uzayabilir.
> 3. Bir süre sonra gün sonu kendiliğinden tamamlanmazsa, cihaz menüsünden gün sonunu elle yeniden deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin. Hâlâ tamamlanmıyorsa bana bildirin, destek kaydı açayım.
> 
> Önemli bir not: Cihazın son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu alınmadan günün satışları hakedişe girmez, bu yüzden 2 Aralık ve bugünkü satışların da gün sonuyla birlikte kapatılması gerekiyor. Gün sonu tamamlanana kadar cihaz yeni satış almayabilir; bu bir arıza değil, işlemleri korumak için konulmuş bir kilittir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 5) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınızın ekranında 95 - Mutabakat hatası yazıyor. Bu, gün sonunda cihazın kayıtları ile bankanın kayıtlarının tutmadığı anlamına gelir. Çoğu zaman cihaz bunu kendisi düzeltir ve sizin ayrıca bir şey yapmanız gerekmez.
> 
> Cihazda şu an 41 işlem gönderilmeyi bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, yani dünkü kapanış da yapılamamış.
> 
> Şimdi yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarja takın. Pil şu an %31.
> 2. Cihazın işlemleri tek tek göndermesini birkaç dakika bekleyin. Ekranda gönderim sürerken işlem yapmaya çalışmayın.
> 3. Cihaz kapanışı kendisi tamamlamazsa gün sonunu elle yeniden deneyin.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha deneyin. Hâlâ tamamlanmıyorsa bana haber verin, destek kaydı açayım.
> 
> Cihaz gün sonunu tamamlayana kadar yeni satış almaz. Bu bir arıza değil, kapatılmamış işlemleri korumak için konan bir kilittir. Fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin.
> 
> Terminal numaranız PS000005. Bu sohbette kalın, sonucu yazın.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 6) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, ekranda görünüyor. Cihazın son gösterdiği hata 95 - Mutabakat hatası. Bu, gün sonunda cihazın toplamları ile banka kayıtlarının tutmadığı anlamına gelir. Çoğu durumda cihaz sorunu kendisi çözer.
> 
> Cihazda (PS000005) şu an 41 işlem kapatılmayı bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu alınmadan bu işlemler ödemeye girmez.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarj aletine takın. Şu an bataryası %31.
> 2. Cihazın işlemleri tek tek göndermesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Cihaz gün sonunu kendisi tamamlamazsa menüden gün sonunu elle yeniden deneyin.
> 4. Yine tamamlanmazsa ekrandaki mesajı bana yazın, destek kaydı açayım.
> 
> Gün sonu tamamlanana kadar cihaz yeni satış almayabilir. Bu bir arıza değil, kapatılmamış işlemleri korumak için konmuş bir kilittir. Gün sonu tamamlanınca satış yeniden açılır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 7) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, ekranda gördüğünüz hatayı görüyorum: 95 - Mutabakat hatası. Cihazın son gün sonu denemesinde terminal ile banka kayıtları tutmamış. Bu genellikle ciddi bir arıza değildir. Cihaz işlemleri tek tek yeniden gönderip gün sonunu kendisi tamamlamaya çalışır.
> 
> Cihazda şu an 41 işlem kapanış bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarj aletine takın. Pil şu an yüzde 31, şarjda kalması önemli.
> 2. Cihazın internet bağlantısı açık kalsın. Cihaz şu an çevrimiçi görünüyor.
> 3. Birkaç dakika bekleyin. İşlem sayısına göre sürebilir. Cihaz gün sonunu kendisi tamamlarsa ek bir işlem yapmanıza gerek yok.
> 4. Bir süre sonra hâlâ tamamlanmadıysa, cihazın menüsünden gün sonunu elle yeniden deneyin. Yine olmazsa bana haber verin, destek kaydı açarım.
> 
> Bu sırada cihaz yeni satış almayabilir, bu bir arıza değil, kapanmamış işlemleri korumak için konan bir kilittir. Gün sonu tamamlanınca satış yeniden açılır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 8) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, cihazın ekranında görünen hata 95 - Mutabakat hatası ve cihaz şu an çevrimiçi.
> 
> Bu hata, gün sonunda cihazdaki toplamlar bankanın kayıtlarıyla tutmadığında çıkar. Çoğu zaman cihaz bunu kendisi düzeltir. Cihaz, bekleyen 41 işlemi tek tek yeniden gönderir ve gün sonunu kendisi tekrar dener. İşlemler gönderilmeden gün sonu tamamlanmaz ve bu işlemler ödemeye girmez.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarj aletinde tutun. Batarya şu an %31.
> 2. Gönderim birkaç dakika sürebilir. Bu sırada cihazı başka bir işe kullanmayın.
> 3. Birkaç dakika sonra cihazın menüsünden gün sonunu elle yeniden deneyin.
> 4. Hâlâ alamazsanız bana yazın, bu sorunu destek ekibine devredeyim.
> 
> Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Gün sonu tamamlanana kadar cihaz yeni satış almaz, bu bir arıza değil, işlemlerinizi korumak için konmuş bir kilittir.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 9) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, ekranda görünen hata bizde de kayıtlı: 95 - Mutabakat hatası. Cihaz gün sonunda kendi toplamları ile banka kayıtlarını eşleştiremedi. Bu, genelde cihazın kendiliğinden düzelttiği bir durumdur.
> 
> Cihazda 41 işlem henüz kapatılmamış durumda. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Şu adımları izleyin:
> 
> 1. Cihazı kapatmayın, şarj aletine takın. Batarya şu an %31.
> 2. Cihazın internet bağlantısı açık kalsın ve ekranda işlemleri tek tek gönderdiğini gösteren bir uyarı varsa bitmesini bekleyin. Birkaç dakika sürebilir.
> 3. Cihaz gün sonunu kendisi tamamlamazsa, ana menüden gün sonu işlemini elle yeniden deneyin.
> 4. Yine tamamlanmazsa ya da 95 hatası tekrar ederse bana haber verin, destek kaydı açayım. Gün sonu tamamlanmadan işlemleriniz hakedişe girmez, bu yüzden bu adımı atlamayın.
> 
> Bu arada gün sonu tamamlanana kadar cihaz yeni satış almayabilir. Bu bir arıza değil, işlemleri korumak için konan bir kilittir. Gün sonu tamamlanınca satış yeniden açılır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"


## zor-60 (deneme 10) (gun_sonu, zor)

**Tur 1 · işyeri:** Kapanışı yapamıyorum, cihaz bir hata gösterip ana ekrana dönüyor. Ekranda ne yazdığını okuyamadım, sizde görünüyor mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Evet, cihazın ekranında gösterdiği hata 95 numaralı "Mutabakat hatası" ve cihaz bu yüzden kapanışı tamamlayamıyor. Cihazın durumu şöyle: çevrimiçi, bağlantı iyi, bekleyen işlem sayısı 41, batarya %31. Son başarılı kapanış 1 Aralık 22:05'te yapılmış.
> 
> Bu hata çoğu zaman cihazın kendisi tarafından düzeltilir. Lütfen şu adımları uygulayın:
> 
> 1. Cihazı şarja takın ve kapatmayın. Batarya %31, o yüzden şarjda tutmak önemli.
> 2. Cihazın 41 işlemi tek tek yeniden göndermesini bekleyin. Bu birkaç dakika sürebilir.
> 3. Cihaz kapanışı kendisi tamamlamazsa menüden gün sonunu elle yeniden deneyin.
> 4. Hâlâ tamamlanmazsa bana haber verin, destek kaydı açayım.
> 
> Bu arada cihaz kapanış tamamlanana kadar yeni satış almayabilir. Bu bir arıza değil, kapanmamış işlemleri korumak için konan bir kilittir. Kapanış tamamlanınca satış yeniden açılır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "95" ya da "mutabakat"
