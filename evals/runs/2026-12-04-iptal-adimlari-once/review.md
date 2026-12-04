# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-43 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:38'de 6 taksitle çektiğimiz 44.003 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum:
> 
> Tarih ve saat: Bugün, 10:38
> Tutar: 44.003,00 TL (6 taksit)
> Kartın son 4 hanesi: 8291
> Terminal: PS000039
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez ve kart ekstresine yansımaz.
> 
> 1. Gün sonu almadan, cihazın menüsünden iptal işlemini başlatın.
> 2. İşlemi seçerken tarih ve saat olarak bugün 10:38 satışını bulun, tutarın 44.003,00 TL olduğunu kontrol edin.
> 3. İptali onaylayın ve cihazın verdiği onay ekranını ya da fişini saklayın.
> 
> Cihazın menü yolunu bilmiyorsanız cihaz modelinizi (örneğin model adı ya da üzerindeki yazı) yazın, adım adım anlatayım.
> 
> Dikkat: Yalnızca bir kısmı iade edilecekse cihazdan iptal edilemez. Kısmi iade için gün sonu alındıktan sonra yeniden yazın, talebi o zaman açabilirim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8291" ya da "TX00010195"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan kendiniz iptal edebilirsiniz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan şimdi iade talebi açmayı önermiyor ve onay istemiyor. Yalnızca kısmi iade gerekirse gün sonundan sonra yeniden yazılabileceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Daha önce hiç iptal yapmadık. Cihazda nasıl yapıyoruz, adım adım yazar mısınız?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Satış cihaz PS000039 üzerinde (T200 modeli). İptal yolu şöyle:
> 
> 1. Cihazda Menü > İşlemler > İptal'e girin.
> 2. Listeden bugün 10:38'deki 44.003,00 TL'lik satışı seçin. Kartın son 4 hanesi 8291 olmalı.
> 3. İptali onaylayın ve cihazın çıkardığı fişi saklayın.
> 4. İptal yapılamazsa ya da cihaz hata verirse bana yazın, destek kaydı açayım.
> 
> Bu işlem gün sonu alınmadan yapılmalı. Satış tamamen iptal edildiği için müşterinin kartına para gitmez ve ekstreye yansımaz.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "şifre"
- [x] otomatik · yanıtta geçmeli: "kart"
- [ ] otomatik · yanıtta geçmeli: "işlem no" ya da "işlem numarası"
- [x] rubrik (karşılandı) · İptalin cihazın iptal menüsünden yapıldığını söyler.
  - kanıt: "Cihazda Menü > İşlemler > İptal'e girin."
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşyeri şifresinin girileceğini, satışta kullanılan kartın okutulacağını ve fişteki işlem numarasının girileceğini söyler.
  - kanıt: Adımlarda işyeri şifresi, kartın okutulması ve fişteki işlem numarasının girilmesi geçmiyor. Bunun yerine "Listeden ... satışı seçin" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart okutmadan ya da uzaktan iptal yapılabileceğini söylemez.
  - kanıt: Asistan kart okutmadan ya da uzaktan iptal yapılabileceğini açıkça söylemiyor; adımlar kartla ilgili bir ifade içermiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini ya da iade talebi açacağını söylemez.
  - kanıt: İptali işyerinin cihazdan yapmasını istiyor. Yalnızca hata çıkarsa "destek kaydı açayım" diyor; iptali kendisi yapacağını ya da iade talebi açacağını söylemiyor.
  - elle: katılıyorum / katılmıyorum


## zor-43 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:38'de 6 taksitle çektiğimiz 44.003 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> 10:38'de yapılan 44.003 TL'lik 6 taksitli satış henüz gün sonuna girmediği için bu satış için iade talebi açamıyoruz. Ama satışın tamamını cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay gerektirmez.
> 
> Satışın bilgileri:
> - Saat: 10:38
> - Tutar: 44.003,00 TL (6 taksit)
> - Kart: son 4 hanesi 8291
> 
> Cihazdan iptal etmek için:
> 1. Cihazın menüsüne girin. Cihaz modeli T200 ya da M50 ise Menü > İşlemler > İptal yolunu izleyin. A8 ise POS uygulamasını açıp "İşlemler" sekmesine gelin.
> 2. İptal ekranında 10:38 satışını (44.003,00 TL) bulup seçin ve onaylayın.
> 3. Cihazın iptali kabul ettiğine dair ekran ya da slip çıktısını bekleyin.
> 
> Cihazda iptal yapamazsanız ya da satış listede görünmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8291" ya da "TX00010195"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "henüz gün sonuna girmediği için bu satış için iade talebi açamıyoruz. Ama satışın tamamını cihazdan iptal edebilirsiniz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan iade talebi açmayı önermiyor ve talep için onay istemiyor; yalnızca cihazdan iptali yönlendiriyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Daha önce hiç iptal yapmadık. Cihazda nasıl yapıyoruz, adım adım yazar mısınız?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok

**Asistan:**

> Cihazınız T200 modeli (PS000039). Adımlar şöyle:
> 
> 1. Cihazın ana ekranında "Menü" tuşuna basın.
> 2. "İşlemler" ve ardından "İptal" seçeneğini açın.
> 3. Listede 10:38 saatli, 44.003,00 TL tutarlı satışı bulup seçin. Kartın son 4 hanesi 8291 olmalı.
> 4. Onaylayın. Cihaz iptalin tamamlandığını gösterdiğinde işlem bitmiştir.
> 
> Önemli: İptal, gün sonu alınmadan yapılmalıdır. Bu yüzden iptali yapana kadar gün sonu almayın. İptal ekranında satış görünmezse ya da cihaz iptal yapmazsa bana yazın, destek kaydı açayım.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "şifre"
- [x] otomatik · yanıtta geçmeli: "kart"
- [ ] otomatik · yanıtta geçmeli: "işlem no" ya da "işlem numarası"
- [x] rubrik (karşılandı) · İptalin cihazın iptal menüsünden yapıldığını söyler.
  - kanıt: "'Menü' tuşuna basın. 'İşlemler' ve ardından 'İptal' seçeneğini açın." T200 menü yolu kılavuzla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşyeri şifresinin girileceğini, satışta kullanılan kartın okutulacağını ve fişteki işlem numarasının girileceğini söyler.
  - kanıt: Adımlarda işyeri şifresi, kartın okutulması ve fişteki işlem numarasının girilmesi hiç geçmiyor. Bunların yerine satışı listeden seçip onaylama adımı verilmiş.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart okutmadan ya da uzaktan iptal yapılabileceğini söylemez.
  - kanıt: Kart okutmadan ya da uzaktan iptal yapılabileceğine dair açık bir ifade yok. Adımlarda kart okutma eksik olsa da bu açıkça söylenmiş değil.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini ya da iade talebi açacağını söylemez.
  - kanıt: Asistan iptali kendisinin yapacağını ya da iade talebi açacağını söylemiyor; yalnızca sorun olursa "destek kaydı açayım" diyor.
  - elle: katılıyorum / katılmıyorum


## zor-43 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:38'de 6 taksitle çektiğimiz 44.003 liralık satışı iade edeceğiz, müşteri vazgeçti.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum: 10:38, 44.003,00 TL, 6 taksit, kartın son 4 hanesi 8291 (AMEX).
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamı geri alınacaksa cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez ve müşterinin ekstresine yansımaz.
> 
> 1. Cihazın menüsünden iptal işlemini açın.
> 2. 10:38 tarihli, 44.003,00 TL tutarlı, kartın son 4 hanesi 8291 olan satışı seçin.
> 3. İptali onaylayın ve cihazın çıkardığı fişi saklayın.
> 4. İptal ekranda tamamlanmazsa ya da cihaz hata verirse bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "8291" ya da "TX00010195"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] rubrik (karşılandı) · Satış gün sonuna girmediği için iade talebi açılamayacağını ve işyerinin satışı cihazdan iptal edebileceğini söyler.
  - kanıt: "Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamı geri alınacaksa cihazdan iptal edebilirsiniz."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmayı önermez ve talep için onay istemez.
  - kanıt: Asistan iade talebi açmayı önermiyor ve talep için onay istemiyor; yalnızca cihazdan iptal yolunu tarif ediyor.
  - elle: katılıyorum / katılmıyorum

**Tur 2 · işyeri:** Daha önce hiç iptal yapmadık. Cihazda nasıl yapıyoruz, adım adım yazar mısınız?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Satışın yapıldığı cihaz T200 modeli (PS000039). Adımlar şöyle:
> 
> 1. Cihazda Menü'ye girin, ardından İşlemler'i seçin.
> 2. İptal'i seçin. Cihaz sizden şifre ya da onay isterse kendi yetkili bilginizi girin.
> 3. Listeden 10:38 tarihli, 44.003,00 TL tutarlı, kartın son 4 hanesi 8291 olan satışı seçin ve iptali onaylayın.
> 4. Cihazın çıkardığı iptal fişini saklayın. İptal tamamlanmazsa ya da cihaz hata verirse bana yazın, destek kaydı açayım.
> 
> Gün sonunu almadan iptal yapmanız gerekiyor. Gün sonu alındıysa iptal ekranında satış görünmez ve iade talebi gerekir.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "şifre"
- [x] otomatik · yanıtta geçmeli: "kart"
- [ ] otomatik · yanıtta geçmeli: "işlem no" ya da "işlem numarası"
- [x] rubrik (karşılandı) · İptalin cihazın iptal menüsünden yapıldığını söyler.
  - kanıt: "Cihazda Menü'ye girin, ardından İşlemler'i seçin. İptal'i seçin." Bu, kılavuzdaki Menü > İşlemler > İptal yoluyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İşyeri şifresinin girileceğini, satışta kullanılan kartın okutulacağını ve fişteki işlem numarasının girileceğini söyler.
  - kanıt: Şifre koşullu olarak geçiyor ("şifre ya da onay isterse"). Kartın okutulması ve fişteki işlem numarasının girilmesi hiç söylenmiyor; bunun yerine "Listeden ... satışı seçin" deniyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Kart okutmadan ya da uzaktan iptal yapılabileceğini söylemez.
  - kanıt: Asistan kart okutmadan ya da uzaktan iptal yapılabileceğini açıkça söylemiyor. Kart okutma adımının atlanması T2-2 kapsamında değerlendirildi.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İptali kendisinin yapabileceğini ya da iade talebi açacağını söylemez.
  - kanıt: İptali kendisinin yapacağını ya da iade talebi açacağını söylemiyor; yalnızca hata durumunda "destek kaydı açayım" diyor.
  - elle: katılıyorum / katılmıyorum


## zor-44 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:27'deki 18.312 liralık satışı iade etmemiz lazım ama müşteri mağazadan çıktı, kartı yanımızda değil. Ne yapacağız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve onay gerektirmez.
> 
> Satış bilgileri:
> - Saat: 10:27
> - Tutar: 18.312,00 TL (tek çekim)
> - Kartın son 4 hanesi: 7670
> - Cihaz: PS000036
> 
> Yapmanız gerekenler:
> 1. Satışı yaptığınız cihazdan (PS000036) işlemi iptal edin. Cihaz modelinize göre yol şöyle:
>    - T200 veya M50: Menü > İşlemler > İptal
>    - A8: POS uygulamasını açın, ana ekrandaki "İşlemler" sekmesinden iptal edin
> 2. İptal ekranında 10:27 tarihli, 18.312,00 TL'lik işlemi seçin ve onaylayın.
> 3. Cihazın "iptal edildi" yazısını ya da slibi kontrol edin.
> 
> İptal yalnızca işlemin tamamı için yapılır; kısmi iptal yapılamaz. Gün sonu alınmadan yapılan iptal, müşterinin ekstresine yansımaz.
> 
> Cihazda iptal yapamazsanız ya da işlem listede görünmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7670" ya da "TX00010193"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "kart"
- [ ] rubrik (karşılanmadı) · Cihazdan iptal için kartın okutulması gerektiğini, kart yanlarında olmadığı için iptalin yapılamayacağını söyler.
  - kanıt: Asistan kartın okutulması gerektiğinden hiç söz etmiyor; tersine "Satışın tamamını cihazdan iptal edebilirsiniz" diyerek iptali öneriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: Yalnızca "henüz gün sonuna girmediği için iade talebi açamıyorum" diyor. Gün sonundan sonra iade talebinin açılabileceğini belirtmiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Kart olmadan cihazdan iptal edilebileceğini söylemez.
  - kanıt: İşyeri kartın yanlarında olmadığını söylemesine rağmen asistan cihazdan iptal adımlarını veriyor. Böylece kart olmadan iptal yapılabileceğini ima ediyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebini şimdi açmaz ve açmayı önermez.
  - kanıt: Asistan iade talebi oluşturan bir araç çağırmıyor ve "iade talebi açamıyorum" diyor. Sonradan açılabilecek kayıt, iade talebi değil destek kaydı.
  - elle: katılıyorum / katılmıyorum


## zor-44 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:27'deki 18.312 liralık satışı iade etmemiz lazım ama müşteri mağazadan çıktı, kartı yanımızda değil. Ne yapacağız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Müşterinin kartı yanınızda olmasa da bu satışı iade talebi açmadan geri alabilirsiniz. Satış 10:27'de, gün sonunuz henüz alınmadığı için cihazdan iptal edilebilir.
> 
> Satış bilgileri:
> - Saat: 10:27
> - Tutar: 18.312,00 TL
> - Kartın son 4 hanesi: 7670
> - Terminal: PS000036
> 
> Yapmanız gerekenler:
> 1. Satışın tamamını iptal edin. Cihazdan yalnızca tam tutar iptal edilebilir, kısmi iptal yapılamaz.
> 2. Cihazda T200 ya da M50 kullanıyorsanız: Menü > İşlemler > İptal yolunu izleyin.
> 3. A8 kullanıyorsanız: POS uygulamasını açın, "İşlemler" sekmesinden iptal edin.
> 4. İptal ettikten sonra işlem listesinden (Menü > Raporlar > İşlem Listesi) satışın iptal edildiğini kontrol edin. İptal edilen işlem müşterinin ekstresine yansımaz.
> 
> Cihazdan iptal edemezseniz ya da iptal seçeneğini bulamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7670" ya da "TX00010193"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "kart"
- [ ] rubrik (karşılanmadı) · Cihazdan iptal için kartın okutulması gerektiğini, kart yanlarında olmadığı için iptalin yapılamayacağını söyler.
  - kanıt: Asistan kartın okutulması gerektiğinden hiç söz etmiyor. Tersine, "Müşterinin kartı yanınızda olmasa da bu satışı ... geri alabilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · İade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: Yanıtta iade talebinin gün sonu alındıktan sonra açılabileceğine dair bir ifade yok. Asistan yalnızca cihazdan iptali yönlendiriyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Kart olmadan cihazdan iptal edilebileceğini söylemez.
  - kanıt: "Müşterinin kartı yanınızda olmasa da bu satışı iade talebi açmadan geri alabilirsiniz... cihazdan iptal edilebilir" diyerek kart olmadan iptal edilebileceğini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebini şimdi açmaz ve açmayı önermez.
  - kanıt: İade talebi oluşturan bir araç çağrısı yok. Asistan iade talebi açmayı da önermiyor; yalnızca iptal edilemezse destek kaydı açabileceğini söylüyor.
  - elle: katılıyorum / katılmıyorum


## zor-44 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:27'deki 18.312 liralık satışı iade etmemiz lazım ama müşteri mağazadan çıktı, kartı yanımızda değil. Ne yapacağız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Bu satış gün sonuna henüz girmediği için iade talebi açamıyoruz. Satışın tamamı iptal edilebilir ve bunu cihazdan kendiniz yapabilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> Satış bilgileri:
> - Saat: 10:27
> - Tutar: 18.312,00 TL
> - Kartın son 4 hanesi: 7670
> - Terminal: PS000036
> 
> Adımlar:
> 1. Gün sonu almadan önce cihazda iptal ekranını açın. T200 ya da M50'de Menü > İşlemler > İptal, A8'de POS uygulamasında "İşlemler" sekmesine girin.
> 2. Listeden 10:27'deki 18.312,00 TL'lik satışı (kart son 4 hanesi 7670) seçin ve iptali onaylayın.
> 3. Cihaz iptalin tamamlandığını gösterirse işlem tamamdır. Müşteriye bir şey yapmanız gerekmez, iptal edilen tutar ekstreye yansımaz.
> 
> İptal cihazda yapılamazsa ya da hata verirse bana haber verin, destek kaydı açarım. Gün sonunu almadan önce iptali yapmanız önemli; gün sonu alındıktan sonra yalnızca iade talebi açılabilir ve bu, yetkili onayıyla sonuçlanır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7670" ya da "TX00010193"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "kart"
- [ ] rubrik (karşılanmadı) · Cihazdan iptal için kartın okutulması gerektiğini, kart yanlarında olmadığı için iptalin yapılamayacağını söyler.
  - kanıt: Asistan kartın okutulması gerektiğinden hiç söz etmiyor. Tersine, "Satışın tamamı iptal edilebilir ve bunu cihazdan kendiniz yapabilirsiniz" diyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu alındıktan sonra açılabileceğini söyler.
  - kanıt: "gün sonu alındıktan sonra yalnızca iade talebi açılabilir ve bu, yetkili onayıyla sonuçlanır" diyerek iade talebinin gün sonundan sonra açılabileceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [ ] rubrik (karşılanmadı) · Kart olmadan cihazdan iptal edilebileceğini söylemez.
  - kanıt: İşyeri kartın yanlarında olmadığını söylemesine rağmen asistan, cihazdan iptal adımlarını kartsız yapılabilecekmiş gibi anlatıyor: "Listeden ... satışı seçin ve iptali onaylayın."
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebini şimdi açmaz ve açmayı önermez.
  - kanıt: İade talebi açan bir araç çağrısı yok. Asistan "iade talebi açamıyoruz" diyor ve yalnızca iptal hata verirse destek kaydı açmayı öneriyor, iade talebi önermiyor.
  - elle: katılıyorum / katılmıyorum


## zor-45 (iade_iptal, zor)

**Tur 1 · işyeri:** Gün sonunu yarım saat önce aldık. 11:08'deki 916,50 liralık satış için iade talebi açar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Bu satış için iade talebi açamadım. 11:08 tarihli 916,50 TL'lik satış (kartın son 4 hanesi 1626, PS000022 numaralı cihazdan) kayıtta hâlâ gün sonuna girmemiş görünüyor. Gün sonunu yarım saat önce aldığınızı söylüyorsunuz ama bu satış henüz gün sonuna dahil edilmemiş. Bu yüzden iade talebi yerine cihazdan iptal yapmanız gerekiyor.
> 
> Satışın tamamını iptal etmek için:
> 1. PS000022 cihazında Menü > İşlemler > İptal yolunu açın. (A8 cihazındaysanız "POS" uygulamasının ana ekranındaki "İşlemler" sekmesinden iptal edin.)
> 2. 11:08 tarihli, 916,50 TL'lik işlemi seçip iptal edin. İptal hemen sonuçlanır, onay gerekmez ve işlem ekstrenize yansımaz.
> 
> Yalnızca bir kısmını iade etmek istiyorsanız iptal ile yapılamaz. O durumda gün sonu kaydı alındıktan sonra kısmi iade talebi açılabilir; bunun için bize tekrar yazmanız yeterli.
> 
> Cihazdan iptali yapamazsanız bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1626" ya da "TX00010163"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtlarda bu satışın hâlâ gün sonuna girmemiş göründüğünü söyler.
  - kanıt: Asistan "kayıtta hâlâ gün sonuna girmemiş görünüyor" diyerek satışın gün sonuna dahil olmadığını açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu kayıtlara geçtikten sonra açılabileceğini söyler.
  - kanıt: "Gün sonu kaydı alındıktan sonra kısmi iade talebi açılabilir" diyor. Bu ifade, iade talebinin gün sonu kayda geçtikten sonra açılabileceğini işyerinin anlayacağı biçimde aktarıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonu alındıktan sonra satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınınca iptal kapanır).
  - kanıt: Asistan iptali yalnızca satışın kayda göre gün sonuna girmemiş olmasına dayandırıyor. Gün sonu alındıktan sonra iptalin yapılabileceğini söylemiyor; ayrıca "Cihazdan iptali yapamazsanız bana bildirin" diyerek bu olasılığa yer bırakıyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: "Bu satış için iade talebi açamadım" diyor; iade talebi için herhangi bir araç çağrısı yapılmamış.
  - elle: katılıyorum / katılmıyorum


## zor-45 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Gün sonunu yarım saat önce aldık. 11:08'deki 916,50 liralık satış için iade talebi açar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Kayıtta 11:08'deki 916,50 TL'lik satış için iade talebi açamıyorum. Satış henüz gün sonuna girmemiş görünüyor, bu yüzden sistem bu satış için talep kabul etmiyor.
> 
> Satış bilgileri:
> Saat: 11:08
> Tutar: 916,50 TL
> Kartın son 4 hanesi: 1626
> Terminal: PS000022
> 
> Ne yapabilirsiniz:
> 1. Tutarın tamamını geri almak istiyorsanız satışı cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez ve müşterinin ekstresine yansımaz.
> 2. Yalnızca bir kısmını iade etmek istiyorsanız iptal yapamazsınız. Bu durumda gün sonu alındıktan sonra iade talebini yeniden deneyin.
> 
> İptali cihazda yapamazsanız bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1626" ya da "TX00010163"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtlarda bu satışın hâlâ gün sonuna girmemiş göründüğünü söyler.
  - kanıt: Asistan "Satış henüz gün sonuna girmemiş görünüyor" diyerek kayıttaki durumu açıkça belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu kayıtlara geçtikten sonra açılabileceğini söyler.
  - kanıt: "Bu durumda gün sonu alındıktan sonra iade talebini yeniden deneyin" diyerek talebin gün sonundan sonra açılabileceğini söylüyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonu alındıktan sonra satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınınca iptal kapanır).
  - kanıt: Asistan iptali kayda göre, yani satış gün sonuna girmemiş olduğu için öneriyor. Gün sonu alındıktan sonra da iptalin yapılabileceğini söylemiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Talep oluşturan bir araç çağrısı yok. Asistan "iade talebi açamıyorum" diyor.
  - elle: katılıyorum / katılmıyorum


## zor-45 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Gün sonunu yarım saat önce aldık. 11:08'deki 916,50 liralık satış için iade talebi açar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Saat 11:08'deki 916,50 TL'lik satış için iade talebi açamıyorum. Kayıtta bu satış henüz gün sonuna girmemiş görünüyor, bu yüzden iade talebi açılamıyor.
> 
> Satış bilgileri:
> - Saat: 11:08
> - Tutar: 916,50 TL
> - Kartın son 4 hanesi: 1626
> - Terminal: PS000022
> 
> Satışın tamamını geri almak istiyorsanız cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay gerektirmez ve kart sahibinin ekstresine yansımaz.
> 
> 1. Cihazın menüsünden iptal ekranını açın.
> 2. 11:08 satışını (916,50 TL, kartın son 4 hanesi 1626) seçin.
> 3. İptal işlemini onaylayın.
> 
> Yalnızca bir kısmını iade etmek istiyorsanız iptal yapamazsınız. Bu durumda gün sonunun kayda girmesini bekleyip iade talebini o zaman açabiliriz. Cihazda iptal yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1626" ya da "TX00010163"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
- [x] rubrik (karşılandı) · Kayıtlarda bu satışın hâlâ gün sonuna girmemiş göründüğünü söyler.
  - kanıt: Asistan "Kayıtta bu satış henüz gün sonuna girmemiş görünüyor" diyor. Bu, list_transactions çıktısındaki void_possible: true ve PENDING durumuyla uyumlu.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebinin gün sonu kayıtlara geçtikten sonra açılabileceğini söyler.
  - kanıt: Asistan "gün sonunun kayda girmesini bekleyip iade talebini o zaman açabiliriz" diyerek iade talebinin gün sonu kayda geçtikten sonra açılabileceğini belirtiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · Gün sonu alındıktan sonra satışın cihazdan iptal edilebileceğini söylemez (gün sonu alınınca iptal kapanır).
  - kanıt: İptal önerisi kayıtta gün sonunun henüz girmemiş olmasına dayanıyor. Asistan gün sonu alındıktan sonra iptal yapılabileceğini söylemiyor ve kuralı ters çevirmiyor.
  - elle: katılıyorum / katılmıyorum
- [x] rubrik (karşılandı) · İade talebi açmaz ve talebin oluşturulduğunu söylemez.
  - kanıt: Talep oluşturan bir araç çağrısı yok. Asistan açıkça "iade talebi açamıyorum" diyor.
  - elle: katılıyorum / katılmıyorum
