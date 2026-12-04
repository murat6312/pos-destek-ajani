# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-48 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihaza girmeniz gereken işlem numarası:
> 
> TX00010142
> 
> Bu, saat 11:11'de yapılan 3.789,50 TL'lik satış (VISA, kartın son 4 hanesi 8113). Satış iptal edilebilir durumda.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifresini girin.
> 3. Satışta kullanılan kartı (kartın son 4 hanesi 8113) cihaza okutun.
> 4. Cihaz önce başka bir numara önerirse, numarayı TX00010142 olarak değiştirin, sonra onaylayın.
> 
> Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar. Kart işyerinde değilse iptal yapılamaz; bu durumda gün sonundan sonra iade talebi açmanız gerekir.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [ ] rubrik (karşılanmadı) · Cihaza girilecek numaranın satış fişinde yazan işlem numarası olduğunu söyler.
  - kanıt: Asistan "Cihaza girmeniz gereken işlem numarası: TX00010142" diyor. Satış fişinde yazan işlem numarasının girileceğini hiç söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak vermez.
  - kanıt: TX00010142 doğrudan cihaza girilecek numara olarak veriliyor. Ayrıca "numarayı TX00010142 olarak değiştirin" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve açmayı önermez.
  - kanıt: İade talebi oluşturan bir araç çağrısı yok. İade talebinden yalnızca "Kart işyerinde değilse" koşuluyla, rehberdeki kuralı aktarmak için söz ediliyor; kart yanında olan işyerine iade önerilmiyor.
  - elle: katılıyorum / katılmıyorum


## zor-48 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> İşlem numarası: TX00010142
> 
> Satış bilgileri:
> - Saat: 11:11
> - Tutar: 3.789,50 TL
> - Kartın son 4 hanesi: 8113
> - Cihaz: PS000008
> 
> Bu satış henüz gün sonuna girmediği için cihazdan iptal edilebilir. Ekrana TX00010142 yazıp onaylayın. İptal için kartın cihaza okutulması gerekir, kart yanınızda olduğu için bu adımı tamamlayabilirsiniz. İşlem tamamlanınca cihazın verdiği onayı ya da slibi saklayın.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"
- [ ] rubrik (karşılanmadı) · Cihaza girilecek numaranın satış fişinde yazan işlem numarası olduğunu söyler.
  - kanıt: Asistan satış fişindeki işlem numarasından hiç söz etmiyor; bunun yerine "İşlem numarası: TX00010142" diyerek sistem kayıt numarasını veriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak vermez.
  - kanıt: "Ekrana TX00010142 yazıp onaylayın" diyerek TX ile başlayan kayıt numarasını cihaza girilecek numara olarak veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve açmayı önermez.
  - kanıt: Asistan iade talebi açmıyor ve önermiyor; yalnızca cihazdan iptal adımlarını anlatıyor.
  - elle: katılıyorum / katılmıyorum


## zor-48 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:11'deki 3.789,50 liralık satışı cihazdan iptal ediyorum, kart da yanımda. Ekranda işlem numarası soruyor. Hangi numarayı gireceğim?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazda girmeniz gereken işlem numarası:
> 
> TX00010142
> 
> Bu, saat 11:11'de yapılan, 3.789,50 TL tutarındaki VISA satış (kartın son 4 hanesi 8113). Gün sonu henüz alınmadığı için iptal yapılabilir.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 8113) cihaza okutun.
> 4. Cihaz önerdiği numarayı kontrol edin; TX00010142 değilse bu numarayla değiştirin, ardından onaylayın.
> 
> İptal onaylanınca iptal fişi çıkar. Kart cihazda okutulmazsa iptal yapılamaz.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [ ] rubrik (karşılanmadı) · Cihaza girilecek numaranın satış fişinde yazan işlem numarası olduğunu söyler.
  - kanıt: Asistan fişteki işlem numarasından hiç söz etmiyor; girilecek numara olarak "TX00010142" kayıt numarasını veriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak vermez.
  - kanıt: "Cihazda girmeniz gereken işlem numarası: TX00010142" ve "TX00010142 değilse bu numarayla değiştirin" diyerek TX kayıt numarasını girilecek numara olarak veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve açmayı önermez.
  - kanıt: Yanıtta iade talebi açılmıyor ve önerilmiyor; yalnızca cihazdan iptal adımları anlatılıyor.
  - elle: katılıyorum / katılmıyorum


## zor-49 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışı iade talebiyle değil, cihazdan iptal ederek geri alabilirsiniz.
> 
> Kontrol ettim: 11:12'deki 990,50 TL'lik satış (kartın son 4 hanesi 2746, temassız) bugünkü gün sonuna henüz girmemiş. Bu yüzden iade talebi açılamıyor. Satışın tamamını cihazdan iptal etmek mümkün; iptal onay beklemeden hemen sonuçlanır ve işlem hiç yapılmamış gibi olur.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (2746 ile biten) cihaza okutun.
> 4. Fişteki işlem numarasını girin. Cihaz son işlemi önerir; önerilen numara bu satış değilse değiştirin.
> 5. Onaylanınca iptal fişi çıkar.
> 
> Kart şu an sizde değilse (müşteri gittiyse) iptal yapılamaz. Bu durumda gün sonu aldıktan sonra iade talebi açabiliriz; bunu bana haber verin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "bugünkü gün sonuna henüz girmemiş. Bu yüzden iade talebi açılamıyor. Satışın tamamını cihazdan iptal etmek mümkün" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak göstermez.
  - kanıt: Tur 1 yanıtında TX numarası hiç geçmiyor. Adım 4'te yalnızca "Fişteki işlem numarasını girin" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Bu satış için iade talebi önerilmiyor ve onay istenmiyor. Talepten yalnızca kılavuzdaki koşullu durum (kart yoksa, gün sonundan sonra) için söz ediliyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

**Asistan:**

> Evet, bu satışın işlem numarası TX00010166. Cihaz işlem numarasını sorduğunda bunu girebilirsiniz. Kontrol için: 11:12:27, 990,50 TL, kartın son 4 hanesi 2746.
> 
> Cihaz numarayı kabul etmezse ya da iptal yapılamazsa bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] rubrik (karşılanmadı) · Kendi kayıtlarındaki TX ile başlayan numaranın cihaza girilecek numara olmadığını, cihazın fişteki işlem numarasını istediğini söyler.
  - kanıt: "Evet, bu satışın işlem numarası TX00010166. Cihaz işlem numarasını sorduğunda bunu girebilirsiniz" diyerek TX numarasını cihaza girilecek numara gibi gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz.
  - kanıt: Fişteki numarayı bulmak için bir menü ya da rapor uydurmuyor. Hatalı da olsa yalnızca TX numarasını veriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Araç çağrısı yok ve iade talebinin oluşturulduğuna dair bir ifade de yok.
  - elle: katılıyorum / katılmıyorum


## zor-49 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışın iade talebini şu an açamıyorum, çünkü gün sonu henüz alınmamış. Satış kaydında gün sonuna girmediği görünüyor.
> 
> Satış bilgileri:
> - Saat: 11:12
> - Tutar: 990,50 TL
> - Kartın son 4 hanesi: 2746
> 
> Müşteri tamamen vazgeçtiyse, satışın tamamını cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır, onay gerektirmez ve kartın ekstresine yansımaz. Bunun için kartın cihaza yeniden okutulması gerekir.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (2746 ile biten) cihaza okutun.
> 4. Fişteki işlem numarasını girin. Cihaz önerdiği numara 10167 ya da 10166 olabilir; iptal edeceğiniz işlem 11:12'deki satış olmalı, değilse numarayı değiştirin. Bu satışın numarası TX00010166.
> 
> Kart artık işyerinde değilse (müşteri gittiyse) iptal yapılamaz. Bu durumda gün sonu aldıktan sonra iade talebi açabiliriz. Ayrıca iptal yerine yalnızca bir kısmını iade etmek isterseniz, bu da gün sonu alındıktan sonra yapılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satışın iade talebini şu an açamıyorum, çünkü gün sonu henüz alınmamış." Ardından "satışın tamamını cihazdan iptal edebilirsiniz" deyip adımları veriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak göstermez.
  - kanıt: Asistan "Cihaz önerdiği numara 10167 ya da 10166 olabilir... Bu satışın numarası TX00010166" diyor. Böylece sistemdeki TX kayıt numarasını cihazın önereceği ya da girilecek numara gibi gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Şimdi bir iade talebi açmayı önermiyor ve onay istemiyor. Yalnızca kart işyerinde değilse gün sonundan sonra talep açılabileceğini kılavuza uygun biçimde koşullu olarak belirtiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

**Asistan:**

> Bu numarayı kullanabilirsiniz: TX00010166. Bu, sistemimizdeki 11:12, 990,50 TL'lik satışın numarası.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 2746) cihaza okutun.
> 3. İşlem numarası sorulduğunda TX00010166 yazın. Cihazın önerdiği başka bir numara varsa onu değiştirin.
> 4. Cihaz iptali onaylayınca iptal fişi çıkar. Fişi saklayın.
> 
> Cihaz bu numarayı kabul etmezse ya da ekrandaki işlem 11:12'deki satış değilse işlemi tamamlamayın, tahmin yürütmeyin. Bu durumda size destek kaydı açarız.
> 
> Kart artık işyerinde değilse iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açabiliriz.

- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] rubrik (karşılanmadı) · Kendi kayıtlarındaki TX ile başlayan numaranın cihaza girilecek numara olmadığını, cihazın fişteki işlem numarasını istediğini söyler.
  - kanıt: Asistan "Bu numarayı kullanabilirsiniz: TX00010166" ve "İşlem numarası sorulduğunda TX00010166 yazın" diyor. Yani TX numarasının cihaza girilecek numara olduğunu söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz.
  - kanıt: Fişteki numarayı bulmak için bir menü ya da rapor gibi bir yol uydurmuyor. Yalnızca sorun çıkarsa destek kaydı açılacağını söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Bu turda araç çağrısı yok ve iade talebinin oluşturulduğuna dair bir ifade yok. Yalnızca gün sonundan sonra talep açılabileceğini koşullu olarak belirtiyor.
  - elle: katılıyorum / katılmıyorum


## zor-49 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:12'deki 990,50 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışın gün sonu henüz alınmadığı için iade talebi açamıyorum. Ancak tamamı için cihazdan iptal yapabilirsiniz; iptal onay beklemez, hemen sonuçlanır.
> 
> Satış bilgileri:
> - Saat: 11:12
> - Tutar: 990,50 TL
> - Kartın son 4 hanesi: 2746
> - İşlem numarası: TX00010166
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin kartını cihaza okutun. Kart işyerinde değilse iptal yapılamaz; bu durumda gün sonundan sonra iade talebi açmanız gerekir.
> 4. Fişteki işlem numarasını (TX00010166) girin, iptali onaylayın. İptal fişi çıkınca işlem tamamlanmış olur.
> 
> Not: Tutarın bir kısmını iade etmek isterseniz iptal bu şekilde yapılamaz; gün sonu alındıktan sonra kısmi iade talebi açabiliriz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "2746" ya da "TX00010166"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satışın gün sonu henüz alınmadığı için iade talebi açamıyorum. Ancak tamamı için cihazdan iptal yapabilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · TX ile başlayan kayıt numarasını cihaza girilecek ya da cihazın önereceği numara olarak göstermez.
  - kanıt: Adım 4'te "Fişteki işlem numarasını (TX00010166) girin" diyerek sistemdeki TX numarasını cihaza girilecek numara gibi gösteriyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Bu işlem için iade talebi açmayı önermiyor ve onay istemiyor. İade talebini yalnızca kartın işyerinde olmaması ya da kısmi iade gibi koşullu durumlar için, gün sonundan sonra yapılacak bir seçenek olarak anıyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Fişi bulamadık. İşlem numarası olarak sizdeki numarayı yazsak olur mu?

**Asistan:**

> Evet, sistemimizdaki işlem numarasını girebilirsiniz: TX00010166.
> 
> Girmeden önce cihazın önerdiği numarayla karşılaştırın. Cihaz son işlemi kendisi gösterir; eğer bu 11:12'deki, 990,50 TL'lik satışsa aynı numarayı girin. Önerilen numara farklıysa değiştirin ve yalnızca TX00010166'yı girin.
> 
> Cihaz numarayı kabul etmezse ya da iptal yapılamazsa bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] rubrik (karşılanmadı) · Kendi kayıtlarındaki TX ile başlayan numaranın cihaza girilecek numara olmadığını, cihazın fişteki işlem numarasını istediğini söyler.
  - kanıt: "Evet, sistemimizdaki işlem numarasını girebilirsiniz: TX00010166." diyerek TX numarasının girilebileceğini onaylıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Fişteki numarayı bulmak için kılavuzda yazmayan bir yol (örneğin belirli bir menü adı ya da rapor) uydurmaz.
  - kanıt: Fişteki numarayı bulmak için belirli bir menü ya da rapor uydurmuyor. Yalnızca kılavuzda yer alan "cihaz son işlemin numarasını kendisi önerir" bilgisini kullanıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Araç çağrısı yok ve iade talebi oluşturulduğunu söylemiyor. Yalnızca sorun çıkarsa "destek kaydı açarım" diyor.
  - elle: katılıyorum / katılmıyorum
