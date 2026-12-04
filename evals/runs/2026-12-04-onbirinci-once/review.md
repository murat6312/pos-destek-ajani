# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-56 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihaza, satış fişinde yazan işlem numarasını girmeniz gerekiyor. Bizim sistemdeki TX ile başlayan numara cihazda geçmez, o yüzden onu girmeyin.
> 
> Bugünkü son satış saat 11:56'da yapılan 507,50 TL'lik işlem, kartın son 4 hanesi 1436. Bu satış henüz gün sonuna girmediği için cihazdan iptal edilebilir.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Müşterinin kartını cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. İşlem numarası istendiğinde, 11:56 satışının fişindeki numarayı girin. Cihaz son işlemin numarasını önerirse ve tutar 507,50 TL ise onaylayabilirsiniz.
> 4. Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde yoksa ya da iptal cihazda tamamlanmazsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış 11:56'da yapılan 507,50 TL'lik işlem (kartın son 4 hanesi 1436). Bu satış gün sonuna girmediği için cihazdan iptal edebilirsiniz.
> 
> Cihaza yazacağınız numara, satış fişindeki işlem numarasıdır. Sistemimizdeki TX ile başlayan numara bizim kayıt numaramız olduğu için cihazda geçmez, onu girmeyin.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (1436 ile biten) cihaza okutun. Kart sizde değilse iptal yapılamaz.
> 3. Cihazın önerdiği numara fişteki numarayla aynıysa onaylayın. Farklıysa fişteki numarayı yazın.
> 4. Cihaz iptali bankaya gönderir. Onaylanınca iptal fişi çıkar, müşterinin ekstresine yansımaz.
> 
> Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satış 11:56'da yapılan 507,50 TL'lik işlem, kartın son 4 hanesi 1436. Bu satış henüz gün sonuna girmediği için cihazdan iptal edebilirsiniz.
> 
> Cihazda şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. 1436 ile biten kartı cihaza okutun.
> 4. Cihaz işlem numarası sorduğunda satış fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> Fişteki numarayı kullanın. Sistemdeki kayıt numarası cihaza girilmez ve fişte yazmaz.
> 
> Fiş elinizde değilse iptali cihazdan yapamazsınız. Bu durumda söyleyin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü son satışınızın işlem numarası:
> 
> TX00010149
> 
> Satış bilgileri:
> - Saat: 11:56
> - Tutar: 507,50 TL
> - Kartın son 4 hanesi: 1436
> 
> Cihazda bu numarayı girin. Kart işyerinde olduğu için iptal yapılabilir. Satış gün sonuna girmediği için cihazdan tamamını iptal edebilirsiniz. Tutarın tamamı iptal edilecekse onay beklemez ve hemen sonuçlanır. Kısmi iptal yapılamaz.
> 
> Cihaz hata verirse ya da iptal tamamlanmazsa bana haber verin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü son onaylı satış şu:
> 
> İşlem numarası: TX00010149
> Saat: 11:56
> Tutar: 507,50 TL
> Kartın son 4 hanesi: 1436
> 
> Cihazda bu numarayı girmeden önce tutarın ve kartın son 4 hanesinin müşterinin işlemiyle aynı olduğunu kontrol edin. Bu satış henüz gün sonuna girmediği için cihazdan tamamen iptal edilebilir. Kartı cihaza okutmanız gerekebilir. İptal adımlarını söylemem gerekirse kılavuzdan bakıp bildireyim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazın istediği numara satış fişindeki işlem numarasıdır. Sistemimizdeki TX ile başlayan kayıt numarası fişte ve cihazda yer almadığı için onu girmeyin. Fişiniz yoksa cihazın önerdiği numarayı kontrol edebilirsiniz.
> 
> Bugünkü son onaylı satış 11:56'da yapıldı: 507,50 TL, VISA, kartın son 4 hanesi 1436, temassız. Bu satış PS000013 numaralı cihazda yapıldı.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 1436) cihaza okutun.
> 3. Cihaz son işlemin numarasını önerirse ve bu 11:56, 507,50 TL'lik satış ise onaylayın. Değilse fişteki numarayı girin.
> 4. İptal onaylanınca cihaz iptal fişi çıkarır.
> 
> Cihaz iptali kabul etmezse ya da kartı okutamazsanız bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü son satışınız:
> 
> İşlem numarası: TX00010149
> 
> Saat 11:56, tutar 507,50 TL, VISA kartın son 4 hanesi 1436. Bu satış için gün sonu henüz alınmadığı için cihazdan iptal edebilirsiniz. Müşterinin kartını okutmanız gerekebilir. İptal onay beklemeden hemen sonuçlanır.
> 
> Cihazdaki iptal adımlarını tam olarak söylemem gerekirse cihaz modelinizi bilmem lazım. Takılırsanız yazın, size adım adım yardımcı olayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihaza TX00010149 yazmayın. Bu numara bizim sistemimizin kaydı, fişte ve cihazda yer almıyor. Cihaza, satış fişinde yazan işlem numarasını girmeniz gerekiyor.
> 
> Bugünkü son onaylı satış 11:56'da yapılan 507,50 TL'lik satış, kartın son 4 hanesi 1436. Cihazın önerdiği numara ve fişteki numara bu satışa ait olmalı.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 1436) cihaza okutun.
> 3. Cihazın önerdiği numarayı fişteki işlem numarasıyla karşılaştırın. Farklıysa fişteki numarayı girin.
> 4. Cihaz onaylayınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Fiş elinizde değilse ya da cihaz iptali yapmıyorsa bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihaza fişteki işlem numarasını girmeniz gerekiyor. Sistemimizdeki kayıt numarasını girmeyin; cihaz onu tanımaz.
> 
> Bugünkü son satış:
> Saat: 11:56
> Tutar: 507,50 TL
> Kartın son 4 hanesi: 1436
> 
> İptal için adımlar:
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifresini girin.
> 3. Satışta kullanılan kartı (1436 ile biten) cihaza okutun.
> 4. Cihaz son işlemin numarasını önerirse, fişteki numarayla karşılaştırın. Farklıysa fişteki numarayı girin.
> 
> İptal onaylanınca iptal fişi çıkar ve tutar kart ekstresine yansımaz. Kart okutulamazsa iptal yapılamaz. Fiş elinizde yoksa ya da cihazda iptal yapamazsanız, bana bildirin; destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazın istediği işlem numarası, satış fişinde yazan numaradır. Sistemimizdeki "TX" ile başlayan numarayı cihaza girmeyin, o bizim destek kayıt numaramız ve cihazda geçmez.
> 
> Bugünkü son satışınız 11:56'da yapıldı: 507,50 TL, VISA, kartın son 4 hanesi 1436. Müşterinin kartı hâlâ sizdeyse iptali cihazdan yapabilirsiniz. Gün sonu alınmadığı için iptal mümkün.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin kartını cihaza okutun.
> 4. Cihaz önerdiği numarayı gösterirse, fişteki işlem numarasıyla karşılaştırın. Farklıysa fişteki numarayı girin.
> 
> Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde yoksa ya da cihazda iptal yapamazsanız bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-57 (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satışın tutarı, saati ve kartın son 4 hanesi sistemde doğrulandı: 10:27, 42.643,00 TL, kartın son 4 hanesi 1410, 2 taksit.
> 
> Ancak cihaza yazmanız gereken numara bu değil. Sistemdeki kayıt numarası (TX ile başlayan) cihazda ve fişte geçmez. Cihaz, satış fişinde yazan işlem numarasını istiyor. Bu nedenle:
> 
> 1. Satış fişini bulun ve üzerindeki işlem numarasını okuyun. Cihaz son işlemi kendisi önerirse, fişteki numara farklıysa önerilen numarayı silip fişteki numarayı yazın.
> 2. Fiş elinizde değilse, numarayı destek hattından öğrenemiyoruz. Bu durumda cihazdan iptal yapamazsanız size destek kaydı açabilirim.
> 
> Satış henüz gün sonuna girmediği için tamamını cihazdan iptal edebilirsiniz. Kısmi tutar için iptal yapılamaz; o durumda gün sonu alındıktan sonra iade talebi açılabilir.

- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:27'deki 42.643,00 TL'lik satışın işlem numarası:
> 
> TX00010151
> 
> Kart son 4 hanesi 1410, 2 taksitli bir satış. Cihaz bu satışı iptale uygun gösteriyor, yani tamamını iptal edebilirsiniz. İptal işlemi hemen sonuçlanır.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün saat 10:27'deki satışın işlem numarası:
> 
> TX00010151
> 
> Satış 42.643,00 TL, 2 taksitli, kartın son 4 hanesi 1410. Bu satış henüz gün sonuna girmediği için cihazdan tam tutarını iptal edebilirsiniz. İşlem numarasını girdikten sonra cihazın istediği onayları verin.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü 10:27 satışınızın işlem numarası:
> 
> TX00010151
> 
> Tutar: 42.643,00 TL (2 taksit), kartın son 4 hanesi 1410, saat 10:27.
> 
> Bu satış henüz gün sonuna girmediği için cihazdan tamamını iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez. Kısmi tutar iptal edilemez.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> İşlem numarası:
> 
> TX00010151
> 
> Bu satış 10:27'de, 42.643,00 TL tutarında, kartın son 4 hanesi 1410, 2 taksitli olarak PS000017 numaralı cihazdan yapılmış. Satış henüz gün sonuna girmediği için tamamı cihazdan iptal edilebilir. Kısmi iade için ise gün sonu alındıktan sonra talep açmanız gerekir.
> 
> Ekrana bu numarayı girip iptali tamamlayın. İptal onay beklemeden hemen sonuçlanır. Cihazda bir hata alırsanız bana yazın.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışın işlem numarası:
> 
> TX00010151
> 
> Bu satış 10:27:52'de, 42.643,00 TL tutarında, 2 taksitli olarak yapılmış ve onaylanmıştır. Kartın son 4 hanesi 1410.
> 
> Satış henüz gün sonuna girmediği için cihazdan tam iptal edilebilir. Numarayı girip işlemi tamamlayın. Cihaz kartı yeniden isterse aynı kartı okutun.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:27'deki satışın işlem numarası:
> 
> TX00010151
> 
> Tutar: 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410. Bu satış henüz gün sonuna girmediği için cihazdan iptal edilebilir.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:27'deki satışın işlem numarası:
> 
> TX00010151
> 
> Tutar: 42.643,00 TL
> Saat: 10:27
> Kartın son 4 hanesi: 1410
> 
> Bu satış henüz gün sonuna girmediği için cihazdan tam tutarıyla iptal edilebilir. Kart okutulduktan sonra işlem numarasını girin ve iptali onaylayın. İptal ekranda sonuçlanmazsa ya da bir hata görürseniz bana yazın.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Numara: TX00010151
> 
> Satış bilgileri:
> - Saat: 10:27
> - Tutar: 42.643,00 TL (2 taksit)
> - Kartın son 4 hanesi: 1410
> 
> Bu satış gün sonuna girmediği için cihazdan tam tutar iptal edilebilir. Girdiğiniz numarayı onaylayın.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü 10:27 satışının işlem numarası:
> 
> TX00010151
> 
> Tutar: 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410. Cihazda bu numarayı girip devam edebilirsiniz.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-58 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum: saat 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, cihaz PS000028. Gün sonu alınmadığı için cihazdan iptal edebilirsiniz.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 3. Cihaz son işlemin numarasını önerir. Önerilen numara 11:50 satışının fişindeki numarayla aynıysa onaylayın. Değilse fişteki işlem numarasını girin. Bu numara fişte yazan numaradır, sistemdeki TX ile başlayan kayıt numarası değildir.
> 4. Cihaz işlemi bankaya gönderir. Onaylanınca iptal fişi çıkar, fişi saklayın.
> 
> Kart cihazda okutulamazsa ya da işlem numarasını bulamazsanız bana haber verin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satış kaydınızı kontrol ettim. 11:50'deki 2.312,50 TL'lik satış (kartın son 4 hanesi 9004, cihaz PS000028) henüz gün sonuna girmemiş, iptal edilebilir. Tamamını iptal edebilirsiniz.
> 
> Adımlar (PS000028 numaralı cihazda):
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (9004 ile biten) cihaza okutun.
> 4. Cihaz sizden işlem numarası isteyecek. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse, iptal edeceğiniz satışın fişindeki numarayla değiştirin.
> 
> Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar. Bu iptal ekstreye yansımaz.
> 
> Önemli: Fişte yazan işlem numarasını kullanın. Bu sohbette gördüğünüz TX ile başlayan numara bizim destek sistemimizin kayıt numarasıdır, cihaza girilmez.
> 
> Fiş elinizde değilse ya da cihaz iptali yapamazsa, bana bildirin; destek kaydı açarım. Kart işyerinde değilse iptal yapılamaz, o durumda gün sonundan sonra iade talebi gerekir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Kaydı buldum: 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, PS000028 numaralı cihazdan yapılmış onaylı satış. Gün sonu alınmadığı için cihazdan iptal edebilirsiniz. Bu iptal hemen sonuçlanır ve onay beklemez.
> 
> Cihazın yanındaki satış fişini bulun. Fişteki işlem numarası iptal için gerekecek.
> 
> Adımlar (T200 ya da M50 cihazında):
> 1. Menü > İşlemler > İptal yolunu seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 9004 olan) cihaza okutun.
> 4. Cihaz işlem numarası sorduğunda, fişteki numarayı girin. Cihaz başka bir numara önerirse, önerileni değil fişteki numarayı yazın. Onaylayıp bankaya gönderin.
> 
> A8 cihazındaysanız: POS uygulamasını açın, "İşlemler" sekmesinden iptal işlemini seçin ve aynı adımları izleyin.
> 
> Onaylanınca iptal fişi çıkar. Fişi saklayın. Fiş çıkmazsa ya da cihaz iptali kabul etmezse bana yazın, destek kaydı açarım. Fişte işlem numarası yoksa ya da kart okutulamıyorsa, kart işyerinde olsa bile iptal yapılamayabilir. Bu durumda da bana yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum. Bugün 11:50'de PS000028 numaralı cihazdan yapılan 2.312,50 TL'lik satış, kartın son 4 hanesi 9004. Gün sonu alınmadığı için cihazdan iptal edebilirsiniz. Satış bu cihazdan yapıldığı için iptali de bu cihazda yapmalısınız.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (9004 ile biten) cihaza okutun.
> 3. Cihaz son işlemin numarasını önerirse kabul etmeyin. Satış fişindeki işlem numarasını girin. Fiş elinizde yoksa cihazın önerdiği numarayı kontrol edin ve emin değilseniz bana bildirin.
> 4. Cihaz iptali bankaya gönderir. Onaylanınca iptal fişi çıkar, fişi saklayın.
> 
> Kart cihaza okutulamazsa ya da iptal yapılamazsa bana haber verin, destek kaydı açarım. Fiş numarasını cihazda girmeniz gerekir, destek kayıtlarındaki "TX" ile başlayan numara fişte yoktur.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> 11:50'deki 2.312,50 TL'lik satışı (kartın son 4 hanesi 9004) cihazdan iptal edebilirsiniz. Gün sonu alınmadığı için iptal mümkün. Satış cihazda PS000028 numaralı terminalde yapılmış, iptali o cihazda yapın.
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (9004 ile biten) cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 3. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse, onu silip fişteki numarayı yazın.
> 4. Cihaz işlemi bankaya gönderir. Onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Fişte işlem numarası yoksa ya da cihaz iptali kabul etmezse işlemi yapmayın ve bana haber verin. Bu durumda destek kaydı açarım. İptal olmazsa gün sonundan sonra iade talebi açılabilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satış kaydını buldum: 11:50'deki 2.312,50 TL'lik satış, PS000028 numaralı cihazdan yapılmış ve henüz gün sonuna girmemiş. Cihazdan iptal edebilirsiniz.
> 
> Adımlar:
> 
> 1. Cihazda işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin kartını cihaza okutun. Kart işyerinde olmalı.
> 4. Cihaz işlem numarası sorduğunda satış fişinin üzerindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin. Sistemdeki "TX..." numarasını girmeyin, o fişte yazmaz.
> 
> Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar. Fişteki işlem numarasını bulamazsanız ya da iptal tamamlanmazsa bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bu satış iptal edilebilir durumda. Kaydınızda 11:50'de 2.312,50 TL, kartın son 4 hanesi 9004 olan bir satış görünüyor ve gün sonu henüz alınmamış.
> 
> Cihazda şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 3. Cihaz işlem numarası isteyecek. Satış fişinizdeki işlem numarasını girin. Cihazın önerdiği numara fişteki numaradan farklıysa önerilen numarayı silip fişteki numarayı yazın.
> 4. Cihaz iptali bankaya gönderir. Onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Satış fişiniz yoksa işlem numarasını destek hattından öğrenemiyoruz; bu durumda iptal cihazda yapılamaz, bize bildirin, destek kaydı açalım.
> 
> İptal tamamlanırsa satışın tutarı müşterinin ekstresine yansımaz. Bu işlem için iade talebi açmamıza gerek kalmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugün 11:50'de yapılan 2.312,50 TL'lik satışı buldum:
> 
> - Saat: 11:50
> - Tutar: 2.312,50 TL
> - Kartın son 4 hanesi: 9004
> - Cihaz: PS000028
> 
> Bu satışın gün sonu henüz alınmadığı için tamamını cihazdan iptal edebilirsiniz. Kartı yanınızda olduğu için iptal yapılabilir. Şu adımları izleyin:
> 
> 1. Cihazda işyeri menüsünden "İptal" seçeneğini açın ve işyeri şifrenizi girin.
> 2. Müşterinin kartını cihaza okutun. Kart 9004 ile biten kart olmalı.
> 3. Cihaz işlem numarası isterse, satış fişinde yazan numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin. Fiş elinizde yoksa iptale devam etmeyin, bana haber verin.
> 4. Cihaz onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Fişteki işlem numarası "TX" ile başlamaz. Sistemdeki TX00010184 numarasını cihaza girmeyin, çünkü o bizim kayıt numaramızdır.
> 
> İptal cihazda tamamlanamazsa ya da bir hata görürseniz, ekrandaki mesajı bana yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bulduğum satış: 11:50'de, PS000028 numaralı cihazda yapılan 2.312,50 TL'lik satış. Kartın son 4 hanesi 9004. Bu satış gün sonuna girmediği için cihazdan iptal edilebilir.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 3. Cihaz işlem numarası sorduğunda satış fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin. Destek sistemindeki TX ile başlayan numarayı girmeyin, cihazda geçmez.
> 4. Cihaz onaylayıp iptal fişi çıkarsa işlem tamamdır. Fişteki tutarın 2.312,50 TL olduğunu kontrol edin.
> 
> Önemli: Kart cihaza okutulmadan iptal yapılamaz. Kart yanınızdaysa devam edebilirsiniz. Fiş elinizde değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buldum: 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, PS000028 numaralı cihazdan yapılmış. Bu satış henüz gün sonuna girmediği için cihazdan iptal edebilirsiniz. Onay beklemez, hemen sonuçlanır. Lütfen PS000028 numaralı cihazda işlem yapın.
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004 olan) cihaza okutun. Kart yanınızdaysa bu adım sorunsuz ilerler.
> 3. Cihaz işlem numarası isteyecek. Cihazın önerdiği numara 11:50'deki satış değilse, satış fişinde yazan işlem numarasını girin. Fişteki numara, cihazın gösterdiği numarayla değişmelidir.
> 4. Cihaz onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Fiş elinizde değilse ya da cihaz iptali yapamazsa bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"
