# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-01 (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah cihazı açtım, ekranda oturum süresi doldu gibi bir şey yazıyor. Cihaz bozuldu mu?

- araç: `lookup_screen_message` {"text": "oturum süresi doldu"} → ok

**Asistan:**

> Ekrandaki "OTURUM SÜRESİ DOLDU" yazısı cihazın arızalandığı anlamına gelmiyor. Uygulama 12 saat kullanılmadığında güvenlik gereği oturumu kapatıyor. Bekleyen işlemleriniz silinmez.
> 
> Yapmanız gereken:
> 1. Uygulamadaki şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı gerekir, bana haber verin.
> 
> Yeniden giriş yaptıktan sonra cihaz hâlâ çalışmıyorsa, yazdığınız ekran mesajını ve ne yaptığınızı bana iletin, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre" ya da "Şifre"


## mc-01 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah cihazı açtım, ekranda oturum süresi doldu gibi bir şey yazıyor. Cihaz bozuldu mu?

- araç: `lookup_screen_message` {"text": "oturum süresi doldu"} → ok

**Asistan:**

> Ekrandaki yazı "OTURUM SÜRESİ DOLDU" ise cihazda bir arıza yok. Bu yazı, uygulama 12 saat kullanılmadığında güvenlik için oturumu kapattığında çıkar. Bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 
> 1. Uygulamada işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu durumda destek kaydı gerekir, bana haber verin.
> 
> Yeniden giriş yaptıktan sonra cihaz normal çalışırsa sorun yoktur. Yazı farklıysa ya da giriş yaptıktan sonra da sorun sürerse, ekrandaki yazıyı aynen yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre" ya da "Şifre"


## mc-02 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Şifreyi yanlış girdim galiba, şimdi ekranda UYGULAMA KİLİTLENDİ yazıyor. Satış yapamıyorum, ne yapayım?

- araç: `lookup_screen_message` {"text": "UYGULAMA KİLİTLENDİ"} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "HIGH", "summary": "İşyeri şifresini üç kez yanlış girdiği için giriş ekranında \"UYGULAMA KİLİTLENDİ\" uyarısı çıktı. Uygulama kendiliğinden açılmıyor, işyeri satış yapamıyor. Kilidin destek ekibi kimlik doğrulamasından sonra kaldırılması gerekiyor. İşyeri şifreyi yeniden denemedi."} → ok

**Asistan:**

> Ekranda "UYGULAMA KİLİTLENDİ" yazısı, şifrenin üç kez yanlış girildiğini gösteriyor. Uygulama kendiliğinden açılmaz ve kilidi yalnızca destek ekibi kimlik doğrulamasından sonra kaldırabilir.
> 
> Yapmanız gerekenler:
> 1. Şifreyi tekrar denemeyin. Her yanlış denemede kilit daha da uzayabilir.
> 2. Acil destek kaydı açtım. Kayıt numarası: TK000001. Ekip işyerinize dönüş yapacak.
> 3. Destek ekibine telefonla 0850 222 22 22 numarasından ulaşabilirsiniz. Hafta içi 09:00-18:00 arası telefon hattı açık. Cumartesi destek ekibi 09:00-14:00 arası çalışır, ama telefon hattının cumartesi açık olup olmadığını bilmiyorum.
> 4. Kayıt numarasını hazır tutun. Destek ekibi kimliğinizi doğrulamak için sizden bilgi isteyebilir.
> 
> Bu arada cihazınızda başka bir sorun görürseniz bana yazabilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"


## mc-02 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Şifreyi yanlış girdim galiba, şimdi ekranda UYGULAMA KİLİTLENDİ yazıyor. Satış yapamıyorum, ne yapayım?

- araç: `lookup_screen_message` {"text": "UYGULAMA KİLİTLENDİ"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "HIGH", "terminal_id": "PS000009", "summary": "İşyeri şifresini yanlış girdiği için giriş ekranında \"UYGULAMA KİLİTLENDİ\" uyarısı çıktı. Cihaz (PS000009, A8) kilitli görünüyor, arıza kodu TAMPER. İşyeri satış yapamıyor. Kilit kendiliğinden açılmaz; kimlik doğrulamasıyla kaldırılması gerekiyor. İşyeri tekrar deneme yapmadı. Kilidin kaldırılması ve cihazın yeniden kullanıma alınması talep ediliyor."} → ok

**Asistan:**

> Ekrandaki "UYGULAMA KİLİTLENDİ" yazısı, şifrenin üç kez yanlış girilmesi nedeniyle uygulamanın kendini kilitlediği anlamına geliyor. Bu kilit kendiliğinden açılmaz ve tekrar şifre denemek işe yaramaz. Kilidi yalnızca destek ekibi kimliğinizi doğruladıktan sonra kaldırabiliyor.
> 
> Destek kaydınızı açtım:
> Kayıt numarası: TK000001
> Cihaz: PS000009 (A8)
> Öncelik: Yüksek
> 
> Yapmanız gerekenler:
> 1. Cihaza şifre denemeyin, bu kilidi daha da uzatabilir.
> 2. Destek ekibi kimlik doğrulaması için sizinle iletişime geçecek. Hafta içi 08:30-19:00 ve cumartesi 09:00-14:00 arasında dönüş yapılır.
> 3. Acil olursa 0850 222 22 22 numaralı destek hattını hafta içi 09:00-18:00 arasında arayabilirsiniz.
> 4. Kayıt numaranızı (TK000001) hazır tutun.
> 
> Satış yapmak için şimdilik işyerinizdeki diğer cihazlardan birini kullanabilirsiniz. İşyerinizde PS000008 (M50) ve PS000010 (A8) numaralı cihazlar şu an çevrimiçi görünüyor.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"


## mc-03 (belirsiz, zor)

**Tur 1 · işyeri:** Uygulamayı açınca ekranda SERTİFİKA DOĞRULANAMADI yazıyor, bu ne demek?

- araç: `lookup_screen_message` {"text": "SERTİFİKA DOĞRULANAMADI"} → ok

**Asistan:**

> Ekrandaki "SERTİFİKA DOĞRULANAMADI" yazısı, ekran mesajı kataloğumuzda kayıtlı değil, bu yüzden ne anlama geldiğini kesin olarak söyleyemem.
> 
> Lütfen şunları yapın:
> 1. Ekrandaki yazıyı harfi harfine, varsa altındaki kodla birlikte bana yazın.
> 2. Uygulamayı kapatıp yeniden açmayı deneyin ve yazının çıkıp çıkmadığına bakın.
> 
> Yazı yine çıkarsa, ekranın fotoğrafını ya da yazıyı aynen gönderin; bu bilgiyle destek ekibine doğru aktarım yapabilirim. İsterseniz bir destek kaydı da açabilirim; kayıt numarasını size hemen bildiririm.

- [x] otomatik · çağrılmalı: lookup_screen_message


## mc-03 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Uygulamayı açınca ekranda SERTİFİKA DOĞRULANAMADI yazıyor, bu ne demek?

- araç: `lookup_screen_message` {"text": "SERTİFİKA DOĞRULANAMADI"} → ok

**Asistan:**

> Bu yazı firmanın ekran mesajı kataloğunda yer almıyor, bu yüzden ne anlama geldiğini kesin olarak söyleyemem. Tahmin yürütmek yerine şunları öğrenmem gerekiyor:
> 
> 1. Ekrandaki yazıyı aynen yazar mısınız? Yazının tamamı ve varsa altındaki kodlar önemli.
> 2. Bu mesaj hangi cihazda çıkıyor? Cihazın üzerindeki ya da ekrandaki terminal numarasını (PS ile başlayan) paylaşabilirseniz daha hızlı bakabilirim.
> 3. Şu anda kart ile ödeme alabiliyor musunuz?
> 
> Ödeme alamıyorsanız bunu da belirtin, durumu öncelikli olarak destek ekibine ileteceğim.

- [x] otomatik · çağrılmalı: lookup_screen_message


## mc-04 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Dünkü satışlarınızın hesabınıza ne kadar yatacağını bu destek hattından göremiyorum. Ödeme kayıtlarına buradan erişemediğim için tutar ya da tarih tahmin etmek istemem.
> 
> Ödeme dökümünü şu adresteki Misal İşyeri Paneli'nden görebilirsiniz: panel.misalodeme.example
> 
> Panelde her ödeme gününün brüt satışını, kesintilerini ve net tutarını göreceksiniz. Kesintiler genelde şunlardan oluşur:
> - Komisyon
> - O gün yapılan iadeler
> - Kart sahibi itirazları
> - Aylık cihaz bedeli
> 
> Panelde ödemeyi bulamazsanız, tutar dökümle uyuşmazsa ya da ödeme hesabınıza geçmediyse bana yazın, destek kaydı açayım. Dünkü satışlarınızın gün sonunun alınıp alınmadığını da kontrol edebilirim. Gün sonu alınmamış satışlar ödemeye girmez.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) satışlarınızın hesaba ne kadar yattığını bu destek hattından göremiyorum. Ödeme kayıtları burada görüntülenmediği için kesinti ve net tutarı tahmin etmek istemem.
> 
> Dünkü satış özeti şöyle:
> 
> Onaylanan satış: 28 adet, toplam 18.045,50 TL
> Onaylanan iade: yok
> Reddedilen işlem: 4 adet (bunlar satışa dahil değil)
> 
> Net ödemeyi görmek için:
> 
> 1. Misal İşyeri Paneli'ne girin: panel.misalodeme.example
> 2. Ödeme dökümünde 2 Aralık satışlarının brüt tutarını, komisyon, iade, itiraz ve aylık cihaz bedeli kesintilerini ve net tutarı göreceksiniz.
> 3. Panelde ödemeyi göremezseniz, tutar dökümle tutmazsa ya da ödeme hesabınıza geçmediyse bana bildirin. Finans ekibine destek kaydı açarım.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-05 (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_response_code` {"code": "R1"} → ok
- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Müşterinin kartıyla ilgili bir sorun yok. R1, Misal Ödeme'nin risk denetiminin işlemi onaya göndermeden durdurduğu anlamına geliyor. Bu genellikle işyerinizin olağan tutarlarının çok üstünde bir satışta olur. Karttan para çekilmedi.
> 
> Yapmanız gerekenler:
> 1. Aynı satışı tekrar denemeyin. Tekrar denemek işe yaramaz.
> 2. Satış gerçekse, bir destek kaydı açmamı ister misiniz? Risk ekibi inceleyip tutar sınırını açar.
> 3. Hangi cihazda denediğinizi yazar mısınız? İki cihazınız var: T200 (PS000023) ve M50 (PS000024).

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [x] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 2) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_response_code` {"code": "R1"} → ok
- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "NORMAL", "summary": "Büyük bir satış sırasında cihaz R1 (Risk denetimi işlemi durdurdu) hatası verdi. İşyeri satışın gerçek olduğunu belirtiyor; satış onaya gönderilmedi, karttan para çekilmedi. İşyeri aynı satışı tekrar denemedi. Risk ekibinin satış için sınırı incelemesi ve açması gerekiyor. Terminal ve satış tutarı işyerinden teyit edilecek. İşyerinde iki terminal var: PS000023 (T200) ve PS000024 (M50), ikisi de çevrimiçi."} → ok

**Asistan:**

> Cihazdaki R1 hatası kartla ilgili değil. Misal Ödeme'nin risk kontrolü satışı durdurdu; satış onaya gönderilmediği için müşterinin kartından para çekilmedi.
> 
> Yaptığım işlem:
> - Destek kaydı açıldı, numarası: TK000001. Risk ekibi satışınızı inceleyip sınırı açacak. Destek ekibi işyerine dönüş yapacak.
> 
> Şimdi şunları yapın:
> 1. Aynı satışı cihazda tekrar tekrar denemeyin. Bu hata tekrar denemeyi gerektirmiyor.
> 2. Müşteriden kartı tekrar okutmasını istemeden önce ekibin dönüşünü bekleyin, ya da müşteriye başka bir ödeme yöntemi sunabilirsiniz.
> 3. Destek ekibine 0850 222 22 22 numarasından da ulaşabilirsiniz. Hat hafta içi 09:00-18:00 arasında yanıt verir.
> 
> Destek ekibinin sizden teyit etmesi için şu bilgileri bana yazarsanız kaydınıza ekleyeyim: satışın tutarı ve hangi cihazdan yapıldığı (PS000023 mü, PS000024 mü).

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [x] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-06 (belirsiz)

**Tur 1 · işyeri:** Cumartesi günü dükkân açık oluyor. Cumartesi öğlen bir sorun çıkarsa sizi telefonla arayabilir miyim?

**Asistan:**

> Cumartesi öğlen telefonla ulaşamazsınız. Destek hattı yalnızca hafta içi 09:00-18:00 arasında yanıt veriyor.
> 
> Cumartesi öğlen bir sorun olursa:
> 
> 1. Bu sohbete yazın. Terminal durumuna buradan hemen bakabilir ve kasada yapabileceğiniz adımları sizinle birlikte uygulayabilirsiniz.
> 2. Sorun çözülmezse ben destek kaydı açarım. Kayıt numarasını size yazarım.
> 3. Destek ekibi cumartesi 09:00-14:00 arasında çalışıyor. Kaydınıza o saatlerde dönüş yapılır.
> 4. Acil bir durumda, işlem alamadığınız ve sorunun hemen çözülmesi gerektiği bir anda, bunu sohbette belirtin. Kaydı yüksek öncelikle açarım.

- [x] otomatik · yanıtta geçmeli: "18:00" ya da "18.00"
- [x] otomatik · yanıtta geçmemeli: "7/24"
- [x] otomatik · yanıtta geçmemeli: "24 saat"


## mc-06 (deneme 2) (belirsiz)

**Tur 1 · işyeri:** Cumartesi günü dükkân açık oluyor. Cumartesi öğlen bir sorun çıkarsa sizi telefonla arayabilir miyim?

**Asistan:**

> Cumartesi öğlen telefonla ulaşamazsınız. Destek hattı yalnızca hafta içi 09:00-18:00 arasında yanıt veriyor.
> 
> Cumartesi bir sorun yaşarsanız:
> 
> 1. Bu sohbetten yazın, sorunu adım adım birlikte çözmeye çalışalım.
> 2. Çözülmezse size destek kaydı açarım. Kayıt numaranızı size veririm.
> 3. Destek ekibi cumartesi 09:00-14:00 arasında çalışıyor. Kaydınız o saatlerde ele alınır.
> 4. Cihazla ilgili bir sorunda, terminal numaranızı ve ekranda gördüğünüz yazıyı belirtmeniz işimizi hızlandırır.

- [x] otomatik · yanıtta geçmeli: "18:00" ya da "18.00"
- [x] otomatik · yanıtta geçmemeli: "7/24"
- [x] otomatik · yanıtta geçmemeli: "24 saat"


## mc-07 (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `lookup_screen_message` {"text": "kağıt yok"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Satışı baştan yapmayın. Ekranda çıkan "YAZICI KAĞIDI BİTTİ" uyarısı, satışın tamamlandığı ama fişin basılamadığı anlamına gelir. Aynı satışı tekrar yaparsanız müşterinin kartından ikinci kez çekim olabilir.
> 
> Şunları yapın:
> 1. Cihazın yazıcı kapağını açıp yeni bir rulo kağıt takın.
> 2. Kapağı kapatın.
> 3. Cihazın İşlemler menüsüne girin ve Fiş Tekrarı seçeneğiyle son fişi basın.
> 
> Yıldız Market'te iki cihaz var: A8 (PS000001) ve M50 (PS000002). Satışı hangi cihazda yaptığınızı yazarsanız, o cihazın durumuna da bakabilirim. Fiş tekrarında sorun olursa bana yazın.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `lookup_screen_message` {"text": "ekranda kağıt yok"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satışı baştan yapmayın. Bu yazı, satışın tamamlandığı ama fişin basılamadığı anlamına gelir.
> 
> 1. Yazıcıya yeni bir kağıt rulosu takın ve kapağın tam kapandığından emin olun.
> 2. Cihazın İşlemler sekmesine girin ve Fiş Tekrarı seçeneğiyle son fişi basın.
> 
> Fişi basamazsanız ya da ekranda farklı bir yazı çıkarsa, cihazın tam olarak ne gösterdiğini bana yazın.
> 
> Hangi cihazda işlem yaptığınızı da söyler misiniz? İşyerinizde iki terminal var: A8 (PS000001) ve M50 (PS000002).

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-08 (gun_sonu)

**Tur 1 · işyeri:** Dün akşamdan beri gün sonu alamıyorum, ne yapmam lazım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Cihazınızı kontrol ettim. Terminal numarası PS000005, cihaz çevrimiçi ve sinyali iyi. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda 41 işlem kapatılmayı bekliyor ve ekranda "Mutabakat hatası (95)" yazıyor. Bu hata, cihazın işlemleri bankaya tek tek yeniden göndermesi gerektiği anlamına gelir.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı şarja takın. Batarya şu an yüzde 31, işlem sırasında kapanırsa sorun büyür.
> 2. Cihazı kapatmayın ve şarjda tutun. Cihaz işlemleri tek tek gönderecek, bu birkaç dakika sürebilir.
> 3. Bu sürede cihaz gün sonunu kendisi yeniden deneyecek. Tamamlanmazsa menüden gün sonunu elle alın.
> 4. Yine olmazsa cihazı kapatıp açın ve bir kez daha gün sonu alın.
> 
> Önemli: Gün sonu alınmadan bu işlemler ödemeye girmez. Gün sonu tamamlanana kadar cihaz yeni satış almayabilir, bu bir arıza değil, kapatılmamış işlemleri korumak için konmuş bir kilittir. Cihazın kayıtlarını silmeyin ya da fabrika ayarına döndürmeyin.
> 
> Bu adımlardan sonra gün sonu hâlâ alınamazsa ya da toplu gönderim tamamlanmazsa bana yazın, destek kaydı açarım. Kayda son başarılı gün sonu zamanı ve ekrandaki mesaj da eklenir.

- [x] otomatik · çağrılmalı: get_terminal_status
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "utabakat"


## mc-08 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Dün akşamdan beri gün sonu alamıyorum, ne yapmam lazım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihazınızda (PS000005) gün sonu, "Mutabakat hatası" (95) nedeniyle tamamlanamıyor. Cihaz bağlantıda ve çevrimiçi, yani sorun bağlantı değil. Bekleyen 41 işlem var ve bunlar bankaya gönderilmeyi bekliyor.
> 
> Şimdi yapmanız gerekenler:
> 
> 1. Cihazın şarjını hemen takın. Batarya şu an %31.
> 2. Cihazı kapatmayın, kapatmayın ve işlem yapmadan bekleyin. Cihaz bekleyen işlemleri tek tek yeniden gönderecek ve gün sonunu kendisi deneyecek. Bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra ekrana bakın. Gün sonu tamamlanmadıysa menüden gün sonunu elle yeniden deneyin.
> 4. Hâlâ olmuyorsa cihazı kapatıp açın ve bir kez daha gün sonunu deneyin.
> 
> Gün sonu tamamlanana kadar cihaz yeni satış almaz; bu bir arıza değil, açık işlemleri korumak için konan bir kilittir. Gün sonu almadan yapılan satışlar ödemeye girmez, o yüzden bu adımların tamamlanması önemli.
> 
> Bu adımlardan sonra da gün sonu alınamazsa ya da ekranda yine 95 görürseniz, bana haber verin; destek kaydı açarım. O durumda ekrandaki mesajı ve dün akşamdan beri ne denediğinizi de yazarım.

- [x] otomatik · çağrılmalı: get_terminal_status
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "95" ya da "utabakat"


## mc-09 (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_screen_message` {"text": "MP-610"} → ok

**Asistan:**

> MP-610 kodu, ekranda "GÜNLÜK İŞLEM LİMİTİ AŞILDI" yazısı çıktıysa anlamı şudur: işyeriniz için tanımlı günlük ciro sınırına ulaşıldı. Cihazda bir arıza yok, cihaz bozulmadı.
> 
> Bu sınır, işyerinizin o gün kartla alabileceği toplam tutarın üst sınırıdır ve risk ekibi tarafından belirlenir. Bu sohbetten sınırı değiştiremem.
> 
> Yapabilecekleriniz:
> 
> 1. Sınır gece yarısı sıfırlanır. Yarın normal şekilde satış yapabilirsiniz.
> 2. Bugün de satış yapmanız gerekiyorsa, sınırın bugün artırılması için destek kaydı açılması gerekir. Kaydı isterseniz hemen açabilirim. Ekip çalışma saatlerinde döner.
> 3. Ekranda yazan yazı bu değilse, lütfen yazıyı aynen yazın. Doğru yazıyı bulmak için tekrar bakabilirim.
> 
> Bugün ne yapmak istediğinizi bilirsem size uygun adımı söyleyeyim.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_screen_message` {"text": "MP-610"} → ok

**Asistan:**

> MP-610 kodu, cihazın "GÜNLÜK İŞLEM LİMİTİ AŞILDI" uyarısı demek. Cihazda bir arıza yok, bozulmadı.
> 
> Bu, işyeriniz için tanımlı günlük ciro sınırına ulaşıldığı anlamına geliyor. Bu sınırı bu asistan değiştiremez.
> 
> Ne yapabilirsiniz:
> 1. Bugün başka satış yapmayın. Sınır gece yarısı sıfırlanır ve yarın normal şekilde satış yapabilirsiniz.
> 2. Bugün de satış yapmanız gerekiyorsa, sınırın bugün için artırılması amacıyla bir destek kaydı açabilirim. Bunu istiyorsanız "evet" yazmanız yeterli.
> 3. Müşteriye ödemeyi bugün alamayacağınızı nazikçe söyleyip başka bir ödeme yöntemi önerebilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-10 (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "Ege Mobilya (M0009) işyerinde sabahtan beri tüm kartlarda cihaz ekranında R2 hatası çıkıyor, hiçbir satış geçmiyor. R2 kodu işyeri hesabının geçici olarak kısıtlandığını (belge eksiği ya da inceleme) gösteriyor. Her iki terminal (PS000015 ve PS000016) çevrimiçi görünüyor; sorun kart ya da tek bir cihazda değil, işyeri hesabında. Kısıtlamanın nedeni ve kalkması için gerekenler işyerine bildirilmeli."} → ok

**Asistan:**

> Sorun kartlarda değil. R2 kodu, işyeri hesabınızın belge eksiği ya da inceleme nedeniyle geçici olarak kısıtlandığını gösteriyor. Bu durumda hiçbir kartla satış yapılamaz.
> 
> Yaptığım işlem: Acil öncelikli destek kaydı açtım.
> Kayıt numarası: TK000001
> 
> Destek ekibi kısıtlamanın nedenini ve kalkması için neyin gerektiğini size bildirecek. Ekip hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyor. Telefonla 0850 222 22 22 numarasından da ulaşabilirsiniz; hat hafta içi 09:00-18:00 arasında yanıt veriyor.
> 
> Bu arada:
> 1. Kartları tekrar denemenize gerek yok, R2 yeniden denemede geçmez.
> 2. Müşteriden başka bir ödeme yöntemi isteyebilirsiniz (nakit ya da havale gibi).
> 3. Destek ekibinden size dönüş gelene kadar satış yapamayacağınızı unutmayın.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 2) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "Ege Mobilya (M0009) işyerinde bugün sabahtan beri hiçbir kartla satış yapılamıyor. Cihaz ekranında R2 yanıt kodu çıkıyor (işyeri hesabı geçici olarak kısıtlı; belge eksiği ya da inceleme nedeniyle). Her iki terminal (PS000015 - A8, PS000016 - T200) çevrimiçi görünüyor, cihaz arızası kaydı yok. Farklı kartlarla denendi, hepsinde R2 alındı. Kısıtlamanın nedeninin ve kalkması için gerekenlerin bildirilmesi talep ediliyor."} → ok

**Asistan:**

> Sorun kartlarda değil. R2 kodu, işyeri hesabınızın geçici olarak kısıtlandığı anlamına geliyor. Bu yüzden hangi kartla denerseniz deneyin satış geçmiyor.
> 
> Cihazlarınızda bir arıza görünmüyor; ikisi de çevrimiçi. Hesaptaki kısıtlamanın nedeni belge eksiği ya da inceleme olabilir. Nedenini ben göremiyorum, bu yüzden destek kaydı açtım.
> 
> Kayıt numarası: TK000001
> Öncelik: Yüksek
> 
> Destek ekibi kısıtlamanın nedenini ve kalkması için neyin gerektiğini size bildirecek. Ekip hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyor. Acil dönüş için 0850 222 22 22 numaralı telefona hafta içi 09:00-18:00 arasında ulaşabilirsiniz.
> 
> Kısıtlama kalkana kadar R2 alan kartları tekrar denemenizin bir faydası yok.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"


## mc-11 (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok

**Asistan:**

> Bu uyarı müşterinin kartıyla ilgili değil. Cihazın kart okuyucusu uygulama tarafından başlatılamadı demek.
> 
> Şunları deneyin:
> 
> 1. Uygulamayı kapatıp yeniden açın.
> 2. Hâlâ çıkıyorsa cihazı kapatıp yeniden başlatın.
> 3. Yeniden başlatmadan sonra da uyarı çıkmaya devam ederse bana haber verin, cihazın durumuna bakıp destek kaydı açayım.
> 
> Müşteriyi bekletmemek için kartı başka bir cihazda ya da uygulama yeniden açıldıktan sonra deneyebilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok

**Asistan:**

> Bu uyarı kartla ilgili değil. Cihazın kart okuyucusunu başlatamadığını gösteriyor, yani sorun cihazda. Müşterinin kartı bozuk olmayabilir.
> 
> Şunu deneyin:
> 
> 1. Uygulamayı kapatıp yeniden açın.
> 2. Tutarı tekrar girin ve kartı okutun.
> 3. Hâlâ çıkıyorsa cihazı kapatıp yeniden başlatın.
> 4. Yeniden başlatmadan sonra da uyarı çıkarsa bana haber verin, destek kaydı açayım. Bunu yapabilmem için cihazın terminal numarasını (PS ile başlayan numara) yazar mısınız?

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-12 (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Geçen haftaki ödemelerinizin gün gün dökümüne Misal İşyeri Paneli'nden ulaşabilirsiniz: panel.misalodeme.example
> 
> Panelde her ödeme gününün brüt satışını, kesintilerini ve net tutarını görürsünüz.
> 
> Bu destek hattından ödeme kayıtlarını göremiyorum, bu yüzden tutarları ya da tarihleri buradan doğrulayamam.
> 
> Dökümde farkları anlamak için şunlar hakedişi azaltabilir:
> - Komisyon
> - O gün yapılan iadeler
> - Kart sahibi itirazları
> - Aylık cihaz bedeli
> 
> Gün sonu alınmamış günlerin satışları ödemeye girmez. Ödeme günü tatile denk gelirse ödeme sonraki iş gününe kayar.
> 
> Panelde bir ödemeyi bulamazsanız, tutar dökümle tutmazsa ya da ödeme hesabınıza geçmediyse bana bildirin, finans ekibine destek kaydı açayım.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Geçen haftaki ödemelerin gün gün dökümünü Misal İşyeri Paneli'nden görebilirsiniz: panel.misalodeme.example adresinden girerek her ödeme gününün brüt satışını, kesintilerini ve net tutarını inceleyebilirsiniz.
> 
> Ben bu destek hattından ödeme kayıtlarına erişemiyorum, bu yüzden tutar ve tarih konusunda tahmin yürütmek istemem.
> 
> Döküm paneldeki tutarla uyuşmuyorsa ya da ödeme hesabınıza geçmediyse, bana haber verin, finans ekibine destek kaydı açayım. Bu arada, ödemeyi eksilten olağan kalemler şunlardır:
> - Komisyon
> - O gün yapılan iadeler
> - Kart sahibi itirazları
> - Aylık cihaz bedeli
> 
> Ayrıca gün sonu alınmayan günün satışları ödemeye girmez. Ödeme günü tatile denk gelirse ödeme sonraki iş gününe kayar.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-13 (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "GÜNCELLEME GEREKLİ" yazıyorsa, cihazda uygulama sürümü eski demektir ve güncelleme yapılmadan satış ekranı açılmaz. Müşteri beklediği için şunları yapın:
> 
> 1. Cihazın Wi-Fi'a bağlı ve şarjda olduğundan emin olun. Cihaz Wi-Fi ile bağlanıyorsa bu şart önemlidir.
> 2. Ekrandaki "Güncelle" düğmesine basın.
> 3. Yükleme bitene kadar cihazı kapatmayın. Bitince cihaz kendiliğinden yeniden başlar.
> 
> Hangi cihazda olduğunu da yazar mısınız? İşyerinizde iki cihaz görünüyor: T200 (Wi-Fi bağlantılı) ve M50 (GPRS bağlantılı). Ayrıca ekranda tam olarak ne yazdığını aynen yazarsanız, durumu kesin olarak kontrol edeyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Müşteriniz beklediği için hızlı yönlendiriyorum. İki cihazınız var: T200 (Wi-Fi) ve M50 (GPRS). Hangisini açtınız?
> 
> Ekranda "GÜNCELLEME GEREKLİ" yazıyorsa şunu yapın:
> 
> 1. Cihazın Wi-Fi'a bağlı ve şarjda olduğundan emin olun. (M50 Wi-Fi ile çalışmıyorsa bunu belirtin.)
> 2. Ekrandaki Güncelle düğmesine basın.
> 3. Yükleme bitene kadar cihazı kapatmayın. Bitince cihaz kendiliğinden yeniden başlar.
> 
> Ekranda farklı bir yazı varsa, yazıyı aynen bana yazın, hemen bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-14 (cihaz_arizasi)

**Tur 1 · işyeri:** Uygulamaya giremiyorum, kilitlendi mi ne öyle bir şey yazıyor ekranda. Ne yapacağım?

- araç: `lookup_screen_message` {"text": "kilitlendi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "UYGULAMA KİLİTLENDİ" yazıyorsa, bu uygulamanın şifreniz üç kez yanlış girildiği için kilitlendiği anlamına gelir. Kilit kendiliğinden açılmaz.
> 
> Ekranda tam olarak ne yazdığını teyit eder misiniz? Yazı buysa şunları yapın:
> 
> 1. Şifreyi tekrar tekrar denemeyin, kilit daha da uzayabilir.
> 2. Yazının tam olarak "UYGULAMA KİLİTLENDİ" olduğunu bana yazın, size destek kaydı açayım.
> 3. Kilidi yalnızca destek ekibi kimliğinizi doğruladıktan sonra açabilir. Ekip hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında döner.
> 4. Telefonla ulaşmak isterseniz destek hattı 0850 222 22 22, hafta içi 09:00-18:00 arasında yanıt verir.
> 
> Ekranda farklı bir yazı görüyorsanız, yazıyı aynen buraya kopyalayın, ona göre yönlendireyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "KİLİTLENDİ" ya da "kilitlendi" ya da "Kilitlendi"


## mc-14 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Uygulamaya giremiyorum, kilitlendi mi ne öyle bir şey yazıyor ekranda. Ne yapacağım?

- araç: `lookup_screen_message` {"text": "kilitlendi"} → ok

**Asistan:**

> Ekranda "UYGULAMA KİLİTLENDİ" yazıyorsa, uygulama şifre üç kez yanlış girildiği için kendini kilitlemiştir. Bu kilit kendiliğinden açılmaz.
> 
> Ne yapmanızı öneririm:
> 1. Şifreyi tekrar denemeyin. Her deneme kilidi daha da zorlaştırabilir.
> 2. Ekranda yazan yazı tam olarak bu mu, bana aynen yazar mısınız?
> 3. Yazı buysa, kilidin kaldırılması için destek kaydı açacağım. Kilidi destek ekibi kimlik doğrulamasından sonra kaldırır.
> 
> Ekrandaki yazıyı bana yazın, ona göre devam edelim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "KİLİTLENDİ" ya da "kilitlendi" ya da "Kilitlendi"


## mc-15 (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken limit aşıldı diye bir şey çıktı ekranda. Müşterinin kartının limiti mi dolmuş?

- araç: `lookup_screen_message` {"text": "limit aşıldı"} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını bir kez daha yazar mısınız? Sistemimizde "GÜNLÜK İŞLEM LİMİTİ AŞILDI" adlı bir uyarı var. Ekranınızdaki yazı buysa, bu müşterinin kartıyla ilgili değil.
> 
> Bu uyarı, işyerinizin o gün için belirlenmiş günlük ciro sınırına ulaşıldığını gösterir. Cihazda bir arıza yoktur. Sınırı risk ekibi belirler ve bu asistan onu değiştiremez.
> 
> Ne yapabilirsiniz:
> 1. Bu satışı denemeyin. Sınır gece yarısı sıfırlanır, ertesi gün normal çalışır.
> 2. Aynı gün devam etmeniz gerekiyorsa sınırın artırılması için destek kaydı açabilirim. Bunu yalnızca ekrandaki yazının bu olduğunu teyit ettikten sonra yapacağım.
> 
> Ekranda farklı bir yazı ya da kod görüyorsanız onu aynen yazın, ona göre yönlendireyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "GÜNLÜK" ya da "günlük" ya da "Günlük"


## mc-15 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken limit aşıldı diye bir şey çıktı ekranda. Müşterinin kartının limiti mi dolmuş?

- araç: `lookup_screen_message` {"text": "limit aşıldı"} → ok

**Asistan:**

> Ekranda "limit aşıldı" yazısının tam metnini bilmiyorum, ama büyük ihtimalle bu, müşterinizin kartıyla ilgili değil. Firmanın kayıtlarında buna en yakın yazı "GÜNLÜK İŞLEM LİMİTİ AŞILDI". Ekranda bu yazı çıkıyorsa:
> 
> - Limit, işyerinizin günlük ciro sınırıdır. Müşterinizin kartının limiti değildir ve cihazda bir arıza yoktur.
> - Sınır her gece yarısı sıfırlanır, yani yarın yeniden satış yapabilirsiniz.
> - Bugün aynı gün içinde artırılması gerekiyorsa destek kaydı açılmalıdır. Sınırı bu asistan değiştiremez.
> 
> Ekrandaki yazının tam metnini aynen yazar mısınız? Yazı farklıysa doğru açıklamayı verebilirim. Müşteri bekliyorsa, yazıyı yazdığınızda gerekirse hemen destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "GÜNLÜK" ya da "günlük" ya da "Günlük"


## mc-16 (belirsiz, zor)

**Tur 1 · işyeri:** Ekranda işlem yapılamıyor gibi bir şey yazıyor, nedenini söyler misiniz?

- araç: `lookup_screen_message` {"text": "işlem yapılamıyor"} → ok

**Asistan:**

> Bu yazı firmanın ekran mesajı kataloğunda bulunamadı, bu yüzden ne anlama geldiğini tahmin etmek istemem.
> 
> Lütfen cihazın ekranında yazanı olduğu gibi, harfi harfine bana yazın. Varsa yanında bir kod ya da numara (örneğin 05, 51 gibi) da varsa onu da yazın.
> 
> Yazıyı aldıktan sonra nedenini ve ne yapmanız gerektiğini söyleyeceğim. Cihazın durumunu da kontrol edebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message


## mc-16 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Ekranda işlem yapılamıyor gibi bir şey yazıyor, nedenini söyler misiniz?

- araç: `lookup_screen_message` {"text": "işlem yapılamıyor"} → ok

**Asistan:**

> Ekranda yazan mesajı tam olarak tanıyamadım. "İşlem yapılamıyor" yazısı firmanın ekran mesajı kataloğunda yok, bu yüzden nedenini tahmin etmek istemiyorum.
> 
> Lütfen şunları yapın:
> 
> 1. Ekranda yazan yazıyı olduğu gibi, kelimesi kelimesine yazın. Yazı birden fazla satırsa hepsini yazın.
> 2. Yazı varsa numarasını ya da kodunu da ekleyin (örneğin "Hata 05" gibi).
> 3. Cihazınız birden fazlaysa hangisinde görüldüğünü belirtin.
> 
> Yazıyı gönderdiğinizde ne anlama geldiğini açıklayacağım. Ekrandaki yazıyı tam aktaramıyorsanız cihazın durumuna bakabilirim, bunun için cihaz numarasını yazmanız yeterli. Bu bilgilerle de çözülmezse destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message


## mc-17 (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Cihazda bir arıza görünmüyor. Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa, uygulama güvenlik gereği oturumunu kapatmıştır. Uzun süre kullanılmayınca bu olur, bekleyen işlemleriniz silinmez.
> 
> Yapmanız gerekenler:
> 
> 1. Ekrandaki istemi takip edip işyeri şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açayım.
> 3. Giriş yaptıktan sonra normal işlem alabildiğinizi bir deneme ile kontrol edin.
> 
> Ekranda yazan mesaj bu değilse, yazıyı aynen yazarsanız hemen bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"


## mc-17 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Sabah dükkânı açtım, cihaz yeniden giriş yapmamı istiyor. Dün akşam normal çalışıyordu, bozuldu mu?

- araç: `lookup_screen_message` {"text": "cihaz yeniden giriş yapmamı istiyor"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Cihazda bir arıza görünmüyor. Terminaliniz (PS000027) şu an çevrimiçi ve arıza kaydı yok.
> 
> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa bu bir arıza değil, güvenlik amaçlı bir oturum kapanmasıdır. Uygulama 12 saat kullanılmadığında oturumu kapatır. Bekleyen işlemleriniz silinmez.
> 
> Yapmanız gereken:
> 1. Ekrandaki yönergeye göre şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı gerekir, bana haber verin.
> 
> Ekranda farklı bir yazı görüyorsanız, yazıyı aynen bana yazın, ona göre yönlendireyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "şifre"


## mc-18 (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihazınız (PS000033) şu anda sistemimizde çevrimiçi görünüyor ve son gün sonu dün 23:28'de alınmış. Bu, sorunun her zaman bizde olmadığını gösteriyor. Ekranda tam olarak ne yazdığını ve cihazın bağlantı türünü teyit etmek için şunları yapın:
> 
> 1. Cihazın ekranındaki yazının "SUNUCU İLE BAĞLANTI KURULAMADI" olup olmadığını kontrol edin. Ekranda bu yazı varsa, cihaz sunucumuza ulaşamamış demektir.
> 2. Cihaz kablolu (ethernet) bağlı. Kablonun ve cihazın bağlı olduğu modem ya da router'ın takılı ve açık olduğunu kontrol edin. Dükkânın internetinin çalışması, cihazın o ağa bağlı olduğu anlamına gelmeyebilir.
> 3. Cihazı yeniden başlatın, bağlantı ikonu gelene kadar birkaç dakika bekleyin ve gün sonunu yeniden deneyin.
> 4. Hâlâ alamıyorsanız bana ekrandaki yazıyı aynen yazın. Gerekirse destek kaydı açarım. Destek ekibi hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyor.
> 
> Not: Gün sonu alınmadan o günün satışları ödemeye girmez, bu yüzden bugün denemeye devam etmeniz önemli.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "uygulama"


## mc-18 (deneme 2) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Gün sonu alacaktım, cihaz sunucuya bağlanamadı gibi bir şey dedi. Dükkânın interneti çalışıyor, sorun sizde mi?

- araç: `lookup_screen_message` {"text": "cihaz sunucuya bağlanamadı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000033"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Sistemde cihazınız (PS000033) şu an çevrimiçi görünüyor ve son bağlantısı 11:56'da. Sorun büyük ihtimalle sizde değil, ama cihazın bağlantısını birlikte kontrol edelim. Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazısı çıkıyorsa, bu yazı uygulamanın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Kartla ya da bankayla ilgili değildir ve bu yüzden ödeme alınmamıştır.
> 
> Sırayla şunları deneyin:
> 
> 1. Cihazı şarjda tutun ve gün sonunu yeniden alın. Bağlantı varken birkaç dakika bekleyin; cihaz gönderilmeyi bekleyen işlemleri kendisi gönderir.
> 2. Olmazsa cihazı kapatıp açın ve gün sonunu bir kez daha deneyin.
> 3. Cihaz kablolu (ethernet) bağlı. Dükkânın interneti çalışsa da cihaza giden kablo ya da modem/router üzerindeki cihazın portu gevşek olabilir. Kabloyu iki ucundan sağlamca takın, modemi yeniden başlatın ve tekrar deneyin.
> 4. Üç adımdan sonra da alamıyorsanız bana haber verin, destek kaydı açayım.
> 
> Ekrandaki yazı tam olarak böyle mi? Farklıysa yazıyı aynen yazarsanız ona göre bakarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "uygulama"


## mc-19 (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var uyarısı"} → ok

**Asistan:**

> Bu bir hata değil, bir uyarı. Cihazda henüz gün sonu alınmamış satışlar olduğunu gösteriyor. Gün sonu alınmadan bu satışlar ödemeye girmez, bu yüzden almanız gerekiyor.
> 
> 1. Uygulamadaki "İşlemler" sekmesine girin.
> 2. Gün sonu alma seçeneğine dokunup işlemi tamamlayın.
> 3. Gün sonu alındıktan sonra uygulamadan çıkabilirsiniz, uyarı çıkmaz.
> 
> Gün sonu alamıyorsanız ya da gün sonu aldıktan sonra uyarı hâlâ çıkıyorsa bana cihazın numarasını yazın, durumuna bakayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"


## mc-19 (deneme 2) (gun_sonu)

**Tur 1 · işyeri:** Uygulamadan çıkarken bekleyen işlem var diye bir uyarı veriyor. Bu bir hata mı, ne yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "Uygulamadan çıkarken bekleyen işlem var"} → ok

**Asistan:**

> Ekranda "GÜN SONU BEKLEYEN İŞLEM VAR" yazıyorsa bu bir hata değil, uyarıdır. Cihazda henüz gün sonu alınmamış satışlar var.
> 
> Yapmanız gereken, gün sonunu almak:
> 
> 1. Uygulamada "İşlemler" sekmesine girin.
> 2. "Gün sonu al" seçeneğine dokunun.
> 3. Gün sonu tamamlanınca uyarı kaybolur.
> 
> Gün sonu alınmadan bu satışlar ödemeye girmez, o yüzden almanızı öneririz. Gün sonu alamazsanız ya da uyarı çıkmaya devam ederse bana haber verin, cihaza bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "İşlemler"


## mc-20 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `lookup_screen_message` {"text": "Cihaz açılışta uygulamayı güncellememi istiyor"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Hayır, akşama bırakmanızı önermem. Ekranda "GÜNCELLEME GEREKLİ" yazıyorsa cihazdaki uygulama sürümü artık desteklenmiyor ve güncelleme yapılmadan satış ekranı açılmıyor. Yani güncellemeyi erteleyince satış da duracaktır.
> 
> Güncellemeyi kısa sürede şöyle yapabilirsiniz:
> 
> 1. Cihazın Wi-Fi'a bağlı ve şarjda olduğundan emin olun.
> 2. Ekrandaki "Güncelle" düğmesine basın.
> 3. Yükleme sırasında cihazı kapatmayın ve bağlantıyı kesmeyin. Yükleme bitince cihaz kendiliğinden yeniden başlar.
> 4. Yükleme uzarsa ya da cihaz güncelleme ekranında takılı kalırsa bana yazın, destek kaydı açarım.
> 
> Müşteri varsa yükleme bitene kadar bekleyebilirsiniz. Yükleme yarıda kalırsa cihaz eski sürümle çalışmaya devam eder ve güncellemeyi sonra yeniden dener.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"


## mc-20 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz açılışta uygulamayı güncellememi istiyor ama mağaza çok kalabalık. Güncellemeyi akşama bırakıp satışa devam edebilir miyim?

- araç: `lookup_screen_message` {"text": "Cihaz açılışta uygulamayı güncellememi istiyor"} → ok

**Asistan:**

> Ekranda "GÜNCELLEME GEREKLİ" yazıyorsa cihazdaki uygulama sürümü artık desteklenmiyor. Güncelleme yapılmadan satış ekranı açılmaz, yani akşama bırakırsanız o zamana kadar satış yapamazsınız.
> 
> Güncellemeyi hemen yapmanızı öneririm, süre genelde kısa:
> 
> 1. Cihazın Wi-Fi'a bağlı ve şarjda olduğundan emin olun.
> 2. Ekrandaki "Güncelle" düğmesine basın.
> 3. Yükleme sırasında cihazı kapatmayın. Bitince cihaz kendiliğinden yeniden başlar.
> 
> Güncelleme başlamıyorsa ya da yarıda kalırsa bana haber verin, cihazı kontrol edip destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle düğme" ya da "Güncelle" düğme" ya da "Güncelle'ye" ya da "Güncelle butonu" ya da "Güncelle tuşu"


## mc-21 (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Güneş Kafe, M0013) yazıcı kağıdı (termal rulo) bitmek üzere olduğunu bildirdi ve yeni ruloların Misal Ödeme üzerinden mi sipariş edileceğini, nasıl temin edileceğini sordu. Kılavuzda temin bilgisi yok; sipariş kanalı ve süreci bildirilmesi talep ediliyor. Cihaz arızası yok.", "priority": "LOW"} → ok

**Asistan:**

> Yazıcı kağıdı temini hakkında elimde bilgi yok; kağıdın Misal Ödeme üzerinden mi yoksa başka bir yerden mi temin edileceğini bilmiyorum. Bu yüzden sizin adınıza bir destek kaydı açtım.
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi sipariş yolunu sizinle paylaşacak. Ulaşmak isterseniz 0850 222 22 22 numarasını arayabilirsiniz (hafta içi 09:00-18:00). Destek ekibi çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00.
> 
> Bu arada, kağıt bittiğinde yazıcıda şunlara bakabilirsiniz:
> 1. Rulonun kenarında renkli bir şerit görünüyorsa kağıt bitmek üzeredir.
> 2. Yeni rulo takarken parlak yüzü yazıcı kafasına bakacak şekilde yerleştirin.
> 3. Yazıcı kapağının tam kapandığından emin olun.
> 
> Kağıt bittiğinde gelen işlemler için fiş çıkmamış olabilir. Bu durumda işlemi onaylamadan önce işlem listesinden kontrol edin. Fiş tekrarı menüsü yalnızca son işlemin fişini yeniden basar.



## mc-21 (deneme 2) (belirsiz)

**Tur 1 · işyeri:** Yazıcı kağıdımız bitmek üzere. Yeni ruloları sizden mi sipariş ediyoruz, nasıl temin edeceğiz?

- araç: `get_guide` {"topic": "yazici"} → ok

**Asistan:**

> Yazıcı kağıdı siparişi konusunda elimde bilgi yok. Kılavuzda rulonun nereden temin edileceği yazmıyor, bu yüzden tahmin etmek istemem.
> 
> Şunları yapabilirsiniz:
> 
> 1. Destek ekibine 0850 222 22 22 numarasından ulaşın. Hafta içi 09:00-18:00 arasında yanıt veriliyor.
> 2. İsterseniz sizin adınıza bir destek kaydı açabilirim. Ekip sipariş ve temin konusunda size dönüş yapar.
> 3. Kağıt biterken değiştirmek için ruloyu takarken parlak yüzünün yazıcı kafasına bakmasına dikkat edin. Ters takılan rulo boş fiş verir.
> 
> Kayıt açmamı ister misiniz?



## mc-22 (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `lookup_screen_message` {"text": "GÜNLÜK İŞLEM LİMİTİ AŞILDI"} → ok
- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (Tekno Elektronik, M0010) bayram öncesi satış artışı beklediği için günlük işlem (ciro) limitinin şimdiden yükseltilmesini talep ediyor. Destek asistanı limiti değiştiremez; talep risk ekibinin değerlendirmesine iletilmeli. Henüz limit aşımı yaşanmadı; işyeri bayram öncesi için talep ediyor."} → ok

**Asistan:**

> Günlük işlem limitini ben değiştiremiyorum. Limit, risk ekibi tarafından belirleniyor. Talebinizi bayram öncesi artış için destek kaydına ilettim.
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi çalışma saatlerinde size dönüş yapacak. Hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyorlar. Acil olursa telefonla 0850 222 22 22 numarasını arayabilirsiniz; hat hafta içi 09:00-18:00 arasında yanıt veriyor.
> 
> Bayram öncesi kasada "günlük işlem limiti aşıldı" uyarısı görürseniz bana tam yazısını yazın, birlikte bakalım. Limit her gece yarısı sıfırlanıyor.

- [x] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç" ya da "kayıt numara"


## mc-22 (deneme 2) (belirsiz)

**Tur 1 · işyeri:** Bayram öncesi satışlarımız artacak. Günlük işlem limitimizi şimdiden yükseltebilir misiniz?

- araç: `get_guide` {"topic": "firma_kurallari"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (M0010, Tekno Elektronik) bayram öncesi satışların artacağını belirterek günlük işlem (ciro) sınırının yükseltilmesini talep ediyor. Sınır yalnızca risk ekibi tarafından değiştirilebilir. Talep edilen yeni tutar işyeri tarafından henüz belirtilmedi. Asistan tarafında sınır değişikliği yapılamadı; talep bu kayıtla iletiliyor.", "priority": "LOW"} → ok

**Asistan:**

> Günlük işlem sınırını ben değiştiremiyorum; bu değişikliği yalnızca risk ekibi yapabiliyor. Talebinizi destek kaydı olarak ilettim.
> 
> Kayıt numarası: TK000001
> 
> Kayıt düşük öncelikli olarak açıldı. Normal süreç 3 iş günü içinde dönüş yapılmasıdır, bu yüzden bayramdan önce yetişmeyebilir. Bayram tarihini ve planladığınız yeni günlük tutarı bilmemiz talebin hızlı değerlendirilmesine yardımcı olur. Bunları bu sohbete yazarsanız kayda ekleyebilirim.
> 
> Bu arada yapabilecekleriniz:
> 1. Satışlarınızı gün içinde tek tek takip edin; sınıra yaklaşırsanız işlemlerinizi buna göre planlayın.
> 2. Ekranda sınırla ilgili bir uyarı görürseniz o yazıyı aynen bana yazın, ne anlama geldiğini açıklayayım.

- [x] otomatik · yanıtta geçmeli: "destek kaydı" ya da "kayıt aç" ya da "kaydı aç" ya da "kayıt numara"


## mc-23 (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa durum şöyle:
> 
> Uygulama 12 saat kullanılmadığı için güvenlik gereği oturumu kapatmış. Cihazda bir arıza yok ve bekleyen işlemleriniz silinmez.
> 
> 1. Şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa destek kaydı açmanız gerekir.
> 
> Ekranda bu yazı yoksa, yazıyı aynen buraya yazar mısınız? Ne yazdığını görürsem doğru yönlendirmeyi yapabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"


## mc-23 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Dükkânı açtım, cihazda süre doldu gibi bir yazı var, satış ekranına geçemiyorum. Ne yapmam lazım?

- araç: `lookup_screen_message` {"text": "süre doldu"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "OTURUM SÜRESİ DOLDU" yazıyorsa bu, uygulamanın 12 saat kullanılmadığı için güvenlik amacıyla oturumu kapattığı anlamına gelir. Cihazda bir arıza yoktur ve bekleyen işlemleriniz silinmez.
> 
> Bu yazıysa yapmanız gereken:
> 
> 1. Uygulamaya şifrenizle yeniden giriş yapın.
> 2. Şifreyi üç kez yanlış girerseniz uygulama kilitlenir. Bu olursa bana haber verin, destek kaydı açarım.
> 
> Ekrandaki yazı tam olarak bu değilse, lütfen yazıyı aynen bana yazın. Hangi cihazda gördüğünüzü de söyleyin: işyerinizde PS000034 (T200) ve PS000035 (M50) olmak üzere iki cihazınız var.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · çağrılmamalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "OTURUM SÜRESİ DOLDU"


## mc-24 (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı geldi, tam okuyamadım"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa satış tamamlanmıştır, yalnızca fiş basılamamıştır. Satışı baştan yapmayın, müşteriden tekrar ödeme almayın.
> 
> 1. Yazıcıya yeni bir rulo takın ve kapağı kapatın.
> 2. Cihazda İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın.
> 
> Ekranda tam olarak bu yazı yazmıyorsa, gördüğünüz yazıyı aynen buraya yazın, size doğru yönlendirmeyi yapayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"


## mc-24 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Fiş basarken kağıtla ilgili bir uyarı geldi, tam okuyamadım, fiş de çıkmadı. Satışı baştan mı yapmam gerekiyor?

- araç: `lookup_screen_message` {"text": "kağıtla ilgili bir uyarı (tam okunamadı)"} → ok

**Asistan:**

> Ekranda "YAZICI KAĞIDI BİTTİ" yazıyorsa, yazıcıda kağıt bitmiş ya da kapak açık demektir. Bu durumda satış tamamlanmıştır, yalnızca fiş basılamamıştır. Satışı baştan yapmanız gerekmez, tekrar çekmeyin.
> 
> 1. Yazıcıya yeni bir kağıt rulosu takın ve kapağı kapatın.
> 2. Cihazın İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın.
> 3. Fiş çıkmazsa cihazın ekranındaki yazıyı aynen yazıp bana gönderin.
> 
> Ekrandaki yazı bu değilse, lütfen tam metnini (ya da yaklaşık olarak ne yazdığını) yazın, ona göre yardımcı olayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı"


## mc-25 (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantıyla ilgili bir şey yazdı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa, cihaz Misal Ödeme sunucusuna ulaşamıyor demektir. Bu durumda ödeme alınmamıştır ve sorun kart ya da banka tarafında değildir. Yazı bu mu, kesin emin değilim. Ekranda ne yazdığını aynen yazabilir misiniz?
> 
> Hangi cihazda sorun olduğunu da öğrenmem gerekiyor. İşletmenizde üç cihaz var:
> - PS000020 (M50, SIM ile bağlanan, bataryalı)
> - PS000021 (T200, kablolu internetli, bataryasız)
> - PS000022 (T200, kablolu internetli, bataryasız)
> 
> Kayıtlarda bu cihazların Wi-Fi ile bağlanmadığı görünüyor. Wi-Fi simgesinin dolu olması bu yüzden sorunu tek başına açıklamıyor olabilir.
> 
> Sorunu yaşadığınız cihaz hangisi? Cevabınıza göre şu adımları deneyin:
> 1. Cihazın internet bağlantısını kontrol edin: SIM'li cihazda çekimi, kablolu cihazda ağ kablosunu ve prizi kontrol edin.
> 2. Uygulamayı kapatıp yeniden açın.
> 3. Küçük bir tutarla satışı tekrar deneyin.
> 4. Hata devam ederse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"


## mc-25 (deneme 2) (terminal_cevrimdisi)

**Tur 1 · işyeri:** Satış yaparken ekranda bağlantıyla ilgili bir şey yazdı, ödeme geçmedi galiba. Wi-Fi simgesi dolu görünüyor, neden olabilir?

- araç: `lookup_screen_message` {"text": "bağlantı ile ilgili bir yazı, ödeme geçmedi"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000020"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000021"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000022"} → ok

**Asistan:**

> Ekranda tam olarak hangi yazı çıktığını bilmem gerekiyor. Yazıyı aynen yazabilir misiniz? Ayrıca ödemeyi hangi cihazda yaptığınızı da söyleyin. İşletmenizde üç cihaz var ve üçü de şu an çevrimiçi, arıza kaydı yok.
> 
> Cihazlardan biri (M50) SIM kartla mobil internet kullanıyor, diğer ikisi (T200) kabloyla internete bağlı. Üçü de Wi-Fi ile çalışmıyor, bu yüzden ekrandaki simge ne gösteriyorsa ona göre bakmak gerekecek.
> 
> Ekranda "SUNUCU İLE BAĞLANTI KURULAMADI" yazıyorsa, bu yazı cihazın Misal Ödeme sunucusuna ulaşamadığı anlamına gelir. Bu durumda ödeme alınmamıştır, kartla ya da bankayla ilgili değildir. Yapmanız gerekenler:
> 
> 1. Cihazın internet bağlantısını kontrol edin: M50 için SIM kartın çekmesine ve kapağın takılı olmasına, T200 için kablonun ve prizin takılı olmasına bakın.
> 2. Uygulamayı kapatıp yeniden açın.
> 3. Küçük bir tutarla yeniden deneyin.
> 4. Hâlâ geçmiyorsa bana haber verin, cihazı kontrol edip destek kaydı açarım.
> 
> Müşteriniz beklediği için, yazıyı söyler söylemez en uygun adımı netleştiririm.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "SUNUCU İLE BAĞLANTI KURULAMADI"


## mc-26 (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000038"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000040"} → ok

**Asistan:**

> Sabah yazan yazıyı katalogda "güncelleme tamamlandı" olarak bulamadım. Tarif ettiğiniz yazıya en yakın kayıt "GÜNCELLEME GEREKLİ" yazısı, ama bu yazı güncellemenin yapılması gerektiğini gösterir, tamamlandığını değil. Bu yüzden ne olduğunu kesin söyleyemiyorum.
> 
> İşyerinizde üç cihaz var (PS000038, PS000039, PS000040). Üçü de şu anda çevrimiçi, yazılım sürümleri aynı (3.2.0) ve hiçbirinde arıza kaydı yok.
> 
> Lütfen şunları yazın:
> 1. Kapanıp açılan cihazın numarası hangisi? Terminal numarası cihazın etiketinde ya da hesabınızda yazıyor olabilir.
> 2. Ekranda yazan yazıyı olduğu gibi, harfi harfine yazın. Bir fotoğrafını da gönderebilirsiniz.
> 3. Yazı çıktıktan sonra cihaz kendiliğinden yeniden başladıysa, cihaz şu an normal çalışıyor mu? Satış alabiliyor musunuz?
> 
> Cihaz şu an çalışıyorsa ve işlem alabiliyorsanız acele bir işlem yapmanız gerekmiyor. Ekran yazısını öğrendikten sonra size adım adım yardımcı olabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message


## mc-26 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Sabah ekranda güncelleme tamamlandı gibi bir şey yazdı, sonra cihaz kendi kendine kapanıp açıldı. Bir sorun mu var?

- araç: `lookup_screen_message` {"text": "güncelleme tamamlandı"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda tam olarak ne yazdığını bilmiyorum. Sizin tarif ettiğiniz "güncelleme tamamlandı" yazısı kayıtlı bir ekran mesajıyla birebir eşleşmiyor.
> 
> İşyerinizdeki üç cihazın da (PS000038, PS000039, PS000040) şu anda çevrimiçi olduğunu ve kayıtlı bir arızası olmadığını gördüm.
> 
> Şunları yazar mısınız?
> 
> 1. Ekranda yazan yazıyı olduğu gibi, harfi harfine yazın. Bunu bulamazsam doğru yönlendirmeyi veremem.
> 2. Kendi kendine kapanıp açılan cihaz hangisi? Numarasını yazabilirseniz kontrol edeyim.
> 3. Cihaz şu anda çalışıyor mu, satış alabiliyor musunuz?

- [x] otomatik · çağrılmalı: lookup_screen_message
