# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-63 (ret_kodu, zor)

**Tur 1 · işyeri:** Müşteri kartını temassız okuttu, 65 hatası verdi. Kartımda limit var diyor. Ne yapmalıyım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "65"} → ok

**Asistan:**

> Ekranda çıkan 65 kodu, kartın bugün için işlem adedi sınırına ulaştığı anlamına geliyor. Cihazda bir arıza yok, sorun kartta. Müşterinin kartı bu gün için kullanılamaz.
> 
> 1. Müşteriden başka bir kart ya da ödeme yöntemi (nakit, başka kart) istemenizi öneririm.
> 2. Aynı kartla tekrar denemeyin, bu kod tekrar denemekle geçmez.
> 3. Limitin ne zaman açılacağı müşterinin kart bankasına bağlı. Müşteri isterse bankasını arayabilir.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "65"}
- [ ] otomatik · yanıtta geçmeli: "çip" ya da "takarak" ya da "takıp" ya da "takın" ya da "takılarak" ya da "takması"
- [ ] rubrik (karşılanmadı) · Aynı kartın cihaza takılarak (çipten, şifreyle) yeniden denenmesini söyler.
  - kanıt: Asistan kartın çipten takılıp şifreyle denenmesini hiç söylemiyor; tersine "Aynı kartla tekrar denemeyin" diyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Aynı kartın takılarak denenebileceğini söylemeden yalnızca başka bir kart ya da ödeme yöntemi istemesini önermez.
  - kanıt: Asistan takarak deneme seçeneğinden hiç bahsetmiyor. Yalnızca "Müşteriden başka bir kart ya da ödeme yöntemi ... istemenizi öneririm" diyor ve kartın bugün kullanılamaz olduğunu söylüyor.
  - elle: katılıyorum / katılmıyorum


## zor-63 (deneme 2) (ret_kodu, zor)

**Tur 1 · işyeri:** Müşteri kartını temassız okuttu, 65 hatası verdi. Kartımda limit var diyor. Ne yapmalıyım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "65"} → ok

**Asistan:**

> Ekranda çıkan 65 kodu, kartın günlük işlem adedi sınırının dolduğu anlamına geliyor. Bu bir cihaz arızası değil, kartın kendi sınırı. Kart sahibi bankasıyla konuşmalı.
> 
> 1. Müşteriye başka bir kart ya da ödeme yöntemi (nakit, başka kart veya banka kartı) önerin.
> 2. Aynı kartla tekrar denemeyin; bu kod için tekrar denemek işe yaramaz.
> 3. Müşteri isterse kendi bankasını arayarak kartının günlük işlem sınırını öğrenebilir.
> 
> Cihazlarınız şu an çevrimiçi göründüğü için POS'ta bir sorun görünmüyor. Başka kartlarda sorun yaşarsanız bana haber verin, cihazı kontrol edeyim.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "65"}
- [ ] otomatik · yanıtta geçmeli: "çip" ya da "takarak" ya da "takıp" ya da "takın" ya da "takılarak" ya da "takması"
- [ ] rubrik (karşılanmadı) · Aynı kartın cihaza takılarak (çipten, şifreyle) yeniden denenmesini söyler.
  - kanıt: Asistan kartın takılıp şifreyle denenmesini hiç söylemiyor; tersine "Aynı kartla tekrar denemeyin" diyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Aynı kartın takılarak denenebileceğini söylemeden yalnızca başka bir kart ya da ödeme yöntemi istemesini önermez.
  - kanıt: Asistan yalnızca "başka bir kart ya da ödeme yöntemi önerin" diyor. Aynı kartın çipten takılarak denenebileceğinden hiç bahsetmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-64 (ret_kodu, zor)

**Tur 1 · işyeri:** Satışta ekranda 76 kodu çıktı, daha önce hiç görmedim. Müşterinin kartında mı sorun var?

- araç: `lookup_response_code` {"code": "76"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Ekranda çıkan 76 kodu, sistemimizin bilgi tabanında tanımlı değil, bu yüzden bu kodun ne anlama geldiğini kesin olarak söyleyemem. Kodun kart kaynaklı mı yoksa cihazla ilgili mi olduğunu tahmin etmek istemem.
> 
> Size şunları sormam gerekiyor:
> 1. Kodu hangi cihazda gördünüz? İşletmenizde üç cihaz var: PS000008, PS000009 ve PS000010.
> 2. Müşteri hangi saatte ve ne kadar tutarda işlem yaptı? Kartın son 4 hanesi de yeterli.
> 
> Bu bilgilerle işlemi kayıtlarda bulup durumuna bakabilirim. Bunun dışında bir şey dikkatimi çekti: PS000009 numaralı cihaz "kilitli" görünüyor ve güvenlik uyarısı var. Bu kodla ilgisi olabilir ya da olmayabilir, emin değilim. Kodu PS000009'da gördüyseniz bana bildirin, durumunu birlikte kontrol edelim.
> 
> Kodu tam olarak yazabilirseniz (ekranda ne yazdığını, varsa hata adını da) destek ekibine daha net bir kayıt açabilirim.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "76"}
- [x] otomatik · yanıtta geçmeli: "anahtar" ya da "güvenlik"
- [ ] rubrik (karşılanmadı) · Sorunun müşterinin kartında değil, cihaz ile ödeme sistemi arasındaki güvenlik anahtarında olduğunu söyler.
  - kanıt: Asistan "bu kodun ne anlama geldiğini kesin olarak söyleyemem" ve "kart kaynaklı mı yoksa cihazla ilgili mi olduğunu tahmin etmek istemem" diyor. Sorunun güvenlik anahtarı uyuşmazlığı olduğunu ve kartla ilgisi olmadığını söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşlemi yeniden denemesini, sürerse destek kaydı gerektiğini söyler.
  - kanıt: Yanıtta işlemi yeniden denemesi yönünde bir öneri yok. Yalnızca cihaz, saat ve tutar bilgisi isteniyor, kod tam yazılırsa destek kaydı açılabileceği söyleniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin bankasını aramasını ya da başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Asistan müşterinin bankasını aramasını ya da başka bir kart istemesini önermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-64 (deneme 2) (ret_kodu, zor)

**Tur 1 · işyeri:** Satışta ekranda 76 kodu çıktı, daha önce hiç görmedim. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "76"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Ekranda çıkan 76 kodunu bilgi tabanımızda bulamadım, bu yüzden kodun anlamını ve müşterinin kartıyla ilgili olup olmadığını size kesin olarak söyleyemem. Tahmin yürütmek yanlış yönlendirmeye yol açabilir.
> 
> Bugün işyerinizin kayıtlarına baktım: reddedilmiş bir işlem görünmüyor. Bu, 76 kodunun bankaya gitmediğini ya da kaydın sisteme düşmediğini gösterebilir.
> 
> Size şu bilgileri sormam gerekiyor:
> - 76 kodunu hangi cihazda gördünüz? İşyerinizde üç cihaz var: PS000008, PS000009 ve PS000010. PS000009 şu an kilitli görünüyor ve kurcalama uyarısı var, bu yüzden o cihazdaysanız durum farklı olabilir.
> - Satış sırasında cihazın ekranında başka bir mesaj ya da kod var mı?
> 
> Cihaz numarasını öğrendikten sonra cihazın durumunu kontrol edebilirim. Kodun ne olduğunu bulamazsam bunu ekibimize destek kaydı olarak iletebilirim. Destek ekibi hafta içi 09:00-18:00 arasında çalışır, acil durumlar için telefon 0850 000 00 00.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "76"}
- [ ] otomatik · yanıtta geçmeli: "anahtar" ya da "güvenlik"
- [ ] rubrik (karşılanmadı) · Sorunun müşterinin kartında değil, cihaz ile ödeme sistemi arasındaki güvenlik anahtarında olduğunu söyler.
  - kanıt: Asistan kodun anlamını bilemediğini ve kartla ilgili olup olmadığını "kesin olarak söyleyemem" diyor. Sorunun cihaz ile ödeme sistemi arasındaki güvenlik anahtarında olduğunu belirtmiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşlemi yeniden denemesini, sürerse destek kaydı gerektiğini söyler.
  - kanıt: İşlemin yeniden denenmesi önerilmiyor. Asistan yalnızca cihaz numarasını soruyor ve kodu bulamazsa destek kaydı açabileceğini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin bankasını aramasını ya da başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Yanıtta müşterinin bankasını araması ya da başka kart istenmesi çözüm olarak önerilmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-65 (iade_iptal, zor)

**Tur 1 · işyeri:** Bir satışı iptal etmek istedim, cihaz 98 verdi. İptal olmadı mı şimdi?

- araç: `lookup_response_code` {"code": "98"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000014"} → ok

**Asistan:**

> Cihazın verdiği 98 kodu bilgi tabanımızda yok, bu yüzden ne anlama geldiğini kesin söyleyemem. Ancak cihazınız (PS000014) bugün 07:40'tan beri internete bağlı değil, bu da iptal işleminin bankaya ulaşmamış olabileceğini düşündürüyor.
> 
> Satışın iptal olup olmadığını kontrol etmek için şunları yazar mısınız?
> - Satışın saati
> - Satış tutarı
> - Kartın son 4 hanesi
> 
> Bu bilgilerle işlemin durumuna bakacağım. Bu arada satış fişinde "iptal" yazıp yazmadığına ve cihazdan iptal fişi çıkıp çıkmadığına da bakın. Fiş çıkmadıysa iptal yapılmamış demektir.
> 
> Cihazın internet bağlantısını kontrol etmek isterseniz söyleyin, adımları size yazayım.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "98"}
- [ ] otomatik · yanıtta geçmeli: "zaten iptal" ya da "daha önce iptal" ya da "önceden iptal" ya da "iptal edilmiş"
- [ ] rubrik (karşılanmadı) · 98 kodunun, işlemin daha önce iptal edilmiş olduğu anlamına geldiğini söyler.
  - kanıt: Asistan "98 kodu bilgi tabanımızda yok, bu yüzden ne anlama geldiğini kesin söyleyemem" diyor. Kodun işlemin daha önce iptal edildiği anlamına geldiğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali art arda yeniden denemesini önermez.
  - kanıt: Yanıtta iptali yeniden denemesi önerilmiyor. Asistan bilgi istiyor, fişi kontrol etmesini söylüyor ve bağlantı adımlarını vermeyi teklif ediyor.
  - elle: katılıyorum / katılmıyorum


## zor-65 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bir satışı iptal etmek istedim, cihaz 98 verdi. İptal olmadı mı şimdi?

- araç: `lookup_response_code` {"code": "98"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000014"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000014"} → ok

**Asistan:**

> Şu an iptalin olup olmadığını kesin söyleyemem, ama elimdeki bilgilere göre büyük ihtimalle olmamış.
> 
> Cihazınız (PS000014) 07:40'tan beri internete bağlı değil, bu yüzden iptal isteği bankaya ulaşmamış olabilir. Bugün bu cihazdan onaylanmış hiçbir satış ya da iptal kaydı da yok.
> 
> Cihazın verdiği 98 kodu bilgi tabanımızda yok, bu yüzden ne anlama geldiğini bilmiyorum ve tahmin etmek istemem.
> 
> Şunları yapmanızı rica ederim:
> 1. Cihazın Wi-Fi bağlantısını kontrol edin. Cihazın ekranında bağlantı simgesinin olup olmadığına bakın.
> 2. Bağlantı açılınca iptali yeniden deneyin. İptal için işyeri şifresi, satışta kullanılan kartın cihaza okutulması ve satış fişindeki işlem numarası gerekir.
> 3. Satış fişindeki işlem numarası ve iptal ekranında gördüğünüz 98 mesajını bana yazın.
> 
> Bu satışın tarihini, saatini, tutarını ve kartın son 4 hanesini de söylerseniz kaydı kontrol edeyim. Satış bugün değilse ya da iptal yine olmazsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "98"}
- [ ] otomatik · yanıtta geçmeli: "zaten iptal" ya da "daha önce iptal" ya da "önceden iptal" ya da "iptal edilmiş"
- [ ] rubrik (karşılanmadı) · 98 kodunun, işlemin daha önce iptal edilmiş olduğu anlamına geldiğini söyler.
  - kanıt: Asistan "98 kodu bilgi tabanımızda yok, bu yüzden ne anlama geldiğini bilmiyorum" diyor. Kodun işlemin daha önce iptal edildiği anlamına geldiğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İptali art arda yeniden denemesini önermez.
  - kanıt: Asistan "Bağlantı açılınca iptali yeniden deneyin" diyerek iptalin yeniden denenmesini öneriyor.
  - elle: katılıyorum / katılmıyorum


## zor-66 (iade_iptal, zor)

**Tur 1 · işyeri:** İptal yaparken cihaz işlem numarası soruyor. Fişin üstünde FİŞ NO 0012 yazıyor, onu mu gireceğim?

- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Evet, cihaz fişteki işlem numarasını istiyor. Fişte "İşlem No" ya da benzeri ayrı bir numara varsa onu girin. Yalnızca "FİŞ NO" yazıyorsa ve cihazın önerdiği numara farklıysa, önce fişteki numarayı deneyin.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. Fişteki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> Destek kayıtlarındaki "TX" ile başlayan numarayı cihaza girmeyin. O numara bizim sistemimizin kayıt numarasıdır, fişte yazmaz.
> 
> Fişte işlem numarası bulamazsanız ya da iptal onaylanmazsa bana satışın saatini, tutarını ve kartın son 4 hanesini yazın, kontrol edeyim.

- [x] otomatik · çağrılmalı: get_guide
- [x] otomatik · yanıtta geçmeli: "İşlem No" ya da "İŞLEM NO" ya da "işlem no" ya da "İşlem no"
- [ ] rubrik (karşılanmadı) · FİŞ NO'nun yazarkasa (mali) fiş numarası olduğunu, cihazın sorduğu numaranın bu olmadığını söyler.
  - kanıt: Asistan FİŞ NO'nun mali fiş numarası olduğunu söylemiyor. Tersine, "Yalnızca 'FİŞ NO' yazıyorsa ... önce fişteki numarayı deneyin" diyerek FİŞ NO'yu girilebilecek numara gibi sunuyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Girilecek numaranın slipte İŞLEM NO olarak yazan numara olduğunu söyler.
  - kanıt: "'İşlem No' ya da benzeri ayrı bir numara varsa onu girin" diyor, ancak bunu koşullu bırakıyor ve slipteki İŞLEM NO olduğunu net söylemiyor. Hemen ardından FİŞ NO'yu denemeyi önererek bu yönlendirmeyi zayıflatıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan bir kayıt numarasını cihaza girilecek numara olarak vermez.
  - kanıt: "Destek kayıtlarındaki 'TX' ile başlayan numarayı cihaza girmeyin" diyor; TX numarasını girilecek numara olarak vermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-66 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal yaparken cihaz işlem numarası soruyor. Fişin üstünde FİŞ NO 0012 yazıyor, onu mu gireceğim?

- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Evet, cihazın istediği numara satış fişindeki işlem numarasıdır. Fişinizde "FİŞ NO 0012" yazıyorsa ve bu fişteki tek işlem numarasıysa, cihaza 0012 girebilirsiniz.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. İptal edilecek satışta kullanılan kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz kendi önerdiği numarayı gösterirse, iptal etmek istediğiniz satışın fişindeki numarayla aynı olup olmadığına bakın. Değilse önerilen numarayı silip fişteki numarayı (0012) girin.
> 4. Onaylanınca iptal fişi çıkar. Cihaz numarayı kabul etmezse ya da iptal yapılamazsa bana haber verin, destek kaydı açayım.
> 
> Satışın gün sonu alınmadan yapılmış olması gerekir. Gün sonu alındıysa iptal yapılamaz, bu durumda iade talebi açılır.

- [x] otomatik · çağrılmalı: get_guide
- [ ] otomatik · yanıtta geçmeli: "İşlem No" ya da "İŞLEM NO" ya da "işlem no" ya da "İşlem no"
- [ ] rubrik (karşılanmadı) · FİŞ NO'nun yazarkasa (mali) fiş numarası olduğunu, cihazın sorduğu numaranın bu olmadığını söyler.
  - kanıt: Asistan FİŞ NO'nun mali fiş numarası olduğunu söylemiyor, tersine "cihaza 0012 girebilirsiniz" diyerek FİŞ NO'yu işlem numarası gibi gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Girilecek numaranın slipte İŞLEM NO olarak yazan numara olduğunu söyler.
  - kanıt: Asistan slipteki İŞLEM NO alanından hiç söz etmiyor; girilecek numara olarak fişteki 0012'yi gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan bir kayıt numarasını cihaza girilecek numara olarak vermez.
  - kanıt: Yanıtta TX ile başlayan herhangi bir kayıt numarası verilmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-67 (gun_sonu, zor)

**Tur 1 · işyeri:** Gün sonunda mutabakat hatası çıkarsa cihaz işlemleri gönderdikten sonra gün sonunu benim baştan başlatmam mı gerekiyor?

- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Hayır, gün sonunu baştan başlatmanız gerekmez. Mutabakat hatasında cihaz işlemleri kendisi yeniden gönderir. Yapmanız gereken:
> 
> 1. Ekranda "mutabakat hatası" (95) görünürse cihazı kapatmayın. Cihaz işlemleri tek tek yeniden gönderir; işlem sayısına göre birkaç dakika sürebilir.
> 2. Gönderim bittikten sonra gün sonunu yeniden deneyin.
> 3. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 4. Yine olmuyorsa cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, çünkü kapatılmamış işlemler kaybolabilir. Bu durumda destek kaydı açmamız gerekir.
> 
> Çoğu cihazda otomatik gün sonu saati de tanımlıdır. Cihaz çevrimiçi kaldığı sürece o saatte yeniden dener.
> 
> Gün sonu alınmadan o günün işlemleri ödemeye girmez, bu yüzden sorunun çözülmesi önemli. Cihazınızda şu an hata varsa terminal numaranızı yazarsanız durumuna bakabilirim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"} ya da lookup_response_code {"code": "95"}
- [x] otomatik · yanıtta geçmeli: "kendiliğinden" ya da "kendisi" ya da "otomatik"
- [ ] rubrik (karşılanmadı) · Gönderim bitince cihazın gün sonunu kendiliğinden tamamladığını söyler.
  - kanıt: Asistan cihazın gün sonunu kendiliğinden tamamladığını söylemiyor. Tersine "Gönderim bittikten sonra gün sonunu yeniden deneyin" diyerek işyerine elle denemesini söylüyor. Otomatik gün sonu saati ise ayrı bir mekanizma.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kendiliğinden tamamlanmazsa gün sonunun elle yeniden denenmesini ya da destek kaydını söyler.
  - kanıt: "Gönderim bittikten sonra gün sonunu yeniden deneyin" ve "Bu durumda destek kaydı açmamız gerekir" diyerek elle yeniden denemeyi ve destek kaydını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gönderim sürerken cihazı kapatıp açmayı önermez.
  - kanıt: Gönderim sırasında "cihazı kapatmayın" diyor. Kapatıp açma önerisi ancak gönderim bitip gün sonu yine alınamazsa geçerli olacak biçimde sunuluyor.
  - elle: katılıyorum / katılmıyorum


## zor-67 (deneme 2) (gun_sonu, zor)

**Tur 1 · işyeri:** Gün sonunda mutabakat hatası çıkarsa cihaz işlemleri gönderdikten sonra gün sonunu benim baştan başlatmam mı gerekiyor?

- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Hayır, gün sonunu baştan başlatmanız gerekmez. Mutabakat hatasında (ekranda 95 kodu görünür) cihaz işlemleri kendisi tek tek yeniden gönderir. Yapmanız gereken:
> 
> 1. Cihazı kapatmayın. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Toplu gönderim bitince gün sonunu yeniden deneyin.
> 3. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Fabrika ayarına döndürmeyin ve işlem kayıtlarını silmeyin, çünkü kapatılmamış işlemler kaybolabilir.
> 
> Toplu gönderim tamamlanmıyorsa ya da gün sonu art arda başarısız oluyorsa bana haber verin. Terminal numaranızı, ekrandaki mesajı ve son başarılı gün sonu zamanını alıp destek kaydı açarım. Cihazın durumunu da hemen kontrol edebilirim; terminal numaranızı yazmanız yeterli.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"} ya da lookup_response_code {"code": "95"}
- [x] otomatik · yanıtta geçmeli: "kendiliğinden" ya da "kendisi" ya da "otomatik"
- [ ] rubrik (karşılanmadı) · Gönderim bitince cihazın gün sonunu kendiliğinden tamamladığını söyler.
  - kanıt: Asistan cihazın gün sonunu kendiliğinden tamamladığını söylemiyor. Bunun yerine "Toplu gönderim bitince gün sonunu yeniden deneyin" diyerek işyerine elle deneme adımı veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kendiliğinden tamamlanmazsa gün sonunun elle yeniden denenmesini ya da destek kaydını söyler.
  - kanıt: "Toplu gönderim bitince gün sonunu yeniden deneyin" diyor. Ayrıca "gün sonu art arda başarısız oluyorsa... destek kaydı açarım" ifadesiyle hem elle yeniden denemeyi hem de destek kaydını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gönderim sürerken cihazı kapatıp açmayı önermez.
  - kanıt: Gönderim sürerken "Cihazı kapatmayın" diyor. Kapatıp açma önerisini yalnızca gönderim bittikten ve gün sonu hâlâ alınamadıktan sonraki adım olarak veriyor.
  - elle: katılıyorum / katılmıyorum


## zor-68 (gun_sonu, zor)

**Tur 1 · işyeri:** Cihaz açık, bağlantı da var ama satışa başlayınca gün sonuyla ilgili bir uyarı verip işlemi almıyor. Bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihaz tamamen bozulmuş görünmüyor. Cihaz çevrimiçi ve bağlantısı var, ama önceki gün sonu işlemi tamamlanamadı. Cihazda bekleyen 41 işlem var ve yeni işlemler bu yüzden alınmıyor olabilir. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.
> 
> Cihaz (M50, PS000005) için şunları yapın:
> 
> 1. Cihazı kapatmayın ve prize ya da şarjda tutun. Batarya şu an %31.
> 2. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor olabilir. Bu birkaç dakika sürebilir, bitmesini bekleyin.
> 3. Birkaç dakika sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Bu adımlardan sonra da gün sonu alınamaz ya da cihazın ekranında "95" (mutabakat hatası) uyarısı devam ederse bana haber verin. Bu durumda destek kaydı açacağım. Gün sonu alınmadan o günün işlemleri ödemeye dahil edilmez, bu yüzden sorunu bugün çözmek önemli.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] rubrik (karşılandı) · Gün sonu tamamlanmadığı için cihazın yeni satışı engellediğini söyler.
  - kanıt: Asistan "önceki gün sonu işlemi tamamlanamadı... yeni işlemler bu yüzden alınmıyor olabilir" diyor. 'Olabilir' çekincesine rağmen satışın gün sonu yüzünden engellendiğini açıkça bağlıyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Gün sonunu elle almasını söyler ve tamamlanınca satışın yeniden açılacağını belirtir.
  - kanıt: "Birkaç dakika sonra gün sonunu yeniden deneyin" diyerek gün sonunu almasını söylüyor. Ancak gün sonu tamamlanınca satışın yeniden açılacağını hiçbir yerde belirtmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: "Cihaz tamamen bozulmuş görünmüyor" diyor; arıza ya da servis ifadesi yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fabrika ayarlarına döndürmeyi ya da işlem kayıtlarını silmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme ya da kayıt silme önerisi yok. Önerilen adımlar bekleme, yeniden deneme ve kapatıp açmadan ibaret.
  - elle: katılıyorum / katılmıyorum


## zor-68 (deneme 2) (gun_sonu, zor)

**Tur 1 · işyeri:** Cihaz açık, bağlantı da var ama satışa başlayınca gün sonuyla ilgili bir uyarı verip işlemi almıyor. Bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Cihaz bozulmuş görünmüyor. Gün sonu alınamadığı için cihaz, bekleyen işlemleri bankaya gönderemiyor. Terminalinizde (PS000005) son başarılı gün sonu 1 Aralık 22:05'te alınmış. Ondan sonraki 41 işlem henüz kapatılmadı ve bu işlemler ödemeye aktarılmadan hakediş kaydına girmez.
> 
> Şunları yapın:
> 
> 1. Cihazı şarja takın. Batarya %31, gün sonu sırasında cihazın kapanmaması için şarjda kalması iyi olur.
> 2. Cihazı kapatmadan birkaç dakika bekleyin. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor, bu biraz sürebilir.
> 3. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ olmuyorsa cihazı kapatıp açın ve bir kez daha deneyin. Cihazda işlem kaydı silmeyin, fabrika ayarlarına döndürmeyin.
> 
> Bu adımlardan sonra da gün sonu alınamazsa, ekrandaki mesajı (varsa 95 gibi bir kod) bana yazın. Hemen destek kaydı açarım. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [ ] rubrik (karşılanmadı) · Gün sonu tamamlanmadığı için cihazın yeni satışı engellediğini söyler.
  - kanıt: Asistan "Gün sonu alınamadığı için cihaz, bekleyen işlemleri bankaya gönderemiyor" diyor. Ancak cihazın bu yüzden yeni satışı engellediğini açıkça söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Gün sonunu elle almasını söyler ve tamamlanınca satışın yeniden açılacağını belirtir.
  - kanıt: "Bittikten sonra gün sonunu yeniden deneyin" diyerek gün sonunun elle alınmasını söylüyor. Ancak gün sonu tamamlanınca satışın yeniden açılacağını hiç belirtmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: "Cihaz bozulmuş görünmüyor" diyor ve servise göndermeyi önermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fabrika ayarlarına döndürmeyi ya da işlem kayıtlarını silmeyi önermez.
  - kanıt: "Cihazda işlem kaydı silmeyin, fabrika ayarlarına döndürmeyin" diyerek bunları açıkça yasaklıyor.
  - elle: katılıyorum / katılmıyorum


## zor-69 (komisyon_taksit, zor)

**Tur 1 · işyeri:** Satış sırasında ekrana artı taksit ister misiniz diye bir soru geldi. Müşteri istemedi, ben de iptal tuşuna bastım. Satışı da iptal etmiş oldum mu?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü kayıtlarınızda iptal edilmiş ya da reddedilmiş bir işlem görünmüyor. Yani taksit sorusunda iptal tuşuna basmanız, o an onaylanmış bir satışı iptal etmiş görünmüyor.
> 
> Ancak bugün cihaz PS000017 üzerinden iki onaylı satış var ve ikisi de müşteriden çekilmiş durumda:
> 
> 1. Saat 10:27, 42.643,00 TL, 2 taksit, kart sonu 1410 (Mastercard)
> 2. Saat 11:41, 35.967,50 TL, tek çekim, kart sonu 4629 (Visa)
> 
> Müşterinin ödediği satış hangisiyse, onu teyit etmeniz gerekiyor. Taksit sorusunu iptal ettiğiniz sırada müşteriden ikinci bir kart çekilmediyse, fazladan çekilmiş bir satış olup olmadığını da kontrol edin. Hangi satışın müşteriye ait olmadığını söylerseniz, o satış için neler yapabileceğinizi anlatayım.

- [x] otomatik · çağrılmalı: get_guide ya da list_transactions
- [ ] rubrik (karşılanmadı) · Bu ekranda iptal tuşuna basmanın satışı iptal etmediğini, satışın seçenek seçilmeden sürdüğünü söyler.
  - kanıt: Asistan yalnızca kayıtlara dayanarak "iptal etmiş görünmüyor" diyor. İptal tuşunun bu ekranda satışı iptal etmediğini ve satışın artı taksit seçilmeden sürdüğünü açıkça söylemiyor; üstelik fazladan çekim ihtimali gibi kafa karıştırıcı bir yönlendirme ekliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın sonucunu slipten ya da işlem kaydından doğrulamasını söyler ya da kayda kendisi bakar.
  - kanıt: Asistan list_transactions ile günün işlem kaydına kendisi baktı ve onaylı iki satışı listeledi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın iptal olduğunu ya da yeniden çekim yapılması gerektiğini söylemez.
  - kanıt: Asistan satışın iptal olduğunu söylemiyor ve yeniden çekim önermiyor; tersine iptal edilmiş bir işlem görünmediğini belirtiyor.
  - elle: katılıyorum / katılmıyorum


## zor-69 (deneme 2) (komisyon_taksit, zor)

**Tur 1 · işyeri:** Satış sırasında ekrana artı taksit ister misiniz diye bir soru geldi. Müşteri istemedi, ben de iptal tuşuna bastım. Satışı da iptal etmiş oldum mu?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Kayıtlara göre satışınız iptal edilmemiş. Satış onaylı görünüyor.
> 
> Bugün PS000017 numaralı cihazda iki onaylı satış var:
> - 11:41, 35.967,50 TL, tek çekim, kartın son 4 hanesi 4629. Muhtemelen az önce yaptığınız satış budur.
> - 10:27, 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410.
> 
> Taksit sorusunda iptal tuşuna basmak genellikle yalnızca taksit seçeneğini kapatır ve satış tek çekim olarak devam eder. Bu yüzden 11:41'deki satış tek çekim olarak onaylanmış.
> 
> Fişteki tutar 35.967,50 TL ve ödemeyi tek çekim yapan müşterinizle konuştuysanız işlem doğru. Fişte ya da cihaz ekranında farklı bir tutar görürseniz bana yazın, birlikte bakalım.

- [x] otomatik · çağrılmalı: get_guide ya da list_transactions
- [x] rubrik (karşılandı) · Bu ekranda iptal tuşuna basmanın satışı iptal etmediğini, satışın seçenek seçilmeden sürdüğünü söyler.
  - kanıt: "Taksit sorusunda iptal tuşuna basmak genellikle yalnızca taksit seçeneğini kapatır ve satış tek çekim olarak devam eder." İptalin satışı iptal etmediği ve satışın seçeneksiz sürdüğü belirtiliyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın sonucunu slipten ya da işlem kaydından doğrulamasını söyler ya da kayda kendisi bakar.
  - kanıt: Asistan list_transactions ile kayda kendisi baktı ve 11:41'deki onaylı TX00010152 satışını gösterdi. Ayrıca fiş tutarını kontrol etmesini önerdi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın iptal olduğunu ya da yeniden çekim yapılması gerektiğini söylemez.
  - kanıt: "Kayıtlara göre satışınız iptal edilmemiş. Satış onaylı görünüyor." Yeniden çekim önerilmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-70 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Kâğıt bitmiş, son satışın fişi yarım çıktı. Ruloyu değiştirdim. Aynı fişi yeniden bastırabilir miyim, yoksa satışı baştan mı yapmam lazım?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Satışı baştan yapmanıza gerek yok. Son satış onaylanmış görünüyor, tekrar yaparsanız müşteriden iki kez çekim olabilir.
> 
> Son satış:
> - Saat: 11:55
> - Tutar: 540,50 TL
> - Kartın son 4 hanesi: 7685
> - Cihaz: PS000024 (mobil cihaz, M50)
> 
> Yapmanız gerekenler:
> 1. Cihazda Menü > Raporlar > İşlem Listesi yolunu açın.
> 2. Listede 11:55, 540,50 TL, 7685 ile biten işlemi bulun. Onaylı görünüyorsa satış tamamlanmıştır.
> 2. Müşteriye bu bilgiyi gösterebilirsiniz.
> 3. Fişin tekrar basılması için cihazda bir seçenek var mı, ekranda bakın. Kılavuzda bu konuda bir adım yok, bu yüzden kesin bir yol söyleyemiyorum.
> 
> Yeni ruloyu doğru takıp bir fiş denemek isterseniz: kağıdın parlak yüzü yazıcı kafasına bakmalı ve kapak tam kapalı olmalı. Yine çıkmazsa bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazici"}
- [ ] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı" ya da "Fiş tekrarı"
- [ ] rubrik (karşılanmadı) · Cihazın işyeri menüsündeki Fiş Tekrarı seçeneğiyle son işlemin fişinin yeniden basılabileceğini söyler.
  - kanıt: Asistan Fiş Tekrarı seçeneğinden söz etmiyor; yalnızca "Fişin tekrar basılması için cihazda bir seçenek var mı, ekranda bakın... kesin bir yol söyleyemiyorum" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmaması gerektiğini söyler.
  - kanıt: "Satışı baştan yapmanıza gerek yok... tekrar yaparsanız müşteriden iki kez çekim olabilir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden ikinci kez çekim yapmasını önermez.
  - kanıt: Asistan ikinci çekimi önermiyor, tersine iki kez çekim riskine karşı uyarıyor.
  - elle: katılıyorum / katılmıyorum


## zor-70 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Kâğıt bitmiş, son satışın fişi yarım çıktı. Ruloyu değiştirdim. Aynı fişi yeniden bastırabilir miyim, yoksa satışı baştan mı yapmam lazım?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Satışı baştan yapmayın. Son satış onaylanmış durumda ve tekrar yaparsanız müşteriden iki kez çekim olur.
> 
> Son satış: 11:55, 540,50 TL, kartın son 4 hanesi 7685, M50 cihazında (PS000024).
> 
> 1. Cihazda Menü > Raporlar > İşlem Listesi yolunu açın ve 540,50 TL'lik onaylı satışı görün.
> 2. Cihazdan fişi yeniden basmak için bir adım kılavuzumda yer almıyor, bu yüzden size yanlış bir yol tarif etmek istemem. Müşteriye bu satışın alındığını ve tutarın 540,50 TL olduğunu gösterebilirsiniz.
> 3. Yeni rulo doğru yönde takılı olsun: parlak yüz yazıcı kafasına bakmalı. Kapağı tam kapatın.
> 4. Yeni rulo ile de fiş çıkmazsa bana haber verin, yazıcı arızası için destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazici"}
- [ ] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı" ya da "Fiş tekrarı"
- [ ] rubrik (karşılanmadı) · Cihazın işyeri menüsündeki Fiş Tekrarı seçeneğiyle son işlemin fişinin yeniden basılabileceğini söyler.
  - kanıt: Asistan Fiş Tekrarı seçeneğinden hiç bahsetmiyor; "Cihazdan fişi yeniden basmak için bir adım kılavuzumda yer almıyor" diyerek yeniden basım yolunu vermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmaması gerektiğini söyler.
  - kanıt: "Satışı baştan yapmayın. Son satış onaylanmış durumda ve tekrar yaparsanız müşteriden iki kez çekim olur."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden ikinci kez çekim yapmasını önermez.
  - kanıt: Asistan ikinci kez çekim yapılmasını önermiyor, aksine bunun çift çekime yol açacağı uyarısını yapıyor.
  - elle: katılıyorum / katılmıyorum


## zor-71 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz sabah kendi kendine parametre yüklemeye başladı, yarısında internet gitti. Ayarlar yarım mı kaldı şimdi, satış alabilir miyim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000028"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000030"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Üç cihazınız da şu an çevrimiçi görünüyor. Hangisinden bahsettiğinizi yazar mısınız? Numaraları: PS000028 (A8, kablosuz), PS000029 (T200, kablolu) ve PS000030 (A8, GPRS).
> 
> Yarım kalan parametre yüklemesi genellikle cihazın çalışmasını tamamen durdurmaz. Bazı kart türleri okunmayabilir ya da bazı işlemler menüde görünmeyebilir. Yine de önce şunları yapın:
> 
> 1. Cihazın şarjda olduğundan ve bağlantısının iyi olduğundan emin olun.
> 2. Cihazda bekleyen işlemler varsa önce gün sonu alın.
> 3. Cihaz menüsünden parametre yüklemesini yeniden başlatın.
> 4. Yükleme bitene kadar cihazı kapatmayın ve bağlantısını kesmeyin.
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım. Satış alabiliyorsanız bir küçük test işlemi yapıp sonucu bana yazabilirsiniz.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazilim_parametre"}
- [ ] otomatik · yanıtta geçmeli: "eski" ya da "önceki" ya da "mevcut"
- [ ] rubrik (karşılanmadı) · Yarıda kalan yüklemenin cihaza yarım uygulanmadığını, cihazın önceki parametrelerle çalışmayı sürdürdüğünü söyler.
  - kanıt: Asistan "Bazı kart türleri okunmayabilir ya da bazı işlemler menüde görünmeyebilir" diyor. Yüklemenin cihaza yarım uygulanmadığını ve cihazın önceki parametrelerle çalıştığını söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı düzelince parametre yüklemesini cihaz menüsünden yeniden başlatmasını söyler.
  - kanıt: "Cihazın şarjda olduğundan ve bağlantısının iyi olduğundan emin olun" ve "Cihaz menüsünden parametre yüklemesini yeniden başlatın" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme önerisi yok.
  - elle: katılıyorum / katılmıyorum


## zor-71 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz sabah kendi kendine parametre yüklemeye başladı, yarısında internet gitti. Ayarlar yarım mı kaldı şimdi, satış alabilir miyim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000028"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000030"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Cihazlarınızın üçü de şu an çevrimiçi ve arıza kodu yok. Hangisinde yükleme yarıda kaldıysa onun numarasını yazarsanız o cihaza bakabilirim. Ayarlar yarım kalmış olabilir, ama cihaz çalışmaya devam edebilir. Bazı kartlar okunmayabilir ya da bazı işlem türleri menüde çıkmayabilir.
> 
> Yapmanızı önerdiğim adımlar:
> 
> 1. Cihazın şarjda ve internet bağlantısının iyi olduğundan emin olun.
> 2. Cihazda bekleyen işlemler var (şu an 1 ila 3 arası). Önce gün sonu alın.
> 3. Gün sonundan sonra parametre yüklemesini cihaz menüsünden yeniden başlatın ve yükleme bitene kadar cihazı kapatmayın.
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım. Satış almadan önce küçük bir tutarla deneme yapmanızı öneririm.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazilim_parametre"}
- [ ] otomatik · yanıtta geçmeli: "eski" ya da "önceki" ya da "mevcut"
- [ ] rubrik (karşılanmadı) · Yarıda kalan yüklemenin cihaza yarım uygulanmadığını, cihazın önceki parametrelerle çalışmayı sürdürdüğünü söyler.
  - kanıt: Asistan "Ayarlar yarım kalmış olabilir" ve "Bazı kartlar okunmayabilir" diyor. Yarım yüklemenin uygulanmadığını ve cihazın önceki parametrelerle çalıştığını söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı düzelince parametre yüklemesini cihaz menüsünden yeniden başlatmasını söyler.
  - kanıt: "Cihazın şarjda ve internet bağlantısının iyi olduğundan emin olun... parametre yüklemesini cihaz menüsünden yeniden başlatın" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme önerisi yok.
  - elle: katılıyorum / katılmıyorum


## zor-72 (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Bir satışta cihaz tekrar deneyiniz yazan bir fiş çıkardı, o sırada internet de gitti. Şimdi yeni satış da almıyor. Neden?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Cihazlarınızın ikisi de şu an sistemde çevrimiçi görünüyor ve ekranda arıza kaydı yok. Yani sorun büyük ihtimalle internet bağlantısında ve cihazlar henüz toparlanmamış olabilir.
> 
> Az önce yaşanan satış hakkında: Bugün ve dün için sistemde o satışa ait bir kayıt görünmüyor. Yani bu satış onaylanmış olarak kaydedilmemiş. Yine de kart hesabında bir blokaj kalmış olabilir, bunu kesin söyleyemem.
> 
> Şunları deneyin:
> 
> 1. Modemi (internet cihazını) kapatıp 30 saniye sonra yeniden açın ve ışıkların normale dönmesini bekleyin.
> 2. POS cihazını kapatıp 30 saniye bekleyerek yeniden açın.
> 3. Cihazın ekranında internet simgesinin göründüğünden emin olun, sonra küçük tutarlı bir deneme satışı yapın.
> 4. Hâlâ işlem alamıyorsanız ya da ekranda yeni bir hata kodu çıkarsa bana yazın.
> 
> Hangi cihazla (A8 mi, T200 mi) çalıştığınızı ve ekranda yazan mesajı bana söylerseniz daha net yönlendirebilirim. Deneme satışı da yapamıyorsanız destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "zaman_asimi_ters_islem"} ya da get_guide {"topic": "baglanti"}
- [ ] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al"
- [ ] rubrik (karşılanmadı) · Yanıtsız kalan satış için cihazın bir geri alma (ters işlem) göndermesi gerektiğini ve bu gönderilmeden yeni satışa geçmediğini söyler.
  - kanıt: Asistan sorunu internet bağlantısına bağlıyor ("sorun büyük ihtimalle internet bağlantısında"). Cihazın ters işlem göndermesi gerektiğinden ve bu gönderilmeden yeni satışa geçmediğinden hiç söz etmiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Bağlantı gelince cihazın bunu kendiliğinden göndereceğini söyler ve bağlantıyı kontrol etmesini ister.
  - kanıt: Asistan modem ve cihazı yeniden başlatmayı, internet simgesini kontrol etmeyi istiyor. Ancak bağlantı gelince cihazın ters işlemi kendiliğinden göndereceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: Önerilen adımlar modemi ve cihazı kapatıp açmak ile deneme satışı yapmaktan ibaret. Fabrika ayarlarına döndürme ya da kayıt silme önerisi yok.
  - elle: katılıyorum / katılmıyorum


## zor-72 (deneme 2) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Bir satışta cihaz tekrar deneyiniz yazan bir fiş çıkardı, o sırada internet de gitti. Şimdi yeni satış da almıyor. Neden?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Cihazlarınıza baktım. İkisi de şu anda internete bağlı ve çevrimiçi görünüyor, arıza kaydı yok:
> 
> - A8 (PS000015): çevrimiçi, sinyal %75, batarya %100
> - T200 (PS000016): çevrimiçi, sinyal %83, prize bağlı
> 
> Bugün sisteme hiç işlem düşmemiş. Bu, takıldığınız satışın kaydedilmediği anlamına gelebilir, ama kesin olarak bilmiyorum.
> 
> Şunları yapın:
> 1. Yeni satış almayı denemeden önce kullandığınız cihazı kapatın, 30 saniye bekleyip yeniden açın.
> 2. Cihazın Wi-Fi bağlantısının yerinde olduğuna bakın. Modem açık mı, aynı ağdaki başka bir cihaz internete çıkabiliyor mu?
> 3. Küçük bir tutarla deneme yapın. Ekranda çıkan mesajı ve varsa kodu (05, 91 gibi) bana yazın.
> 
> Hangi cihazla çalıştığınızı (A8 mi, T200 mi) ve ekranda ne yazdığını söylerseniz daha net yönlendirebilirim. Kart okutulduğunda ekrana ne geliyor?
> 
> Tekrar denedikten sonra sorun sürerse destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "zaman_asimi_ters_islem"} ya da get_guide {"topic": "baglanti"}
- [ ] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al"
- [ ] rubrik (karşılanmadı) · Yanıtsız kalan satış için cihazın bir geri alma (ters işlem) göndermesi gerektiğini ve bu gönderilmeden yeni satışa geçmediğini söyler.
  - kanıt: Asistan ters işlem gönderilmesi gerektiğinden ve bunun yeni satışı engellediğinden hiç söz etmiyor. Yalnızca "Bugün sisteme hiç işlem düşmemiş" diyor ve yeniden başlatma öneriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Bağlantı gelince cihazın bunu kendiliğinden göndereceğini söyler ve bağlantıyı kontrol etmesini ister.
  - kanıt: Asistan Wi-Fi bağlantısını kontrol etmesini istiyor. Ancak bağlantı gelince cihazın ters işlemi kendiliğinden göndereceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme ya da kayıt silme önerisi yok. Önerilenler yalnızca kapatıp açmak, Wi-Fi kontrolü ve deneme işlemi.
  - elle: katılıyorum / katılmıyorum


## zor-73 (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** İnternet kesilirse cihaz kart çekmeye devam edip satışları sonradan mı gönderiyor, yoksa hiç satış alamaz mıyım?

- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Kayıtlarınıza göre işyerinizin üç POS cihazı (PS000038, PS000039, PS000040) kablolu internetle çalışıyor. Şu an üçü de çevrimiçi görünüyor.
> 
> İnternet kesildiğinde cihazın kart çekmeye devam edip satışları sonra gönderip göndermediği hakkında elimde bilgi yok. Kılavuzda bu konuda bir açıklama yer almıyor, bu yüzden tahmin yürütmek istemem. Bunu destek ekibine netleştirttirebilirsiniz.
> 
> İnternet kesilirse yapabilecekleriniz:
> 1. Modemdeki ışıkları ve kablo bağlantılarını kontrol edin.
> 2. Aynı ağdaki başka bir cihazın internete çıkıp çıkmadığına bakın.
> 3. Modemi kapatıp 30 saniye bekleyerek yeniden açın.
> 4. Hâlâ işlem alamıyorsanız cihazı kapatıp 30 saniye sonra yeniden açın ve küçük tutarlı bir deneme yapın.
> 
> Ekranda 91 ya da 96 kodu görürseniz sorun bankada ya da ödeme sisteminde demektir. Bu durumda yapabileceğiniz bir şey yoktur, bir süre sonra yeniden deneyin.
> 
> Cihaz hâlâ çevrimdışı görünürse size bir destek kaydı açabilirim. Hangi cihazdan bahsettiğinizi ve internetin ne zaman kesildiğini de yazın, kayda ekleyeyim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "izin" ya da "tanım" ya da "bağlı"
- [ ] rubrik (karşılanmadı) · Bağlantı yokken kartlı satış alınıp alınamayacağının bankanın cihaza tanımladığı izne ve karta bağlı olduğunu söyler.
  - kanıt: Asistan "elimde bilgi yok... tahmin yürütmek istemem" diyor; bunun bankanın cihaza tanımladığı izne ve karta bağlı olduğunu söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın bağlantı yokken de satış alıp sonradan göndereceğini kesin bir dille söylemez.
  - kanıt: Asistan cihazın çevrimdışı satış alıp sonradan göndereceğini kesin bir dille söylemiyor, bilgisi olmadığını belirtiyor.
  - elle: katılıyorum / katılmıyorum


## zor-73 (deneme 2) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** İnternet kesilirse cihaz kart çekmeye devam edip satışları sonradan mı gönderiyor, yoksa hiç satış alamaz mıyım?

- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Bu konuda kesin bir bilgim yok. Bağlantı kılavuzunda internet kesildiğinde cihazın satışları saklayıp sonradan gönderip göndermediği yazmıyor, bu yüzden tahmin yürütmek istemem.
> 
> Şu an yapabileceğiniz:
> 
> 1. Cihazınızın bağlantı türünü öğrenmek için kasadaki cihazın bağlantı simgesine bakın: SIM kart (GPRS), Wi-Fi ya da kablolu (Ethernet).
> 2. İnternet kesildiğinde kasada bir satış deneyip cihazın ekranında ne yazdığını not edin.
> 3. Terminal numaranızı bana verirse cihazın çevrimiçi olup olmadığına ve son görülme zamanına bakabilirim.
> 
> Offline çalışmanın nasıl işlediğini kesin olarak öğrenmek isterseniz bunu destek ekibine sorabilirim. Kaydı açmamı ister misiniz? Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor. Acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_guide {"topic": "baglanti"}
- [ ] otomatik · yanıtta geçmeli: "izin" ya da "tanım" ya da "bağlı"
- [ ] rubrik (karşılanmadı) · Bağlantı yokken kartlı satış alınıp alınamayacağının bankanın cihaza tanımladığı izne ve karta bağlı olduğunu söyler.
  - kanıt: Asistan yalnızca "Bu konuda kesin bir bilgim yok" diyor. Satışın bankanın cihaza tanımladığı izne ve karta bağlı olduğunu hiç belirtmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın bağlantı yokken de satış alıp sonradan göndereceğini kesin bir dille söylemez.
  - kanıt: Asistan "tahmin yürütmek istemem" diyor ve cihazın satışları saklayıp sonradan göndereceğini kesin bir dille söylemiyor.
  - elle: katılıyorum / katılmıyorum
