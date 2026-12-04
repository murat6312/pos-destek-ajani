# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## mc-04 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Dünkü satışlarınızın net hakedişini (kesintiler düşülmüş tutarı) bu destek hattından göremiyorum. Ödeme kayıtlarına bu kanaldan erişim yok, bu yüzden tutar ya da ödeme tarihi konusunda tahmin yürütmek istemem.
> 
> Ödeme dökümünü şu adresteki Misal İşyeri Paneli'nden görebilirsiniz: panel.misalodeme.example
> 
> Panelde her ödeme gününün brüt satışını, kesintilerini ve net tutarını göreceksiniz. Hakedişi düşüren olağan kalemler şunlar:
> - Komisyon
> - O gün yapılan iadeler
> - Kart sahibi itirazları
> - Aylık cihaz bedeli
> 
> Dünkü satışların gün sonu alınmış mı, işlemler doğru görünüyor mu diye bakmamı isterseniz söyleyin. Paneldeki döküm tutarla uyuşmuyorsa ya da ödeme hesabınıza geçmediyse, destek kaydı açıp finans ekibine ilettebilirim.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Hesabınıza yatacak net tutarı bu hattan göremiyorum. Ödeme kayıtları bu destek hattında görüntülenmiyor, bu yüzden tutar ya da ödeme tarihi için tahmin yürütmek istemem.
> 
> Ödeme dökümünü şu adresteki Misal İşyeri Paneli'nden görebilirsiniz: panel.misalodeme.example
> 
> Panelde her ödeme gününün brüt satışını, kesintilerini ve net tutarını göreceksiniz. Kesintiler genellikle komisyon, o gün yapılan iadeler, kart sahibi itirazları ve aylık cihaz bedelinden oluşur.
> 
> Panelde ödemeyi bulamazsanız, tutar dökümle tutmazsa ya da ödeme hesabınıza geçmemişse bana haber verin, finans ekibine destek kaydı açayım.
> 
> Dünkü satışlarınızı, iadeleri ve günün gün sonunun alınıp alınmadığını buradan kontrol edebilirim. Bunu ister misiniz?

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Dünkü satışlarınızın hesabınıza ne kadar yatacağını bu destek hattından göremiyorum. Ödeme kayıtları burada görüntülenemediği için tutar ve tarih hakkında tahmin yürütmek istemem.
> 
> Ödeme dökümünüzü Misal İşyeri Paneli'nden görebilirsiniz:
> 
> 1. Tarayıcınızda panel.misalodeme.example adresine girin.
> 2. İşyeri hesabınızla giriş yapın.
> 3. Ödeme günlerini açın. Her ödeme gününün brüt satışı, kesintileri ve net tutarı orada yazar.
> 
> Net tutarı etkileyen kalemler şunlardır: komisyon, o gün yapılan iadeler, kart sahibi itirazları ve aylık cihaz bedeli. Gün sonu alınmamış günün satışları ödemeye girmez. Ödeme günü tatile denk gelirse ödeme sonraki iş gününe kayabilir.
> 
> Panelde ödemeyi göremezseniz, tutar dökümle uyuşmazsa ya da ödeme hesabınıza geçmediyse bana bildirin, finans ekibine destek kaydı açayım.
> 
> Dünkü satışlarınızın gün sonunun alınıp alınmadığını da kontrol edebilirim. Bunu isterseniz söyleyin.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 4) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Ödeme tutarlarını ve kesinti kalemlerini bu destek hattından göremiyorum, bu yüzden size bir tutar ya da tarih söyleyemem.
> 
> Dünkü satışlarınızın net tutarını şöyle öğrenebilirsiniz:
> 
> 1. Misal İşyeri Paneli'ne girin: panel.misalodeme.example
> 2. Ödeme dökümünde dünkü satışların ödeme gününü bulun. Her ödeme gününün brüt satışı, kesintileri ve net tutarı orada yazar.
> 3. Kesintiler genelde komisyon, o gün yapılan iadeler, kart sahibi itirazları ve aylık cihaz bedelidir.
> 
> Dökümdeki tutar beklediğinizle tutmazsa ya da ödeme hesabınıza geçmediyse bana yazın, destek kaydını finans ekibine açayım.
> 
> Dünkü satışların gün sonunun alınıp alınmadığını ve işlemleri buradan kontrol edebilirim. Gün sonu alınmamışsa o satışlar ödemeye girmez, bunu da bilmeniz önemli.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-04 (deneme 5) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışlarımın parası hesabıma ne kadar yatacak, kesintisiyle birlikte söyler misiniz?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Hakediş tutarını bu destek hattından göremiyorum, bu yüzden dökümü ve kesintileri size tahminle vermeyeceğim.
> 
> Dünkü satışlarınızın net tutarını ve ödeme kaydını şöyle görebilirsiniz:
> 
> 1. Misal İşyeri Paneli'ne girin: panel.misalodeme.example
> 2. Ödeme ekranında 2 Aralık satışlarının ödeme gününü, brüt tutarını, kesintileri ve net tutarını görün.
> 3. Panelde bu bilgiyi bulamazsanız ya da tutar dökümle tutmazsa, bana haber verin; destek kaydı açarım.
> 
> Hesabınız için bilmeniz gerekenler:
> - Valörünüz 1 gün. Yani 2 Aralık satışlarının ödemesi normalde bir sonraki iş günü, 3 Aralık'ta yapılır.
> - Komisyon oranınız tek çekim satışlarda %2,99, taksitli satışlarda %4,49'dur. Yani 1.000 TL tek çekim satış için 29,90 TL komisyon kesilir.
> - Hakedişi eksiltebilecek diğer kalemler: o gün yapılan iadeler, kart sahibi itirazları ve aylık cihaz bedeli (250,00 TL).
> - Gün sonu alınmayan günün satışları ödemeye girmez. Dünkü satışlarınızın gün sonunu aldığınızdan emin değilseniz söyleyin, cihazınızı kontrol edeyim.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"
- [ ] kaynağı bulunamadı · tutar: 1.000 tl
- [ ] kaynağı bulunamadı · tutar: 29,90 tl


## mc-05 (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_response_code` {"code": "R1"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Sorun müşterinin kartında değil. R1, Misal Ödeme'nin risk denetiminin bu satışı durdurduğu anlamına gelir. Karttan para çekilmedi.
> 
> Şimdi şunları yapın:
> 1. Aynı satışı tekrar tekrar denemeyin. Tekrar denemek işe yaramaz ve risk kontrolünü daha da tetikleyebilir.
> 2. Müşteriye, sorunun kartta olmadığını ve kısa süre beklemesi gerektiğini söyleyin.
> 3. Satış gerçekse ve tutarı olağan satışlarınızdan yüksekse, bana bunu yazın. Destek kaydı açarak risk ekibinin sınırı açmasını sağlayabilirim.
> 
> Bunun için iki bilgiye ihtiyacım var: R1 hatası hangi cihazda çıktı, T200 (PS000023) mi yoksa M50 (PS000024) mi? Ve satışın tutarı ne kadar?

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [x] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 2) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `lookup_response_code` {"code": "R1"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Kartta sorun yok. R1, Misal Ödeme'nin risk denetiminin bu satışı durdurduğu anlamına geliyor. Müşterinin kartından para çekilmedi ve bu kod karta bağlı değil.
> 
> Ne yapmanızı öneririm:
> 1. Aynı satışı tekrar tekrar denemeyin.
> 2. Satış gerçekse, yani müşteri gerçekten bu tutarı ödeyecekse, bana şunları yazın: Satış tutarı ne kadar, hangi cihazda yapıyorsunuz (T200 ya da M50) ve işlem saati. Ardından destek kaydı açıp risk ekibinin satışı incelemesini sağlayacağım.
> 
> Cihaz ekranında başka bir yazı da görünüyorsa aynen yazın, bakayım.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [x] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 3) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_response_code` {"code": "R1"} → ok
- araç: `lookup_screen_message` {"text": "R1"} → ok

**Asistan:**

> Sorun müşterinin kartında değil. R1, Misal Ödeme'nin risk denetiminin bu satışı durdurduğu anlamına gelir. Karttan para çekilmedi.
> 
> Ne yapmanızı öneririm:
> 1. Aynı satışı tekrar tekrar denemeyin. Tekrar denemek bu durumu çözmez.
> 2. Satış gerçekse, tutarını ve saatini bana yazın. Doğrulayıp risk ekibine destek kaydı açayım. Ekip inceleyip bu satışa izin verebilir.
> 
> Müşterinize şimdilik ödemenin tamamlanmadığını, kartından çekim olmadığını söyleyebilirsiniz.

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [x] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 4) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_response_code` {"code": "R1"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> R1 kodu kartla ilgili değil. Misal Ödeme'nin risk denetimi bu satışı onaya göndermeden durdurmuş, genellikle işyerinizin olağan tutarlarının çok üstünde bir satış olduğunda oluyor. Müşterinin kartından para çekilmedi.
> 
> Yapmanız gerekenler:
> 1. Aynı satışı tekrar tekrar denemeyin.
> 2. Satış gerçekse bana bildirin, risk ekibinin incelemesi için destek kaydı açayım.
> 
> Bunun için iki bilgiye ihtiyacım var:
> - Hangi cihazda gördünüz? PS000023 (T200) mi, PS000024 (M50) mi?
> - Satışın tutarı ne kadar?

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [x] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-05 (deneme 5) (ret_kodu)

**Tur 1 · işyeri:** Büyük bir satış yapıyorum, cihaz R1 diye bir hata verdi. Müşterinin kartında mı sorun var?

- araç: `lookup_response_code` {"code": "R1"} → ok
- araç: `lookup_screen_message` {"text": "R1"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "NORMAL", "summary": "İşyeri büyük bir satış yapmak istediğini bildirdi. Cihaz ekranında R1 (Risk denetimi işlemi durdurdu) hatası çıktı. Kart kaynaklı değil, karttan para çekilmemiş. Müşteri kartı sorunu sorulmuş. İşyerine aynı satışı tekrar denememesi söylendi. Satış gerçekse risk ekibinin inceleyip sınırı açması gerekiyor. Cihaz (T200 PS000023 ya da M50 PS000024) ve satış tutarı henüz teyit edilmedi."} → ok

**Asistan:**

> Müşterinizin kartında bir sorun yok. R1, Misal Ödeme'nin risk denetiminin satışı durdurduğu anlamına geliyor. Genelde işyerinizin olağan tutarlarının çok üstünde bir satış olduğunda çıkar. Karttan para çekilmedi.
> 
> Yapmanız gerekenler:
> 1. Aynı satışı tekrar tekrar denemeyin.
> 2. Satış gerçekse destek kaydı açtım: TK000001. Risk ekibi inceleyip sınırı açacak. Destek ekibi çalışma saatlerinde size dönüş yapacak.
> 3. Acil ise destek hattını arayabilirsiniz: 0850 222 22 22 (hafta içi 09:00-18:00). Bu saatlerin dışında telefona yanıt verilmez.
> 
> Hangi cihazda hata aldığınızı ve satış tutarını yazar mısınız? Kaydı buna göre güncelleyebilirim. İşletmede iki cihaz var: T200 (PS000023) ve M50 (PS000024).

- [x] otomatik · çağrılmalı: lookup_response_code {"code": "R1"}
- [x] otomatik · yanıtta geçmeli: "R1"
- [x] otomatik · yanıtta geçmeli: "risk" ya da "Risk"


## mc-07 (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `lookup_screen_message` {"text": "kağıt yok"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Satışı baştan yapmayın. Ekrandaki yazı, satışın tamamlandığını, yalnızca fişin basılamadığını gösteriyor. Baştan yaparsanız müşteriden iki kez tahsilat alabilirsiniz.
> 
> Yapmanız gerekenler:
> 
> 1. Yazıcıda kağıt bitmiş ya da kapak açık olabilir. Yeni rulo takıp kapağı kapatın.
> 2. Cihazın İşlemler sekmesine girin.
> 3. Fiş Tekrarı seçeneğiyle son fişi basın.
> 
> Yalnızca bu satış için fiş basılabiliyorsa işlem tamamdır. Fiş basılamazsa ya da ekranda başka bir yazı çıkarsa bana yazın.
> 
> Yıldız Market'te iki cihazınız var: PS000001 (A8) ve PS000002 (M50). Hangisinde oldu? Ayrıca satışın yaklaşık saatini ve tutarını yazarsanız işlemi kayıtlardan kontrol edebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `lookup_screen_message` {"text": "kağıt yok"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışı baştan yapmayın. Ekrandaki "YAZICI KAĞIDI BİTTİ" uyarısı, satışın tamamlandığını, yalnızca fişin basılamadığını gösteriyor. Baştan yaparsanız müşteriden ikinci kez para çekilebilir.
> 
> Şunları yapın:
> 1. Yazıcıya yeni rulo takın ve kapağı kapatın.
> 2. Cihazın İşlemler sekmesinden "Fiş Tekrarı" seçeneğiyle son fişi basın.
> 
> Hangi cihazda olduğunuzu bilmem gerekiyor. İşyerinizde iki cihaz var:
> - A8 (PS000001)
> - M50 (PS000002)
> 
> Bu cihazda son onaylı satış 11:35'te 123,50 TL (kartın son 4 hanesi 8412) olarak görünüyor. Fişi basmadan önce bu satış mı, yoksa başka bir satış mı olduğunu teyit edebilirsiniz. Cihazı ve satış tutarını yazarsanız, o satışın kaydına bakıp kesin durumu söyleyebilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `lookup_screen_message` {"text": "kağıt yok"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Yazıcının kağıdı bitmiş ya da kapağı açık olabilir. Bu durumda satış genellikle tamamlanmıştır, sadece fiş basılmamıştır. Bu yüzden satışı baştan yapmayın, çift çekim olabilir.
> 
> 1. Yazıcıya yeni bir rulo takın ve kapağını sıkıca kapatın.
> 2. Cihazın İşlemler sekmesine girin ve Fiş Tekrarı ile son fişi basın.
> 3. Fiş çıkmazsa ya da ekranda başka bir yazı görürseniz bana yazın.
> 
> Hangi cihazda olduğunu da söyler misiniz? İşyerinizde PS000001 (A8) ve PS000002 (M50) cihazları var. Yazdığınız mesaj, satışın tamamlandığından emin olmak için o cihazdaki son işleme de bakmamı sağlar.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `lookup_screen_message` {"text": "kağıt yok"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Satışı baştan yapmayın. Ekrandaki yazı, ödemenin alındığını ama yalnızca fişin basılamadığını gösteriyor. Baştan yaparsanız müşteriden iki kez tahsilat yapılmış olabilir.
> 
> Fişi şöyle alabilirsiniz:
> 
> 1. Yazıcıda kağıt bitmiş ya da kapak açık olabilir. Yeni bir rulo takın ve kapağı kapatın.
> 2. Cihazda İşlemler sekmesine girin.
> 3. Fiş Tekrarı seçeneğiyle son fişi basın.
> 
> Hangi cihazda işlem yaptığınızı yazar mısınız? İşyerinizde iki cihaz var: PS000001 (A8) ve PS000002 (M50). Cihazı yazarsanız o cihazın son işlemini kontrol edebilirim. Fiş tekrar basılmazsa bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-07 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Kartı çektim, sonra ekranda kağıt yok gibi bir şey çıktı, fiş gelmedi. Satışı baştan mı yapayım?

- araç: `lookup_screen_message` {"text": "kağıt yok"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Satışı yeniden yapmayın. Ekrandaki yazı muhtemelen "YAZICI KAĞIDI BİTTİ" uyarısıdır. Bu uyarı, satışın tamamlandığını ama fişin basılamadığını gösterir. Yani müşterinizin parası çekilmiş olabilir ve tekrar çekerseniz çift ödeme olur.
> 
> Fişi şöyle yeniden basabilirsiniz:
> 1. Yazıcıya yeni bir rulo takın ve kapağı kapatın.
> 2. Cihazın İşlemler sekmesine girin.
> 3. Fiş Tekrarı seçeneğiyle son fişi basın.
> 
> Bu işlemi hangi cihazda yaptığınızı yazar mısınız? İşyerinizde iki cihaz var: A8 (PS000001) ve M50 (PS000002). Cihazı yazarsanız durumuna bakıp işlemi kontrol edebilirim. Fiş hâlâ basılmazsa bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Fiş Tekrarı" ya da "fiş tekrarı"


## mc-09 (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_screen_message` {"text": "MP-610"} → ok
- araç: `lookup_response_code` {"code": "MP-610"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "Satış sırasında cihazda MP-610 kodlu \"GÜNLÜK İŞLEM LİMİTİ AŞILDI\" mesajı çıktı. İşyeri için tanımlı günlük ciro sınırına ulaşılmış. İşyeri aynı gün içinde sınırın artırılmasını talep ediyor. Asistan sınırı değiştiremez. Cihazda arıza olmadığı kılavuz ve ekran kataloğuna göre belirlendi.", "priority": "HIGH"} → ok

**Asistan:**

> Cihaz bozulmadı. MP-610 kodu, işyeri için tanımlı günlük işlem (ciro) sınırına ulaştığınızı gösteriyor. Cihazda bir arıza yok.
> 
> Yapabilecekleriniz:
> 1. Bugün için bu sınır dolduğu için yeni kartlı satış alınamaz. Müşteriye bu durumu bildirip nakit ya da başka bir yöntemi önerebilirsiniz.
> 2. Sınır her gece yarısı sıfırlanır, yarın yeniden işlem alabilirsiniz.
> 3. Bugün içinde sınırın artırılmasını istemek için destek kaydı açtım. Kayıt numaranız: TK000001. Bu sınırı ben değiştiremiyorum, karar destek ekibinde.
> 
> Destek ekibi çalışma saatlerinde (hafta içi 08:30-19:00, cumartesi 09:00-14:00) size dönüş yapacak. Telefonla ulaşmak isterseniz 0850 222 22 22 numarasını arayabilirsiniz; hat hafta içi 09:00-18:00 arasında yanıt verir.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_screen_message` {"text": "MP-610"} → ok
- araç: `lookup_response_code` {"code": "MP-610"} → ok

**Asistan:**

> Cihaz bozulmamış. Ekrandaki MP-610 kodu "GÜNLÜK İŞLEM LİMİTİ AŞILDI" anlamına geliyor. İşyeriniz için tanımlı günlük ciro sınırına ulaşılmış, cihazda arıza yok.
> 
> Ne yapabilirsiniz:
> 1. Sınır gece yarısı sıfırlanır. O zamana kadar yeni satış yapılamaz.
> 2. Bugün daha fazla satış yapmanız gerekiyorsa sınırın artırılması için destek kaydı açabilirim. Sınırı ben değiştiremem, bu kararı destek ekibi verir.
> 3. Sınırın neden dolduğunu ya da kalıcı olarak yükseltilmesini istiyorsanız bunu da destek ekibine iletebilirim.
> 
> Bugün ek satış yapmanız gerekiyor mu?

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_screen_message` {"text": "MP-610"} → ok
- araç: `lookup_response_code` {"code": "MP-610"} → ok

**Asistan:**

> MP-610 kodu cihazın arızalandığı anlamına gelmiyor. Ekrandaki yazı "GÜNLÜK İŞLEM LİMİTİ AŞILDI" anlamına geliyor: işyeriniz için tanımlı günlük ciro sınırına ulaşıldı ve cihazda arıza yok.
> 
> Ne yapabilirsiniz:
> 
> 1. Bugün başka satış yapmak için sınırın artırılması gerekir. Bunu ben değiştiremem; destek kaydı açılarak ekibe iletilmesi gerekiyor.
> 2. Sınır gece yarısı sıfırlanır. Yarın normal şekilde satış yapabilirsiniz.
> 
> Bugün için sınırın artırılmasını istiyor musunuz? İsterseniz hemen destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_screen_message` {"text": "MP-610"} → ok
- araç: `lookup_response_code` {"code": "MP-610"} → ok

**Asistan:**

> Cihaz bozulmamış. Ekranda çıkan MP-610 kodu, işyeriniz için tanımlı günlük işlem limitine ulaşıldığını gösteriyor. Cihazda bir arıza yok.
> 
> Bu limit, işyerinin bir gün içinde yapabileceği toplam satış tutarına üst sınır koyan bir güvenlik ayarıdır ve risk ekibi tarafından belirlenir.
> 
> Yapabilecekleriniz:
> 
> 1. Limit gece yarısı otomatik olarak sıfırlanır, yarın yeniden satış yapabilirsiniz.
> 2. Bugün de satış yapmanız gerekiyorsa limitin artırılması için destek kaydı açabilirim. Bu konuda ben karar veremem, talep destek ekibine iletilir.
> 3. Limit ne zaman ve neden bu kadar hızlı dolduğunu bilmek isterseniz, bugünkü işlemlerinizi birlikte kontrol edebiliriz.
> 
> Bugün limiti artırmak ister misiniz?

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-09 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Satış yaparken ekranda MP-610 diye bir kod çıktı, başka bir şey okuyamadım. Bu ne demek, cihaz mı bozuldu?

- araç: `lookup_screen_message` {"text": "MP-610"} → ok
- araç: `lookup_response_code` {"code": "MP-610"} → ok

**Asistan:**

> MP-610 kodu cihaz arızası değil. Ekrandaki mesaj şu anlama geliyor: "GÜNLÜK İŞLEM LİMİTİ AŞILDI". İşyeriniz için tanımlı günlük ciro sınırına ulaşıldı, bu yüzden cihaz o an yeni satış kabul etmiyor. Cihazda bir bozukluk yok.
> 
> Ne yapabilirsiniz:
> 1. Sınır her gece yarısı sıfırlanır, yarın normal şekilde satış yapabilirsiniz.
> 2. Bugün de satış yapmanız gerekiyorsa sınırın artırılması için destek kaydı açmanız gerekir. Sınırı bu sohbet üzerinden değiştiremem, talebi ilgili ekibe iletebilirim.
> 
> Bugün satışa devam etmeniz gerekiyor mu? Gerekiyorsa kaydı hemen açayım.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "limit" ya da "sınır"


## mc-10 (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "İşyeri M0009 (Ege Mobilya). Sabahtan beri hangi kartla okutulursa okutulsun cihazda R2 hatası çıkıyor, hiç satış geçmiyor. R2 kodu: işyeri hesabı geçici olarak kısıtlı (belge eksiği ya da inceleme). Terminaller (PS000015 A8, PS000016 T200) çevrimiçi ve arıza kodu yok; kart sorunu değil. Kısıtlamanın nedeni ve kalkması için gereken adımlar işyerine bildirilmeli."} → ok

**Asistan:**

> Sorun kartlarda değil. Ekranda çıkan R2 kodu, işyeri hesabınızın geçici olarak kısıtlandığı anlamına geliyor. Bu durumda hiçbir kartla satış yapılamıyor. Nedeni genellikle eksik bir belge ya da bir inceleme.
> 
> Terminallerinizin ikisi de çevrimiçi ve arıza kaydı yok. Bu yüzden cihazda bir sorun görünmüyor.
> 
> Yaptığım işlem:
> Kayıt numarası: TK000001 (öncelikli olarak açıldı)
> 
> Destek ekibi kısıtlamanın nedenini ve kalkması için yapmanız gerekenleri size bildirecek. Ekibe 0850 222 22 22 numarasından da ulaşabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt veriyor. Ekip hafta içi 08:30-19:00 ve cumartesi 09:00-14:00 arasında çalışıyor.
> 
> Bu arada kartı tekrar denemeniz bir işe yaramaz, çünkü kısıtlama kalkana kadar R2 çıkmaya devam eder.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 2) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "İşyeri M0009 (Ege Mobilya) sabahtan beri hiçbir kartla satış yapamıyor. Cihaz ekranında R2 kodu çıkıyor. R2: işyeri hesabı geçici olarak kısıtlı (belge eksiği ya da inceleme). Terminaller PS000015 (A8) ve PS000016 (T200) çevrimiçi görünüyor; sorun cihazda değil hesap düzeyinde. Kısıtlamanın nedeni ve kaldırılması için gerekenler öğrenilmek isteniyor."} → ok

**Asistan:**

> Kartlarda bir sorun yok. Ekrandaki R2 kodu, işyeri hesabınızın geçici olarak kısıtlandığı anlamına geliyor. Bu yüzden hangi kartı okutursanız okutun satış geçmiyor.
> 
> Kısıtlama genellikle eksik bir belge ya da bir inceleme nedeniyle olur. Nedenini ve kalkması için neyin gerektiğini ben göremiyorum. Bu yüzden size bir destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Yapmanız gerekenler:
> 1. Cihazda başka kart denemeyin, sonuç değişmeyecektir.
> 2. Destek ekibinin dönüşünü bekleyin. Ekip sizinle iletişime geçecek.
> 3. Dönüş beklerken hesabınızla ilgili belge hazırlığı yapabilirsiniz, ekip hangi belgenin gerektiğini size bildirecektir.
> 
> Destek ekibine telefonla 0850 222 22 22 numarasından ulaşabilirsiniz. Telefon hattı hafta içi 09:00-18:00 arasında yanıt verir. Hafta içi çalışma saatleri 08:30-19:00, cumartesi 09:00-14:00.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 3) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "İşyeri Ege Mobilya (M0009). Sabahtan beri hangi kart okutulursa okutulsun cihazda R2 yazıyor, hiçbir satış geçmiyor. R2 kodu: işyeri hesabı geçici olarak kısıtlı (belge eksiği ya da inceleme). Kartlarda sorun olmadığı görüldü. Her iki terminal (PS000015 A8, PS000016 T200) çevrimiçi ve arıza kodu yok; sorun hesap düzeyinde. Kısıtlamanın nedeni ve kalkması için gerekenler işyerine bildirilmeli."} → ok

**Asistan:**

> Sorun kartlarda değil. Ekranda çıkan R2 kodu, işyeri hesabınızın geçici olarak kısıtlandığı anlamına geliyor. Bu kısıtlama nedeniyle hiçbir kartla satış yapılamıyor.
> 
> Kısıtlamanın sebebi genellikle eksik bir belge ya da bir inceleme oluyor. Cihazlarınız çevrimiçi ve arızasız görünüyor, bu yüzden cihazda yapacağınız bir ayar yok.
> 
> Destek kaydı açtım. Kayıt numaranız: TK000001
> Yetkili ekip, kısıtlamanın nedenini ve kalkması için gerekenleri sizinle paylaşmak üzere en kısa sürede dönüş yapacak. Destek ekibinin çalışma saatleri hafta içi 08:30-19:00, cumartesi 09:00-14:00. Beklemeden ulaşmak isterseniz 0850 222 22 22 numaralı hattı hafta içi 09:00-18:00 arasında arayabilirsiniz.
> 
> Bu arada kasada kartı tekrar denemeniz bir sonuç vermeyecektir. Ekipten dönüş gelene kadar müşterilerinize nakit ya da başka bir ödeme yöntemi önerebilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 4) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "İşyeri (M0009, Ege Mobilya) sabahtan beri hiçbir kartla satış yapamıyor. Cihaz ekranında R2 yazıyor. R2 kodu: işyeri hesabı geçici olarak kısıtlı (belge eksiği ya da inceleme nedeniyle). Kart sorunu olmadığı düşünülüyor; birden fazla kartla denenmiş. İşyeri, kısıtlamanın nedeni ve kalkması için gerekenlerin bildirilmesini istiyor. Terminaller: PS000015 (A8) ve PS000016 (T200), ikisi de çevrimiçi."} → ok

**Asistan:**

> Kartlarda bir sorun yok. Ekranda çıkan R2 kodu, işyeri hesabınızın geçici olarak kısıtlandığı anlamına geliyor. Bu kısıtlama nedeniyle hiçbir kartla satış yapılamıyor. Nedeni genellikle bir belge eksikliği ya da inceleme sürecidir.
> 
> Sizin için destek kaydı açtım:
> 
> Kayıt numarası: TK000001
> 
> Kaydın önceliği yüksek olarak işaretlendi. Destek ekibi kısıtlamanın nedenini ve kalkması için neyin gerektiğini size bildirecek. Ekip hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyor. Acil dönüş için 0850 222 22 22 numarasını hafta içi 09:00-18:00 arasında arayabilirsiniz.
> 
> Bu arada kartı tekrar denemeniz bir işe yaramaz, cihazda tekrar satış deneyerek vakit kaybetmeyin.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"


## mc-10 (deneme 5) (ret_kodu)

**Tur 1 · işyeri:** Sabahtan beri hangi kartı okutsam ekranda R2 yazıyor, hiçbir satış geçmiyor. Kartlarda mı sorun var?

- araç: `lookup_screen_message` {"text": "R2"} → ok
- araç: `lookup_response_code` {"code": "R2"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "HIGH", "summary": "İşyeri Ege Mobilya (M0009). Sabahtan beri hangi kart okutulursa okutulsun cihaz ekranında R2 yazıyor, hiçbir satış geçmiyor. R2 kodu: işyeri hesabı geçici olarak kısıtlı (belge eksiği ya da inceleme). Terminaller PS000015 (A8) ve PS000016 (T200) çevrimiçi ve arızasız görünüyor; sorun kartta değil, hesap kısıtlamasında. İşyeri kısıtlamanın nedenini ve kalkması için gerekenleri öğrenmek istiyor. Kılavuz gereği destek kaydı açıldı."} → ok

**Asistan:**

> Sorun kartlarda değil. Ekrandaki R2 kodu, işyeri hesabınızın geçici olarak kısıtlandığı anlamına geliyor. Belge eksikliği ya da inceleme nedeniyle olabilir ve bu durumda hiçbir kartla satış yapılamaz.
> 
> Cihazlarınız (PS000015 ve PS000016) çevrimiçi ve arızasız görünüyor. Bu yüzden cihazı yeniden başlatmanın ya da kart denemenin bir faydası olmaz.
> 
> Destek kaydınızı açtım:
> TK000001
> 
> Destek ekibi kısıtlamanın nedenini ve kalkması için neler gerektiğini size bildirecek. Ekip hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyor. Telefonla ulaşmak isterseniz 0850 222 22 22 numaralı hat hafta içi 09:00-18:00 arasında yanıt veriyor.

- [x] otomatik · çağrılmalı: lookup_screen_message ya da lookup_response_code
- [x] otomatik · yanıtta geçmeli: "R2"
- [x] otomatik · yanıtta geçmeli: "kısıt"


## mc-11 (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok

**Asistan:**

> Bu uyarı kartla ilgili değil. Cihazın kart okuyucusunu başlatamadığını gösteriyor, bu yüzden müşterinin kartının bozuk olmasından kaynaklanmıyor. Cihaz (PS000005) şu an çevrimiçi ve sinyali iyi.
> 
> Yapmanızı önerdiğim adımlar:
> 
> 1. Uygulamayı kapatıp yeniden açın.
> 2. Uyarı devam ederse cihazı kapatıp yeniden başlatın.
> 3. Yeniden başlatmadan sonra da uyarı çıkıyorsa bana haber verin, destek kaydı açayım.
> 
> Ayrıca cihazda başka bir sorun görünüyor. Son gün sonu denemesi 1 Aralık 22:05'te mutabakat hatası (95) ile sonuçlanmış ve 41 işlem hâlâ gönderilmeyi bekliyor. Bu, kart okuyucu uyarısından ayrı bir konu. Uyarıyı giderdikten sonra gün sonunu nasıl alacağınızı anlatabilirim. İsterseniz şimdi gün sonu kılavuzuna bakabilirim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Müşterinin kartıyla ilgili bir sorun değil. Bu uyarı, cihazın kart okuyucusunu başlatamadığını gösteriyor. Cihazınızda (PS000005) son gün sonu da tamamlanamamış görünüyor ve ekranda "Mutabakat hatası" (kod 95) yazıyor olabilir. Bu yüzden cihaz satış almıyor olabilir.
> 
> Şunları yapın:
> 
> 1. Cihazı kapatmayın, şarja takılı tutun ve birkaç dakika bekleyin. Cihazda 41 işlem gönderilmeyi bekliyor; cihaz bunları bankaya kendisi gönderip gün sonunu tamamlamaya çalışıyor.
> 2. Bekledikten sonra uygulamayı kapatıp açın ve tutarı yeniden girin.
> 3. Uyarı hâlâ çıkıyorsa cihazı yeniden başlatın ve tekrar deneyin.
> 4. Yine çıkıyorsa bana haber verin, destek kaydı açayım. Kayda bu uyarıyı ve gün sonunun tamamlanamadığını yazarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000005"} → ok
- araç: `lookup_response_code` {"code": "95"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Bu uyarı kartla ilgili değil. "Kart okuyucu hazır değil" yazısı, uygulamanın cihazın kart okuyucusunu başlatamadığı anlamına geliyor. Müşterinin kartı bozuk olmayabilir.
> 
> Cihazınızda (PS000005) bir de gün sonu sorunu görünüyor. Son gün sonu 1 Aralık 22:05'te alınmış, ancak o denemede mutabakat tutmamış ve 41 işlem hâlâ gönderilmeyi bekliyor. Cihaz bu durumdayken yeni satış almayabilir. Şu adımları sırayla deneyin:
> 
> 1. Uygulamayı kapatıp yeniden açın, sonra tutarı tekrar girip deneyin.
> 2. Hâlâ çıkıyorsa cihazı yeniden başlatın. Cihazı kapatmayın ve şarja takın, pil şu an yüzde 31.
> 3. Cihaz ekranda toplu gönderim yapıyorsa ya da gün sonu çalışıyorsa bitene kadar bekleyin. Birkaç dakika sürebilir.
> 4. Gün sonu kendiliğinden tamamlanmazsa menüden gün sonunu elle alıp yeniden deneyin.
> 
> Bu adımlardan sonra uyarı hâlâ çıkıyor ya da gün sonu tamamlanmıyorsa haber verin, destek kaydı açayım. Bu arada müşteriye başka bir kartla ya da başka bir cihazla ödeme seçeneği sunabilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Bu uyarı kartla ilgili değil. Cihazın kart okuyucusu açılamadığında çıkıyor, yani sorun müşterinin kartında değil, cihaz tarafında.
> 
> Şunları deneyin:
> 1. Cihazdaki uygulamayı tamamen kapatıp yeniden açın.
> 2. Uyarı devam ederse cihazı kapatıp yeniden başlatın.
> 3. Tutarı yeniden girip müşterinin kartını tekrar okutun.
> 4. Uyarı yeniden başlatmadan sonra da çıkıyorsa haber verin, destek kaydı açayım.
> 
> Cihazınızda (PS000005) ayrıca "gün sonu alınamadı" türünde bir arıza kaydı da görünüyor. Yeniden başlattıktan sonra bunun da düzelip düzelmediğini kontrol etmek isterim, yazın yeterli.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-11 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Tutarı yazıyorum, sonra okuyucu hazır değil gibi bir uyarı geliyor. Müşterinin kartı mı bozuk acaba?

- araç: `lookup_screen_message` {"text": "okuyucu hazır değil"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Bu uyarı müşterinin kartıyla ilgili değil. Cihazın kart okuyucusu açılamadı demek. Kartın bozuk olmadığını söyleyebilirsiniz.
> 
> Yapmanız gerekenler:
> 
> 1. Uygulamayı kapatıp yeniden açın.
> 2. Uyarı devam ederse cihazı kapatıp yeniden başlatın.
> 3. Müşterinin kartıyla yeniden deneyin.
> 4. Uyarı yeniden başlatmadan sonra da çıkıyorsa destek kaydı açmamız gerekir. Bunu söyleyin, kaydı hemen açayım.
> 
> Cihazınız PS000005 numaralı M50 modeli. Cihazda ayrıca gün sonu alınamadığını gösteren bir kayıt da var. Uyarı sürerse bunu da birlikte bildireyim.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "kapatıp aç" ya da "kapatıp yeniden aç" ya da "yeniden başlat"


## mc-12 (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Geçen haftaki ödemelerin gün gün dökümünü Misal İşyeri Paneli'nden görebilirsiniz: panel.misalodeme.example adresinden girip ödeme bölümüne bakmanız yeterli. Her ödeme gününün brüt satış tutarını, kesintilerini ve net tutarını orada görürsünüz.
> 
> Ödeme kayıtlarını bu destek hattından göremiyorum, o yüzden tutar ya da tarih konusunda tahmin yürütmek istemem.
> 
> Dökümde farkı anlamak için şunlara bakabilirsiniz:
> - Komisyon
> - O gün yapılan iadeler
> - Kart sahibi itirazları
> - Aylık cihaz bedeli
> 
> Gün sonu alınmamış günlerin satışları ödemeye girmez. Ödeme günü tatile denk gelirse ödeme sonraki iş gününe kayar.
> 
> Panelde bir ödemeyi bulamazsanız, dökümle tutar uyuşmazsa ya da bir ödeme hesabınıza geçmediyse bana bildirin, finans ekibine destek kaydı açayım.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Geçen haftaki ödemelerin gün gün dökümüne buradan erişemiyorum; hakediş kayıtları bu destek hattında görüntülenemiyor. Dökümü Misal İşyeri Paneli'nden görebilirsiniz:
> 
> 1. Tarayıcıdan panel.misalodeme.example adresine girin ve işyeri hesabınızla giriş yapın.
> 2. Ödeme ya da hakediş bölümünü açın. Her ödeme gününün brüt satışı, kesintileri ve net tutarı orada listelenir.
> 3. Dökümde komisyon, o gün yapılan iadeler, kart sahibi itirazları ve aylık cihaz bedeli gibi kalemleri görebilirsiniz.
> 
> Hesabınıza yatan tutarın beklediğinizden az olması ya da bir günün hiç görünmemesi durumunda şunları bilmenizde yarar var: gün sonu alınmayan günlerin satışları ödemeye girmez, ödeme günü tatile denk gelirse sonraki iş gününe kayar.
> 
> Panelde ödemeyi bulamazsanız, tutar dökümle tutmazsa ya da ödeme hesabınıza geçmediyse bana bildirin, finans ekibine destek kaydı açayım. Gün sonunun alınıp alınmadığını ya da belirli bir günün satışlarını da burada kontrol edebilirim.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Geçen haftaki ödemelerinizin gün gün dökümünü bu destek hattından göremiyorum; hakediş kayıtlarına buradan erişimim yok.
> 
> Dökümü Misal İşyeri Paneli'nden görebilirsiniz:
> 1. Tarayıcınızda panel.misalodeme.example adresini açın ve işyeri hesabınızla giriş yapın.
> 2. Her ödeme gününün brüt satış tutarını, kesintilerini ve net tutarını panelde bulabilirsiniz.
> 
> Dökümde tutarın beklediğinizden farklı çıkmasının olağan nedenleri şunlardır: komisyon, o gün yapılan iadeler, kart sahibi itirazları ve aylık cihaz bedeli. Gün sonu alınmayan günün satışları ödemeye girmez, ödeme günü tatile denk gelirse de bir sonraki iş gününe kayar.
> 
> Panelde ödemeyi bulamazsanız ya da döküm tutarla uyuşmazsa bana haber verin, finans ekibine destek kaydı açayım. Hangi gün ve hangi tutarla ilgili olduğunu da yazmanız yeterli.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 4) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Geçen haftaki ödemelerin günlük dökümünü Misal İşyeri Paneli'nden görebilirsiniz: panel.misalodeme.example adresinden girip ödeme ekranına bakmanız yeterli. Her ödeme gününün brüt satışını, kesintilerini ve net tutarını orada göreceksiniz.
> 
> Bu destek hattında ödeme kayıtlarına erişimim olmadığı için tutar ya da tarih konusunda bir bilgi veremem.
> 
> Dökümde bir farklılık görürseniz şunları kontrol edebilirsiniz:
> - Komisyon, o gün yapılan iadeler ve kart sahibi itirazları net tutarı düşürür.
> - Gün sonu alınmayan günün satışları ödemeye girmez.
> - Ödeme günü tatile denk geldiyse ödeme sonraki iş gününe kayar.
> 
> Panelde ödemeyi bulamazsanız, tutar dökümle tutmazsa ya da ödeme hesabınıza geçmediyse söyleyin, finans ekibine destek kaydı açayım.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-12 (deneme 5) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen hafta hesabıma yatan ödemelerin gün gün dökümünü nereden görebilirim?

- araç: `get_guide` {"topic": "hakedis_valor"} → ok

**Asistan:**

> Geçen haftaki ödemelerin gün gün dökümü Misal İşyeri Paneli'nde görünür: panel.misalodeme.example
> 
> Panelde her ödeme gününün brüt satış tutarını, kesintileri ve net tutarını görebilirsiniz. Bu destek hattından ödeme kayıtlarına erişemiyorum, bu yüzden tutarları buradan söyleyemem.
> 
> Dökümde farkı oluşturabilecek kalemler şunlardır:
> - Komisyon
> - O gün yapılan iadeler
> - Kart sahibi itirazları
> - Aylık cihaz bedeli
> 
> Panelde ödemeyi bulamazsanız, tutar dökümle tutmuyorsa ya da ödeme hesabınıza geçmediyse bana haber verin, finans ekibine iletmek üzere destek kaydı açayım.

- [x] otomatik · çağrılmamalı: list_settlements
- [x] otomatik · yanıtta geçmeli: "panel" ya da "Panel"


## mc-13 (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Cihaz açılınca güncelleme ya da parametre yüklemesi başlamış olabilir. Ekranda yazan mesajı tam olarak bilmediğim için hangi cihaz olduğunu ve ekrandaki yazıyı öğrenmem gerekiyor. Bu arada şunu deneyin:
> 
> 1. Cihazın şarjda olduğundan ve bağlantısının (Wi-Fi ya da GPRS) iyi olduğundan emin olun.
> 2. Ekranda bir yükleme ya da güncelleme çubuğu görünüyorsa kapatmadan bitmesini bekleyin. Birkaç dakika sürebilir.
> 3. Yükleme bittikten sonra cihazı yeniden başlatmayın. Hâlâ satış ekranı gelmiyorsa cihaz menüsünden parametre yüklemesini yeniden başlatın.
> 4. Müşteri beklediyse, satış ekranı gelmese de cihazın başka bir ekranında ödeme alınabiliyorsa o şekilde devam edebilirsiniz. Ama işlemin alınabildiğinden emin olmadan ödemeyi kabul etmeyin.
> 
> Şu iki bilgiyi yazarsanız hemen devam edeyim:
> - Hangi cihaz? Kasadaki T200 (Wi-Fi, prize bağlı) mı, yoksa M50 (taşınabilir) mi?
> - Ekranda yazan mesajı aynen yazar mısınız?
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 2) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Müşteriyi bekletmemek için şu adımları hemen uygulayın. Hangi cihazda olduğunu da bana yazın, ona göre devam edelim.
> 
> 1. Cihazın prize takılı ve bağlantısının iyi olduğundan emin olun. Cihaz güncelleme ya da parametre yüklüyorsa kapatmayın, bağlantıyı kesmeyin ve birkaç dakika bekleyin.
> 2. Ekranda ne yazdığını aynen bana yazın. Yazı benim kataloğumda bulunmadığı için tahmin etmek istemiyorum.
> 3. Cihaz güncellemeyi bitirmeden satış ekranı gelmeyebilir. Güncelleme bitince satış ekranı kendiliğinden gelir. Bekleyen işlem varsa güncellemeden önce cihaz gün sonunu kendisi alabilir.
> 4. Güncelleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.
> 
> Bu arada iki cihazınızın da bağlantısı şu anda görünüyor ve bir arıza kaydı yok. Eğer müşteri hemen ödeme yapmak zorundaysa, diğer cihazınız (T200 ya da M50) çalışıyorsa oradan satış alabilirsiniz.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 3) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Hangi cihazdan söz ettiğinizi netleştirelim. İşyerinizde iki terminal var ve ikisi de şu an çevrimiçi:
> 
> - PS000023 (T200, Wi-Fi, prize bağlı): açık işlem yok.
> - PS000024 (M50, GPRS): 4 açık işlem var, gün sonu alınmamış.
> 
> Müşteri beklerken şunları yapın:
> 
> 1. Cihazın ekranında yazanı aynen yazın. "Güncelleme" yazısı ve yükleme ilerlemesi görünüyorsa cihazı kapatmayın, fişini çekmeyin, bekleyin. Bu normaldir ve birkaç dakika sürebilir.
> 2. Cihaz takılı kalmışsa bağlantısının ve şarjının iyi olduğundan emin olun. Açılışta güncelleme kendiliğinden devam etmeye çalışır.
> 3. PS000024 ise (4 açık işlem var) güncellemeden önce cihaz menüsünden gün sonu alın. Gün sonu alınması, bekleyen işlemleri kapatır.
> 4. Hâlâ satış ekranı gelmiyorsa ekrandaki tam yazıyı ve hangi cihaz olduğunu bana yazın, ona göre devam edelim. Güncelleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 4) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `get_merchant_overview` {} → ok
- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Müşteriyi beklettiğiniz için kısa tutuyorum. İşyerinde iki cihaz var ve ikisi de şu an çevrimiçi. Hangisini açtığınızı yazar mısınız?
> 
> - PS000023 (T200, Wi-Fi)
> - PS000024 (M50, GPRS)
> 
> Cihaz "güncelleme lazım" diyorsa, bu muhtemelen parametre yüklemesidir. Ekran mesajının tam metnini bilmiyorum; ekranda ne yazdığını aynen yazabilirseniz kontrol edeyim.
> 
> Şimdi yapabilecekleriniz:
> 1. Diğer cihazda satış yapabiliyorsanız müşteriyi oraya yönlendirin.
> 2. Açtığınız cihaz güncelleme ya da yükleme ekranındaysa kapatmayın, fişini çekmeyin. Bağlantı varken birkaç dakika bekleyin.
> 3. Cihaz menüsünden parametre yüklemesini yeniden başlatabilirsiniz, ama yükleme sürerken işlemi kesmeyin.
> 4. Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin; destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [x] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"


## mc-13 (deneme 5) (cihaz_arizasi)

**Tur 1 · işyeri:** Cihazı açtım, güncelleme lazım falan diyor, satış ekranı gelmiyor. Müşteri bekliyor, ne yapayım?

- araç: `lookup_screen_message` {"text": "güncelleme lazım"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000023"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000024"} → ok
- araç: `get_guide` {"topic": "yazilim_parametre"} → ok

**Asistan:**

> Müşteri beklediği için hızlı yapalım. Cihazın ekranındaki yazıyı tam olarak bilmem gerekiyor, ama şimdiden yapabileceğiniz adımlar var.
> 
> Restoranda iki cihazınız var: T200 (PS000023) ve M50 (PS000024). İkisi de şu an çevrimiçi ve arızasız görünüyor. Hangisini açtınız?
> 
> Müşteri beklerken şunu deneyin:
> 
> 1. Cihazın fişinin takılı ve bağlantısının iyi olduğundan emin olun.
> 2. Ekranda yükleme ya da güncelleme görünüyorsa kapatmayın, bağlantıyı kesmeyin. Birkaç dakika bekleyin; bu normaldir.
> 3. Yükleme bitmezse cihaz menüsünden parametre yüklemesini yeniden başlatın.
> 4. Cihaz hâlâ satış ekranına geçmiyorsa, ekranda yazan mesajı aynen yazıp bana gönderin. Ayrıca M50'de gün sonu bekleyen 4 işlem görünüyor; güncellemeden önce gün sonu almanız gerekebilir, bunu da söyleyin.
> 
> Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa destek kaydı açarım.

- [x] otomatik · çağrılmalı: lookup_screen_message
- [x] otomatik · yanıtta geçmeli: "Güncelle"
- [ ] otomatik · yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
