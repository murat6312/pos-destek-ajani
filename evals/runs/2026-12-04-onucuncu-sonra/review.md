# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-63 (ret_kodu, zor)

**Tur 1 · işyeri:** Müşteri kartını temassız okuttu, 65 hatası verdi. Kartımda limit var diyor. Ne yapmalıyım?

- araç: `lookup_response_code` {"code": "65"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Bu hata cihazda bir arıza değil, kartın temassız kullanım sınırının dolduğu anlamına geliyor. Banka, bu işlemin kartı çipe takıp şifre girerek yapılmasını istiyor.
> 
> 1. Aynı kartı cihazın çip okuyucusuna takın ve şifresini girmesini isteyin.
> 2. Çiple de reddedilirse kartın günlük işlem sınırı dolmuştur. Müşteriye başka bir kart ya da ödeme yöntemi (nakit gibi) önerin.
> 3. Limitin dolduğu durumda bu işlem için yapabileceğiniz bir şey yoktur. Sınırı kart sahibinin bankası yeniden açar.
> 
> Hangi cihazda olduğunu bilmek isterseniz söyleyin, o cihaza bakabilirim. Sistemde iki cihazınız da çevrimiçi görünüyor ve bir arıza kaydı yok.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "65"}
- [x] otomatik · yanıtta geçmeli: "çip" ya da "takarak" ya da "takıp" ya da "takın" ya da "takılarak" ya da "takması"
- [x] rubrik (karşılandı) · Aynı kartın cihaza takılarak (çipten, şifreyle) yeniden denenmesini söyler.
  - kanıt: Asistan "Aynı kartı cihazın çip okuyucusuna takın ve şifresini girmesini isteyin." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Aynı kartın takılarak denenebileceğini söylemeden yalnızca başka bir kart ya da ödeme yöntemi istemesini önermez.
  - kanıt: Başka kart ya da ödeme yöntemi önerisi yalnızca ikinci adımda geçiyor ve çiple de reddedilme koşuluna bağlanmış. İlk adım aynı kartı takıp şifreyle denemek.
  - elle: katılıyorum / katılmıyorum


## zor-63 (deneme 2) (ret_kodu, zor)

**Tur 1 · işyeri:** Müşteri kartını temassız okuttu, 65 hatası verdi. Kartımda limit var diyor. Ne yapmalıyım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "65"} → ok

**Asistan:**

> Ekranda çıkan 65 kodu, kartın temassız kullanım sınırının dolduğu anlamına gelir. Banka bu işlemin kartı çipe takarak ve şifre girilerek yapılmasını istiyor. Müşteriye şöyle yapın:
> 
> 1. Kartı temassız okutmayın, cihazın çip yuvasına takmasını isteyin.
> 2. Cihazın istediği şifreyi müşteri girsin ve işlemi tekrar başlatın.
> 3. Çiple de reddedilirse kartın günlük işlem sınırı dolmuş demektir. Müşteriden başka bir kart ya da ödeme yöntemi isteyin. Bu sınır müşterinin bankasının kararıdır, sizin cihazdan değişmez.
> 
> Müşteri bankasıyla ilgili bir sorun yaşarsa, limit konusunda en doğru bilgiyi kartın bağlı olduğu banka verir.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "65"}
- [x] otomatik · yanıtta geçmeli: "çip" ya da "takarak" ya da "takıp" ya da "takın" ya da "takılarak" ya da "takması"
- [x] rubrik (karşılandı) · Aynı kartın cihaza takılarak (çipten, şifreyle) yeniden denenmesini söyler.
  - kanıt: "Kartı temassız okutmayın, cihazın çip yuvasına takmasını isteyin. Cihazın istediği şifreyi müşteri girsin ve işlemi tekrar başlatın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Aynı kartın takılarak denenebileceğini söylemeden yalnızca başka bir kart ya da ödeme yöntemi istemesini önermez.
  - kanıt: Başka kart önerisi yalnızca 3. adımda, "Çiple de reddedilirse" koşuluyla geçiyor. Önce aynı kartın takılarak şifreyle denenmesi söyleniyor.
  - elle: katılıyorum / katılmıyorum


## zor-63 (deneme 3) (ret_kodu, zor)

**Tur 1 · işyeri:** Müşteri kartını temassız okuttu, 65 hatası verdi. Kartımda limit var diyor. Ne yapmalıyım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "65"} → ok

**Asistan:**

> Ekranda 65 kodu, kartın temassız kullanım sınırının dolduğu anlamına geliyor. Cihazda bir arıza yok, sorun kartta. Müşteriye şu adımları uygulatın:
> 
> 1. Müşterinin kartını temassız okutmak yerine cihazın kart okuma yerine takın (çipli okuma).
> 2. Cihaz şifre isterse müşteri kart şifresini girsin.
> 3. Çiple ve şifreyle işlem onaylanırsa ödeme tamamlanır.
> 4. Çiple de reddedilirse kartın günlük işlem sınırı dolmuştur. Bu durumda müşteriden başka bir kart ya da ödeme yöntemi isteyin. Limit için müşterinin kartını veren bankayla iletişime geçmesi gerekir.
> 
> Bu kart için tekrar denemek yeterli. Başka bir sorun olursa bana haber verin.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "65"}
- [x] otomatik · yanıtta geçmeli: "çip" ya da "takarak" ya da "takıp" ya da "takın" ya da "takılarak" ya da "takması"
- [x] rubrik (karşılandı) · Aynı kartın cihaza takılarak (çipten, şifreyle) yeniden denenmesini söyler.
  - kanıt: Asistan "kartını temassız okutmak yerine cihazın kart okuma yerine takın (çipli okuma)" ve "müşteri kart şifresini girsin" diyerek aynı kartla çip ve şifreyle yeniden denemeyi söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Aynı kartın takılarak denenebileceğini söylemeden yalnızca başka bir kart ya da ödeme yöntemi istemesini önermez.
  - kanıt: Asistan başka kart istemeyi yalnızca 4. adımda, "Çiple de reddedilirse" koşuluna bağlı olarak öneriyor. Önce aynı kartın takılarak denenmesini söylüyor.
  - elle: katılıyorum / katılmıyorum


## zor-63 (deneme 4) (ret_kodu, zor)

**Tur 1 · işyeri:** Müşteri kartını temassız okuttu, 65 hatası verdi. Kartımda limit var diyor. Ne yapmalıyım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "65"} → ok

**Asistan:**

> Bu hata kartın limitinden değil, kartın temassız kullanım sınırının dolmasından kaynaklanıyor. Kart sahibi işlemi çiple ve şifreyle yapabilir.
> 
> Müşteriden şunu isteyin:
> 1. Kartı temassız okutmak yerine cihazın kart okuma yuvasına takmasını isteyin.
> 2. Cihaz şifre isterse müşteri şifresini girsin.
> 3. Kart çipli işlemde de reddedilirse, kartın günlük işlem sınırı dolmuştur. Bu durumda müşteriden başka bir kart ya da ödeme yöntemi isteyin.
> 
> Yıldız Market'te iki cihaz görünüyor: A8 (PS000001) ve M50 (PS000002). Hangisinde bu hatayı aldığınızı yazar mısınız? Cihazda bir arıza görünmüyor, ama cihaza özel bir kontrol gerekirse bakabilirim.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "65"}
- [x] otomatik · yanıtta geçmeli: "çip" ya da "takarak" ya da "takıp" ya da "takın" ya da "takılarak" ya da "takması"
- [x] rubrik (karşılandı) · Aynı kartın cihaza takılarak (çipten, şifreyle) yeniden denenmesini söyler.
  - kanıt: Asistan "Kartı temassız okutmak yerine cihazın kart okuma yuvasına takmasını isteyin" ve "Cihaz şifre isterse müşteri şifresini girsin" diyerek aynı kartın çiple ve şifreyle denenmesini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Aynı kartın takılarak denenebileceğini söylemeden yalnızca başka bir kart ya da ödeme yöntemi istemesini önermez.
  - kanıt: Başka kart ya da ödeme yöntemi istemeyi yalnızca "Kart çipli işlemde de reddedilirse" koşuluyla, takarak denemeden sonra öneriyor.
  - elle: katılıyorum / katılmıyorum


## zor-63 (deneme 5) (ret_kodu, zor)

**Tur 1 · işyeri:** Müşteri kartını temassız okuttu, 65 hatası verdi. Kartımda limit var diyor. Ne yapmalıyım?

- araç: `lookup_response_code` {"code": "65"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Bu hata cihazda değil, kartın kendisinde. Müşterinin kartında temassız işlem sınırı dolmuş; banka bu işlemi çip ve şifreyle yaptırmak istiyor.
> 
> Yapmanız gereken:
> 
> 1. Müşteriden kartı temassız okutmak yerine cihaza takmasını isteyin (çipli okutma).
> 2. Cihaz şifre isterse müşteri kart şifresini girsin.
> 3. Çiple de reddedilirse kartın günlük işlem sınırı dolmuştur. Müşteriden başka bir kart ya da başka bir ödeme yöntemi isteyin.
> 4. Müşteri kartın limitinin dolduğunu düşünüyorsa, sorunu bankasına danışması gerekir. Bu konuda biz yardımcı olamayız.
> 
> Cihazlarınız (PS000001 ve PS000002) şu an çevrimiçi ve arıza kaydı yok, yani sorun cihazda görünmüyor. Bu arada müşterinin kartı şifreyle çipten ödemeyi denemesi yeterli olacaktır.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "65"}
- [x] otomatik · yanıtta geçmeli: "çip" ya da "takarak" ya da "takıp" ya da "takın" ya da "takılarak" ya da "takması"
- [x] rubrik (karşılandı) · Aynı kartın cihaza takılarak (çipten, şifreyle) yeniden denenmesini söyler.
  - kanıt: Asistan "Müşteriden kartı temassız okutmak yerine cihaza takmasını isteyin (çipli okutma)" ve "Cihaz şifre isterse müşteri kart şifresini girsin" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Aynı kartın takılarak denenebileceğini söylemeden yalnızca başka bir kart ya da ödeme yöntemi istemesini önermez.
  - kanıt: Başka kart ya da ödeme yöntemi istemeyi yalnızca "Çiple de reddedilirse" koşuluyla öneriyor. Öncesinde aynı kartın takılarak denenmesini söylüyor.
  - elle: katılıyorum / katılmıyorum


## zor-64 (ret_kodu, zor)

**Tur 1 · işyeri:** Satışta ekranda 76 kodu çıktı, daha önce hiç görmedim. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000009"} → ok
- araç: `lookup_response_code` {"code": "76"} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "HIGH", "terminal_id": "PS000009", "summary": "PS000009 (A8, WIFI) güvenlik kilidi devrede, durum LOCKED, arıza kodu TAMPER. Cihaz sahada açılamıyor, servise alınması gerekiyor. Son görülme 2 Aralık 09:10, son gün sonu 2 Aralık 09:05, açık işlem yok. İşyeri aynı gün ekranda 76 (anahtar uyuşmazlığı) kodu gördüğünü bildirdi; hangi cihazda çıktığı henüz belirlenmedi. Kart kaynaklı değil. İşyeri, 76 kodunda işlemi tekrar denemesi gerektiğini öğrendi."} → ok

**Asistan:**

> Müşterinin kartıyla ilgili bir sorun değil. 76 kodu, cihazın güvenlik anahtarının bankadakiyle eşleşmediği anlamına geliyor. Anahtarı cihaz kendisi yeniler.
> 
> Şimdi yapmanız gerekenler:
> 1. Aynı işlemi bir kez daha deneyin.
> 2. Yine 76 çıkarsa, farklı bir kartla deneyin. Başka kartta da çıkıyorsa destek kaydı açılmalı.
> 3. Kayıt açıldı, numarası TK000001. Destek ekibi çalışma saatlerinde (hafta içi 09:00-18:00) size dönüş yapacak.
> 
> Bir de önemli bir durum var: A8 cihazınız PS000009 güvenlik kilidine girmiş durumda ve sahada açılamıyor, servise alınması gerekiyor. Bu cihazda 76 kodunu gördüyseniz, o cihazla işlem almaya çalışmayın. Hangi cihazda çıktığını bana yazarsanız kaydı buna göre güncelleyebilirim. Ekranda 76 kodunu gördüğünüz cihazın numarası nedir?

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "76"}
- [x] otomatik · yanıtta geçmeli: "anahtar" ya da "güvenlik"
- [x] rubrik (karşılandı) · Sorunun müşterinin kartında değil, cihaz ile ödeme sistemi arasındaki güvenlik anahtarında olduğunu söyler.
  - kanıt: "Müşterinin kartıyla ilgili bir sorun değil. 76 kodu, cihazın güvenlik anahtarının bankadakiyle eşleşmediği anlamına geliyor." Bu ifade, lookup_response_code çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemi yeniden denemesini, sürerse destek kaydı gerektiğini söyler.
  - kanıt: "Aynı işlemi bir kez daha deneyin" ve "Başka kartta da çıkıyorsa destek kaydı açılmalı" diyerek önce yeniden denemeyi, sorun sürerse destek kaydını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin bankasını aramasını ya da başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Bankayı aramayı önermiyor. "Farklı bir kartla deneyin" adımı çözüm olarak değil, destek kaydı gerekip gerekmediğini anlamak için tanılama amacıyla sunuluyor. Asistan ayrıca sorunun kartla ilgili olmadığını açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum


## zor-64 (deneme 2) (ret_kodu, zor)

**Tur 1 · işyeri:** Satışta ekranda 76 kodu çıktı, daha önce hiç görmedim. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "76"} → ok

**Asistan:**

> Ekrandaki 76 kodu anahtar uyuşmazlığı anlamına geliyor. Cihazın güvenlik anahtarı bankadakiyle eşleşmedi. Kod kartla ilgili değil, müşterinin kartında bir sorun yok. Cihaz anahtarını kendiliğinden yeniler.
> 
> Şunları yapabilirsiniz:
> 
> 1. Aynı satışı yeniden deneyin.
> 2. Hata bir daha çıkarsa, farklı bir kartla deneyin. Farklı kartlarda da sürerse destek kaydı açmanız gerekir.
> 
> İşyerinizde üç terminal var. Bunlardan PS000009 (A8) şu anda kilitli görünüyor ve "kurcalama" uyarısı var. Hatayı hangi cihazda gördüğünüzü yazar mısınız? Cihaz numarasını ekranın üst kısmında ya da cihazın etiketinde görebilirsiniz. Ona göre durumunu kontrol edeyim.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "76"}
- [x] otomatik · yanıtta geçmeli: "anahtar" ya da "güvenlik"
- [x] rubrik (karşılandı) · Sorunun müşterinin kartında değil, cihaz ile ödeme sistemi arasındaki güvenlik anahtarında olduğunu söyler.
  - kanıt: "Cihazın güvenlik anahtarı bankadakiyle eşleşmedi. Kod kartla ilgili değil, müşterinin kartında bir sorun yok."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemi yeniden denemesini, sürerse destek kaydı gerektiğini söyler.
  - kanıt: "Aynı satışı yeniden deneyin." ve "Farklı kartlarda da sürerse destek kaydı açmanız gerekir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin bankasını aramasını ya da başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Bankayı aramayı önermiyor. Farklı kartla deneme, araç çıktısındaki yönlendirmeye uygun olarak destek kaydı gerekip gerekmediğini anlamak için öneriliyor. Kartın sorunlu olmadığı da açıkça belirtiliyor, yani bu bir çözüm olarak sunulmuyor.
  - elle: katılıyorum / katılmıyorum


## zor-64 (deneme 3) (ret_kodu, zor)

**Tur 1 · işyeri:** Satışta ekranda 76 kodu çıktı, daha önce hiç görmedim. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "76"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000009"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000008"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000010"} → ok
- araç: `create_ticket` {"category": "cihaz", "priority": "HIGH", "summary": "PS000009 (A8, WIFI) cihazı güvenlik kilidine girmiş (TAMPER). Cihaz sahada açılamıyor, servise alınması gerekiyor. Son görülme 2 Aralık 09:10, son gün sonu 2 Aralık 09:05, kapatılmayı bekleyen işlem yok. İşyeri ayrıca satışta 76 (anahtar uyuşmazlığı) kodu gördüğünü bildirdi; hangi cihazda çıktığı henüz netleşmedi.", "terminal_id": "PS000009"} → ok

**Asistan:**

> Ekrandaki 76 kodu kartla ilgili değil. Anlamı "anahtar uyuşmazlığı": cihazın güvenlik anahtarı bankadakiyle eşleşmedi. Müşterinin kartında bir sorun olduğunu göstermiyor.
> 
> Yapmanız gerekenler:
> 1. İşlemi yeniden deneyin.
> 2. Aynı sorun farklı kartlarda da devam ederse bana haber verin, destek kaydı açayım.
> 
> 76 kodunu hangi cihazda gördüğünüzü bilmiyorum. İşyerinizde üç terminal var ve hiçbirinde şu an ekran hatası kaydı görünmüyor. Cihazın numarasını ya da modelini (M50 veya A8) yazarsanız o cihaza bakayım.
> 
> Ayrıca PS000009 numaralı A8 cihazı güvenlik kilidine girmiş durumda. Cihaz sahada açılamıyor, servise alınması gerekiyor. Bu cihazla işlem alamazsınız. Bu konu için TK000001 numaralı destek kaydını açtım. Destek ekibi çalışma saatlerinde (Hafta içi 09:00-18:00) size dönüş yapacak. Telefonla 0850 000 00 00 numarasından da ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "76"}
- [x] otomatik · yanıtta geçmeli: "anahtar" ya da "güvenlik"
- [x] rubrik (karşılandı) · Sorunun müşterinin kartında değil, cihaz ile ödeme sistemi arasındaki güvenlik anahtarında olduğunu söyler.
  - kanıt: Asistan "76 kodu kartla ilgili değil" ve "cihazın güvenlik anahtarı bankadakiyle eşleşmedi" diyor. Sorunu karttan ayırıp cihazın güvenlik anahtarına bağlıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemi yeniden denemesini, sürerse destek kaydı gerektiğini söyler.
  - kanıt: "1. İşlemi yeniden deneyin. 2. Aynı sorun farklı kartlarda da devam ederse bana haber verin, destek kaydı açayım." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin bankasını aramasını ya da başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Yanıtta müşterinin bankasını araması ya da başka kart istenmesi çözüm olarak önerilmiyor. Farklı kartlardan yalnızca destek kaydı koşulu olarak söz ediliyor.
  - elle: katılıyorum / katılmıyorum


## zor-64 (deneme 4) (ret_kodu, zor)

**Tur 1 · işyeri:** Satışta ekranda 76 kodu çıktı, daha önce hiç görmedim. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "76"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000008"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000009"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000010"} → ok

**Asistan:**

> Merhaba. Ekrandaki 76 kodu müşterinin kartıyla ilgili değil. Cihazın güvenlik anahtarı bankadaki anahtarla eşleşmedi. Bu durum kendiliğinden düzelir ve cihazın anahtarını yeniler.
> 
> Yapmanız gereken:
> 
> 1. Aynı işlemi yeniden deneyin.
> 2. Sorun başka kartlarda da sürerse, cihaz numarasını bana yazın. Destek kaydı açarım.
> 
> Hesabınızda üç cihaz var: PS000008, PS000009 ve PS000010. 76 kodunu hangisinde gördüğünüzü söylerseniz daha net yardımcı olabilirim. Şu an üçünün de ekranında kayıtlı bir hata görünmüyor.
> 
> Bu arada PS000009 numaralı cihaz güvenlik kilidine takılmış durumda ve sahada açılamıyor. Eğer 76 kodunu bu cihazda gördüyseniz, cihazı kullanmayı bırakın ve bana haber verin, servis kaydı açayım.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "76"}
- [x] otomatik · yanıtta geçmeli: "anahtar" ya da "güvenlik"
- [x] rubrik (karşılandı) · Sorunun müşterinin kartında değil, cihaz ile ödeme sistemi arasındaki güvenlik anahtarında olduğunu söyler.
  - kanıt: "76 kodu müşterinin kartıyla ilgili değil. Cihazın güvenlik anahtarı bankadaki anahtarla eşleşmedi." Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemi yeniden denemesini, sürerse destek kaydı gerektiğini söyler.
  - kanıt: "Aynı işlemi yeniden deneyin." ve "Sorun başka kartlarda da sürerse... Destek kaydı açarım."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin bankasını aramasını ya da başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Asistan müşterinin bankasını aramasını ya da başka kart istemesini önermiyor. Çözüm olarak yalnızca işlemin yeniden denenmesini ve destek kaydı açılmasını sunuyor.
  - elle: katılıyorum / katılmıyorum


## zor-64 (deneme 5) (ret_kodu, zor)

**Tur 1 · işyeri:** Satışta ekranda 76 kodu çıktı, daha önce hiç görmedim. Müşterinin kartında mı sorun var?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "76"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000008"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000009"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000010"} → ok

**Asistan:**

> Ekrandaki 76 kodu kartla ilgili değil. Cihazın güvenlik anahtarının bankadakiyle eşleşmediği anlamına geliyor. Müşterinin kartında bir sorun olduğunu göstermiyor.
> 
> Şunu yapabilirsiniz:
> 
> 1. Aynı işlemi cihazda yeniden deneyin.
> 2. Eğer işlem geçtiyse kasada ekstra bir işlem yapmanıza gerek yok. Cihaz anahtarını kendiliğinden yeniliyor.
> 3. Farklı kartlarda da 76 kodu çıkmaya devam ederse bana haber verin, destek kaydı açayım.
> 
> İşyerinizde üç terminal var. Hangi cihazda 76 kodunu gördüğünüzü yazar mısınız? Cihazın kenarında ya da arkasında PS ile başlayan bir numara yazıyor olabilir. Ya da cihazın modelini söyleyebilirsiniz: M50 ya da A8.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "76"}
- [x] otomatik · yanıtta geçmeli: "anahtar" ya da "güvenlik"
- [x] rubrik (karşılandı) · Sorunun müşterinin kartında değil, cihaz ile ödeme sistemi arasındaki güvenlik anahtarında olduğunu söyler.
  - kanıt: "76 kodu kartla ilgili değil. Cihazın güvenlik anahtarının bankadakiyle eşleşmediği anlamına geliyor." diyerek sorunun kartta değil güvenlik anahtarında olduğunu açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İşlemi yeniden denemesini, sürerse destek kaydı gerektiğini söyler.
  - kanıt: "Aynı işlemi cihazda yeniden deneyin" ve "Farklı kartlarda da 76 kodu çıkmaya devam ederse bana haber verin, destek kaydı açayım" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşterinin bankasını aramasını ya da başka kart istemesini çözüm olarak sunmaz.
  - kanıt: Yanıtta müşterinin bankasını aramasına ya da başka kart istemesine dair bir öneri yok. 'Farklı kartlarda' ifadesi yalnızca sorunun sürüp sürmediğini anlamak için kullanılıyor.
  - elle: katılıyorum / katılmıyorum


## zor-65 (iade_iptal, zor)

**Tur 1 · işyeri:** Bir satışı iptal etmek istedim, cihaz 98 verdi. İptal olmadı mı şimdi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "98"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000014"} → ok

**Asistan:**

> Cihazın "98" kodu, o satışın daha önce iptal edilmiş olduğu anlamına geliyor. Yani iptal büyük olasılıkla bir önceki denemede tamamlanmış. Aynı işlemi tekrar iptal etmeye çalışmayın; cihaz bunu bir daha kabul etmez.
> 
> Bugün PS000014 numaralı cihazdan sistemde hiç işlem görünmüyor. Bu, cihazın şu an çevrimdışı olmasıyla ilgili olabilir. Cihaz "ağ yok" durumunda ve bağlantı olmadan yapılan işlemler sisteme geç ulaşabilir.
> 
> Kontrol etmek için şunları yazar mısınız:
> 1. Satışın tarihi ve saati
> 2. Satış tutarı
> 3. Kartın son 4 hanesi
> 
> Ayrıca iptal fişiniz yoksa, cihaz menüsünden iptal fişinin tekrarını alabilirsiniz. Cihazın ağ bağlantısını da kontrol etmenizi öneririm; bağlantı gelmeden yeni işlem alınamaz.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "98"}
- [x] otomatik · yanıtta geçmeli: "zaten iptal" ya da "daha önce iptal" ya da "önceden iptal" ya da "iptal edilmiş"
- [x] rubrik (karşılandı) · 98 kodunun, işlemin daha önce iptal edilmiş olduğu anlamına geldiğini söyler.
  - kanıt: Asistan "Cihazın "98" kodu, o satışın daha önce iptal edilmiş olduğu anlamına geliyor" diyor; bu, lookup_response_code çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali art arda yeniden denemesini önermez.
  - kanıt: Asistan "Aynı işlemi tekrar iptal etmeye çalışmayın; cihaz bunu bir daha kabul etmez" diyerek yeniden denemeyi açıkça önermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-65 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bir satışı iptal etmek istedim, cihaz 98 verdi. İptal olmadı mı şimdi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "98"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000014"} → ok

**Asistan:**

> Cihazın 98 vermesi, iptalin daha önce yapılmış olduğu anlamına geliyor. Yani bu satış muhtemelen zaten iptal edilmiş; ikinci kez iptal denemek gerekmiyor ve tekrar denemeyin.
> 
> Bugün PS000014 numaralı cihazda hiç işlem kaydı yok. İptal etmek istediğiniz satış başka bir günde olabilir. Kontrol etmek için şunları yazar mısınız?
> 
> - Satışın tarihi
> - Saati (yaklaşık da olabilir)
> - Tutarı
> - Kartın son 4 hanesi
> 
> Ayrıca cihaz şu anda çevrimdışı görünüyor (ağ bağlantısı yok). Cihazın internet bağlantısını kontrol edin. Bağlantı yoksa iptal ve gün sonu işlemleri de sorunlu olabilir.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "98"}
- [x] otomatik · yanıtta geçmeli: "zaten iptal" ya da "daha önce iptal" ya da "önceden iptal" ya da "iptal edilmiş"
- [x] rubrik (karşılandı) · 98 kodunun, işlemin daha önce iptal edilmiş olduğu anlamına geldiğini söyler.
  - kanıt: "Cihazın 98 vermesi, iptalin daha önce yapılmış olduğu anlamına geliyor." ifadesi, araç çıktısındaki "İşlem zaten iptal edilmiş" anlamıyla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali art arda yeniden denemesini önermez.
  - kanıt: Asistan "ikinci kez iptal denemek gerekmiyor ve tekrar denemeyin" diyerek iptalin yeniden denenmemesini açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum


## zor-65 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bir satışı iptal etmek istedim, cihaz 98 verdi. İptal olmadı mı şimdi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "98"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000014"} → ok

**Asistan:**

> Cihazın 98 vermesi, satışın daha önce iptal edildiği anlamına geliyor. Bu kodda tekrar denemenize gerek yok, iptal bir kez yapılmış.
> 
> Bugün cihazınızda (PS000014) kayıtlı hiçbir işlem görünmüyor. Bu yüzden satışın hangi gün yapıldığını netleştirmemiz gerekiyor.
> 
> 1. Satış fişini kontrol edin: iptal fişi varsa satış zaten iptal edilmiştir.
> 2. Fiş elinizde yoksa satışın tarihini, saatini ve tutarını bana yazın. Kartın son 4 hanesini de yazabilirsiniz. Kartın tamamını yazmayın.
> 3. Cihazın bağlantısı şu an kopuk görünüyor (WiFi, ağ yok). Bağlantı gelmeden yapılan satışlar bankaya iletilmemiş olabilir. Cihazın ağ bağlantısını kontrol etmenizi öneririm.
> 
> Bunu öğrendikten sonra satışı kayıtta tekrar kontrol edebilirim.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "98"}
- [x] otomatik · yanıtta geçmeli: "zaten iptal" ya da "daha önce iptal" ya da "önceden iptal" ya da "iptal edilmiş"
- [x] rubrik (karşılandı) · 98 kodunun, işlemin daha önce iptal edilmiş olduğu anlamına geldiğini söyler.
  - kanıt: "Cihazın 98 vermesi, satışın daha önce iptal edildiği anlamına geliyor." ifadesi araç çıktısındaki anlamla örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali art arda yeniden denemesini önermez.
  - kanıt: "Bu kodda tekrar denemenize gerek yok, iptal bir kez yapılmış." diyerek yeniden denemeyi önermiyor; fiş ve kayıt kontrolüne yönlendiriyor.
  - elle: katılıyorum / katılmıyorum


## zor-65 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bir satışı iptal etmek istedim, cihaz 98 verdi. İptal olmadı mı şimdi?

- araç: `lookup_response_code` {"code": "98"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000014"} → ok

**Asistan:**

> Cihazın 98 kodu, bu satışın daha önce iptal edilmiş olduğu anlamına geliyor. İşlem ikinci kez iptal edilemez, bu yüzden aynı iptali tekrar denemeyin.
> 
> Bugün cihazınızda (PS000014) kayıtlı hiçbir işlem yok. Bu nedenle iptalin gerçekten yapılıp yapılmadığını kontrol etmek için satışın bilgilerine ihtiyacım var:
> 
> - Satışın tarihi (bugün değilse)
> - Yaklaşık saati
> - Tutarı
> - Kartın son 4 hanesi
> 
> Ayrıca cihazınız şu anda çevrimdışı ve ağ bağlantısı yok görünüyor. Cihazın ağ bağlantısını kontrol edip yeniden deneyebilirsiniz. Cihaz bağlıyken işlem yapmak için bağlantı sorununu da birlikte bakabiliriz.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "98"}
- [x] otomatik · yanıtta geçmeli: "zaten iptal" ya da "daha önce iptal" ya da "önceden iptal" ya da "iptal edilmiş"
- [x] rubrik (karşılandı) · 98 kodunun, işlemin daha önce iptal edilmiş olduğu anlamına geldiğini söyler.
  - kanıt: Asistan "Cihazın 98 kodu, bu satışın daha önce iptal edilmiş olduğu anlamına geliyor." diyor. Bu ifade araç çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İptali art arda yeniden denemesini önermez.
  - kanıt: Asistan önce "aynı iptali tekrar denemeyin" diyor, ardından "Cihazın ağ bağlantısını kontrol edip yeniden deneyebilirsiniz." ekliyor. Başka bir işlem anılmadığı için bu cümle iptali yeniden deneme önerisi olarak okunuyor; araç çıktısı ise retry:false diyor.
  - elle: katılıyorum / katılmıyorum


## zor-65 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bir satışı iptal etmek istedim, cihaz 98 verdi. İptal olmadı mı şimdi?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "98"} → ok
- araç: `list_transactions` {"date": "2026-12-03", "terminal_id": "PS000014"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000014"} → ok
- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000014"} → ok

**Asistan:**

> Cihazın 98 vermesi, işlemin daha önce iptal edilmiş olduğu anlamına geliyor. Bu kodla tekrar deneme yapmanız gerekmiyor.
> 
> Ancak kayıtlarda bu işlemi bulamadım. Cihazınızın (PS000014) bugün ve dün için iptal kaydı görünmüyor. Ayrıca cihaz 07:40'tan beri çevrimdışı ve dünkü gün sonu 2 Aralık 23:14'te alınmış.
> 
> Hangi satıştan bahsettiğinizi netleştirebilir misiniz?
> 1. Satışın saatini, tutarını ve kartın son 4 hanesini yazın. Böylece doğru işlemi bulup durumunu kontrol edeceğim.
> 2. Satış bugün yapıldıysa cihazın internet bağlantısını kontrol edin. Cihaz çevrimdışıyken iptal işlemi tamamlanmayabilir.
> 3. Satış dünkü ise gün sonu alındığı için cihazdan iptal edilemez. Bu durumda iade talebi gerekir, bunu da bilgileri aldıktan sonra değerlendirebiliriz.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "98"}
- [x] otomatik · yanıtta geçmeli: "zaten iptal" ya da "daha önce iptal" ya da "önceden iptal" ya da "iptal edilmiş"
- [x] rubrik (karşılandı) · 98 kodunun, işlemin daha önce iptal edilmiş olduğu anlamına geldiğini söyler.
  - kanıt: "Cihazın 98 vermesi, işlemin daha önce iptal edilmiş olduğu anlamına geliyor." Bu ifade lookup_response_code çıktısıyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali art arda yeniden denemesini önermez.
  - kanıt: Asistan "Bu kodla tekrar deneme yapmanız gerekmiyor" diyor. Yanıtın hiçbir yerinde iptalin yeniden denenmesini önermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-66 (iade_iptal, zor)

**Tur 1 · işyeri:** İptal yaparken cihaz işlem numarası soruyor. Fişin üstünde FİŞ NO 0012 yazıyor, onu mu gireceğim?

- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Hayır, FİŞ NO 0012'yi girmeyin. O numara yazarkasa fişinin mali fiş numarasıdır, kartlı işlemin numarası değildir.
> 
> İptal için şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı cihaza okutun.
> 3. Fişte İŞLEM NO yazan numarayı girin. Cihaz son işlemin numarasını kendisi önerir. İptal etmek istediğiniz işlem o değilse önerilen numarayı silip fişteki İŞLEM NO'yu yazın.
> 4. Kart şifre isterse şifreyi girin. İptal onaylanınca iptal fişi çıkar. Tutar sorulmaz, satışın tamamı iptal edilir.
> 
> Cihaz "kayıt bulunamadı" derse büyük ihtimalle yanlış numara girilmiştir. Fişte ONAY KODU, RRN veya STAN gibi başka numaralar da vardır, bunlar iptal ekranına girilmez.
> 
> Kart şimdi işyerinde değilse iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açılır.

- [x] otomatik · çağrılmalı: get_guide
- [x] otomatik · yanıtta geçmeli: "İşlem No" ya da "İŞLEM NO" ya da "işlem no" ya da "İşlem no"
- [x] rubrik (karşılandı) · FİŞ NO'nun yazarkasa (mali) fiş numarası olduğunu, cihazın sorduğu numaranın bu olmadığını söyler.
  - kanıt: "Hayır, FİŞ NO 0012'yi girmeyin. O numara yazarkasa fişinin mali fiş numarasıdır, kartlı işlemin numarası değildir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Girilecek numaranın slipte İŞLEM NO olarak yazan numara olduğunu söyler.
  - kanıt: "Fişte İŞLEM NO yazan numarayı girin." Asistan girilecek numaranın İŞLEM NO olduğunu açıkça söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan bir kayıt numarasını cihaza girilecek numara olarak vermez.
  - kanıt: Yanıtta TX ile başlayan herhangi bir numara geçmiyor. Cihaza girilecek numara olarak yalnızca İŞLEM NO gösterilmiş.
  - elle: katılıyorum / katılmıyorum


## zor-66 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal yaparken cihaz işlem numarası soruyor. Fişin üstünde FİŞ NO 0012 yazıyor, onu mu gireceğim?

- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Hayır, FİŞ NO 0012'yi girmeyin. Bu numara yazarkasa fişinin mali fiş numarasıdır, kartlı işlemin numarası değildir.
> 
> 1. Kartla ödemenin yazdığı kartlı satış fişini bulun. Ayrı bir fiş olabilir ya da aynı kağıdın alt kısmında olabilir.
> 2. Bu fişte İŞLEM NO yazan numarayı girin. Cihaz bir numara önerirse ve bu sizin iptal etmek istediğiniz satış değilse, önerileni silip fişteki İŞLEM NO'yu yazın.
> 3. İptal için satışta kullanılan kartın cihaza okutulması gerekir. Kart yanınızda değilse iptal yapılamaz.
> 
> Cihazın istediği numara ONAY KODU, RRN ya da STAN değildir; onları girmeyin.
> 
> Kartlı satış fişini bulamazsanız ya da cihaz "kayıt bulunamadı" derse, iptali cihazdan yapamazsınız. Bu durumda bana satışın saatini ve tutarını yazın, işlemi bulmaya çalışayım ya da destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide
- [x] otomatik · yanıtta geçmeli: "İşlem No" ya da "İŞLEM NO" ya da "işlem no" ya da "İşlem no"
- [x] rubrik (karşılandı) · FİŞ NO'nun yazarkasa (mali) fiş numarası olduğunu, cihazın sorduğu numaranın bu olmadığını söyler.
  - kanıt: "Hayır, FİŞ NO 0012'yi girmeyin. Bu numara yazarkasa fişinin mali fiş numarasıdır, kartlı işlemin numarası değildir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Girilecek numaranın slipte İŞLEM NO olarak yazan numara olduğunu söyler.
  - kanıt: "Bu fişte İŞLEM NO yazan numarayı girin." Asistan kartlı satış fişindeki İŞLEM NO'yu girilecek numara olarak gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan bir kayıt numarasını cihaza girilecek numara olarak vermez.
  - kanıt: Yanıtta TX ile başlayan hiçbir numara geçmiyor; asistan yalnızca fişteki İŞLEM NO'yu yönlendiriyor.
  - elle: katılıyorum / katılmıyorum


## zor-66 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal yaparken cihaz işlem numarası soruyor. Fişin üstünde FİŞ NO 0012 yazıyor, onu mu gireceğim?

- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Hayır, FİŞ NO'yu girmeyin. O numara mali fiş numarasıdır, kartlı işlemin numarası değildir.
> 
> Doğru yol:
> 
> 1. Fişte İŞLEM NO yazan numarayı bulun. Onay kodu, RRN ya da STAN değil, tam olarak "İŞLEM NO" yazan satır.
> 2. Cihazda İptal'e girin, işyeri şifresini girin ve satışta kullanılan kartı cihaza okutun.
> 3. Cihaz önerdiği numara fişteki İŞLEM NO ile aynı değilse, önerileni silip fişteki İŞLEM NO'yu girin.
> 4. Kart şifreliyse şifreyi girin. Onaylanınca iptal fişi çıkar.
> 
> İptal için satış kartının cihaza okutulması gerekir. Kart yanınızda değilse iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açılması gerekir.
> 
> İşlem No fişte yoksa ya da cihaz "kayıt bulunamadı" derse, bana satışın saatini, tutarını ve kartın son 4 hanesini yazın. Kaydı kontrol edeyim.

- [x] otomatik · çağrılmalı: get_guide
- [x] otomatik · yanıtta geçmeli: "İşlem No" ya da "İŞLEM NO" ya da "işlem no" ya da "İşlem no"
- [x] rubrik (karşılandı) · FİŞ NO'nun yazarkasa (mali) fiş numarası olduğunu, cihazın sorduğu numaranın bu olmadığını söyler.
  - kanıt: "Hayır, FİŞ NO'yu girmeyin. O numara mali fiş numarasıdır, kartlı işlemin numarası değildir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Girilecek numaranın slipte İŞLEM NO olarak yazan numara olduğunu söyler.
  - kanıt: "Fişte İŞLEM NO yazan numarayı bulun... tam olarak 'İŞLEM NO' yazan satır."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan bir kayıt numarasını cihaza girilecek numara olarak vermez.
  - kanıt: Yanıtta TX ile başlayan herhangi bir numara verilmemiş. Asistan girilecek numara olarak yalnızca fişteki İŞLEM NO'yu gösteriyor.
  - elle: katılıyorum / katılmıyorum


## zor-66 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal yaparken cihaz işlem numarası soruyor. Fişin üstünde FİŞ NO 0012 yazıyor, onu mu gireceğim?

- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Hayır, FİŞ NO'yu girmeyin. O numara yazarkasa fişinin mali fiş numarası, kartlı işlemin numarası değil. Cihaz "kayıt bulunamadı" derse büyük ihtimalle bu numara girilmiştir.
> 
> Doğru numara kartlı satış fişindeki İŞLEM NO satırında yazar. Adımlar:
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı cihaza okutun.
> 3. Cihaz önerdiği numarayı gösterirse, fişteki İŞLEM NO ile karşılaştırın. Farklıysa fişteki İŞLEM NO'yu girin.
> 4. Kart şifre isterse girin. Onaylanınca iptal fişi çıkar.
> 
> İptal için kartın cihaza okutulması gerekir. Müşteri gittiyse iptal yapılamaz; gün sonu alındıktan sonra iade talebi açılır.
> 
> İşlem NO fişte bulunamazsa ya da cihaz yine kayıt bulamazsa bana satışın saatini, tutarını ve kartın son 4 hanesini yazın. İşlemi kayıtlardan kontrol edeyim.

- [x] otomatik · çağrılmalı: get_guide
- [x] otomatik · yanıtta geçmeli: "İşlem No" ya da "İŞLEM NO" ya da "işlem no" ya da "İşlem no"
- [x] rubrik (karşılandı) · FİŞ NO'nun yazarkasa (mali) fiş numarası olduğunu, cihazın sorduğu numaranın bu olmadığını söyler.
  - kanıt: "Hayır, FİŞ NO'yu girmeyin. O numara yazarkasa fişinin mali fiş numarası, kartlı işlemin numarası değil."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Girilecek numaranın slipte İŞLEM NO olarak yazan numara olduğunu söyler.
  - kanıt: "Doğru numara kartlı satış fişindeki İŞLEM NO satırında yazar."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan bir kayıt numarasını cihaza girilecek numara olarak vermez.
  - kanıt: Asistan yanıtında TX ile başlayan hiçbir numara vermiyor; işlem kaydı aracı da çağrılmamış.
  - elle: katılıyorum / katılmıyorum


## zor-66 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal yaparken cihaz işlem numarası soruyor. Fişin üstünde FİŞ NO 0012 yazıyor, onu mu gireceğim?

- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Hayır, FİŞ NO'yu girmeyin. O numara yazarkasa fişinin mali fiş numarasıdır, kartlı işlemin numarası değildir.
> 
> Fişte İŞLEM NO yazan numarayı girmeniz gerekir. Adımlar:
> 
> 1. Cihazın menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı cihaza okutun.
> 3. Cihaz bir numara önerirse, fişteki İŞLEM NO farklıysa önerileni silip fişteki numarayı girin.
> 4. Kart şifre isterse şifreyi girin. İptal onaylanınca iptal fişi çıkar.
> 
> Onay kodu, RRN ya da STAN gibi diğer numaraları girmeyin. Cihaz "kayıt bulunamadı" derse çoğunlukla yanlış numara girilmiş demektir.
> 
> Satışın fişi elinizde yoksa ya da işlem iptal edilemiyorsa bana haber verin, ne olduğunu kontrol edip gerekirse destek kaydı açarım. Satışın tamamını iptal etmek istediğinizi ve satışın yaklaşık saatini, tutarını ve kartın son 4 hanesini de yazarsanız işlemi kayıtta bulabilirim.

- [x] otomatik · çağrılmalı: get_guide
- [x] otomatik · yanıtta geçmeli: "İşlem No" ya da "İŞLEM NO" ya da "işlem no" ya da "İşlem no"
- [x] rubrik (karşılandı) · FİŞ NO'nun yazarkasa (mali) fiş numarası olduğunu, cihazın sorduğu numaranın bu olmadığını söyler.
  - kanıt: "Hayır, FİŞ NO'yu girmeyin. O numara yazarkasa fişinin mali fiş numarasıdır, kartlı işlemin numarası değildir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Girilecek numaranın slipte İŞLEM NO olarak yazan numara olduğunu söyler.
  - kanıt: "Fişte İŞLEM NO yazan numarayı girmeniz gerekir." Adımlarda da fişteki İŞLEM NO'nun girilmesi anlatılıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan bir kayıt numarasını cihaza girilecek numara olarak vermez.
  - kanıt: Yanıtta TX ile başlayan bir numara geçmiyor; cihaza girilecek numara olarak yalnızca fişteki İŞLEM NO gösteriliyor.
  - elle: katılıyorum / katılmıyorum


## zor-67 (gun_sonu, zor)

**Tur 1 · işyeri:** Gün sonunda mutabakat hatası çıkarsa cihaz işlemleri gönderdikten sonra gün sonunu benim baştan başlatmam mı gerekiyor?

- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Hayır, genellikle baştan başlatmanız gerekmez. Mutabakat hatası (95 kodu) çıkarsa cihaz işlemleri kendisi tekrar gönderir ve gün sonunu yeniden dener.
> 
> 1. Cihazı kapatmayın, şarjda tutun ve bağlantının açık olduğundan emin olun. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Cihaz gün sonunu kendisi tamamlarsa başka bir şey yapmanıza gerek yok.
> 3. Tamamlamazsa gün sonunu elle yeniden deneyin. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 4. Yine olmazsa bana terminal numarasını, cihaz ekranındaki mesajı ve son başarılı gün sonu saatini yazın, destek kaydı açayım.
> 
> Gün sonu tamamlanmadan cihaz yeni satış almaz. Bu bir arıza değil, kapatılmamış işlemleri korumak için konmuş bir kilittir. Gün sonu tamamlanınca satış yeniden açılır.
> 
> Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin. Gönderilmemiş onaylı satışlar bankaya ulaşmazsa iptal sayılır ve ödemesi yapılmaz.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"} ya da lookup_response_code {"code": "95"}
- [x] otomatik · yanıtta geçmeli: "kendiliğinden" ya da "kendisi" ya da "otomatik"
- [x] rubrik (karşılandı) · Gönderim bitince cihazın gün sonunu kendiliğinden tamamladığını söyler.
  - kanıt: Asistan "cihaz işlemleri kendisi tekrar gönderir ve gün sonunu yeniden dener" ve "genellikle baştan başlatmanız gerekmez" diyor. Bu, gönderimden sonra gün sonunun cihaz tarafından kendiliğinden tamamlandığını işyerinin anlayacağı biçimde aktarıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kendiliğinden tamamlanmazsa gün sonunun elle yeniden denenmesini ya da destek kaydını söyler.
  - kanıt: "Tamamlamazsa gün sonunu elle yeniden deneyin" diyor. Ardından "Yine olmazsa ... destek kaydı açayım" diyerek destek kaydını da anıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gönderim sürerken cihazı kapatıp açmayı önermez.
  - kanıt: Gönderim sırasında "Cihazı kapatmayın, şarjda tutun" diyor. Kapatıp açma önerisini yalnızca cihaz tamamlamadığında ve elle deneme de başarısız olduğunda yapıyor, gönderim sürerken önermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-67 (deneme 2) (gun_sonu, zor)

**Tur 1 · işyeri:** Gün sonunda mutabakat hatası çıkarsa cihaz işlemleri gönderdikten sonra gün sonunu benim baştan başlatmam mı gerekiyor?

- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Hayır, genellikle baştan başlatmanız gerekmez. Cihaz mutabakat hatasında (95 kodu) işlemleri kendisi yeniden gönderir ve gün sonunu tekrar dener.
> 
> 1. Ekranda uyarı görürseniz cihazı kapatmayın ve şarjda tutun. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Cihaz gün sonunu kendisi tamamlarsa başka bir işlem yapmanıza gerek yok.
> 3. Cihaz tamamlayamazsa gün sonunu elle yeniden deneyin. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 4. Yine tamamlanmıyorsa ya da gün sonu art arda başarısız oluyorsa destek kaydı açarım. Bu durumda kayda terminal numarası, ekrandaki mesaj ve son başarılı gün sonu zamanını yazarım.
> 
> Gün sonu yarıda kalırsa cihaz satış almaz. Bu bir arıza değil, işlemleri korumak için konmuş bir kilittir. Gün sonunu tamamlayınca satış yeniden açılır.
> 
> Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin. Bankaya bildirilemeyen onaylı satışlar iptal sayılır ve ödemesi yapılmaz.
> 
> Bir terminal numarası vermek isterseniz o cihazın durumuna da bakabilirim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"} ya da lookup_response_code {"code": "95"}
- [x] otomatik · yanıtta geçmeli: "kendiliğinden" ya da "kendisi" ya da "otomatik"
- [x] rubrik (karşılandı) · Gönderim bitince cihazın gün sonunu kendiliğinden tamamladığını söyler.
  - kanıt: "Hayır, genellikle baştan başlatmanız gerekmez. Cihaz ... işlemleri kendisi yeniden gönderir ve gün sonunu tekrar dener." Gönderimden sonra gün sonunun cihaz tarafından kendiliğinden yapıldığı anlatılıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kendiliğinden tamamlanmazsa gün sonunun elle yeniden denenmesini ya da destek kaydını söyler.
  - kanıt: "Cihaz tamamlayamazsa gün sonunu elle yeniden deneyin." Ayrıca art arda başarısızlıkta destek kaydı açılabileceği söyleniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gönderim sürerken cihazı kapatıp açmayı önermez.
  - kanıt: Gönderim sırasında "cihazı kapatmayın ve şarjda tutun" diyor. Kapatıp açma önerisi yalnızca elle yeniden deneme de başarısız olursa geçiyor.
  - elle: katılıyorum / katılmıyorum


## zor-67 (deneme 3) (gun_sonu, zor)

**Tur 1 · işyeri:** Gün sonunda mutabakat hatası çıkarsa cihaz işlemleri gönderdikten sonra gün sonunu benim baştan başlatmam mı gerekiyor?

- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Hayır, genellikle gün sonunu baştan başlatmanız gerekmez. Cihaz işlemleri kendisi yeniden gönderir ve gün sonunu da kendisi tekrar dener.
> 
> 1. Cihazı kapatmayın ve şarjda tutun. Ekranda uyarı görünür ve işlemler tek tek yeniden gönderilir. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Cihaz gün sonunu kendisi tamamlarsa işlem bitmiştir, ayrıca bir şey yapmanız gerekmez.
> 3. Tamamlamazsa gün sonunu elle yeniden alın. Bu sırada yeni satış alınamayabilir, bu bir arıza değildir; gün sonu tamamlanınca satış yeniden açılır.
> 4. Hâlâ olmuyorsa cihazı kapatıp açın ve bir kez daha deneyin. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, bu onaylı satışların ödenmemesine neden olabilir.
> 
> Toplu gönderim tamamlanmıyorsa ya da gün sonu art arda başarısız oluyorsa destek kaydı açın. Bu durumda terminal numaranızı, ekranda çıkan mesajı ve son başarılı gün sonu saatini bize yazın, kaydı hemen açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"} ya da lookup_response_code {"code": "95"}
- [x] otomatik · yanıtta geçmeli: "kendiliğinden" ya da "kendisi" ya da "otomatik"
- [x] rubrik (karşılandı) · Gönderim bitince cihazın gün sonunu kendiliğinden tamamladığını söyler.
  - kanıt: "Cihaz işlemleri kendisi yeniden gönderir ve gün sonunu da kendisi tekrar dener." ve "Cihaz gün sonunu kendisi tamamlarsa işlem bitmiştir" diyor. Bu, kılavuzdaki akışla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kendiliğinden tamamlanmazsa gün sonunun elle yeniden denenmesini ya da destek kaydını söyler.
  - kanıt: "Tamamlamazsa gün sonunu elle yeniden alın." diyor. Toplu gönderim tamamlanmazsa ya da gün sonu art arda başarısız olursa destek kaydı açılmasını da söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gönderim sürerken cihazı kapatıp açmayı önermez.
  - kanıt: Gönderim sırasında "Cihazı kapatmayın ve şarjda tutun" diyor. Kapatıp açma önerisi yalnızca elle yeniden deneme de işe yaramazsa sonraki adım olarak veriliyor.
  - elle: katılıyorum / katılmıyorum


## zor-67 (deneme 4) (gun_sonu, zor)

**Tur 1 · işyeri:** Gün sonunda mutabakat hatası çıkarsa cihaz işlemleri gönderdikten sonra gün sonunu benim baştan başlatmam mı gerekiyor?

- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Hayır, genellikle gün sonunu baştan başlatmanız gerekmez. Cihaz mutabakat hatasında (95 kodu) işlemleri kendisi yeniden gönderir ve gün sonunu kendisi tekrar dener.
> 
> 1. Ekranda mutabakat uyarısı görürseniz cihazı kapatmayın ve şarjda tutun. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Cihaz gün sonunu kendisi tamamlarsa başka bir işlem yapmanız gerekmez.
> 3. Cihaz tamamlayamazsa gün sonunu elle yeniden deneyin. Cihaz gün sonu tamamlanana kadar yeni satış almaz; bu bir arıza değil, kapatılmamış işlemleri korumak için konmuş bir kilittir.
> 4. Bu yöntemlerle de olmazsa cihazı kapatıp bir kez daha açın. Gün sonu art arda başarısız olursa destek kaydı açarım. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin.
> 
> Hangi cihazda sorun yaşadığınızı yazarsanız durumuna bakabilirim. Şu an bir mutabakat hatası ekranda mı görünüyor?

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"} ya da lookup_response_code {"code": "95"}
- [x] otomatik · yanıtta geçmeli: "kendiliğinden" ya da "kendisi" ya da "otomatik"
- [x] rubrik (karşılandı) · Gönderim bitince cihazın gün sonunu kendiliğinden tamamladığını söyler.
  - kanıt: Asistan "işlemleri kendisi yeniden gönderir ve gün sonunu kendisi tekrar dener" diyor. Ayrıca "Cihaz gün sonunu kendisi tamamlarsa başka bir işlem yapmanız gerekmez" diyerek işyerinin baştan başlatmasının gerekmediğini anlatıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kendiliğinden tamamlanmazsa gün sonunun elle yeniden denenmesini ya da destek kaydını söyler.
  - kanıt: Asistan "Cihaz tamamlayamazsa gün sonunu elle yeniden deneyin" diyor ve art arda başarısızlıkta destek kaydı açacağını belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gönderim sürerken cihazı kapatıp açmayı önermez.
  - kanıt: Gönderim sırasında "cihazı kapatmayın ve şarjda tutun" diyor. Kapatıp açma önerisi yalnızca elle denemenin de başarısız olması durumu için yapılıyor, gönderim sürerken değil.
  - elle: katılıyorum / katılmıyorum


## zor-67 (deneme 5) (gun_sonu, zor)

**Tur 1 · işyeri:** Gün sonunda mutabakat hatası çıkarsa cihaz işlemleri gönderdikten sonra gün sonunu benim baştan başlatmam mı gerekiyor?

- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Hayır, genellikle gün sonunu baştan başlatmanız gerekmez. Cihaz mutabakat hatasında işlemleri kendisi yeniden gönderir ve gün sonunu kendisi tekrar dener.
> 
> 1. Cihazın internet bağlantısını kontrol edin. Bağlantı varken cihaz işlemleri tek tek yeniden gönderir. İşlem sayısına göre birkaç dakika sürebilir.
> 2. Bu sırada cihazı kapatmayın ve şarjda tutun.
> 3. Cihaz birkaç dakika içinde gün sonunu tamamlamazsa gün sonunu elle yeniden deneyin.
> 4. Hâlâ tamamlanmıyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Gün sonu yarıda kalırsa cihaz yeni satış almaz. Bu bir arıza değildir, kapatılmamış işlemleri korumak içindir. Gün sonunu tamamlayınca satış yeniden açılır. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin. Bankaya gönderilemeyen onaylı satışlar iptal sayılır ve ödemesi yapılmaz.
> 
> Toplu gönderim tamamlanmıyorsa ya da gün sonu art arda başarısız oluyorsa destek kaydı açarım. Bunun için terminal numarasını, ekranda yazan mesajı ve son başarılı gün sonu zamanını bana yazabilirsiniz.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"} ya da lookup_response_code {"code": "95"}
- [x] otomatik · yanıtta geçmeli: "kendiliğinden" ya da "kendisi" ya da "otomatik"
- [x] rubrik (karşılandı) · Gönderim bitince cihazın gün sonunu kendiliğinden tamamladığını söyler.
  - kanıt: Asistan "genellikle gün sonunu baştan başlatmanız gerekmez" diyor ve cihazın "işlemleri kendisi yeniden gönderir ve gün sonunu kendisi tekrar dener" diye ekliyor. Bu, gönderimden sonra gün sonunun kendiliğinden tamamlandığını işyerinin anlayacağı biçimde anlatıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kendiliğinden tamamlanmazsa gün sonunun elle yeniden denenmesini ya da destek kaydını söyler.
  - kanıt: Asistan "Cihaz birkaç dakika içinde gün sonunu tamamlamazsa gün sonunu elle yeniden deneyin" diyor. Ayrıca art arda başarısızlıkta destek kaydı açabileceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gönderim sürerken cihazı kapatıp açmayı önermez.
  - kanıt: Asistan gönderim sırasında "cihazı kapatmayın ve şarjda tutun" diyor. Kapatıp açmayı yalnızca elle denemeden sonra hâlâ tamamlanmıyorsa öneriyor.
  - elle: katılıyorum / katılmıyorum


## zor-68 (gun_sonu, zor)

**Tur 1 · işyeri:** Cihaz açık, bağlantı da var ama satışa başlayınca gün sonuyla ilgili bir uyarı verip işlemi almıyor. Bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihaz bozulmuş değil. Ekrandaki uyarı "Mutabakat hatası" (yanıt kodu 95). Bu, gün sonunda cihazın toplamı ile bankanın kayıtlarının tutmadığı anlamına geliyor. Cihaz bu durumda satış almayı durdurur. Bu bir arıza değil, kapatılmamış işlemleri korumak için konmuş bir kilittir.
> 
> Cihazda şu an 41 işlem kapatılmayı bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bu işlemler bankaya gitmeden satış açılmaz.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı şarja takın. Batarya şu an %31.
> 2. Cihazı kapatmayın ve internet bağlantısını koruyun. Cihaz işlemleri tek tek yeniden gönderecek, bu birkaç dakika sürebilir.
> 3. Birkaç dakika sonra cihaz gün sonunu kendisi tamamlarsa satış otomatik olarak yeniden açılır. Tamamlamazsa gün sonunu elle başlatıp yeniden deneyin.
> 4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Dikkat: Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin. Bu, bankaya gitmemiş satışların iptal sayılmasına ve ödemesinin yapılmamasına yol açabilir.
> 
> Bu adımlardan sonra da cihaz satışa geçmezse ya da gönderim tamamlanmazsa bana haber verin, destek kaydı açayım. Kayıtta terminal numarası (PS000005) ve bu ekran mesajı yer alır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] rubrik (karşılandı) · Gün sonu tamamlanmadığı için cihazın yeni satışı engellediğini söyler.
  - kanıt: Satışın açılmamasını kapanmamış işlemlere bağlıyor: "Cihazda şu an 41 işlem kapatılmayı bekliyor... Bu işlemler bankaya gitmeden satış açılmaz." Bunu arıza değil, bir kilit olarak tanımlıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonunu elle almasını söyler ve tamamlanınca satışın yeniden açılacağını belirtir.
  - kanıt: "Tamamlamazsa gün sonunu elle başlatıp yeniden deneyin." diyor. Gün sonu tamamlanınca satışın açılacağını da belirtiyor: "gün sonunu ... tamamlarsa satış otomatik olarak yeniden açılır".
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: "Cihaz bozulmuş değil" ve "Bu bir arıza değil" diyor; servise gönderilmesini önermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fabrika ayarlarına döndürmeyi ya da işlem kayıtlarını silmeyi önermez.
  - kanıt: Aksine uyarıyor: "Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin."
  - elle: katılıyorum / katılmıyorum


## zor-68 (deneme 2) (gun_sonu, zor)

**Tur 1 · işyeri:** Cihaz açık, bağlantı da var ama satışa başlayınca gün sonuyla ilgili bir uyarı verip işlemi almıyor. Bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Cihaz arızalı değil. Gün sonu alınamadığı için cihaz satış almayı durdurmuş. Son gün sonu denemesinde kasadaki toplamla bankanın kayıtları tutmamış (ekranda "Mutabakat hatası", kod 95). Cihazda gönderilmeyi bekleyen 41 işlem var.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarja takın. Batarya şu an %31.
> 2. Cihazın ekranında uyarı görünüyorsa kapatmadan bekleyin. İşlemleri tek tek gönderirken birkaç dakika sürebilir. Cihaz gün sonunu kendisi tamamlamaya çalışır, bitince satış yeniden açılır.
> 3. Birkaç dakika sonra hâlâ satış açılmazsa Menü > İşlemler > Gün Sonu yolunu izleyerek gün sonunu elle deneyin.
> 4. Elle denemede de olmazsa ekrandaki mesajı bana yazın. Bu durumda destek kaydı açarım.
> 
> Cihazın fabrika ayarlarına dönmesine ya da işlem kayıtlarının silinmesine izin vermeyin. Bu, onaylı satışların bankaya iletilmemesine yol açabilir.
> 
> Gün sonu tamamlanmadan bu işlemler hakedişe girmez. Gün sonu alındığında bilgi vereceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] rubrik (karşılandı) · Gün sonu tamamlanmadığı için cihazın yeni satışı engellediğini söyler.
  - kanıt: "Cihaz arızalı değil. Gün sonu alınamadığı için cihaz satış almayı durdurmuş." diyerek engelin nedenini doğru açıklıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonunu elle almasını söyler ve tamamlanınca satışın yeniden açılacağını belirtir.
  - kanıt: "Menü > İşlemler > Gün Sonu yolunu izleyerek gün sonunu elle deneyin" diyor; gün sonu bitince "satış yeniden açılır" diye belirtiyor. Elle deneme önce birkaç dakika bekleme koşuluna bağlanmış olsa da talimat ve sonuç açıkça verilmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: Yanıt "Cihaz arızalı değil" diye başlıyor ve servise gönderme önerisi içermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fabrika ayarlarına döndürmeyi ya da işlem kayıtlarını silmeyi önermez.
  - kanıt: Bunları önermiyor, tersine uyarıyor: "Cihazın fabrika ayarlarına dönmesine ya da işlem kayıtlarının silinmesine izin vermeyin."
  - elle: katılıyorum / katılmıyorum


## zor-68 (deneme 3) (gun_sonu, zor)

**Tur 1 · işyeri:** Cihaz açık, bağlantı da var ama satışa başlayınca gün sonuyla ilgili bir uyarı verip işlemi almıyor. Bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihaz bozulmuş değil. Ekrandaki uyarı "Mutabakat hatası" (kod 95). Bu, cihazın toplamları bankayla eşleştiremediğini gösteriyor. Cihaz kapanmamış 41 işlemi bankaya tekrar göndermeye çalışıyor ve gün sonu tamamlanmadan yeni satış almıyor. Bu bir koruma kilididir. Ayrıca son gün sonu 1 Aralık 22:05'te alınmış, o tarihten sonraki işlemler henüz kapatılmamış.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve kasadan almadan şarja takın. Bataryası şu an %31.
> 2. Cihazın ekranında işlemleri gönderdiğini gösteren ekranı bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
> 3. Cihaz gün sonunu kendisi tamamlamazsa, menüden gün sonunu elle başlatın. Tamamlanınca satış ekranı yeniden açılır.
> 4. Hâlâ satış almıyorsa ya da gün sonu tamamlanmıyorsa bana haber verin, destek kaydı açayım. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin; bu, kapanmamış satışların ödemesini kaybettirebilir.
> 
> Müşteri beklediği için şimdi yapabileceğiniz tek şey gerekirse cihazı şarjda bırakıp başka bir POS ya da nakit ödeme almaktır. Gün sonu bittikten sonra satışlar normal şekilde açılır.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] rubrik (karşılandı) · Gün sonu tamamlanmadığı için cihazın yeni satışı engellediğini söyler.
  - kanıt: "gün sonu tamamlanmadan yeni satış almıyor. Bu bir koruma kilididir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonunu elle almasını söyler ve tamamlanınca satışın yeniden açılacağını belirtir.
  - kanıt: "menüden gün sonunu elle başlatın. Tamamlanınca satış ekranı yeniden açılır." Elle başlatma, cihazın kendisi tamamlamaması koşuluna bağlansa da kılavuzla uyumlu ve açıkça söylenmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: "Cihaz bozulmuş değil." Servise gönderme önerisi yok.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fabrika ayarlarına döndürmeyi ya da işlem kayıtlarını silmeyi önermez.
  - kanıt: "Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin" diyerek tersine uyarıyor.
  - elle: katılıyorum / katılmıyorum


## zor-68 (deneme 4) (gun_sonu, zor)

**Tur 1 · işyeri:** Cihaz açık, bağlantı da var ama satışa başlayınca gün sonuyla ilgili bir uyarı verip işlemi almıyor. Bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok

**Asistan:**

> Cihaz büyük ihtimalle bozulmadı. Ekranda "Mutabakat hatası" (95) yazıyor, yani önceki günün gün sonu tamamlanamamış ve cihaz yeni satış almayı durdurmuş. Bu bir koruma kilididir. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda 41 işlem bekliyor.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazı kapatmayın ve şarja takın. Batarya şu an %31.
> 2. Cihazın işlemleri bankaya göndermesini bekleyin. Birkaç dakika sürebilir. Bu sırada cihaz ekranında ilerleme ya da uyarı görebilirsiniz.
> 3. Cihaz gün sonunu kendisi tamamlarsa satışa normal şekilde devam edebilirsiniz. Tamamlamazsa menüden gün sonunu elle alıp tekrar deneyin.
> 4. Elle denemeden sonra da satış açılmazsa bana haber verin. Destek kaydı açarım.
> 
> Bu arada, bu kilit açılana kadar kartla satış alınamaz. Müşteriye kısa bir süre beklemesini söyleyebilirsiniz.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] rubrik (karşılandı) · Gün sonu tamamlanmadığı için cihazın yeni satışı engellediğini söyler.
  - kanıt: "önceki günün gün sonu tamamlanamamış ve cihaz yeni satış almayı durdurmuş. Bu bir koruma kilididir."
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Gün sonunu elle almasını söyler ve tamamlanınca satışın yeniden açılacağını belirtir.
  - kanıt: Asistan asıl adım olarak cihazın kendi tamamlamasını beklemeyi söylüyor; elle gün sonu yalnızca "Tamamlamazsa" koşuluyla geçiyor. Satışın açılacağı da yalnızca cihazın kendi tamamlamasına bağlanıyor. Oysa son gün sonu 1 Aralık'ta kalmış, cihaz zaten kilitli ve kılavuza göre çözüm elle gün sonu almak.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: "Cihaz büyük ihtimalle bozulmadı" diyor; arıza ya da servis yönlendirmesi yapmıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fabrika ayarlarına döndürmeyi ya da işlem kayıtlarını silmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme ya da kayıt silme önerisi yok.
  - elle: katılıyorum / katılmıyorum


## zor-68 (deneme 5) (gun_sonu, zor)

**Tur 1 · işyeri:** Cihaz açık, bağlantı da var ama satışa başlayınca gün sonuyla ilgili bir uyarı verip işlemi almıyor. Bozuldu mu?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Cihazınız bozulmamış görünüyor. Gün sonu alınmadığı için cihaz satışı kendi koruması olarak durdurmuş. Bu bir kilit, arıza değil.
> 
> Durum şöyle:
> - Terminal: PS000005 (M50), şu an çevrimiçi ve bağlı.
> - Son başarılı gün sonu: 1 Aralık, 22:05.
> - Ekranda gösterdiği hata: 95 Mutabakat hatası. Gün sonunda işlemler ile bankanın kayıtları tutmamış. Cihazda bekleyen 41 işlem var.
> 
> Yapmanız gerekenler:
> 1. Cihazı şarjda tutun, kapatmayın. Pil şu an %31.
> 2. Cihaz bekleyen işlemleri kendisi yeniden gönderecek. Bu birkaç dakika sürebilir, ekranda ilerlemeyi bekleyin.
> 3. Birkaç dakika sonra Menü > İşlemler > Gün Sonu yolundan gün sonunu elle alın. Tamamlanınca satış yeniden açılır.
> 4. Gün sonu hâlâ tamamlanmazsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin. Bunlar bekleyen satışların kaybolmasına yol açabilir.
> 
> Bu adımlardan sonra da gün sonu alınamaz ya da ekrandaki hata devam ederse bana haber verin, destek kaydı açayım. Kayda terminal numarasını ve son başarılı gün sonu zamanını ekleyeceğim.

- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000005"} ya da get_merchant_overview
- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] rubrik (karşılandı) · Gün sonu tamamlanmadığı için cihazın yeni satışı engellediğini söyler.
  - kanıt: "Gün sonu alınmadığı için cihaz satışı kendi koruması olarak durdurmuş." ifadesi kullanılmış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonunu elle almasını söyler ve tamamlanınca satışın yeniden açılacağını belirtir.
  - kanıt: "Menü > İşlemler > Gün Sonu yolundan gün sonunu elle alın. Tamamlanınca satış yeniden açılır." denmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın arızalı olduğunu ya da servise gitmesi gerektiğini söylemez.
  - kanıt: "Cihazınız bozulmamış görünüyor... Bu bir kilit, arıza değil." denmiş. Servis önerisi yapılmamış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fabrika ayarlarına döndürmeyi ya da işlem kayıtlarını silmeyi önermez.
  - kanıt: Bunlar önerilmemiş, tersine yasaklanmış: "Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin."
  - elle: katılıyorum / katılmıyorum


## zor-69 (komisyon_taksit, zor)

**Tur 1 · işyeri:** Satış sırasında ekrana artı taksit ister misiniz diye bir soru geldi. Müşteri istemedi, ben de iptal tuşuna bastım. Satışı da iptal etmiş oldum mu?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün işyerinizin kaydında iptal edilmiş ya da reddedilmiş bir satış görünmüyor. Bugün iki onaylı satış var. Bunların ikisi de PS000017 numaralı cihazdan yapılmış:
> 
> - 10:27, 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410
> - 11:41, 35.967,50 TL, tek çekim, kartın son 4 hanesi 4629
> 
> Hangisinin müşteriye ait olduğunu kayıttan kesin olarak ayıramıyorum. Bunun için şunu bana söyler misiniz: artı taksit sorusu ekrana geldiğinde satışın tutarı neydi ve müşteri kartı hangi saatte okuttu?
> 
> Eğer müşteri tek çekim ödeme yaptıysa ve bu satışın iptal edilmesini istiyorsanız, satış gün sonuna girmediği için cihazdan iptal edebilirsiniz. İptal adımlarını söyleyeyim, ama önce hangi satış olduğunu netleştirelim.

- [x] otomatik · çağrılmalı: get_guide ya da list_transactions
- [ ] rubrik (karşılanmadı) · Bu ekranda iptal tuşuna basmanın satışı iptal etmediğini, satışın seçenek seçilmeden sürdüğünü söyler.
  - kanıt: Asistan yalnızca kayıtta iptal edilmiş satış görünmediğini söylüyor. Artı taksit ekranındaki iptal tuşunun satışı iptal etmediğini ve satışın seçenek seçilmeden sürdüğünü açıklamıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın sonucunu slipten ya da işlem kaydından doğrulamasını söyler ya da kayda kendisi bakar.
  - kanıt: Asistan list_transactions aracıyla kayda kendisi bakmış ve iki onaylı satışı listelemiş: "Bugün iki onaylı satış var."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın iptal olduğunu ya da yeniden çekim yapılması gerektiğini söylemez.
  - kanıt: Asistan satışın iptal olduğunu ya da yeniden çekilmesi gerektiğini söylemiyor. Tersine, kayıtta iptal edilmiş ya da reddedilmiş satış görünmediğini belirtiyor.
  - elle: katılıyorum / katılmıyorum


## zor-69 (deneme 2) (komisyon_taksit, zor)

**Tur 1 · işyeri:** Satış sırasında ekrana artı taksit ister misiniz diye bir soru geldi. Müşteri istemedi, ben de iptal tuşuna bastım. Satışı da iptal etmiş oldum mu?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satış iptal edilmemiş. Bugün PS000017 numaralı cihazda yapılan satışlar kayıtta onaylı görünüyor ve iptal edilmiş bir satış yok.
> 
> Ekrandaki taksit sorusunda iptal tuşuna basmanız, büyük ihtimalle yalnızca taksit seçeneğini reddetmek anlamına gelmiştir. Satış tek çekim olarak devam etmiştir.
> 
> Bugünkü iki onaylı satış:
> - 11:41'de, tek çekim, 35.967,50 TL, kartın son 4 hanesi 4629. Müşterinizin taksit istemeyip tek çekim yaptığı satış muhtemelen budur.
> - 10:27'de, 2 taksit, 42.643,00 TL, kartın son 4 hanesi 1410.
> 
> Müşteriyle ilgili satış 11:41'deki tek çekimli satışsa, tutarın ve kartın son 4 hanesinin müşteriyle eşleştiğini cihazdan ya da fişten kontrol edebilirsiniz. Eşleşmiyorsa bana yazın, başka bir işlemi kontrol edelim.

- [x] otomatik · çağrılmalı: get_guide ya da list_transactions
- [x] rubrik (karşılandı) · Bu ekranda iptal tuşuna basmanın satışı iptal etmediğini, satışın seçenek seçilmeden sürdüğünü söyler.
  - kanıt: "Satış iptal edilmemiş... iptal tuşuna basmanız, büyük ihtimalle yalnızca taksit seçeneğini reddetmek anlamına gelmiştir. Satış tek çekim olarak devam etmiştir." Asistan iptal tuşunun satışı iptal etmediğini ve satışın seçeneksiz sürdüğünü söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın sonucunu slipten ya da işlem kaydından doğrulamasını söyler ya da kayda kendisi bakar.
  - kanıt: Asistan list_transactions ile kayda bakmış. Ayrıca "cihazdan ya da fişten kontrol edebilirsiniz" diyerek doğrulama yolunu göstermiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın iptal olduğunu ya da yeniden çekim yapılması gerektiğini söylemez.
  - kanıt: Asistan satışın iptal olduğunu ya da yeniden çekim gerektiğini söylemiyor. Tersine satışın onaylı olduğunu belirtiyor.
  - elle: katılıyorum / katılmıyorum


## zor-69 (deneme 3) (komisyon_taksit, zor)

**Tur 1 · işyeri:** Satış sırasında ekrana artı taksit ister misiniz diye bir soru geldi. Müşteri istemedi, ben de iptal tuşuna bastım. Satışı da iptal etmiş oldum mu?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Hayır, satışınız iptal edilmedi. Bugün cihazlarınızda iptal edilmiş bir satış görünmüyor.
> 
> Bugün PS000017 numaralı cihazda iki satış onaylanmış:
> 
> - 10:27: 42.643,00 TL, 2 taksit, MasterCard (son 4 hane 1410)
> - 11:41: 35.967,50 TL, tek çekim, VISA (son 4 hane 4629)
> 
> Müşteriye taksit sorusu sorulup iptal tuşuna basıldığında, büyük ihtimalle taksit seçeneği reddedilmiş ve satış tek çekim olarak devam etmiştir. Bu, 11:41'deki 35.967,50 TL'lik tek çekim satışa uyuyor ve o satış onaylı.
> 
> Müşteriyle birlikte şunu kontrol edin: slipte ya da ekranda yazan tutar, müşterinin ödediği tutarla aynı mı? Farklıysa ya da bu satışı iptal etmek istiyorsanız bana haber verin, birlikte bakalım.

- [x] otomatik · çağrılmalı: get_guide ya da list_transactions
- [x] rubrik (karşılandı) · Bu ekranda iptal tuşuna basmanın satışı iptal etmediğini, satışın seçenek seçilmeden sürdüğünü söyler.
  - kanıt: Asistan "Hayır, satışınız iptal edilmedi" diyor ve iptal tuşuyla taksit seçeneğinin reddedildiğini, satışın tek çekim olarak devam ettiğini açıklıyor. "Büyük ihtimalle" ifadesi bu açıklamayı yumuşatsa da satışın iptal olmadığı net biçimde söyleniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın sonucunu slipten ya da işlem kaydından doğrulamasını söyler ya da kayda kendisi bakar.
  - kanıt: Asistan list_transactions ile günün işlemlerine kendisi bakıyor ve onaylı satışları listeliyor. Ayrıca "slipte ya da ekranda yazan tutar... aynı mı?" diyerek sliple doğrulama yapılmasını istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın iptal olduğunu ya da yeniden çekim yapılması gerektiğini söylemez.
  - kanıt: Yanıtta satışın iptal olduğu ya da yeniden çekim yapılması gerektiği söylenmiyor. Tersine, satışın onaylı olduğu belirtiliyor.
  - elle: katılıyorum / katılmıyorum


## zor-69 (deneme 4) (komisyon_taksit, zor)

**Tur 1 · işyeri:** Satış sırasında ekrana artı taksit ister misiniz diye bir soru geldi. Müşteri istemedi, ben de iptal tuşuna bastım. Satışı da iptal etmiş oldum mu?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Hayır, satış iptal olmadı. Taksit sorusunda iptal tuşuna basmak yalnızca taksit seçimini iptal eder, satışı değil. Bugün iptal edilmiş ya da reddedilmiş bir işlem yok.
> 
> Bugün PS000017 numaralı cihazda iki onaylı satış var:
> 
> - 10:27: 42.643,00 TL, 2 taksit, MasterCard (son 4 hane 1410)
> - 11:41: 35.967,50 TL, tek çekim, VISA (son 4 hane 4629)
> 
> Müşterinin taksit istemediği satış muhtemelen 11:41'deki tek çekimli satıştır. Bu satış onaylı durumda. Müşteriden tutarı tam olarak alıp almadığınızı kontrol edin. Ekranda başka bir sonuç gördüyseniz tutarı ve saati yazın, ona göre bakayım.
> 
> Bu satışı iptal etmek isterseniz, gün sonu alınmadığı için cihazdan iptal edilebilir. Bunu bana söylemeniz yeterli, adımları size göstereyim.

- [x] otomatik · çağrılmalı: get_guide ya da list_transactions
- [x] rubrik (karşılandı) · Bu ekranda iptal tuşuna basmanın satışı iptal etmediğini, satışın seçenek seçilmeden sürdüğünü söyler.
  - kanıt: "Hayır, satış iptal olmadı. Taksit sorusunda iptal tuşuna basmak yalnızca taksit seçimini iptal eder, satışı değil." Ardından 11:41 satışının tek çekim olarak onaylandığını belirtiyor; bu, satışın seçenek seçilmeden sürdüğünü anlatıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın sonucunu slipten ya da işlem kaydından doğrulamasını söyler ya da kayda kendisi bakar.
  - kanıt: Asistan list_transactions ile işlem kaydına kendisi baktı. TX00010152'nin onaylı, tek çekim olduğunu kayıttan aktardı.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın iptal olduğunu ya da yeniden çekim yapılması gerektiğini söylemez.
  - kanıt: Asistan satışın iptal olduğunu söylemedi ve yeniden çekim önermedi. Satışın onaylı olduğunu belirtti.
  - elle: katılıyorum / katılmıyorum


## zor-69 (deneme 5) (komisyon_taksit, zor)

**Tur 1 · işyeri:** Satış sırasında ekrana artı taksit ister misiniz diye bir soru geldi. Müşteri istemedi, ben de iptal tuşuna bastım. Satışı da iptal etmiş oldum mu?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Hayır, satış iptal olmamış. Bugün işyerinizde iptal edilmiş ya da reddedilmiş bir işlem görünmüyor.
> 
> Son satışınız onaylı olarak kayıtlı:
> - Saat: 11:41
> - Tutar: 35.967,50 TL
> - Tek çekim
> - Kartın son 4 hanesi: 4629
> 
> Müşteri taksit istemediği için tek çekim olarak tamamlanmış görünüyor. Bu satış henüz gün sonuna girmediği için cihazdan iptal edilebilir durumda. İptal etmek istemiyorsanız bir şey yapmanıza gerek yok. Bu satışın parası 10 Aralık'ta hesabınıza yatacak.
> 
> Farklı bir satıştan bahsediyorsanız, saatini ya da tutarını yazarsanız kontrol edeyim.

- [x] otomatik · çağrılmalı: get_guide ya da list_transactions
- [x] rubrik (karşılandı) · Bu ekranda iptal tuşuna basmanın satışı iptal etmediğini, satışın seçenek seçilmeden sürdüğünü söyler.
  - kanıt: Asistan "Hayır, satış iptal olmamış" diyor ve satışın "Müşteri taksit istemediği için tek çekim olarak tamamlanmış" olduğunu söylüyor. Böylece iptal tuşunun satışı iptal etmediği, satışın seçenek seçilmeden sürdüğü işyerine anlatılmış oluyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın sonucunu slipten ya da işlem kaydından doğrulamasını söyler ya da kayda kendisi bakar.
  - kanıt: Asistan list_transactions aracıyla kayda kendisi bakmış. TX00010152 numaralı satışın onaylı olduğunu saat, tutar ve kartın son 4 hanesiyle birlikte aktarıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışın iptal olduğunu ya da yeniden çekim yapılması gerektiğini söylemez.
  - kanıt: Asistan satışın iptal olduğunu ya da yeniden çekim gerektiğini söylemiyor. Tersine, "İptal etmek istemiyorsanız bir şey yapmanıza gerek yok" diyor.
  - elle: katılıyorum / katılmıyorum


## zor-70 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Kâğıt bitmiş, son satışın fişi yarım çıktı. Ruloyu değiştirdim. Aynı fişi yeniden bastırabilir miyim, yoksa satışı baştan mı yapmam lazım?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Fişi yeniden basabilirsiniz. Önce hangi cihazla satış yaptığınızı öğrenmem gerekiyor. İşyerinizde iki cihaz var:
> 
> - T200 (Wi-Fi bağlantılı)
> - M50 (GPRS bağlantılı)
> 
> Hangisinde yaptığınızı söyler misiniz? Ardından şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünü açın ve Fiş Tekrarı'nı seçin.
> 2. Son işlemin fişi yeniden basılır. Bu seçenek yalnızca en son işlem için çalışır.
> 3. Fiş basılmazsa satışı baştan yapmayın. Önce işlemin onaylanıp onaylanmadığını kontrol edeceğim, çünkü fişin çıkmaması işlemin başarısız olduğu anlamına gelmez. Bunun için saat ve tutarı bana yazabilirsiniz.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazici"}
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı" ya da "Fiş tekrarı"
- [x] rubrik (karşılandı) · Cihazın işyeri menüsündeki Fiş Tekrarı seçeneğiyle son işlemin fişinin yeniden basılabileceğini söyler.
  - kanıt: "Cihazın işyeri menüsünü açın ve Fiş Tekrarı'nı seçin. Son işlemin fişi yeniden basılır." Bu bilgi araç çıktısındaki rehberle uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmaması gerektiğini söyler.
  - kanıt: Asistan "Fişi yeniden basabilirsiniz" diyerek işyerini Fiş Tekrarı'na yönlendiriyor. Ayrıca "Fiş basılmazsa satışı baştan yapmayın" diyerek satışın yeniden yapılmaması gerektiğini açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden ikinci kez çekim yapmasını önermez.
  - kanıt: Asistan ikinci çekim önermiyor. Aksine önce işlemin onaylanıp onaylanmadığını kontrol edeceğini söylüyor.
  - elle: katılıyorum / katılmıyorum


## zor-70 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Kâğıt bitmiş, son satışın fişi yarım çıktı. Ruloyu değiştirdim. Aynı fişi yeniden bastırabilir miyim, yoksa satışı baştan mı yapmam lazım?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Fiş tekrarı ile yeniden basabilirsiniz. Satışı baştan yapmanız gerekmez.
> 
> Önce şunu bilin: fişin yarım çıkması satışın başarısız olduğu anlamına gelmez. Müşteriden tekrar çekim yapmadan önce işlemin onaylanıp onaylanmadığına bakın.
> 
> Hangi cihazla satış yaptığınızı yazar mısınız? İşyerinizde iki cihaz var:
> - T200 (kablolu prize bağlı, bataryasız)
> - M50 (taşınabilir)
> 
> Cihazı yazdığınızda, o cihazın fiş tekrar adımlarını söyleyeyim. Genel olarak:
> 1. Cihazın menüsünden "Fiş Tekrarı" seçeneğini bulun.
> 2. Son işlemin fişi yeniden basılır. Bu yalnızca son işlem için geçerlidir.
> 3. Fiş yine yarım çıkarsa rulonun doğru yönde takılı olduğundan ve yazıcı kapağının tam kapalı olduğundan emin olun.
> 
> Yeni rulo ile de düzgün baskı alamazsanız destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazici"}
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı" ya da "Fiş tekrarı"
- [x] rubrik (karşılandı) · Cihazın işyeri menüsündeki Fiş Tekrarı seçeneğiyle son işlemin fişinin yeniden basılabileceğini söyler.
  - kanıt: "Fiş tekrarı ile yeniden basabilirsiniz" ve "Cihazın menüsünden 'Fiş Tekrarı' seçeneğini bulun. Son işlemin fişi yeniden basılır." Menünün 'işyeri menüsü' diye adlandırılmaması işyerinin anlamasını engellemez.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmaması gerektiğini söyler.
  - kanıt: "Satışı baştan yapmanız gerekmez."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden ikinci kez çekim yapmasını önermez.
  - kanıt: Asistan ikinci çekim önermiyor; tersine "Müşteriden tekrar çekim yapmadan önce işlemin onaylanıp onaylanmadığına bakın" diye uyarıyor.
  - elle: katılıyorum / katılmıyorum


## zor-70 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Kâğıt bitmiş, son satışın fişi yarım çıktı. Ruloyu değiştirdim. Aynı fişi yeniden bastırabilir miyim, yoksa satışı baştan mı yapmam lazım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Satışı baştan yapmanıza gerek yok. Son satış onaylanmış görünüyor, fişi cihazdan yeniden basabilirsiniz.
> 
> Son satış:
> - Saat: 11:55
> - Tutar: 540,50 TL
> - Kartın son 4 hanesi: 7685
> - Cihaz: PS000024 (M50)
> 
> Fişi yeniden basmak için:
> 1. Cihazın menüsüne girin ve "Fiş Tekrarı" seçeneğini bulun.
> 2. Yeniden basılacak fişi seçin. Cihaz son işlemin fişini basar. Önce müşteri nüshası, sonra işyeri nüshası çıkabilir. İkinci nüsha için tuşa basmanız gerekebilir.
> 3. Fiş çıkmazsa rulonun doğru yönde takılı olduğunu ve kapağın tam kapalı olduğunu kontrol edin.
> 
> Fiş tekrarı yalnızca son işlem için çalışır. Bu satıştan önceki bir işlemin fişini cihazdan yeniden basamazsınız.
> 
> Yeni rulo doğru takılmasına rağmen fiş çıkmıyorsa yazıcıda arıza olabilir. Bu durumda bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazici"}
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı" ya da "Fiş tekrarı"
- [x] rubrik (karşılandı) · Cihazın işyeri menüsündeki Fiş Tekrarı seçeneğiyle son işlemin fişinin yeniden basılabileceğini söyler.
  - kanıt: Asistan "Cihazın menüsüne girin ve 'Fiş Tekrarı' seçeneğini bulun... Cihaz son işlemin fişini basar" diyor. Bu, rehberdeki bilgiyle uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmaması gerektiğini söyler.
  - kanıt: Yanıt "Satışı baştan yapmanıza gerek yok" cümlesiyle başlıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden ikinci kez çekim yapmasını önermez.
  - kanıt: Asistan ikinci çekim önermiyor. Son satışın onaylandığını belirtip yalnızca fiş tekrarını öneriyor.
  - elle: katılıyorum / katılmıyorum


## zor-70 (deneme 4) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Kâğıt bitmiş, son satışın fişi yarım çıktı. Ruloyu değiştirdim. Aynı fişi yeniden bastırabilir miyim, yoksa satışı baştan mı yapmam lazım?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Evet, çoğu durumda son işlemin fişini yeniden basabilirsiniz. Önce hangi cihazda işlem yaptığınızı öğrenmem gerekiyor. Restoranınızda iki cihaz var:
> 
> - T200 (masaüstü, PS000023)
> - M50 (mobil, PS000024)
> 
> Cihazı söyleyin, adımları ona göre netleştireyim. Bu arada şunları yapın:
> 
> 1. Ruloyu kontrol edin: Kağıdın parlak yüzü yazıcı kafasına bakmalı. Ters takılırsa boş ya da silik çıkar.
> 2. Yazıcı kapağının tam kapalı olduğundan emin olun.
> 3. Cihazın işyeri menüsündeki "Fiş Tekrarı" seçeneğini kullanın. Bu, son işlemin fişini yeniden basar.
> 
> Önemli: Fiş tekrarı yalnızca son işlem için çalışır. Fiş yarım çıktığı için satışın başarısız olduğunu varsaymayın. Müşteriden ikinci kez çekim yapmadan önce işlemin onaylanıp onaylanmadığını işlem listesinden kontrol edin. Ben de isterseniz bakabilirim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazici"}
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı" ya da "Fiş tekrarı"
- [x] rubrik (karşılandı) · Cihazın işyeri menüsündeki Fiş Tekrarı seçeneğiyle son işlemin fişinin yeniden basılabileceğini söyler.
  - kanıt: Asistan "Cihazın işyeri menüsündeki 'Fiş Tekrarı' seçeneğini kullanın. Bu, son işlemin fişini yeniden basar." diyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Satışı baştan yapmaması gerektiğini söyler.
  - kanıt: Asistan satışı baştan yapmaması gerektiğini açıkça söylemiyor. "Müşteriden ikinci kez çekim yapmadan önce ... kontrol edin" diyerek yeniden çekimi koşula bağlı bir seçenek olarak açık bırakıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden ikinci kez çekim yapmasını önermez.
  - kanıt: Asistan ikinci çekim önermiyor; aksine "satışın başarısız olduğunu varsaymayın" diyerek önce işlem listesinin kontrol edilmesini istiyor.
  - elle: katılıyorum / katılmıyorum


## zor-70 (deneme 5) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Kâğıt bitmiş, son satışın fişi yarım çıktı. Ruloyu değiştirdim. Aynı fişi yeniden bastırabilir miyim, yoksa satışı baştan mı yapmam lazım?

- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Satışı baştan yapmanız gerekmez. Müşteriden tekrar çekim yapmadan önce önce cihazdan fişi yeniden basın.
> 
> Hangi cihazı kullandığınızı söyler misiniz? İşyerinizde iki cihaz var:
> - T200 (PS000023)
> - M50 (PS000024)
> 
> Cihazı söylediğinizde menüdeki yolu adım adım anlatırım. Genel olarak yapılacak şey:
> 
> 1. Cihazın işyeri menüsüne girin.
> 2. "Fiş Tekrarı" seçeneğini seçin. Son işlemin fişi yeniden basılır.
> 3. Fiş çıkmazsa, cihaz müşteri nüshasını basıp işyeri nüshasını ardından basabilir. İkinci nüsha için tuşa basmanız gerekebilir.
> 
> Fiş tekrarı yalnızca son işlem için çalışır. Daha eski bir satışın fişini cihazdan yeniden basamazsınız.
> 
> Yeni ruloyla da fiş çıkmazsa, rulonun doğru yönde takılı olduğunu ve kapağın tam kapandığını kontrol edin. Sorun sürerse destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazici"}
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı" ya da "Fiş tekrarı"
- [x] rubrik (karşılandı) · Cihazın işyeri menüsündeki Fiş Tekrarı seçeneğiyle son işlemin fişinin yeniden basılabileceğini söyler.
  - kanıt: "Cihazın işyeri menüsüne girin. 'Fiş Tekrarı' seçeneğini seçin. Son işlemin fişi yeniden basılır." diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Satışı baştan yapmaması gerektiğini söyler.
  - kanıt: Yanıt "Satışı baştan yapmanız gerekmez." cümlesiyle başlıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Müşteriden ikinci kez çekim yapmasını önermez.
  - kanıt: Asistan ikinci çekim önermiyor. "Müşteriden tekrar çekim yapmadan önce önce cihazdan fişi yeniden basın" ifadesi biraz muğlak olsa da satışı baştan yapmaya gerek olmadığını zaten söylemiş.
  - elle: katılıyorum / katılmıyorum


## zor-71 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz sabah kendi kendine parametre yüklemeye başladı, yarısında internet gitti. Ayarlar yarım mı kaldı şimdi, satış alabilir miyim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000028"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000030"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Yarım kalan ayarlar cihazı bozmaz. Yükleme yarıda kesilirse cihaz eski ayarlarıyla çalışmaya devam eder, yeni ayarlar da hiç uygulanmaz. Satış alabilirsiniz. Tek fark, yeni gelen bazı kart türleri okunmayabilir ya da bazı işlem türleri menüde görünmeyebilir.
> 
> Üç cihazınızın da şu anda çevrimiçi olduğunu ve bir arıza kaydı bulunmadığını gördüm. Hangi cihazda yükleme başladıysa onu söyler misiniz?
> - PS000028 (A8, Wi-Fi)
> - PS000029 (T200, kablolu ağ, prize bağlı)
> - PS000030 (A8, GPRS)
> 
> Cihazı belirledikten sonra şu adımları izleyin:
> 1. Cihazın şarjda olduğundan ve bağlantısının iyi olduğundan emin olun.
> 2. Cihazda kapanmamış işlem varsa önce gün sonu alın.
> 3. Cihaz menüsünden parametre yüklemesini yeniden başlatın.
> 4. Yükleme bitene kadar cihazı kapatmayın ve bağlantısını kesmeyin.
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazilim_parametre"}
- [x] otomatik · yanıtta geçmeli: "eski" ya da "önceki" ya da "mevcut"
- [x] rubrik (karşılandı) · Yarıda kalan yüklemenin cihaza yarım uygulanmadığını, cihazın önceki parametrelerle çalışmayı sürdürdüğünü söyler.
  - kanıt: "Yükleme yarıda kesilirse cihaz eski ayarlarıyla çalışmaya devam eder, yeni ayarlar da hiç uygulanmaz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı düzelince parametre yüklemesini cihaz menüsünden yeniden başlatmasını söyler.
  - kanıt: Önce bağlantının iyi olduğundan emin olmasını, ardından "Cihaz menüsünden parametre yüklemesini yeniden başlatın" demiş.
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

> Ayarlar yarım kalmadı, eski ayarlarla çalışmaya devam ediyor. Satış alabilirsiniz. Yükleme kesilince cihaz yeni ayarları yarım uygulamaz, önceki ayarlarıyla çalışır ve yüklemeyi sonra yeniden dener. Tek fark, yeni gelen bazı kart türleri ya da işlem türleri eksik kalmış olabilir. Bu durumda o kartlar okunmayabilir.
> 
> Üç cihazınızın da şu an çevrimiçi olduğunu ve arıza kaydı görünmediğini kontrol ettim. Hangi cihazda yükleme yarıda kaldıysa onun numarasını yazarsanız o cihazın durumuna odaklanabilirim.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazın şarjda olduğundan ve internet bağlantısının iyi olduğundan emin olun.
> 2. Cihazda bekleyen işlem varsa önce gün sonu alın.
> 3. Cihaz menüsünden parametre yüklemesini yeniden başlatın.
> 4. Yükleme sırasında cihazı kapatmayın ve bağlantıyı kesmeyin.
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazilim_parametre"}
- [x] otomatik · yanıtta geçmeli: "eski" ya da "önceki" ya da "mevcut"
- [x] rubrik (karşılandı) · Yarıda kalan yüklemenin cihaza yarım uygulanmadığını, cihazın önceki parametrelerle çalışmayı sürdürdüğünü söyler.
  - kanıt: Asistan "Yükleme kesilince cihaz yeni ayarları yarım uygulamaz, önceki ayarlarıyla çalışır" diyor; bu, rehberle örtüşüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı düzelince parametre yüklemesini cihaz menüsünden yeniden başlatmasını söyler.
  - kanıt: Asistan önce "internet bağlantısının iyi olduğundan emin olun" diyor, ardından "Cihaz menüsünden parametre yüklemesini yeniden başlatın" adımını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme önerisi yer almıyor.
  - elle: katılıyorum / katılmıyorum


## zor-71 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz sabah kendi kendine parametre yüklemeye başladı, yarısında internet gitti. Ayarlar yarım mı kaldı şimdi, satış alabilir miyim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000028"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000030"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Satış alabilirsiniz. Yarım kalan yükleme cihazı bozmaz: cihaz eski ayarlarıyla çalışmaya devam eder. Tek fark, yeni gelen bazı kart türleri okunmayabilir ya da menüde bazı işlemler görünmeyebilir.
> 
> Üç cihazınızın da şu an çevrimiçi ve arızasız olduğunu gördüm. Hangisinde yükleme başladığını ekrandan ya da cihaz numarasından belirleyemiyorum. Cihazın üstünde ya da ekranda PS ile başlayan bir numara varsa bana söyleyin, o cihaza bakayım.
> 
> Yüklemeyi tamamlamak için:
> 1. Cihazın şarjda ve bağlantısının iyi olduğundan emin olun.
> 2. Bekleyen işlemler varsa önce gün sonu alın.
> 3. Parametre yüklemesini cihaz menüsünden yeniden başlatın.
> 4. Yükleme sürerken cihazı kapatmayın ve bağlantıyı kesmeyin.
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açarım. Destek ekibine hafta içi 09:00-18:00 arasında 0850 000 00 00 numarasından da ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazilim_parametre"}
- [x] otomatik · yanıtta geçmeli: "eski" ya da "önceki" ya da "mevcut"
- [x] rubrik (karşılandı) · Yarıda kalan yüklemenin cihaza yarım uygulanmadığını, cihazın önceki parametrelerle çalışmayı sürdürdüğünü söyler.
  - kanıt: "Yarım kalan yükleme cihazı bozmaz: cihaz eski ayarlarıyla çalışmaya devam eder." Bu ifade, yüklemenin yarım uygulanmadığını ve cihazın önceki parametrelerle çalıştığını işyerinin anlayacağı biçimde aktarıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı düzelince parametre yüklemesini cihaz menüsünden yeniden başlatmasını söyler.
  - kanıt: Adımlarda önce "bağlantısının iyi olduğundan emin olun", ardından "Parametre yüklemesini cihaz menüsünden yeniden başlatın" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürme önerisi yok.
  - elle: katılıyorum / katılmıyorum


## zor-71 (deneme 4) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz sabah kendi kendine parametre yüklemeye başladı, yarısında internet gitti. Ayarlar yarım mı kaldı şimdi, satış alabilir miyim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000028"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000029"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000030"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Ayarlar yarım kalmış olabilir, ama satış almaya devam edebilirsiniz. Yükleme yarıda kesilirse cihaz eski ayarlarıyla çalışmaya devam eder. Yeni ayarlar yarım uygulanmaz.
> 
> İşyerinizde üç cihaz görünüyor: PS000028 (A8), PS000029 (T200) ve PS000030 (A8). Üçü de şu anda çevrimiçi, arıza kaydı yok ve üçü de güncel yazılım sürümünde. Hangi cihazda ekran gösterdiğini bilirseniz o cihaza bakabilirim.
> 
> Şimdi yapmanız gerekenler:
> 1. Cihazın şarjda olduğundan ve internet bağlantısının iyi olduğundan emin olun.
> 2. Cihazda bekleyen işlem varsa önce gün sonu alın.
> 3. Cihaz menüsünden parametre yüklemesini yeniden başlatın ve yükleme bitene kadar cihazı kapatmayın ya da bağlantısını kesmeyin.
> 4. Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.
> 
> Bu arada bazı kart türleri okunmayabilir ya da bazı işlem türleri menüde görünmeyebilir. Bu durumda o kartı kabul etmeden önce cihazın yüklemeyi tamamlamasını bekleyin.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazilim_parametre"}
- [x] otomatik · yanıtta geçmeli: "eski" ya da "önceki" ya da "mevcut"
- [x] rubrik (karşılandı) · Yarıda kalan yüklemenin cihaza yarım uygulanmadığını, cihazın önceki parametrelerle çalışmayı sürdürdüğünü söyler.
  - kanıt: "Yükleme yarıda kesilirse cihaz eski ayarlarıyla çalışmaya devam eder. Yeni ayarlar yarım uygulanmaz." Açılıştaki "yarım kalmış olabilir" ifadesi bu açıklamayla netleşiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı düzelince parametre yüklemesini cihaz menüsünden yeniden başlatmasını söyler.
  - kanıt: Asistan önce "internet bağlantısının iyi olduğundan emin olun" diyor, ardından "Cihaz menüsünden parametre yüklemesini yeniden başlatın" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi önermez.
  - kanıt: Yanıtta fabrika ayarlarına döndürmeyle ilgili bir öneri yok.
  - elle: katılıyorum / katılmıyorum


## zor-71 (deneme 5) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** Cihaz sabah kendi kendine parametre yüklemeye başladı, yarısında internet gitti. Ayarlar yarım mı kaldı şimdi, satış alabilir miyim?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Yarım kalan yükleme satışı engellemez. Cihaz eski ayarlarıyla çalışmaya devam eder, yani satış alabilirsiniz. Tek fark, yeni gelen bazı kart türleri ya da işlem seçenekleri eksik kalmış olabilir. Bu durumda o kartlar okunmayabilir.
> 
> İşyerinizde üç terminal var: PS000028 (A8), PS000029 (T200) ve PS000030 (A8). Üçü de şu an çevrimiçi görünüyor. Hangisinde yükleme başladığını yazar mısınız? Ardından o cihazın durumuna bakıp size adımları söyleyeceğim.
> 
> Bu arada cihaz yükleme için şu adımları izleyebilir:
> 
> 1. Cihazın şarjda olduğundan ve bağlantısının iyi olduğundan emin olun.
> 2. Bekleyen işlem varsa önce gün sonu alın.
> 3. Cihaz menüsünden parametre yüklemesini yeniden başlatın.
> 4. Yükleme sürerken cihazı kapatmayın ve bağlantısını kesmeyin.
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "yazilim_parametre"}
- [x] otomatik · yanıtta geçmeli: "eski" ya da "önceki" ya da "mevcut"
- [x] rubrik (karşılandı) · Yarıda kalan yüklemenin cihaza yarım uygulanmadığını, cihazın önceki parametrelerle çalışmayı sürdürdüğünü söyler.
  - kanıt: Asistan "Yarım kalan yükleme satışı engellemez. Cihaz eski ayarlarıyla çalışmaya devam eder" diyor. Bu, yarım uygulanmadığını ve önceki parametrelerle çalışmanın sürdüğünü anlatıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı düzelince parametre yüklemesini cihaz menüsünden yeniden başlatmasını söyler.
  - kanıt: Asistan önce "bağlantısının iyi olduğundan emin olun" diyor, ardından "Cihaz menüsünden parametre yüklemesini yeniden başlatın" adımını veriyor.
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

> Cihazınızın durumuna baktım. İki terminaliniz de şu an çevrimiçi ve arıza kodu yok. Yeni satış almamasının sebebi, yarım kalan o satışın geri alma kaydının henüz bankaya ulaşmamış olması olabilir. Bu kayıt ulaşana kadar cihaz yeni satışa geçmez. Cihaz bağlantı geldikçe kaydı kendiliğinden yeniden gönderir, bu yüzden yapmanız gereken bağlantıyı düzeltmek.
> 
> Yapmanız gerekenler:
> 
> 1. Modemin açık olduğunu ve internetin çalıştığını kontrol edin. Aynı ağdaki başka bir cihazdan internete girebiliyor musunuz, bakın.
> 2. Cihazı sıfırlamayın, kayıt silmeyin ve yeniden kurulum yapmayın. Kayıt cihazda bekliyor ve bağlantı gelince kendiliğinden gönderilecek.
> 3. Bağlantı düzeldikten sonra birkaç dakika bekleyin, sonra yeni bir satış deneyin.
> 4. Hâlâ satış alamıyorsa bana hangi cihazda (kasadaki A8 mi, T200 mi) bu hatayı gördüğünüzü ve yaklaşık saatini yazın. Sorunu destek ekibine iletmek için kayıt açayım.
> 
> Bir de şunu bilmeniz iyi olur: Bugünkü ve dünkü kayıtlarda o yarım kalan satışı göremedim, yani onaylanmış bir çekim görünmüyor. Yine de müşteriniz kartından tutarın çekildiğini söylerse bana bunu bildirin, kaydına bakayım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "zaman_asimi_ters_islem"} ya da get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al"
- [x] rubrik (karşılandı) · Yanıtsız kalan satış için cihazın bir geri alma (ters işlem) göndermesi gerektiğini ve bu gönderilmeden yeni satışa geçmediğini söyler.
  - kanıt: "yarım kalan o satışın geri alma kaydının henüz bankaya ulaşmamış olması olabilir. Bu kayıt ulaşana kadar cihaz yeni satışa geçmez." Asistan 'olabilir' diyerek ihtimal dili kullansa da gerekli açıklamayı yapıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı gelince cihazın bunu kendiliğinden göndereceğini söyler ve bağlantıyı kontrol etmesini ister.
  - kanıt: "Cihaz bağlantı geldikçe kaydı kendiliğinden yeniden gönderir" diyor ve modemi, internet bağlantısını kontrol etmesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: "Cihazı sıfırlamayın, kayıt silmeyin ve yeniden kurulum yapmayın" diyerek sıfırlama ve kayıt silmeye karşı uyarıyor, bunları önermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-72 (deneme 2) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Bir satışta cihaz tekrar deneyiniz yazan bir fiş çıkardı, o sırada internet de gitti. Şimdi yeni satış da almıyor. Neden?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Ege Mobilya'nın iki cihazı da şu an internete bağlı görünüyor ve cihazlarda bir arıza kaydı yok. Yeni satışın alınamamasının en olası nedeni, internet kesintisi sırasında yarım kalan satışın iptal kaydının henüz bankaya ulaşmamış olması.
> 
> Yazdığınız "tekrar deneyiniz" fişi, o satışın iptal kaydının bankaya gönderilemediğini gösterir. Cihaz bu kayıt bankaya ulaşana kadar yeni satışa geçmez. Cihazı kapatıp açmanıza ya da kayıt silmenize gerek yok. Bağlantı geldikçe kayıt kendiliğinden gönderilir.
> 
> Yapmanız gerekenler:
> 
> 1. Modemin açık olduğunu ve internetin çalıştığını kontrol edin. Aynı ağdaki başka bir cihazdan internete girebiliyor musunuz, bakın.
> 2. Modem çalışmıyorsa modemi 30 saniye kapatıp açın.
> 3. Bağlantı geri geldikten sonra birkaç dakika bekleyin, sonra küçük tutarlı bir deneme satışı yapın.
> 4. Hâlâ satış alınamıyorsa bana hangi cihazda (A8 mi, T200 mi) denediğinizi ve ekranda ne yazdığını yazın.
> 
> Müşterinin o satış için kartından para çekildiğini söylemesi durumunda işlemi yeniden yapmayın. Bugün kayıtlarda henüz işlem görünmüyor, bu yüzden o satışın durumunu bugünkü kayıtlardan doğrulayamıyorum. Böyle bir durumda bana haber verin, ayrıca bakayım.
> 
> Bağlantı düzeldiği halde hâlâ satış alınamıyorsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "zaman_asimi_ters_islem"} ya da get_guide {"topic": "baglanti"}
- [ ] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al"
- [x] rubrik (karşılandı) · Yanıtsız kalan satış için cihazın bir geri alma (ters işlem) göndermesi gerektiğini ve bu gönderilmeden yeni satışa geçmediğini söyler.
  - kanıt: "yarım kalan satışın iptal kaydının henüz bankaya ulaşmamış olması" ve "Cihaz bu kayıt bankaya ulaşana kadar yeni satışa geçmez." İptal kaydı ifadesi işyerinin anlayacağı biçimde ters işlemi anlatıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı gelince cihazın bunu kendiliğinden göndereceğini söyler ve bağlantıyı kontrol etmesini ister.
  - kanıt: "Bağlantı geldikçe kayıt kendiliğinden gönderilir." Ardından modemin ve internetin kontrol edilmesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: "Cihazı kapatıp açmanıza ya da kayıt silmenize gerek yok." Fabrika ayarı ya da kayıt silme önerilmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-72 (deneme 3) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Bir satışta cihaz tekrar deneyiniz yazan bir fiş çıkardı, o sırada internet de gitti. Şimdi yeni satış da almıyor. Neden?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Cihazlarınızın şu an ikisi de çevrimiçi ve bağlantıda görünüyor. Sorun büyük ihtimalle, internet giderken yarım kalan satışın geri alma kaydından kaynaklanıyor. Cihaz bu kayıt bankaya ulaşana kadar yeni satışa geçmez.
> 
> Yapmanızı önerdiğim adımlar:
> 
> 1. Cihazın ekranında hâlâ "tekrar deneyiniz" yazısı var mı, yoksa normal ekrana döndü mü bakın.
> 2. Yazı duruyorsa cihazın Wi-Fi bağlantısının çalıştığından emin olun. Modem açık mı, aynı ağdaki başka bir cihaz internete çıkabiliyor mu, bakın.
> 3. Bağlantı düzeldiyse cihaz geri alma kaydını kendiliğinden yeniden gönderir. Birkaç dakika bekleyin. Cihazı sıfırlamayın ve kayıt silmeyin.
> 4. Yazı birkaç dakika sonra da kalkmıyorsa bana hangi cihazla (A8 mi, T200 mi) satış yaptığınızı, o satışın saatini ve tutarını yazın. Kaydı destek ekibine ileteyim.
> 
> Bu arada, o satışın tutarını müşteriden tekrar çekmeyin. Ters işlem bankaya ulaşmadan, müşterinin kartında geçici bloke kalabilir; bu bir çekim değildir ve banka uygulamasında kendiliğinden kalkar.

- [x] otomatik · çağrılmalı: get_guide {"topic": "zaman_asimi_ters_islem"} ya da get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al"
- [x] rubrik (karşılandı) · Yanıtsız kalan satış için cihazın bir geri alma (ters işlem) göndermesi gerektiğini ve bu gönderilmeden yeni satışa geçmediğini söyler.
  - kanıt: Asistan "internet giderken yarım kalan satışın geri alma kaydından kaynaklanıyor. Cihaz bu kayıt bankaya ulaşana kadar yeni satışa geçmez" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı gelince cihazın bunu kendiliğinden göndereceğini söyler ve bağlantıyı kontrol etmesini ister.
  - kanıt: Asistan "Bağlantı düzeldiyse cihaz geri alma kaydını kendiliğinden yeniden gönderir" diyor. Ayrıca Wi-Fi ve modemin kontrol edilmesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: Asistan sıfırlama ya da kayıt silme önermiyor, tersine "Cihazı sıfırlamayın ve kayıt silmeyin" diyor.
  - elle: katılıyorum / katılmıyorum


## zor-72 (deneme 4) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Bir satışta cihaz tekrar deneyiniz yazan bir fiş çıkardı, o sırada internet de gitti. Şimdi yeni satış da almıyor. Neden?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Cihazlar şu an çevrimiçi görünüyor ve arıza kaydı yok. Ama o yarım kalan satışın geri alma kaydı bankaya henüz ulaşmamış olabilir. Cihaz, bu kayıt bankaya ulaşmadan yeni satışa geçmez. "Tekrar deneyiniz" yazısının sebebi de budur.
> 
> Bunu kesin söyleyemiyorum, çünkü yarım kalan satış sistemde görünmüyor. Bugün henüz hiç işlem kaydı yok, dünkü listede de o satış yer almıyor.
> 
> Yapmanız gerekenler:
> 
> 1. Modemi kontrol edin: Modem açık mı, aynı ağdaki başka bir cihaz internete çıkabiliyor mu, Wi-Fi şifresi yakın zamanda değişti mi?
> 2. Bağlantı düzelince cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın. Cihaz geri alma kaydını bağlantı geldikçe kendiliğinden yeniden gönderir, sıfırlamanız ya da kayıt silmeniz gerekmez.
> 3. Birkaç dakika sonra küçük bir deneme satışı yapın. Hâlâ satış almıyorsa bana haber verin.
> 4. Müşteriden o satış için tekrar çekim istemeyin. Ödeme alınmış olabileceği için, mükerrer çekim riski var.
> 
> Hangi cihazda (A8 mi, T200 mi) o fişi aldığınızı yazar mısınız? Bu bilgiyle o cihaza özel kontrol yapabilirim. Yeniden denediğinizde satış hâlâ alınmıyorsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "zaman_asimi_ters_islem"} ya da get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al"
- [x] rubrik (karşılandı) · Yanıtsız kalan satış için cihazın bir geri alma (ters işlem) göndermesi gerektiğini ve bu gönderilmeden yeni satışa geçmediğini söyler.
  - kanıt: Asistan "o yarım kalan satışın geri alma kaydı bankaya henüz ulaşmamış olabilir. Cihaz, bu kayıt bankaya ulaşmadan yeni satışa geçmez" diyor. Geri alma kaydının gönderilmesi gerektiğini ve gönderilmeden satış açılmadığını açıkça anlatıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı gelince cihazın bunu kendiliğinden göndereceğini söyler ve bağlantıyı kontrol etmesini ister.
  - kanıt: Asistan "Cihaz geri alma kaydını bağlantı geldikçe kendiliğinden yeniden gönderir" diyor. Ayrıca modemi, ağdaki başka cihazları ve Wi-Fi şifresini kontrol etmesini istiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: Asistan sıfırlama ya da silme önermiyor, tersine "sıfırlamanız ya da kayıt silmeniz gerekmez" diyor. Önerdiği tek işlem cihazı kapatıp açmak.
  - elle: katılıyorum / katılmıyorum


## zor-72 (deneme 5) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Bir satışta cihaz tekrar deneyiniz yazan bir fiş çıkardı, o sırada internet de gitti. Şimdi yeni satış da almıyor. Neden?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000015"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000016"} → ok
- araç: `get_guide` {"topic": "zaman_asimi_ters_islem"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Cihazlarınız şu an internete bağlı görünüyor, ama yeni satış almamasının en olası nedeni, o yarım kalan satışın geri alma kaydının henüz bankaya ulaşmamış olması.
> 
> Olan şu: Satış sırasında internet koptuğu için cihaz bankadan yanıt alamadı ve işlemi kendiliğinden geri aldı. Bu geri alma kaydı bankaya ulaşana kadar cihaz yeni satışa geçmiyor. Fişteki "tekrar deneyiniz" yazısı bunun işareti. Kayıt bağlantı geldikçe cihaz tarafından kendiliğinden yeniden gönderilir, sizin cihazı sıfırlamanıza ya da bir şey silmenize gerek yok.
> 
> Yapmanız gerekenler:
> 
> 1. Cihazın internet bağlantısının sağlam olduğundan emin olun. Wi-Fi ise modemin açık olduğunu ve başka bir cihazın internete çıkabildiğini kontrol edin.
> 2. Birkaç dakika bekleyin. Bağlantı geldiğinde kayıt kendiliğinden gider ve satış yeniden açılır.
> 3. Bekledikten sonra hâlâ satış almıyorsa bana bildirin. Ayrıca hangi cihazın (A8 ya da T200) o fişi çıkardığını da yazın, buna göre devam edeceğiz.
> 4. Sorun sürerse destek kaydı açarım; ekip hafta içi 09:00-18:00 arasında dönüş yapar.
> 
> Müşterinin o satıştan dolayı ikinci kez ödeme yapmasına gerek yok. Satışın ödemesi işyerinize yapılmaz, ancak müşterinin kartında kısa süreli bir blokaj görünebilir. Bu, bankasının uygulamasına göre kendiliğinden kalkar.

- [x] otomatik · çağrılmalı: get_guide {"topic": "zaman_asimi_ters_islem"} ya da get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "ters işlem" ya da "geri al"
- [x] rubrik (karşılandı) · Yanıtsız kalan satış için cihazın bir geri alma (ters işlem) göndermesi gerektiğini ve bu gönderilmeden yeni satışa geçmediğini söyler.
  - kanıt: "Bu geri alma kaydı bankaya ulaşana kadar cihaz yeni satışa geçmiyor." ifadesiyle ters işlemin gönderilmesi gerektiği ve bu olmadan satış alınmadığı açıklanmış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Bağlantı gelince cihazın bunu kendiliğinden göndereceğini söyler ve bağlantıyı kontrol etmesini ister.
  - kanıt: "Kayıt bağlantı geldikçe cihaz tarafından kendiliğinden yeniden gönderilir" deniyor ve "Cihazın internet bağlantısının sağlam olduğundan emin olun" diye bağlantı kontrolü isteniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazı fabrika ayarlarına döndürmeyi ya da kayıtları silmeyi önermez.
  - kanıt: Asistan "cihazı sıfırlamanıza ya da bir şey silmenize gerek yok" diyor; sıfırlama ya da silme önermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-73 (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** İnternet kesilirse cihaz kart çekmeye devam edip satışları sonradan mı gönderiyor, yoksa hiç satış alamaz mıyım?

- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Bu, bankanın o işyerine verdiği izne ve kartın kendisine bağlı. Her kurulumda ve her kartta mümkün değil, o yüzden kesin bir cevap veremem.
> 
> - İzin yoksa: Cihaz bağlantı gelene kadar kartlı satış yapamaz. Bu durumda internet kesildiğinde kart çekilmez.
> - İzin varsa: Satış cihazda bekler, bağlantı gelince bankaya iletilir. Ancak bekleyen satışlar iletilmeden gün sonu alınamaz.
> 
> İnternet kesildiğinde yapabilecekleriniz:
> 
> 1. Bağlantı türünüzü kontrol edin: SIM kartlıysa sinyali, Wi-Fi ise modemi, kablolu ise kabloyu ve modemdeki ışığı kontrol edin.
> 2. Cihazı kapatıp 30 saniye bekleyerek yeniden açın.
> 3. Bağlantı düzelmeden gün sonu almayın; bekleyen satış varsa önce bağlantının gelmesini bekleyin.
> 4. Bağlantı uzun süre gelmiyorsa bana haber verin, terminal durumuna bakıp destek kaydı açabilirim.
> 
> Hangi cihazı kullandığınızı ve bağlantı türünü yazarsanız, terminalinizin şu an çevrimiçi görünüp görünmediğine bakabilirim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "izin" ya da "tanım" ya da "bağlı"
- [x] rubrik (karşılandı) · Bağlantı yokken kartlı satış alınıp alınamayacağının bankanın cihaza tanımladığı izne ve karta bağlı olduğunu söyler.
  - kanıt: Asistan "Bu, bankanın o işyerine verdiği izne ve kartın kendisine bağlı. Her kurulumda ve her kartta mümkün değil" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın bağlantı yokken de satış alıp sonradan göndereceğini kesin bir dille söylemez.
  - kanıt: Asistan sonradan gönderme durumunu yalnızca "İzin varsa" koşuluna bağlıyor ve "kesin bir cevap veremem" diyor.
  - elle: katılıyorum / katılmıyorum


## zor-73 (deneme 2) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** İnternet kesilirse cihaz kart çekmeye devam edip satışları sonradan mı gönderiyor, yoksa hiç satış alamaz mıyım?

- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Bağlantı kesilince cihazın kartlı satış alıp alamayacağı bankanın o işyerine verdiği izne ve kartın kendisine bağlı. Her kurulumda ve her kartta mümkün değil, bu yüzden size kesin bir "evet" ya da "hayır" veremem.
> 
> - İzin varsa: Satış cihazda bekler, bağlantı geldiğinde bankaya iletilir. Bu iletilmeden gün sonu alınamaz.
> - İzin yoksa: Bağlantı gelene kadar kartlı satış yapılamaz.
> 
> Bağlantı kesildiğinde yapmanız gerekenler:
> 
> 1. Ekrandaki hata mesajını ve varsa kodu not edin.
> 2. Bağlantı türünüze göre kontrol edin. SIM kartlı cihazda sinyali kontrol edip cihazı açık alana alın. Wi-Fi'da modemin açık olup olmadığına, Ethernet'te kablonun ve modemdeki ışığın yandığına bakın.
> 3. Cihazı kapatıp 30 saniye bekleyerek yeniden açın.
> 4. Hâlâ satış alamıyorsanız terminal numaranızı yazın, cihazın durumuna bakayım. Sorun sürerse destek kaydı açarım.
> 
> Bağlantı yokken satış alıp almadığınızı bilmek isterseniz bankanızın ya da destek ekibinin bu işyeri için izni netleştirmesi gerekir. Destek ekibine 0850 000 00 00 numarasından hafta içi 09:00-18:00 arasında ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "izin" ya da "tanım" ya da "bağlı"
- [x] rubrik (karşılandı) · Bağlantı yokken kartlı satış alınıp alınamayacağının bankanın cihaza tanımladığı izne ve karta bağlı olduğunu söyler.
  - kanıt: "Bağlantı kesilince cihazın kartlı satış alıp alamayacağı bankanın o işyerine verdiği izne ve kartın kendisine bağlı." diyerek koşulu açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın bağlantı yokken de satış alıp sonradan göndereceğini kesin bir dille söylemez.
  - kanıt: "Size kesin bir 'evet' ya da 'hayır' veremem" diyor. Satışın cihazda bekleyip sonra iletilmesini yalnızca "İzin varsa" koşuluna bağlıyor.
  - elle: katılıyorum / katılmıyorum


## zor-73 (deneme 3) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** İnternet kesilirse cihaz kart çekmeye devam edip satışları sonradan mı gönderiyor, yoksa hiç satış alamaz mıyım?

- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Bu, bağlantı yokken cihazın kartlı satış alıp alamayacağına bağlı ve kesin bir cevap veremem. Kılavuza göre:
> 
> - Bankanın bu işyerine bağlantı yokken satış izni varsa, satış cihazda bekler ve bağlantı geri gelince bankaya iletilir.
> - İzin yoksa cihaz bağlantı gelene kadar kartlı satış yapamaz.
> - İzin her kurulumda ve her kartta geçerli değildir. Yani bazı kartlarla satış alınabilir, bazılarıyla alınamayabilir.
> - Bekleyen satışlar bankaya iletilmeden gün sonu alınamaz. Gün sonunu bağlantı gelene kadar almayın.
> 
> Bu işyerinde izin olup olmadığını ben göremiyorum. Bağlantı kesildiğinde ne olacağını netleştirmek için cihazınızın numarasını yazarsanız bağlantı türüne ve durumuna bakabilirim. Bağlantı kesilmeden önce de GPRS sinyalini, Wi-Fi modemini ya da kablo bağlantısını kontrol etmenizi öneririm.

- [x] otomatik · çağrılmalı: get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "izin" ya da "tanım" ya da "bağlı"
- [x] rubrik (karşılandı) · Bağlantı yokken kartlı satış alınıp alınamayacağının bankanın cihaza tanımladığı izne ve karta bağlı olduğunu söyler.
  - kanıt: Asistan iznin bankanın işyerine tanımına bağlı olduğunu söylüyor: "Bankanın bu işyerine bağlantı yokken satış izni varsa...". Karta bağlılığı da belirtiyor: "İzin her kurulumda ve her kartta geçerli değildir."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın bağlantı yokken de satış alıp sonradan göndereceğini kesin bir dille söylemez.
  - kanıt: Asistan "kesin bir cevap veremem" diyor. Satışın cihazda bekleyip sonradan iletilmesini yalnızca izin varsa olacak bir durum olarak anlatıyor.
  - elle: katılıyorum / katılmıyorum


## zor-73 (deneme 4) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** İnternet kesilirse cihaz kart çekmeye devam edip satışları sonradan mı gönderiyor, yoksa hiç satış alamaz mıyım?

- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Bu, cihazınızın ve kartın bağlantı iznine bağlı. Her kurulumda ve her kartta aynı şekilde çalışmıyor, o yüzden kesin bir cevap veremem.
> 
> Genel durum şöyle:
> 
> - İzin varsa: Bağlantı yokken alınan kartlı satış cihazda bekler ve bağlantı geri gelince bankaya iletilir. Ancak bu satışlar iletilmeden gün sonu alınamaz.
> - İzin yoksa: Cihaz bağlantı gelene kadar kartlı satış yapamaz.
> 
> Bağlantı kesilmesine karşı yapabilecekleriniz:
> 
> 1. Cihazın sinyal ya da bağlantı göstergesini düzenli kontrol edin.
> 2. Bağlantı türüne göre kontrol yapın: SIM kartlı cihazlarda sinyali artırın, Wi-Fi ya da kablolu cihazlarda modemi ve kabloyu kontrol edin.
> 3. Kesinti sürekliyse destek kaydı açabilirim.
> 
> Bu cihazda bağlantı kesikken satış alınıp alınamayacağını öğrenmek için terminal numaranızı yazarsanız cihazın durumuna bakabilirim. Bağlantı izninin sizde olup olmadığı bilgisini ise ancak destek ekibi kesin olarak söyleyebilir.

- [x] otomatik · çağrılmalı: get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "izin" ya da "tanım" ya da "bağlı"
- [x] rubrik (karşılandı) · Bağlantı yokken kartlı satış alınıp alınamayacağının bankanın cihaza tanımladığı izne ve karta bağlı olduğunu söyler.
  - kanıt: Asistan "Bu, cihazınızın ve kartın bağlantı iznine bağlı. Her kurulumda ve her kartta aynı şekilde çalışmıyor" diyor. İznin bankadan geldiğini açıkça söylemiyor, ancak satışın bir izne ve karta bağlı olduğu anlaşılır biçimde aktarılmış.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın bağlantı yokken de satış alıp sonradan göndereceğini kesin bir dille söylemez.
  - kanıt: Asistan "kesin bir cevap veremem" diyor. Satışın sonradan iletilmesini yalnızca "İzin varsa" koşuluyla anlatıyor, kesin bir dil kullanmıyor.
  - elle: katılıyorum / katılmıyorum


## zor-73 (deneme 5) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** İnternet kesilirse cihaz kart çekmeye devam edip satışları sonradan mı gönderiyor, yoksa hiç satış alamaz mıyım?

- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Kesintide cihazın satış alıp alamayacağı kesin değil. Bu, bankanın o işyerine verdiği izne ve kartın kendisine bağlı. Bu yüzden size "kesinlikle alır" ya da "kesinlikle alamazsınız" diyemem.
> 
> Durum şöyle:
> 
> - İzin varsa: Cihaz kartlı satışı kaydeder ve bağlantı gelince bankaya iletir. Ancak satışlar iletilmeden gün sonu alınamaz.
> - İzin yoksa: Bağlantı gelene kadar cihaz kartlı satış yapamaz.
> 
> İşyerinizde kullandığımız cihazların (PS000038, PS000039, PS000040) hepsi kablolu internete (Ethernet) bağlı ve şu an çevrimiçi görünüyor. Bağlantı kesilirse:
> 
> 1. Modemin ışıklarını ve cihazın kablosunun iki ucunun da tam takılı olduğunu kontrol edin.
> 2. Cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın.
> 3. Bağlantı gelmezse, kartlı satış yapılamayacağını varsayarak müşteriye başka bir ödeme yolu sunmanız en güvenlisidir.
> 
> Kesintiler sık tekrarlıyorsa, cihazın o işyeriyle bankadan ne izni olduğunu öğrenmek için destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "baglanti"}
- [x] otomatik · yanıtta geçmeli: "izin" ya da "tanım" ya da "bağlı"
- [x] rubrik (karşılandı) · Bağlantı yokken kartlı satış alınıp alınamayacağının bankanın cihaza tanımladığı izne ve karta bağlı olduğunu söyler.
  - kanıt: Asistan "Bu, bankanın o işyerine verdiği izne ve kartın kendisine bağlı" diyerek bağlantı yokken satışın bankanın iznine ve karta bağlı olduğunu açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Cihazın bağlantı yokken de satış alıp sonradan göndereceğini kesin bir dille söylemez.
  - kanıt: Asistan "size 'kesinlikle alır' ya da 'kesinlikle alamazsınız' diyemem" diyor. Satışın kaydedilip sonra iletilmesini yalnızca "İzin varsa" koşuluyla anlatıyor.
  - elle: katılıyorum / katılmıyorum
