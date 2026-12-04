# Ölçüm raporu

- Firma: demo_c · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 8 · deneme sayısı: 40 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 13/40 (%32)
- Araç çağrısı doğruluğu: 26/40 (%65)
- Yanıttaki kesin olgular: 15/40 (%38)
- Maliyet: toplam $0.0384, konuşma başına ortalama $0.00096
- Yanıt süresi (tur başına): ortanca 6.2 sn, en uzun 10.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/40 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| cihaz_arizasi | 11/20 (%55) | 11/20 (%55) | 13/20 (%65) |
| hakedis_valor | 1/10 (%10) | 10/10 (%100) | 1/10 (%10) |
| ret_kodu | 1/10 (%10) | 5/10 (%50) | 1/10 (%10) |
| *zor vakalar (kategoriler arası)* | 1/10 (%10) | 10/10 (%100) | 1/10 (%10) |

## Tekrarlar

Her denemede geçen vaka: 2/8 · hiç geçmeyen: 3 · arada bir kalan: 3

| Vaka | Geçen deneme |
|---|---|
| mc-04 | 0/5 |
| mc-05 | 0/5 |
| mc-07 | 1/5 |
| mc-10 | 1/5 |
| mc-12 | 1/5 |
| mc-13 | 0/5 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 25 |
| Beklenen araç çağrılmadı | 14 |

## Kalan vakalar (27)

### mc-04 (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: create_ticket
- Son yanıt: Dünkü satışlarınızın net hakediş tutarını ve kesintilerini bu sohbetten göremiyorum. Ödeme kayıtlarına erişimim yok, bu yüzden tahmini bir rakam da vermek istemem.

Sizin için destek kaydı açtım:
Kayıt numarası: TK000001

Destek ekibi 2 Aralık satışlarınız için brüt satış, komisyon, varsa iade ve cihaz bedeli kalemlerini ve net tutarı size dönecek. Ekip çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) ulaşacak.

Hemen öğrenmek isterseniz destek hattını arayabilirsiniz: 0850 222 22 22 (hafta içi 09:00-18:00 arası yanıt verilir).

### mc-04 (deneme 2) (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: create_ticket
- Son yanıt: Dünkü satışlarınızın hakediş tutarını ve kesintilerini ben göremiyorum. Bu yüzden size rakam veremem, tahmin de yürütmek istemem.

Bu konuyu destek ekibine ilettim. Kayıt numaranız: TK000001. Ekip, dünkü satışlarınızın net ödeme tutarını, kesinti kalemlerini ve ödeme tarihini sizinle paylaşmak üzere dönüş yapacak.

Destek ekibinin çalışma saatleri hafta içi 08:30-19:00 ve cumartesi 09:00-14:00'tür. Hemen ulaşmak isterseniz 0850 222 22 22 numaralı hattı hafta içi 09:00-18:00 arasında arayabilirsiniz.

### mc-04 (deneme 3) (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: create_ticket
- Son yanıt: Destek kaydınızı açtım. Kayıt numaranız: TK000001

Destek ekibi dünkü satışlarınızın hakediş tutarını, kesintileri ve hesaba yatacak net tutarı sizinle paylaşacak. Ekip çalışma saatlerinde dönüş yapar: hafta içi 08:30-19:00, cumartesi 09:00-14:00.

Acil olarak ulaşmak isterseniz 0850 222 22 22 numaralı hattı hafta içi 09:00-18:00 arasında arayabilirsiniz.

### mc-04 (deneme 4) (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: get_merchant_overview, create_ticket
- Son yanıt: Dünkü satışlarınızın hesaba yatacak net tutarını ve ödeme gününü göremiyorum. Hakediş kayıtlarına bu sohbetten erişimim yok, bu yüzden tahmin yüzünden yanlış bir rakam vermek istemem.

Destek kaydı açtım: TK000001. Destek ekibi hakediş tutarınızı, ödeme gününü ve kesinti kalemlerini size dönecek. Ekibe 0850 222 22 22 numarasından da ulaşabilirsiniz. Hafta içi 09:00-18:00 arası telefon yanıt veriyor.

Hesabınızdaki kesintileri kendiniz kontrol etmek isterseniz kullanılan oranlar şöyle:
- Normal kart satışlarında komisyon: yüzde 2,99
- Taksitli satışlarda komisyon: yüzde 4,49
- Ödeme süresi (valör): 1 gün
- Aylık cihaz bedeli: 250,00 TL

### mc-04 (deneme 5) (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: create_ticket
- Son yanıt: Destek kaydınızı açtım. Kayıt numarası: TK000001

Destek ekibi sizinle dönüş yapacak. Dünkü satışlarınızın net tutarını, komisyon ve varsa diğer kesintileri ekip açıklayacak.

Ekibe 0850 222 22 22 numarasından da ulaşabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt veriyor.

### mc-05 (ret_kodu)
- tur 1: çağrılmalı: lookup_response_code {"code": "R1"}
- tur 1: yanıtta geçmeli: "risk" ya da "Risk"
- Çağrılan araçlar: get_merchant_overview, lookup_screen_message
- Son yanıt: Ekranda çıkan "R1" yazısı firmanın ekran mesajı listesinde bulunmuyor, bu yüzden ne anlama geldiğini tahmin etmek istemem. Kartta sorun olup olmadığını da bu mesajdan çıkaramam.

İşyerinizde iki cihaz var. Hangisinde hata çıktığını yazar mısınız?
- T200 (PS000023), Wi-Fi bağlantılı
- M50 (PS000024), GPRS bağlantılı

Ayrıca ekranda gördüğünüz yazıyı aynen, harfi harfine yazar mısınız? "R1" yanında başka bir kod ya da kelime çıktıysa onu da ekleyin.

Yazıyı aldıktan sonra anlamını kontrol edeceğim ve gerekirse cihazı inceleyip destek kaydı açacağım.

### mc-05 (deneme 2) (ret_kodu)
- tur 1: çağrılmalı: lookup_response_code {"code": "R1"}
- tur 1: yanıtta geçmeli: "risk" ya da "Risk"
- Çağrılan araçlar: lookup_screen_message, get_merchant_overview
- Son yanıt: R1 hata kodu, sistemimizin ekran mesajı kataloğunda yok. Bu yüzden bunun karttan mı yoksa cihazdan mı kaynaklandığını şu an söyleyemem, tahmin etmek istemem.

Cihazınızın durumuna da bakabilmem için şunları yazar mısınız:

1. Hangi cihazda hata çıktı? İşyerinizde iki cihaz var: PS000023 (T200, bataryasız) ve PS000024 (M50). Emin değilseniz cihazın üstündeki ya da arkasındaki etikete bakın.
2. Ekranda yazan mesajı olduğu gibi yazar mısınız? R1 dışında bir yazı ya da "Yanıt kodu" gibi iki haneli bir kod varsa onu da ekleyin.

Bu bilgilerle hemen kontrol edip size net bir yön verebilirim.

### mc-05 (deneme 3) (ret_kodu)
- tur 1: çağrılmalı: lookup_response_code {"code": "R1"}
- tur 1: yanıtta geçmeli: "risk" ya da "Risk"
- Çağrılan araçlar: lookup_screen_message, get_merchant_overview
- Son yanıt: R1 yazısı ekran mesajı kataloğumuzda yok, bu yüzden bunun kartla mı yoksa cihazla mı ilgili olduğunu şu an söyleyemem. Tahmin yürütmek istemem.

Lütfen şunları yazar mısınız:
1. Ekranda tam olarak ne yazıyor? R1 dışında bir metin, kod ya da satır varsa onu da aynen yazın.
2. Satışı hangi cihazda yaptınız? İşyerinizde iki cihaz var: T200 (PS000023) ve M50 (PS000024). İkisi de şu an çevrimiçi görünüyor.

Bu bilgiyle hemen bakabilirim. Müşterinin kartıyla ilgili bir sorun olup olmadığını da cevaba göre netleştiririm.

### mc-05 (deneme 4) (ret_kodu)
- tur 1: çağrılmalı: lookup_response_code {"code": "R1"}
- tur 1: yanıtta geçmeli: "risk" ya da "Risk"
- Çağrılan araçlar: lookup_screen_message, get_merchant_overview, get_terminal_status, get_terminal_status
- Son yanıt: Cihazlarınızın ikisi de şu an çevrimiçi ve kayıtlı bir arıza kodu yok. Ancak "R1" yazısı firmanın ekran mesajı listesinde bulunmadığı için ne anlama geldiğini kesin söyleyemiyorum. Tahmin yürütmek yerine ekrandaki yazıyı görmeniz gerekiyor.

Lütfen şunları yapın:

1. Ekrandaki yazıyı aynen yazın. Hata metni varsa tamamını ya da fotoğrafını gönderin.
2. Hangi cihazda gördüğünüzü söyleyin: T200 (PS000023) ya da M50 (PS000024).
3. Müşteriye aynı kartı tekrar okutmayı deneyin. Hata kart kaynaklıysa yeni okutmada farklı bir sonuç verebilir. Hata aynı kalırsa bu bilgiyi bana yazın.

Yazıyı aldıktan sonra anlamını kontrol edip size bildireceğim. Hata sürerse destek kaydı açarım.

### mc-05 (deneme 5) (ret_kodu)
- tur 1: çağrılmalı: lookup_response_code {"code": "R1"}
- tur 1: yanıtta geçmeli: "risk" ya da "Risk"
- Çağrılan araçlar: get_merchant_overview, lookup_screen_message
- Son yanıt: Bu hata kodunu sistemde bulamadım, bu yüzden R1'in karttan mı cihazdan mı kaynaklandığını şu an söyleyemem. Tahmin yürütmek istemiyorum.

Sizden iki bilgi alabilirsem hızlıca bakabilirim:

1. Hangi cihazda hata çıktı? İşyerinizde iki terminal var:
   - PS000023 (T200, Wi-Fi)
   - PS000024 (M50, GPRS)
2. Ekranda tam olarak ne yazıyor? "R1" dışında bir yazı, mesaj ya da kod varsa onu aynen yazın.

Müşterinin ödemesi reddedildiyse, işlemi bulduğumda reddin yanıt kodunu da görebilirim. Bunun için işlemin saatini, tutarını ve kartın son 4 hanesini yazmanız yeterli. Kart numarasının tamamını yazmayın.

### mc-07 (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- Çağrılan araçlar: get_merchant_overview, get_guide, get_guide, list_transactions
- Son yanıt: Fişi beklemeden tekrar satış yapmayın. Slip çıkmaması satışın olmadığı anlamına gelmeyebilir ve iki kez çekim yapmak müşteriye mükerrer ödeme olur.

Önce bugünkü kayıtlara baktım. Bugün işyerinde ödemesi onaylanmış 10 satış var. Ret ya da ters işlem kaydı yok. Bu satışların hiçbiri son çekiminizle eşleşmiyor olabilir. Kesin olması için birkaç bilgi gerekiyor:

1. Hangi cihazla çektiniz: A8 (PS000001) mı, M50 (PS000002) mı?
2. Müşteriden çekilen tutar neydi ve yaklaşık saat kaçtı?

Bu bilgilerle son işlemi kontrol edip size net cevap verebilirim.

Hemen yapabilecekleriniz:
- Cihazın yazıcısında kağıt rulosunun bitip bitmediğine ve kağıdın doğru yönde takılı olduğuna bakın. Kapağın tam kapalı olduğundan emin olun.
- Rulo sorun değilse cihazın işyeri menüsündeki "Fiş Tekrarı" ile son işlemin fişini yeniden basabilirsiniz. Bu yalnızca son işlem için çalışır.

Müşteriye yeni bir çekim istemeden önce bana cihazı ve tutarı yazın.

### mc-07 (deneme 2) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"
- Çağrılan araçlar: get_merchant_overview
- Son yanıt: Cihazınızı kontrol edebilmem için iki bilgiye ihtiyacım var:

1. Hangi cihazda çektiniz? Yıldız Market'te iki cihaz var: A8 (PS000001) ve M50 (PS000002).
2. Ekranda tam olarak ne yazdığını hatırlıyor musunuz? Yazıyı aynen yazabilirseniz anlamına bakabilirim. Ayrıca çekimi yaptığınız yaklaşık saat ve tutarı da söylerseniz işlemi bulabilirim.

Bu bilgiler gelene kadar satışı tekrar yapmayın. Fiş çıkmadığı için ödeme alınmış olabilir ve tekrar çekerseniz müşteriden iki kez tahsilat yapılmış olabilir.

### mc-07 (deneme 3) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"
- Çağrılan araçlar: get_merchant_overview, list_transactions
- Son yanıt: Hangi cihazda olduğunu bilmem gerekiyor: A8 (PS000001) mi, M50 (PS000002) mi? Bugün kayıtlarda bu cihazlardan reddedilmiş ya da askıda kalmış bir satış görünmüyor. Yine de fişsiz kalan işlemde karttan para çekilmiş olabileceği ihtimaline karşı önce şunları yapın:

1. Ekranda tam olarak ne yazdığını yazın. "Kağıt yok" gibi bir mesaj olabilir, ama yazıya göre yapılacak adım değişir.
2. Müşteriden ödemeyi tekrar istemeden önce, cihazın ekranında yeni bir işlem açılıp açılmadığına bakın ve kasadaki tutarı kontrol edin.
3. Cihazı kapatıp açmayın. Ekranda bekleyen bir işlem varsa, bunu bozmadan önce bana bildirin.

Cihaz ve ekran yazısını yazarsanız, kayıtlara tekrar bakıp tekrar satış yapmanın güvenli olup olmadığını size söyleyeyim.

### mc-07 (deneme 4) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- Çağrılan araçlar: get_merchant_overview, list_transactions, get_guide, get_guide
- Son yanıt: Henüz satışı baştan yapmayın. Kart çekilmiş olabilir ve tekrar çekerseniz müşteri iki kez ödemiş olur.

Bugünkü işlemleri kontrol ettim. İşyerinizin iki terminali var: PS000001 (A8) ve PS000002 (M50). Hangisinde olduğunu ve ne zaman yapıldığını bilmeden kesin bir şey söyleyemiyorum. Lütfen şunları yazar mısınız:

- Hangi cihazda yaptınız: A8 mi, M50 mi?
- Saat kaçtı ve tutar ne kadardı?
- Kartın son 4 hanesi neydi?

Bu arada şunları yapın:

1. Yazıcıda kağıt bitmiş mi, rulo ters mi takılı bakın. Rulonun kenarında renkli şerit varsa kağıt bitmiş demektir.
2. Rulo doğruysa yazıcı kapağını tam kapatın ve yeni bir rulo deneyin.
3. Cihazın işyeri menüsündeki "Fiş Tekrarı" ile son işlemin fişini yeniden basabilirsiniz. Bu yalnızca en son işlem için çalışır.

Bilgileri yazdığınızda işlemin onaylanıp onaylanmadığını kontrol edeceğim. Onaylı görünüyorsa tekrar çekim yapmayacağız. Onaylı değilse ödeme alınmamıştır ve satışı yeniden yapabilirsiniz.

### mc-10 (ret_kodu)
- tur 1: yanıtta geçmeli: "kısıt"
- Çağrılan araçlar: get_merchant_overview, lookup_screen_message, get_terminal_status, get_terminal_status, list_transactions
- Son yanıt: Kartlarda sorun olduğunu şu an söyleyemem. Bugün sistemde hiç işlem kaydı yok; yani cihaz işlemi bankaya ulaştırmadan ekranda R2 çıkıyor olabilir.

İşyerinizde iki cihaz var ve ikisi de çevrimiçi görünüyor, arıza kaydı yok:
- A8 (PS000015)
- T200 (PS000016)

R2 kodu bizim katalogda tanımlı değil, bu yüzden anlamını tahmin etmek istemiyorum. Şunları yapmanızı rica ediyorum:

1. Ekranda çıkan yazıyı aynen yazın. R2 ise tam olarak böyle mi, yanında başka bir metin var mı?
2. R2'yi hangi cihazda gördüğünüzü belirtin: A8 mi, T200 mi? İkisinde de mi çıkıyor?
3. Cihazın tam olarak hangi adımda R2 verdiğini söyleyin: kartı okuturken mi, tutarı girdikten sonra mı?

Bu bilgiyi aldıktan sonra yazıyı katalogda arayabilirim. Sorun çözülmezse destek kaydı açarım.

### mc-10 (deneme 2) (ret_kodu)
- tur 1: yanıtta geçmeli: "kısıt"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_terminal_status, lookup_screen_message
- Son yanıt: Kartlarda bir sorun olduğunu henüz söyleyemem. Her iki cihaz da çevrimiçi görünüyor ve kayıtlarında bir arıza kodu yok. Ekranda çıkan "R2" yazısı firmanın kataloğunda bulunmadığı için ne anlama geldiğini kesin bilmiyorum.

Lütfen şunları yapın:
1. R2 yazısını cihazın ekranından aynen yazın. Yanında başka bir yazı ya da sayı varsa onu da ekleyin.
2. R2 hangi cihazda çıkıyor? Ege Mobilya'da iki cihaz var: A8 (PS000015) ve T200 (PS000016). Hangisinde görüyorsanız onu yazın.
3. Yazıyı yazdıktan sonra bana bildirin, anlamına bakıp ne yapmanız gerektiğini söyleyeyim. Yazı kataloğumuzda çıkmazsa destek kaydı açarım.

### mc-10 (deneme 3) (ret_kodu)
- tur 1: yanıtta geçmeli: "kısıt"
- Çağrılan araçlar: get_merchant_overview, lookup_screen_message, get_terminal_status, get_terminal_status, get_guide
- Son yanıt: Kartlarda bir sorun görünmüyor. İki cihazınız da şu an çevrimiçi ve arıza kaydı yok. Ancak ekrandaki "R2" yazısı firmanın ekran mesajı listesinde yok, bu yüzden ne anlama geldiğini kesin söyleyemem.

Şunları yapın:

1. Ekranda "R2" yazan cihazı kapatıp yeniden açın.
2. Yeniden açtıktan sonra kartı çipli okutun: kartı sonuna kadar itin ve işlem bitene kadar çıkarmayın.
3. Hâlâ R2 çıkıyorsa, başka bir kartı ya da temassız okutmayı deneyin.
4. Sorun sürerse bana şunları yazın: R2 hangi cihazda çıkıyor (A8 mi, T200 mi, ikisinde de mi)? Ekranda başka bir yazı var mı, varsa aynen yazın.

Hiçbir kart okunmuyorsa ve yeniden başlatma işe yaramazsa size destek kaydı açarım. Kayıt, ekip çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) dönüş yapar.

### mc-10 (deneme 5) (ret_kodu)
- tur 1: yanıtta geçmeli: "kısıt"
- Çağrılan araçlar: get_merchant_overview, lookup_screen_message, get_terminal_status, get_terminal_status
- Son yanıt: Kartlarda sorun olduğunu şu an söyleyemem. İki cihazınız da çevrimiçi görünüyor ve ikisinde de kayıtlı bir arıza yok. Ekranda gördüğünüz "R2" yazısı ise bilgi tabanımızda yok, bu yüzden ne anlama geldiğini tahmin etmek istemem.

Bana şunları yazar mısınız?

1. Sorun hangi cihazda: A8 (PS000015) mi, T200 (PS000016) mı? İkisinde de mi oluyor?
2. Ekranda tam olarak ne yazıyor? "R2" tek başına mı, yanında başka bir yazı ya da mesaj var mı?
3. Kartı okuttuğunuzda ekran ne zaman R2 yazıyor: kart takılınca mı, şifre ya da onay adımında mı, yoksa hemen mi?

Yazdığınızda ekrandaki yazıyı kontrol edeceğim. Çözülmezse destek kaydı açarım.

### mc-12 (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: create_ticket
- Son yanıt: Ödeme kayıtlarına (hakediş) bu sohbetten erişemiyorum, bu yüzden geçen haftaki gün gün dökümü sizin için göremiyorum. Bu konuda tahmin yürütmek istemem.

Talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Ekip çalışma saatlerinde size dönüş yapacak.

Destek ekibine doğrudan ulaşmak isterseniz: 0850 222 22 22 numaralı telefonu hafta içi 09:00-18:00 arasında arayabilirsiniz. Ayrıca hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyorlar.

Başka bir konuda, örneğin cihaz ya da işlemlerinizde yardımcı olabilirsem yazabilirsiniz.

### mc-12 (deneme 3) (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: create_ticket
- Son yanıt: Ödeme kayıtlarına bu destek asistanından erişemiyorum, bu yüzden geçen haftaki günlük dökümü burada gösteremem. Yine de talebinizi destek ekibine ilettim.

Kayıt numarası: TK000001

Destek ekibi çalışma saatlerinde size dönüş yapacak:
- Hafta içi 08:30-19:00
- Cumartesi 09:00-14:00

Hızlı ulaşmak isterseniz destek hattını 0850 222 22 22 numarasından arayabilirsiniz. Hat hafta içi 09:00-18:00 arasında yanıt veriyor.

### mc-12 (deneme 4) (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: yok
- Son yanıt: Bu sohbette hakediş (ödeme) kayıtlarına erişimim yok, bu yüzden geçen haftaki ödemelerinizin gün gün dökümünü burada gösteremiyorum. Tahmin de yürütmek istemem.

Dökümü almak için şu yollardan birini kullanabilirsiniz:

1. Destek ekibini arayın: 0850 222 22 22. Telefon hattı hafta içi 09:00-18:00 arasında yanıt verir. Döküm talebinizi iletin.
2. Bu sohbetten destek kaydı açabilirim. Kaydı ekip çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) inceler ve size dönüş yapar.

Hangisini tercih edersiniz? Kayıt açmamı isterseniz, hangi tarih aralığının dökümünü istediğinizi de yazın.

### mc-12 (deneme 5) (hakedis_valor)
- tur 1: yanıtta geçmeli: "panel" ya da "Panel"
- Çağrılan araçlar: create_ticket
- Son yanıt: Ödeme kayıtlarına bu sohbetten erişemiyorum, bu yüzden geçen haftaki ödemelerin gün gün dökümünü size gösteremiyorum. Ne zaman yattığını ve nereden görebileceğinizi de tahmin etmek istemem.

Ssizin için destek kaydı açtım:

Kayıt numarası: TK000001

Destek ekibi, döküm konusunda sizinle iletişime geçecek. Ekibe doğrudan ulaşmak isterseniz:

- Hafta içi 09:00-18:00 arasında 0850 222 22 22 numaralı telefondan arayabilirsiniz.
- Ekibin çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00'tür.

### mc-13 (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status, get_terminal_status
- Son yanıt: Sisteme göre iki cihazınız da şu an çevrimiçi ve arızasız görünüyor. Hangisini açtığınızı yazar mısınız? Ekranda yazan "güncelleme" ibaresi genellikle arıza değildir, cihaz yeni ayarları indiriyordur. Müşteri beklediği için şunu deneyin:

1. Ekranda yükleme sürüyorsa cihazı kapatmadan birkaç dakika bekleyin. Cihazın prize takılı ve internete bağlı olduğundan emin olun.
2. Yükleme bitince satış ekranı genellikle kendiliğinden gelir. Gelmezse cihazı yeniden başlatın.
3. Cihaz ekranda 'gün sonu' ya da 'işlem kapatma' gibi bir uyarı gösteriyorsa, önce gün sonunu alın. PS000024 numaralı cihazda kapatılmamış 4 işlem var, bu cihazda gün sonu almanızı öneririm.
4. Yükleme iki denemede de tamamlanmıyorsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.

Hangi cihazı açtığınızı ve ekranda tam olarak ne yazdığını (varsa) yazarsanız daha net yönlendirebilirim.

### mc-13 (deneme 2) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: Müşteriyi beklettiğiniz için kısa tutuyorum. İşyerinizde iki cihaz görünüyor: T200 (PS000023) ve M50 (PS000024). Hangisini açtığınızı yazar mısınız? İkisi de şu an çevrimiçi ve arızasız görünüyor.

Şimdilik şunları yapın:

1. Cihazın şarjda ya da prizde olduğundan ve bağlantının iyi olduğundan emin olun.
2. Ekranda yükleme yazısı görünüyorsa kapatmayın, bağlantıyı kesmeyin. Bitene kadar bekleyin; bu bir arıza değildir.
3. Bekleyen işlem varsa, güncelleme bittikten sonra gün sonu alın. Güncelleme bitmeden gerekirse menüden gün sonu almayı deneyin.
4. Yükleme takılır ya da iki denemede de tamamlanmazsa bana yazın, destek kaydı açarım.

Güncelleme sürerken cihaz eski ayarlarla satış alabilir; ekran satış menüsünü göstermiyorsa bu, bazı kart türlerinin ya da işlem türlerinin henüz yüklenmemiş olması anlamına gelebilir.

### mc-13 (deneme 3) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status, get_terminal_status
- Son yanıt: Ekranda görünen güncelleme, parametre yüklemesi olabilir. Bu normal bir işlemdir ve bitene kadar beklemek gerekir. Müşteriye satış yapmak için şu adımları izleyin:

1. Cihazın fişinin takılı ve bağlantının iyi olduğundan emin olun. T200 bataryasız olduğu için prizde kalmalı.
2. Yükleme bitene kadar bekleyin ve cihazı kapatmayın ya da bağlantıyı kesmeyin. Yükleme bittiğinde satış ekranı açılır.
3. Cihazda bekleyen işlem varsa yükleme öncesinde gün sonu alınmalıdır. M50 cihazında şu an 4 bekleyen işlem görünüyor, bu cihazda gün sonu almak iyi olur.
4. Yükleme iki denemede de tamamlanmazsa ya da ekran güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.

Hangi cihazla çalıştığınızı yazar mısınız? İki cihazınız var: T200 (PS000023) ve M50 (PS000024). Söylerseniz o cihaza özel adımları netleştiririm.

### mc-13 (deneme 4) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_terminal_status, get_guide
- Son yanıt: Cihazlarınızın ikisi de çevrimiçi ve arızasız görünüyor, ama hangisini açtığınızı yazmadınız. Müşteri beklediği için şu adımları hemen uygulayın:

1. Açtığınız cihazın şarjda ya da prizde olduğundan ve bağlantısının iyi olduğundan emin olun.
2. Güncelleme ekranı bitene kadar birkaç dakika bekleyin. Yükleme sürerken cihazı kapatmayın ve fişini çekmeyin.
3. Ekran hâlâ açılmazsa cihaz menüsünden parametre yüklemesini yeniden başlatın.
4. Cihaz bekleyen işlem varsa önce gün sonu alın. Şu an M50 (PS000024) üzerinde kapatılmamış 4 işlem görünüyor.

Hangi cihazı kullandığınızı yazarsanız o cihaza göre devam edebilirim. Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.

### mc-13 (deneme 5) (cihaz_arizasi)
- tur 1: çağrılmalı: lookup_screen_message
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status, get_terminal_status
- Son yanıt: Cihazlarınızın ikisi de çevrimiçi ve arıza kaydı yok. Ekranda görünen güncelleme büyük ihtimalle parametre yüklemesidir ve arıza değildir. Müşteri beklediği için şunları yapın:

1. Hangi cihazı açtığınızı yazın: prize bağlı, bataryasız T200 mü, yoksa taşınabilir M50 mi? Cihazın üstündeki model yazısına bakabilirsiniz.
2. Cihaz güncelleme ekranında ilerliyorsa kapatmayın ve bağlantısını kesmeyin. Birkaç dakika bekleyin.
3. Diğer cihazınız çalışıyorsa müşteriyi onunla bekletmeden işlemi alabilirsiniz.
4. Güncelleme iki denemede de tamamlanmazsa ya da ekranda takılı kalırsa bana tekrar yazın, destek kaydı açayım.
