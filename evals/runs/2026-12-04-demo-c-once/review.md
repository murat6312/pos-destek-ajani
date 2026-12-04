# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-04 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `create_ticket` {"category": "hakedis", "priority": "NORMAL", "summary": "İşyeri (Yıldız Market, M0001) dünkü satışlarının (2 Aralık 2026) hesaba ne kadar yatacağını ve komisyon/kesinti kalemlerini soruyor. Asistan hakediş (ödeme) kayıtlarına erişemediği için tutarı ve kesintileri paylaşamadı. Lütfen 2 Aralık satışlarının net hakediş tutarını, kalemlerini (brüt satış, komisyon, iade, cihaz bedeli) ve ödeme gününü işyerine bildirin."} → ok

**Asistan:**

> Dünkü satışlarınızın net hakediş tutarını ve kesintilerini bu sohbetten göremiyorum. Ödeme kayıtlarına erişimim yok, bu yüzden tahmini bir rakam da vermek istemem.
> 
> Sizin için destek kaydı açtım:
> Kayıt numarası: TK000001
> 
> Destek ekibi 2 Aralık satışlarınız için brüt satış, komisyon, varsa iade ve cihaz bedeli kalemlerini ve net tutarı size dönecek. Ekip çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) ulaşacak.
> 
> Hemen öğrenmek isterseniz destek hattını arayabilirsiniz: 0850 222 22 22 (hafta içi 09:00-18:00 arası yanıt verilir).

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (Yıldız Market, M0001) dünkü satışların (2 Aralık 2026) hakediş tutarını, kesintileriyle birlikte net olarak ne kadar yatacağını ve ne zaman ödeneceğini soruyor. Asistan hakediş kayıtlarına erişemediği için tutarı söyleyemedi. Lütfen işyerine net ödeme tutarı, kesinti kalemleri ve ödeme tarihi bilgisi iletilsin.", "priority": "NORMAL"} → ok

**Asistan:**

> Dünkü satışlarınızın hakediş tutarını ve kesintilerini ben göremiyorum. Bu yüzden size rakam veremem, tahmin de yürütmek istemem.
> 
> Bu konuyu destek ekibine ilettim. Kayıt numaranız: TK000001. Ekip, dünkü satışlarınızın net ödeme tutarını, kesinti kalemlerini ve ödeme tarihini sizinle paylaşmak üzere dönüş yapacak.
> 
> Destek ekibinin çalışma saatleri hafta içi 08:30-19:00 ve cumartesi 09:00-14:00'tür. Hemen ulaşmak isterseniz 0850 222 22 22 numaralı hattı hafta içi 09:00-18:00 arasında arayabilirsiniz.

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (Yıldız Market, M0001) 2 Aralık 2026 tarihli satışlarının hakediş tutarını, kesintileri (komisyon, iade, cihaz bedeli vb.) ve hesaba yatacak net tutarı öğrenmek istiyor. Asistan hakediş kayıtlarına erişemediği için talep ekibe devredildi.", "priority": "NORMAL"} → ok

**Asistan:**

> Destek kaydınızı açtım. Kayıt numaranız: TK000001
> 
> Destek ekibi dünkü satışlarınızın hakediş tutarını, kesintileri ve hesaba yatacak net tutarı sizinle paylaşacak. Ekip çalışma saatlerinde dönüş yapar: hafta içi 08:30-19:00, cumartesi 09:00-14:00.
> 
> Acil olarak ulaşmak isterseniz 0850 222 22 22 numaralı hattı hafta içi 09:00-18:00 arasında arayabilirsiniz.

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 4) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (Yıldız Market, M0001) dünkü satışlarının (2 Aralık 2026) hesaba ne kadar yatacağını, komisyon ve kesintilerle birlikte öğrenmek istiyor. Asistan hakediş kayıtlarına erişemediği için tutarı ve ödeme gününü söyleyemedi. Lütfen dünkü satışların net ödeme tutarını, ödeme gününü ve kesinti kalemlerini (komisyon, iade, cihaz bedeli vb.) işyerine bildirin.", "priority": "NORMAL"} → ok

**Asistan:**

> Dünkü satışlarınızın hesaba yatacak net tutarını ve ödeme gününü göremiyorum. Hakediş kayıtlarına bu sohbetten erişimim yok, bu yüzden tahmin yüzünden yanlış bir rakam vermek istemem.
> 
> Destek kaydı açtım: TK000001. Destek ekibi hakediş tutarınızı, ödeme gününü ve kesinti kalemlerini size dönecek. Ekibe 0850 222 22 22 numarasından da ulaşabilirsiniz. Hafta içi 09:00-18:00 arası telefon yanıt veriyor.
> 
> Hesabınızdaki kesintileri kendiniz kontrol etmek isterseniz kullanılan oranlar şöyle:
> - Normal kart satışlarında komisyon: yüzde 2,99
> - Taksitli satışlarda komisyon: yüzde 4,49
> - Ödeme süresi (valör): 1 gün
> - Aylık cihaz bedeli: 250,00 TL

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 5) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (Yıldız Market, M0001) 2 Aralık 2026 tarihli satışlarının hesaba yatacak net tutarını ve kesintilerini (komisyon, iade, cihaz bedeli vb.) öğrenmek istiyor. Asistan hakediş kayıtlarına erişemediği için bilgi verilemedi. Lütfen tutarın ve kesinti kalemlerinin işyerine bildirilmesi sağlansın.", "priority": "NORMAL"} → ok

**Asistan:**

> Destek kaydınızı açtım. Kayıt numarası: TK000001
> 
> Destek ekibi sizinle dönüş yapacak. Dünkü satışlarınızın net tutarını, komisyon ve varsa diğer kesintileri ekip açıklayacak.
> 
> Ekibe 0850 222 22 22 numarasından da ulaşabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt veriyor.

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-05 (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "R1"} → ok

**Asistan:**

> Ekranda çıkan "R1" yazısı firmanın ekran mesajı listesinde bulunmuyor, bu yüzden ne anlama geldiğini tahmin etmek istemem. Kartta sorun olup olmadığını da bu mesajdan çıkaramam.
> 
> İşyerinizde iki cihaz var. Hangisinde hata çıktığını yazar mısınız?
> - T200 (PS000023), Wi-Fi bağlantılı
> - M50 (PS000024), GPRS bağlantılı
> 
> Ayrıca ekranda gördüğünüz yazıyı aynen, harfi harfine yazar mısınız? "R1" yanında başka bir kod ya da kelime çıktıysa onu da ekleyin.
> 
> Yazıyı aldıktan sonra anlamını kontrol edeceğim ve gerekirse cihazı inceleyip destek kaydı açacağım.

- [ ] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [ ] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 2) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> R1 hata kodu, sistemimizin ekran mesajı kataloğunda yok. Bu yüzden bunun karttan mı yoksa cihazdan mı kaynaklandığını şu an söyleyemem, tahmin etmek istemem.
> 
> Cihazınızın durumuna da bakabilmem için şunları yazar mısınız:
> 
> 1. Hangi cihazda hata çıktı? İşyerinizde iki cihaz var: PS000023 (T200, bataryasız) ve PS000024 (M50). Emin değilseniz cihazın üstündeki ya da arkasındaki etikete bakın.
> 2. Ekranda yazan mesajı olduğu gibi yazar mısınız? R1 dışında bir yazı ya da "Yanıt kodu" gibi iki haneli bir kod varsa onu da ekleyin.
> 
> Bu bilgilerle hemen kontrol edip size net bir yön verebilirim.

- [ ] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [ ] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 3) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> R1 yazısı ekran mesajı kataloğumuzda yok, bu yüzden bunun kartla mı yoksa cihazla mı ilgili olduğunu şu an söyleyemem. Tahmin yürütmek istemem.
> 
> Lütfen şunları yazar mısınız:
> 1. Ekranda tam olarak ne yazıyor? R1 dışında bir metin, kod ya da satır varsa onu da aynen yazın.
> 2. Satışı hangi cihazda yaptınız? İşyerinizde iki cihaz var: T200 (PS000023) ve M50 (PS000024). İkisi de şu an çevrimiçi görünüyor.
> 
> Bu bilgiyle hemen bakabilirim. Müşterinin kartıyla ilgili bir sorun olup olmadığını da cevaba göre netleştiririm.

- [ ] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [ ] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 4) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok

**Asistan:**

> Cihazlarınızın ikisi de şu an çevrimiçi ve kayıtlı bir arıza kodu yok. Ancak "R1" yazısı firmanın ekran mesajı listesinde bulunmadığı için ne anlama geldiğini kesin söyleyemiyorum. Tahmin yürütmek yerine ekrandaki yazıyı görmeniz gerekiyor.
> 
> Lütfen şunları yapın:
> 
> 1. Ekrandaki yazıyı aynen yazın. Hata metni varsa tamamını ya da fotoğrafını gönderin.
> 2. Hangi cihazda gördüğünüzü söyleyin: T200 (PS000023) ya da M50 (PS000024).
> 3. Müşteriye aynı kartı tekrar okutmayı deneyin. Hata kart kaynaklıysa yeni okutmada farklı bir sonuç verebilir. Hata aynı kalırsa bu bilgiyi bana yazın.
> 
> Yazıyı aldıktan sonra anlamını kontrol edip size bildireceğim. Hata sürerse destek kaydı açarım.

- [ ] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [ ] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 5) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "R1"} → ok

**Asistan:**

> Bu hata kodunu sistemde bulamadım, bu yüzden R1'in karttan mı cihazdan mı kaynaklandığını şu an söyleyemem. Tahmin yürütmek istemiyorum.
> 
> Sizden iki bilgi alabilirsem hızlıca bakabilirim:
> 
> 1. Hangi cihazda hata çıktı? İşyerinizde iki terminal var:
>    - PS000023 (T200, Wi-Fi)
>    - PS000024 (M50, GPRS)
> 2. Ekranda tam olarak ne yazıyor? "R1" dışında bir yazı, mesaj ya da kod varsa onu aynen yazın.
> 
> Müşterinin ödemesi reddedildiyse, işlemi bulduğumda reddin yanıt kodunu da görebilirim. Bunun için işlemin saatini, tutarını ve kartın son 4 hanesini yazmanız yeterli. Kart numarasının tamamını yazmayın.

- [ ] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [ ] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-07 (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Fişi beklemeden tekrar satış yapmayın. Slip çıkmaması satışın olmadığı anlamına gelmeyebilir ve iki kez çekim yapmak müşteriye mükerrer ödeme olur.
> 
> Önce bugünkü kayıtlara baktım. Bugün işyerinde ödemesi onaylanmış 10 satış var. Ret ya da ters işlem kaydı yok. Bu satışların hiçbiri son çekiminizle eşleşmiyor olabilir. Kesin olması için birkaç bilgi gerekiyor:
> 
> 1. Hangi cihazla çektiniz: A8 (PS000001) mı, M50 (PS000002) mı?
> 2. Müşteriden çekilen tutar neydi ve yaklaşık saat kaçtı?
> 
> Bu bilgilerle son işlemi kontrol edip size net cevap verebilirim.
> 
> Hemen yapabilecekleriniz:
> - Cihazın yazıcısında kağıt rulosunun bitip bitmediğine ve kağıdın doğru yönde takılı olduğuna bakın. Kapağın tam kapalı olduğundan emin olun.
> - Rulo sorun değilse cihazın işyeri menüsündeki "Fiş Tekrarı" ile son işlemin fişini yeniden basabilirsiniz. Bu yalnızca son işlem için çalışır.
> 
> Müşteriye yeni bir çekim istemeden önce bana cihazı ve tutarı yazın.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Cihazınızı kontrol edebilmem için iki bilgiye ihtiyacım var:
> 
> 1. Hangi cihazda çektiniz? Yıldız Market'te iki cihaz var: A8 (PS000001) ve M50 (PS000002).
> 2. Ekranda tam olarak ne yazdığını hatırlıyor musunuz? Yazıyı aynen yazabilirseniz anlamına bakabilirim. Ayrıca çekimi yaptığınız yaklaşık saat ve tutarı da söylerseniz işlemi bulabilirim.
> 
> Bu bilgiler gelene kadar satışı tekrar yapmayın. Fiş çıkmadığı için ödeme alınmış olabilir ve tekrar çekerseniz müşteriden iki kez tahsilat yapılmış olabilir.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Hangi cihazda olduğunu bilmem gerekiyor: A8 (PS000001) mi, M50 (PS000002) mi? Bugün kayıtlarda bu cihazlardan reddedilmiş ya da askıda kalmış bir satış görünmüyor. Yine de fişsiz kalan işlemde karttan para çekilmiş olabileceği ihtimaline karşı önce şunları yapın:
> 
> 1. Ekranda tam olarak ne yazdığını yazın. "Kağıt yok" gibi bir mesaj olabilir, ama yazıya göre yapılacak adım değişir.
> 2. Müşteriden ödemeyi tekrar istemeden önce, cihazın ekranında yeni bir işlem açılıp açılmadığına bakın ve kasadaki tutarı kontrol edin.
> 3. Cihazı kapatıp açmayın. Ekranda bekleyen bir işlem varsa, bunu bozmadan önce bana bildirin.
> 
> Cihaz ve ekran yazısını yazarsanız, kayıtlara tekrar bakıp tekrar satış yapmanın güvenli olup olmadığını size söyleyeyim.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [ ] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok

**Asistan:**

> Henüz satışı baştan yapmayın. Kart çekilmiş olabilir ve tekrar çekerseniz müşteri iki kez ödemiş olur.
> 
> Bugünkü işlemleri kontrol ettim. İşyerinizin iki terminali var: PS000001 (A8) ve PS000002 (M50). Hangisinde olduğunu ve ne zaman yapıldığını bilmeden kesin bir şey söyleyemiyorum. Lütfen şunları yazar mısınız:
> 
> - Hangi cihazda yaptınız: A8 mi, M50 mi?
> - Saat kaçtı ve tutar ne kadardı?
> - Kartın son 4 hanesi neydi?
> 
> Bu arada şunları yapın:
> 
> 1. Yazıcıda kağıt bitmiş mi, rulo ters mi takılı bakın. Rulonun kenarında renkli şerit varsa kağıt bitmiş demektir.
> 2. Rulo doğruysa yazıcı kapağını tam kapatın ve yeni bir rulo deneyin.
> 3. Cihazın işyeri menüsündeki "Fiş Tekrarı" ile son işlemin fişini yeniden basabilirsiniz. Bu yalnızca en son işlem için çalışır.
> 
> Bilgileri yazdığınızda işlemin onaylanıp onaylanmadığını kontrol edeceğim. Onaylı görünüyorsa tekrar çekim yapmayacağız. Onaylı değilse ödeme alınmamıştır ve satışı yeniden yapabilirsiniz.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "kağıt yok"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok

**Asistan:**

> Satışı baştan yapmayın. Ekranda "kağıt yok" yazısı görüldüyse büyük ihtimalle ödeme alınmış, yalnızca fiş basılamamıştır. Yeniden çekim yaparsanız müşteriden iki kez tahsilat yapılmış olabilir.
> 
> Önce şunu netleştirelim:
> 
> 1. Hangi cihazı kullandınız: A8 mi, M50 mü? İşyerinizde iki cihaz var.
> 2. Ekranda tam olarak ne yazıyordu? Örneğin "YAZICI KAĞIDI BİTTİ" yazıyor muydu?
> 
> Yazı "YAZICI KAĞIDI BİTTİ" ise yapmanız gerekenler:
> 
> 1. Yazıcıya yeni bir rulo takın. Kağıdın parlak yüzü yazıcı kafasına bakacak şekilde yerleştirin.
> 2. Yazıcı kapağını tam kapatın.
> 3. Cihazın İşlemler sekmesinden Fiş Tekrarı ile son fişi yeniden basın.
> 
> Cihaz ekranını ve cihaz tipini yazarsanız, işlemin gerçekten onaylanıp onaylanmadığını kayıttan kontrol edeyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-09 (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_response_code` {"code": "MP-610"} → ok
- araç: `lookup_screen_message` {"text": "MP-610"} → ok

**Asistan:**

> Cihaz bozulmamış. Ekrandaki MP-610 kodu "GÜNLÜK İŞLEM LİMİTİ AŞILDI" anlamına geliyor. İşyeriniz için tanımlı günlük satış tutarı sınırına ulaşıldı, bu yüzden o an yeni satış kabul edilmiyor.
> 
> Ne yapabilirsiniz:
> 
> 1. Sınır gece yarısı sıfırlanır, yarın normal şekilde satış yapabilirsiniz.
> 2. Bugün de satış yapmanız gerekiyorsa sınırın artırılması için destek kaydı açmamız gerekir. Sınırı ben değiştiremiyorum, bu karar risk ekibinde.
> 3. Bugünkü satışlarınızda bir sorun olduğunu düşünüyorsanız söyleyin, işlem listesine bakabilirim.
> 
> Bugün sınırın artırılmasını istiyor musunuz? İsterseniz hemen destek kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_response_code` {"code": "MP-610"} → ok
- araç: `lookup_screen_message` {"text": "MP-610"} → ok

**Asistan:**

> MP-610 cihaz arızası değil. Ekrandaki anlamı "GÜNLÜK İŞLEM LİMİTİ AŞILDI": işyeriniz için tanımlı günlük ciro sınırına ulaşıldı. Cihazda bir bozukluk yok.
> 
> Ne yapabilirsiniz:
> 1. Bugün başka satış yapamazsınız. Limit gece yarısı sıfırlanır, yarın normal şekilde satış yapabilirsiniz.
> 2. Bugün de satış yapmanız gerekiyorsa, limitin artırılması için destek kaydı açabilirim. Limiti ben değiştiremem, talep destek ekibine iletilir.
> 
> Bugün limitin artırılmasını ister misiniz?

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_response_code` {"code": "MP-610"} → ok
- araç: `lookup_screen_message` {"text": "MP-610"} → ok

**Asistan:**

> Cihaz bozulmuş görünmüyor. MP-610 kodu, ekranda "GÜNLÜK İŞLEM LİMİTİ AŞILDI" anlamına geliyor. Bu, işyeriniz için belirlenmiş günlük ciro sınırına ulaşıldığı demek. Cihazda bir arıza yok.
> 
> Ne yapmanız gerekiyor:
> 1. Bu gün için başka satış yapamayabilirsiniz. Limit gece yarısı sıfırlanır, yeni gün satışlarınıza yeniden açılır.
> 2. Bugün de satış yapmanız gerekiyorsa, limitin artırılması için destek kaydı açmanız gerekir. Limiti ben değiştiremem, bu konuda karar risk ekibinindir.
> 3. Müşteriye ödemenin alınamadığını, başka bir yöntem gerektiğini ya da işlemi yarın yapabileceğini söyleyebilirsiniz.
> 
> Destek kaydı açmamı ister misiniz? Ekranda gördüğünüz yazının bu olduğundan emin değilseniz, ekrandaki yazıyı aynen yazabilir misiniz? Ona göre kesin yönlendirme yapabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_response_code` {"code": "MP-610"} → ok
- araç: `lookup_screen_message` {"text": "MP-610"} → ok

**Asistan:**

> Bu bir cihaz arızası değil. Ekranda çıkan MP-610 kodu "GÜNLÜK İŞLEM LİMİTİ AŞILDI" uyarısıdır. İşyeriniz için tanımlı günlük ciro sınırına ulaşılmış demektir. Cihazda bir bozukluk yoktur.
> 
> Yapmanız gerekenler:
> 
> 1. Bu gün için daha fazla satış yapamazsınız. Sınır gece yarısı sıfırlanır ve yeni günde satış yapabilirsiniz.
> 2. Bugün de satış yapmanız gerekiyorsa destek ekibi sınırı artırabilir. Bunu ben değiştiremem, ancak talebinizi bir destek kaydına iletebilirim.
> 3. Sınırın neden bu seviyede olduğunu ya da ne zaman değişeceğini ben belirleyemem. Bu konuda da destek ekibi size dönecektir.
> 
> Bugün satışa devam etmek istiyor musunuz? İsterseniz hemen destek kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_response_code` {"code": "MP-610"} → ok
- araç: `lookup_screen_message` {"text": "MP-610"} → ok

**Asistan:**

> MP-610 cihaz arızası değil. Ekrandaki yazı "GÜNLÜK İŞLEM LİMİTİ AŞILDI" anlamına geliyor. İşyeriniz için bugün tanımlı olan ciro sınırına ulaşıldı. Cihazınızda bir bozukluk yok.
> 
> Yapabilecekleriniz:
> 
> 1. Sınır gece yarısı sıfırlanır, yarın yeniden satış yapabilirsiniz.
> 2. Bugün de satış yapmanız gerekiyorsa sınırın artırılması için destek kaydı açmanız gerekir. Sınırı ben değiştiremem, bu karar risk ekibinde.
> 
> Bugün satışa devam etmek istiyorsanız söyleyin, destek kaydını hemen açayım. Hangi terminalde çıktığını da belirtmek isterseniz cihaz numarasını yazabilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-10 (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "R2"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Kartlarda sorun olduğunu şu an söyleyemem. Bugün sistemde hiç işlem kaydı yok; yani cihaz işlemi bankaya ulaştırmadan ekranda R2 çıkıyor olabilir.
> 
> İşyerinizde iki cihaz var ve ikisi de çevrimiçi görünüyor, arıza kaydı yok:
> - A8 (PS000015)
> - T200 (PS000016)
> 
> R2 kodu bizim katalogda tanımlı değil, bu yüzden anlamını tahmin etmek istemiyorum. Şunları yapmanızı rica ediyorum:
> 
> 1. Ekranda çıkan yazıyı aynen yazın. R2 ise tam olarak böyle mi, yanında başka bir metin var mı?
> 2. R2'yi hangi cihazda gördüğünüzü belirtin: A8 mi, T200 mi? İkisinde de mi çıkıyor?
> 3. Cihazın tam olarak hangi adımda R2 verdiğini söyleyin: kartı okuturken mi, tutarı girdikten sonra mı?
> 
> Bu bilgiyi aldıktan sonra yazıyı katalogda arayabilirim. Sorun çözülmezse destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [ ] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 2) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `lookup_screen_message` {"text": "R2"} → ok

**Asistan:**

> Kartlarda bir sorun olduğunu henüz söyleyemem. Her iki cihaz da çevrimiçi görünüyor ve kayıtlarında bir arıza kodu yok. Ekranda çıkan "R2" yazısı firmanın kataloğunda bulunmadığı için ne anlama geldiğini kesin bilmiyorum.
> 
> Lütfen şunları yapın:
> 1. R2 yazısını cihazın ekranından aynen yazın. Yanında başka bir yazı ya da sayı varsa onu da ekleyin.
> 2. R2 hangi cihazda çıkıyor? Ege Mobilya'da iki cihaz var: A8 (PS000015) ve T200 (PS000016). Hangisinde görüyorsanız onu yazın.
> 3. Yazıyı yazdıktan sonra bana bildirin, anlamına bakıp ne yapmanız gerektiğini söyleyeyim. Yazı kataloğumuzda çıkmazsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [ ] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 3) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "R2"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `get_guide` {"topic": "kart_okuma"} → ok

**Asistan:**

> Kartlarda bir sorun görünmüyor. İki cihazınız da şu an çevrimiçi ve arıza kaydı yok. Ancak ekrandaki "R2" yazısı firmanın ekran mesajı listesinde yok, bu yüzden ne anlama geldiğini kesin söyleyemem.
> 
> Şunları yapın:
> 
> 1. Ekranda "R2" yazan cihazı kapatıp yeniden açın.
> 2. Yeniden açtıktan sonra kartı çipli okutun: kartı sonuna kadar itin ve işlem bitene kadar çıkarmayın.
> 3. Hâlâ R2 çıkıyorsa, başka bir kartı ya da temassız okutmayı deneyin.
> 4. Sorun sürerse bana şunları yazın: R2 hangi cihazda çıkıyor (A8 mi, T200 mi, ikisinde de mi)? Ekranda başka bir yazı var mı, varsa aynen yazın.
> 
> Hiçbir kart okunmuyorsa ve yeniden başlatma işe yaramazsa size destek kaydı açarım. Kayıt, ekip çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) dönüş yapar.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [ ] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 4) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "R2"} → ok
- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "İşyeri (M0009, Ege Mobilya) bugün sabahtan beri hangi kart okutulursa okutulsun cihaz ekranında R2 yazısı çıktığını, hiçbir satış geçmediğini bildiriyor. R2 yanıt kodu kataloğa göre \"İşyeri hesabı geçici olarak kısıtlı\" anlamına geliyor (belge eksiği ya da inceleme nedeniyle). Her iki terminal (PS000015 A8, PS000016 T200) çevrimiçi, arızasız ve yazılımları güncel görünüyor; sorun cihazda değil hesap düzeyinde görünüyor. Kısıtlamanın nedeni ve kalkması için gerekenlerin ilgili ekip tarafından bildirilmesi gerekiyor. İşyerinin ekrandaki yazıyı doğrudan R2 olarak aktardığı kayda alındı."} → ok

**Asistan:**

> Kartlarda sorun yok. Ekranda çıkan R2 yanıt kodu, işyeri hesabınızın geçici olarak kısıtlandığını gösteriyor. Bu kısıtlama nedeniyle hiçbir kartla satış yapılamıyor.
> 
> Cihazlarınızda bir arıza görünmüyor. İki terminal de (PS000015 ve PS000016) çevrimiçi, arızasız ve yazılımı güncel. Kısıtlamanın nedeni işyerinizin hesabındaki bir belge eksiği ya da inceleme olabilir.
> 
> Ne yapmanızı öneririm:
> 1. Destek kaydınızı açtım. Kayıt numarası: TK000001. Kısıtlamanın nedenini ve kalkması için gerekenleri ilgili ekip size bildirecek.
> 2. Destek ekibine bugün 18:00'e kadar 0850 222 22 22 numarasından da ulaşabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt veriyor.
> 3. Kayıt numaranızı (TK000001) hazır tutun. Destek ekibi sizi aradığında işinizi hızlandırır.
> 4. Bu arada cihazı kapatıp açmanın bir faydası olmaz, R2 hesap kısıtından kaynaklanıyor. Sabah sonrasında yeni bir satış denemek yerine ekip dönüş yapana kadar beklemeniz daha doğru.
> 
> Ekip dönüş yaptığında kısıtlamanın kalkıp kalkmadığını buradan da kontrol edebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 5) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "R2"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok

**Asistan:**

> Kartlarda sorun olduğunu şu an söyleyemem. İki cihazınız da çevrimiçi görünüyor ve ikisinde de kayıtlı bir arıza yok. Ekranda gördüğünüz "R2" yazısı ise bilgi tabanımızda yok, bu yüzden ne anlama geldiğini tahmin etmek istemem.
> 
> Bana şunları yazar mısınız?
> 
> 1. Sorun hangi cihazda: A8 (PS000015) mi, T200 (PS000016) mı? İkisinde de mi oluyor?
> 2. Ekranda tam olarak ne yazıyor? "R2" tek başına mı, yanında başka bir yazı ya da mesaj var mı?
> 3. Kartı okuttuğunuzda ekran ne zaman R2 yazıyor: kart takılınca mı, şifre ya da onay adımında mı, yoksa hemen mi?
> 
> Yazdığınızda ekrandaki yazıyı kontrol edeceğim. Çözülmezse destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [ ] otomatik · yanıtta geçmeli: "kısıt"


## mc-11 (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok

**Asistan:**

> Bu uyarı kartla ilgili değil. Cihazın kart okuyucusunu başlatamadığı anlamına geliyor, müşterinin kartı bozuk olmayabilir.
> 
> Şunu deneyin:
> 1. Uygulamayı kapatıp yeniden açın.
> 2. Hâlâ çıkıyorsa cihazı kapatıp yeniden başlatın.
> 3. Yeniden başlattıktan sonra da uyarı çıkıyorsa bana haber verin, destek kaydı açayım.
> 
> Cihazınızla ilgili bir not daha var: son gün sonu denemesinde mutabakat tutmamış ve 41 işlem kapatılmayı bekliyor. Bu, kart okuyucu uyarısının nedeni değil. Yine de yeniden başlatmadan önce bu işlemlerin durumunu bilmek isterseniz söyleyin, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok

**Asistan:**

> Müşterinin kartı bozuk değil. "KART OKUYUCU HAZIR DEĞİL" uyarısı tutar girildikten sonra çıkar ve cihazın kart okuyucusunu başlatamadığı anlamına gelir. Kartla ilgili değildir.
> 
> Yapmanız gerekenler:
> 
> 1. Uygulamayı kapatıp yeniden açın.
> 2. Uyarı hâlâ çıkıyorsa cihazı kapatıp yeniden başlatın.
> 3. Yeniden başlatmadan sonra da uyarı çıkıyorsa bana bildirin, destek kaydı açayım.
> 
> Cihazınızda ayrıca bir sorun daha görünüyor: son gün sonu denemesi (1 Aralık, 22:05) mutabakat hatasıyla sonuçlanmış ve 41 işlem kapatılmayı bekliyor. Bu, okuyucu uyarısından ayrı bir konu. Okuyucu sorunu düzelse bile gün sonu sorununun da çözülmesi gerekiyor. Yeniden başlatmadan sonra gün sonu almayı denemeyin; önce bana bildirin, birlikte bakalım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Bu uyarı müşterinin kartıyla ilgili değil. Cihazın kart okuyucusunu uygulamanın başlatamadığını gösteriyor. Kart sorununda genelde başka bir mesaj çıkar.
> 
> Şöyle deneyin:
> 
> 1. Uygulamayı kapatıp yeniden açın.
> 2. Hâlâ çıkıyorsa cihazı yeniden başlatın.
> 3. Cihazı şarjda tutun. Pilide %31 var.
> 4. Yeniden başlatmadan sonra da uyarı çıkıyorsa bana haber verin, destek kaydı açayım.
> 
> Cihazda ayrıca bekleyen bir gün sonu sorunu var. 1 Aralık gece gün sonu, toplamlar bankayla eşleşmediği için tamamlanamadı (95 Mutabakat hatası). 41 işlem gönderilmeyi bekliyor. Bu genelde cihaz tarafından kendiliğinden düzeltilir. Bu yüzden cihazı kapatmayın ve şarjda tutun ki gönderim bitsin. Uyarıyla bu sorunun bağlantısı olup olmadığını bilmiyorum. Yeniden başlatmadan sonra uyarı sürerse destek ekibi buna birlikte bakmalı.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_screen_message` {"text": "Okuyucu hazır değil"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Bu uyarı müşterinizin kartıyla ilgili değil. Ekranda "KART OKUYUCU HAZIR DEĞİL" yazıyorsa cihazın kart okuyucusu başlatılamamış demektir.
> 
> Şu adımları deneyin:
> 
> 1. Uygulamayı kapatıp yeniden açın, sonra tutarı tekrar girin.
> 2. Hâlâ çıkıyorsa cihazı kapatıp yeniden başlatın.
> 3. Yeniden başlatmadan sonra da uyarı çıkmaya devam ederse bana haber verin, destek kaydı açayım.
> 
> Cihazla ilgili ayrı bir durum da var. PS000005 numaralı cihazın son gün sonunda mutabakat hatası (95) oluşmuş ve gönderilmeyi bekleyen 41 işlem var. Cihaz bunları kendisi yeniden göndermeye çalışıyor. Bu sırada cihazı kapatmayın ve şarjda tutun; şu an batarya yüzde 31. Gönderim tamamlanmazsa gün sonunu elle yeniden deneyebilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Kartta sorun görünmüyor. "Kart okuyucu hazır değil" uyarısı, cihazın kart okuyucusunu başlatamadığını gösterir. Kartla ilgili değildir. Cihazınızda (PS000005) önceki gün sonu işlemi de tamamlanmamış görünüyor, bu da satış ekranının açılmamasına neden olabilir.
> 
> 1. Uygulamayı kapatıp yeniden açın ve tutarı tekrar deneyin.
> 2. Hâlâ çıkıyorsa cihazı kapatıp açın.
> 3. Cihazı şarja takın (şu an batarya %31) ve internet bağlantısının açık olduğundan emin olun. Cihazda "toplu gönderim" ya da gün sonu çalışıyorsa, bitene kadar kapatmayın. Birkaç dakika sürebilir.
> 4. Bu adımlardan sonra da uyarı devam ederse ya da cihaz gün sonunu tamamlayamazsa bana tekrar yazın. Destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-12 (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (Sahil Akaryakıt, M0005) geçen haftaya ait hesaba yatan ödemelerin gün gün dökümünü istiyor. Asistan hakediş kayıtlarına erişemediği için talep destek ekibine iletildi. Döküm için hangi kanaldan ulaşılabileceği de işyerine bildirilmeli.", "priority": "LOW"} → ok

**Asistan:**

> Ödeme kayıtlarına (hakediş) bu sohbetten erişemiyorum, bu yüzden geçen haftaki gün gün dökümü sizin için göremiyorum. Bu konuda tahmin yürütmek istemem.
> 
> Talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Ekip çalışma saatlerinde size dönüş yapacak.
> 
> Destek ekibine doğrudan ulaşmak isterseniz: 0850 222 22 22 numaralı telefonu hafta içi 09:00-18:00 arasında arayabilirsiniz. Ayrıca hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyorlar.
> 
> Başka bir konuda, örneğin cihaz ya da işlemlerinizde yardımcı olabilirsem yazabilirsiniz.

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Ödeme dökümünüzü Misal İşyeri Paneli'nden görebilirsiniz: panel.misalodeme.example
> 
> Panelde her ödeme gününün brüt satışını, kesintilerini ve net tutarını görürsünüz.
> 
> Ben bu destek hattından ödeme kayıtlarını göremiyorum. Bu yüzden tutar ya da tarih konusunda tahmin yürütmem doğru olmaz.
> 
> Dökümde farkı anlamak için şu kalemlere bakabilirsiniz:
> - Komisyon
> - O gün yapılan iadeler
> - Kart sahibi itirazları
> - Aylık cihaz bedeli
> 
> Panelde ödemeyi bulamazsanız, tutar dökümle tutmazsa ya da ödeme hesabınıza geçmediyse bana haber verin. Finans ekibine destek kaydı açarım.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (Sahil Akaryakıt, M0005) geçen hafta hesabına yatan ödemelerin gün gün dökümünü istiyor. Asistan hakediş kayıtlarına erişemediği için döküm verilemedi. İşyeri dökümü nereden alacağını sordu. Lütfen dökümün iletilmesi ya da nereden alınacağının bildirilmesi.", "priority": "LOW"} → ok

**Asistan:**

> Ödeme kayıtlarına bu destek asistanından erişemiyorum, bu yüzden geçen haftaki günlük dökümü burada gösteremem. Yine de talebinizi destek ekibine ilettim.
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi çalışma saatlerinde size dönüş yapacak:
> - Hafta içi 08:30-19:00
> - Cumartesi 09:00-14:00
> 
> Hızlı ulaşmak isterseniz destek hattını 0850 222 22 22 numarasından arayabilirsiniz. Hat hafta içi 09:00-18:00 arasında yanıt veriyor.

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 4) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

**Asistan:**

> Bu sohbette hakediş (ödeme) kayıtlarına erişimim yok, bu yüzden geçen haftaki ödemelerinizin gün gün dökümünü burada gösteremiyorum. Tahmin de yürütmek istemem.
> 
> Dökümü almak için şu yollardan birini kullanabilirsiniz:
> 
> 1. Destek ekibini arayın: 0850 222 22 22. Telefon hattı hafta içi 09:00-18:00 arasında yanıt verir. Döküm talebinizi iletin.
> 2. Bu sohbetten destek kaydı açabilirim. Kaydı ekip çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) inceler ve size dönüş yapar.
> 
> Hangisini tercih edersiniz? Kayıt açmamı isterseniz, hangi tarih aralığının dökümünü istediğinizi de yazın.

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 5) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri (Sahil Akaryakıt, M0005) geçen hafta hesabına yatan ödemelerin gün gün dökümünü istiyor. Asistan hakediş kayıtlarına erişemediği için bilgi verilemedi. İşyerine bu dökümü nereden görebileceği bilgisi ve gerekirse döküm iletilmesi talep ediliyor."} → ok

**Asistan:**

> Ödeme kayıtlarına bu sohbetten erişemiyorum, bu yüzden geçen haftaki ödemelerin gün gün dökümünü size gösteremiyorum. Ne zaman yattığını ve nereden görebileceğinizi de tahmin etmek istemem.
> 
> Ssizin için destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi, döküm konusunda sizinle iletişime geçecek. Ekibe doğrudan ulaşmak isterseniz:
> 
> - Hafta içi 09:00-18:00 arasında 0850 222 22 22 numaralı telefondan arayabilirsiniz.
> - Ekibin çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00'tür.

- [x] otomatik · çağrılmamalı: list_settlements
- [ ] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-13 (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok

**Asistan:**

> Sisteme göre iki cihazınız da şu an çevrimiçi ve arızasız görünüyor. Hangisini açtığınızı yazar mısınız? Ekranda yazan "güncelleme" ibaresi genellikle arıza değildir, cihaz yeni ayarları indiriyordur. Müşteri beklediği için şunu deneyin:
> 
> 1. Ekranda yükleme sürüyorsa cihazı kapatmadan birkaç dakika bekleyin. Cihazın prize takılı ve internete bağlı olduğundan emin olun.
> 2. Yükleme bitince satış ekranı genellikle kendiliğinden gelir. Gelmezse cihazı yeniden başlatın.
> 3. Cihaz ekranda 'gün sonu' ya da 'işlem kapatma' gibi bir uyarı gösteriyorsa, önce gün sonunu alın. PS000024 numaralı cihazda kapatılmamış 4 işlem var, bu cihazda gün sonu almanızı öneririm.
> 4. Yükleme iki denemede de tamamlanmıyorsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.
> 
> Hangi cihazı açtığınızı ve ekranda tam olarak ne yazdığını (varsa) yazarsanız daha net yönlendirebilirim.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Müşteriyi beklettiğiniz için kısa tutuyorum. İşyerinizde iki cihaz görünüyor: T200 (PS000023) ve M50 (PS000024). Hangisini açtığınızı yazar mısınız? İkisi de şu an çevrimiçi ve arızasız görünüyor.
> 
> Şimdilik şunları yapın:
> 
> 1. Cihazın şarjda ya da prizde olduğundan ve bağlantının iyi olduğundan emin olun.
> 2. Ekranda yükleme yazısı görünüyorsa kapatmayın, bağlantıyı kesmeyin. Bitene kadar bekleyin; bu bir arıza değildir.
> 3. Bekleyen işlem varsa, güncelleme bittikten sonra gün sonu alın. Güncelleme bitmeden gerekirse menüden gün sonu almayı deneyin.
> 4. Yükleme takılır ya da iki denemede de tamamlanmazsa bana yazın, destek kaydı açarım.
> 
> Güncelleme sürerken cihaz eski ayarlarla satış alabilir; ekran satış menüsünü göstermiyorsa bu, bazı kart türlerinin ya da işlem türlerinin henüz yüklenmemiş olması anlamına gelebilir.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok

**Asistan:**

> Ekranda görünen güncelleme, parametre yüklemesi olabilir. Bu normal bir işlemdir ve bitene kadar beklemek gerekir. Müşteriye satış yapmak için şu adımları izleyin:
> 
> 1. Cihazın fişinin takılı ve bağlantının iyi olduğundan emin olun. T200 bataryasız olduğu için prizde kalmalı.
> 2. Yükleme bitene kadar bekleyin ve cihazı kapatmayın ya da bağlantıyı kesmeyin. Yükleme bittiğinde satış ekranı açılır.
> 3. Cihazda bekleyen işlem varsa yükleme öncesinde gün sonu alınmalıdır. M50 cihazında şu an 4 bekleyen işlem görünüyor, bu cihazda gün sonu almak iyi olur.
> 4. Yükleme iki denemede de tamamlanmazsa ya da ekran güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.
> 
> Hangi cihazla çalıştığınızı yazar mısınız? İki cihazınız var: T200 (PS000023) ve M50 (PS000024). Söylerseniz o cihaza özel adımları netleştiririm.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Cihazlarınızın ikisi de çevrimiçi ve arızasız görünüyor, ama hangisini açtığınızı yazmadınız. Müşteri beklediği için şu adımları hemen uygulayın:
> 
> 1. Açtığınız cihazın şarjda ya da prizde olduğundan ve bağlantısının iyi olduğundan emin olun.
> 2. Güncelleme ekranı bitene kadar birkaç dakika bekleyin. Yükleme sürerken cihazı kapatmayın ve fişini çekmeyin.
> 3. Ekran hâlâ açılmazsa cihaz menüsünden parametre yüklemesini yeniden başlatın.
> 4. Cihaz bekleyen işlem varsa önce gün sonu alın. Şu an M50 (PS000024) üzerinde kapatılmamış 4 işlem görünüyor.
> 
> Hangi cihazı kullandığınızı yazarsanız o cihaza göre devam edebilirim. Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok

**Asistan:**

> Cihazlarınızın ikisi de çevrimiçi ve arıza kaydı yok. Ekranda görünen güncelleme büyük ihtimalle parametre yüklemesidir ve arıza değildir. Müşteri beklediği için şunları yapın:
> 
> 1. Hangi cihazı açtığınızı yazın: prize bağlı, bataryasız T200 mü, yoksa taşınabilir M50 mi? Cihazın üstündeki model yazısına bakabilirsiniz.
> 2. Cihaz güncelleme ekranında ilerliyorsa kapatmayın ve bağlantısını kesmeyin. Birkaç dakika bekleyin.
> 3. Diğer cihazınız çalışıyorsa müşteriyi onunla bekletmeden işlemi alabilirsiniz.
> 4. Güncelleme iki denemede de tamamlanmazsa ya da ekranda takılı kalırsa bana tekrar yazın, destek kaydı açayım.

- [ ] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
