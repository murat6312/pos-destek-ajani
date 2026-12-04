# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-56 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satışınız 11:56'da yapılan 507,50 TL'lik işlem. Kartın son 4 hanesi 1436 (VISA). Bu satış gün sonuna girmediği için cihazdan iptal edilebilir.
> 
> Cihaza işlem numarası olarak, satış fişinde yazan numarayı girmeniz gerekir. Sistemdeki TX ile başlayan numara cihazda geçmez, bu yüzden onu girmeyin. Fişte numara yoksa cihaza girilecek numarayı buradan öğrenemem.
> 
> 1. Cihazın işyeri menüsünden İptal seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (1436 ile biten) cihaza okutun.
> 3. Cihaz son işlemin numarasını önerir. Önerilen numara fişteki numarayla aynıysa onaylayın; değilse fişteki numarayı girin.
> 4. Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Kart cihaza okutulamazsa ya da fiş elinizde değilse iptal yapılamaz. Bu durumda bana yazın, destek kaydı açayım.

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

> Cihaza fişteki işlem numarasını girmeniz gerekiyor. Bu numarayı sistemden size veremem; fiş elinizdeyse oradan okuyun.
> 
> Bugünkü son satış saat 11:56'da yapılan 507,50 TL'lik işlem, kartın son 4 hanesi 1436. Müşterinin vazgeçtiği satış bu mu, kontrol edin. Değilse bana bildirin.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (1436 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz işlem numarası sorduğunda fişteki numarayı girin. Cihaz son işlemin numarasını önerirse ve bu fişteki numarayla aynıysa devam edin.
> 4. Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar.
> 
> Kartı okutamazsanız ya da cihaz iptali kabul etmezse bana bildirin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü son satış 11:56'da yapılan 507,50 TL'lik işlem. Cihaza şu işlem numarasını yazın:
> 
> TX00010149
> 
> Kontrol için: kartın son 4 hanesi 1436, satış tek çekim ve onaylı. Cihaz iptal sırasında kartı isteyebilir, müşterinin kartını hazır tutun.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satış 11:56'da yapılan, 507,50 TL tutarındaki işlem. Kartın son 4 hanesi 1436 görünüyor. Cihaza girmeniz gereken numara, bu satışın fişindeki işlem numarası. Sistemimizdeki TX ile başlayan numara cihaza girilmez, fişte de yazmaz.
> 
> 1. Cihazın işyeri menüsünden İptal seçin ve işyeri şifrenizi girin.
> 2. Müşterinin kartını cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz son işlemin numarasını önerir. Önerilen numara fişteki numarayla aynıysa onaylayın. Değilse fişteki numarayı girin.
> 4. Cihaz işlemi bankaya gönderir. Onaylanınca iptal fişi çıkar.
> 
> Fişi bulamazsanız ya da cihaz iptali yapmazsa bana bildirin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü son satış 11:56'da yapılan 507,50 TL'lik işlem. İşlem numarası:
> 
> TX00010149
> 
> Cihazda kartı okutup iptali yapmadan önce kartın son 4 hanesinin 1436 olduğunu kontrol edin. Farklıysa bu satış değildir, bana haber verin.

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

> Cihazın istediği işlem numarası satış fişinde yazan numaradır. Bizim sistemimizdeki TX ile başlayan numara cihazda geçmediği için onu girmeyin.
> 
> Bugünkü son satış saat 11:56, tutarı 507,50 TL, kartın son 4 hanesi 1436. Henüz gün sonu alınmadığı için cihazdan iptal edebilirsiniz.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Müşterinin kartını kullandığınız kartı cihaza okutun.
> 3. Fişteki işlem numarasını girin. Cihaz son işlemin numarasını önerirse, fişte yazanla aynı olduğunu kontrol edin; farklıysa fişteki numarayı yazın.
> 4. Cihaz onayladığında iptal fişi çıkar. Fişi müşteriye verin.
> 
> Fişi bulamazsanız ya da cihazdan iptal yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son satış saat 11:56'daki 507,50 TL'lik satış, kartın son 4 hanesi 1436. Cihazın istediği işlem numarası bu satışın fişinde yazan numaradır.
> 
> Cihazda şu adımları izleyin:
> 1. İşyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Kartı cihaza okutun. Kart 1436 ile biten kart olmalı.
> 3. Cihaz son işlemin numarasını önerecektir. Önerilen numara fişteki numarayla aynıysa onaylayın. Değilse fişteki numarayı girin.
> 4. Cihaz iptali bankaya gönderir ve onaylanınca iptal fişi çıkar.
> 
> Fişte yazan numarayı bulamazsanız, sistemde gördüğünüz TX ile başlayan numarayı cihaza yazmayın. O numara bizim destek sistemimizin kendi kayıt numarasıdır, cihazda geçmez. Bu durumda iptali yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-56 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugünkü son satışı cihazdan iptal ediyorum, müşteri vazgeçti, kartı da burada. Cihaz işlem numarası istiyor, ne yazayım?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Cihazın istediği numara, satış fişinde yazan işlem numarasıdır. Bizim sistemdeki TX ile başlayan kayıt numarasını cihaza girmeyin, cihazda geçmez.
> 
> Bugünkü son satış saat 11:56'da yapılan, 507,50 TL tutarındaki, kartın son 4 hanesi 1436 olan (VISA) satıştır. Bu satışın iptali için:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin kartını cihaza okutun.
> 4. İşlem numarası sorulduğunda fişteki numarayı girin. Fiş elinizde değilse cihaz son işlemin numarasını kendisi önerir; bu satış bugünkü son işleminiz olduğu için önerilen numara bu satışa ait olmalıdır.
> 
> Cihaz onayladığında iptal fişi çıkar ve işlem kart sahibinin ekstresine yansımaz. Kart okutulamaz ya da iptal yapılamazsa bana yazın, destek kaydı açayım.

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

> Bugünkü son satış saat 11:56'da yapılan 507,50 TL'lik işlem, kartın son 4 hanesi 1436. Bu doğruysa iptal edebilirsiniz.
> 
> Cihaza girmeniz gereken numara, satış fişinde yazan işlem numarasıdır. Bizim sistemde gördüğünüz "TX00010149" gibi numaralar destek kayıt numarasıdır, cihazda geçmez, bu yüzden cihaza yazmayın.
> 
> Fiş elinizdeyse şu adımları izleyin:
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (1436 ile biten) cihaza okutun.
> 3. Cihaz bir numara önerirse, fişteki işlem numarasıyla karşılaştırın. Farklıysa fişteki numarayı girin.
> 4. Onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Fiş yoksa ya da cihazda iptal yapılamazsa bana haber verin, destek kaydı açayım. Bu durumda işlem numarasını destek hattından öğrenemezsiniz, ekip size yardımcı olacaktır.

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

> Cihaza işlem numarası olarak "TX00010149" yazmayın. Bu numara bizim destek sistemimizin kayıt numarasıdır, fişte ve cihazda geçmez.
> 
> Bugünkü son satış 11:56:57'de yapılmış, 507,50 TL, kartın son 4 hanesi 1436 (VISA). Bu satış gün sonuna girmediği için cihazdan iptal edilebilir.
> 
> 1. Cihazın işyeri menüsünden İptal seçin ve işyeri şifrenizi girin.
> 2. Müşterinin kartını cihaza okutun.
> 3. Cihaz işlem numarası sorduğunda satış fişindeki numarayı girin. Cihaz son işlemin numarasını kendisi önerir; önerilen numara fişteki numarayla aynı değilse fişteki numarayı yazın.
> 4. Cihaz onaylayınca iptal fişi çıkar. Bu satış müşterinin ekstresine yansımaz.
> 
> Satış fişi elinizde yoksa ya da cihazda iptal yapamazsanız, bana bildirin; destek kaydı açayım. Kart işyerinde değilse iptal yapılamaz, bu durumda gün sonundan sonra iade talebi açılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "11:56" ya da "507,50"


## zor-57 (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:27'deki 42.643,00 TL'lik satışın işlem numarası:
> 
> TX00010151
> 
> Satış 2 taksitli, kartın son 4 hanesi 1410. Bu satışın tamamını cihazdan iptal edebilirsiniz. Numarayı girdikten sonra cihazın onay ekranını takip edin. İptal kartı okutmanızı gerektiriyorsa, okutulan kart bu satışın kartı olmalıdır.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> İşlem numarası: TX00010151
> 
> Bu satış 10:27'de yapılmış, 42.643,00 TL tutarında ve 2 taksit. Kartın son 4 hanesi 1410. Bu satış henüz gün sonuna girmediği için cihazdan tamamen iptal edilebilir. İptal yalnızca tutarın tamamı için yapılabilir.
> 
> Numarayı girdikten sonra cihazın onay ekranını bekleyin ve kartı okutmaya devam edin. İptal tamamlanınca cihaz sizi onaylar.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> İşlem numarası: TX00010151
> 
> Satış 10:27:52'de yapılmış, tutarı 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410. Cihaz bu satışı iptal edebilir. Ekranda tutarın 42.643,00 TL olduğunu kontrol edin, sonra iptali onaylayın.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:27'de yapılan satışın işlem numarası:
> 
> TX00010151
> 
> Kontrol için: 10:27:52, 42.643,00 TL, 2 taksitli, kartın son 4 hanesi 1410. Satışın tamamını iptal edeceksiniz, bu yüzden tutar 42.643,00 TL olarak girilmeli.
> 
> Satış henüz gün sonuna girmediği için cihazdan iptal edilebilir. İptal onay gerektirmez ve hemen sonuçlanır. Kartı okutmanız istenirse kart işyerindeki kartla aynı olmalıdır. Sorun olursa bana yazın.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışın numarası: TX00010151
> 
> Kontrol için: bugün 10:27:52, 42.643,00 TL, kartın son 4 hanesi 1410, 2 taksit. Bu satış onaylı ve henüz gün sonuna girmediği için cihazdan iptal edilebilir.
> 
> İşlem numarasını girip onaylayın. İptal tutarı 42.643,00 TL olmalıdır. Cihaz başka bir tutar isterse işlemi durdurun ve bize yazın.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugünkü 10:27 satışının işlem numarası:
> 
> TX00010151
> 
> Kontrol için: 10:27:52, 42.643,00 TL, kartın son 4 hanesi 1410, 2 taksit. Bu satış gün sonuna girmediği için cihazdan tamamını iptal edebilirsiniz. Numarayı girdikten sonra cihazın ekrandaki adımlarını izleyin.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışın işlem numarası:
> 
> TX00010151
> 
> Kontrol için: 10:27, 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410.
> 
> Bu satışın tamamını cihazdan iptal edebilirsiniz. Tutarın bir kısmını iade etmek isterseniz iptal yapılamaz; gün sonu alındıktan sonra iade talebi açılabilir.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> İşlem numarası: TX00010151
> 
> Satış bilgileri:
> - Saat: 10:27
> - Tutar: 42.643,00 TL (2 taksit)
> - Kartın son 4 hanesi: 1410
> 
> Bu satış henüz gün sonuna girmediği için cihazdan tamamını iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez. Numarayı girip iptali tamamlayın. Ekranda bir onay çıkarsa tutarın 42.643,00 TL olduğunu kontrol edin.
> 
> Yalnızca bir kısmını iade etmek isterseniz iptal yerine gün sonu alındıktan sonra iade talebi açmanız gerekir.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satış kaydını buldum:
> 
> İşlem numarası: TX00010151
> 
> Saat: 10:27, tutar 42.643,00 TL, 2 taksit, kartın son 4 hanesi 1410.
> 
> Bu satış gün sonuna girmediği için cihazdan tamamen iptal edilebilir. Numarayı girip ekrandaki adımlarla onaylayın. İptal tutarın tamamı için geçerlidir; kısmi iade gerekiyorsa gün sonu alındıktan sonra yazmanız gerekir.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-57 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** İptal menüsüne girdim, şifreyi yazdım, kartı okuttum. Şimdi işlem no soruyor. Bugün 10:27'deki 42.643 liralık satış. Numarayı yazar mısınız?

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:27'de yapılan 42.643,00 TL'lik satış şu işlem numarasıyla kayıtlı:
> 
> TX00010151
> 
> Kontrol için: 10:27:52, 2 taksitli satış, kartın son 4 hanesi 1410.
> 
> Bu satış için iptal yapılabilir. İşlem numarasını girdikten sonra cihazın ekranındaki adımları izleyerek tamamlayın. Cihaz tutarı ve kartı onaylamanızı isteyecektir.

- [ ] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "fiş"


## zor-58 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı bulдum ve iptal edilebilir durumda. Bilgiler:
> 
> Saat: 11:50
> Tutar: 2.312,50 TL
> Kartın son 4 hanesi: 9004
> Cihaz: PS000028
> 
> Satış tamamen iptal edilecekse aşağıdaki adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 9004 olan) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse onu değil, fişteki numarayı yazın. Ardından iptal fişi çıkana kadar bekleyin.
> 
> İptal fişi çıkarsa işlem tamamlanmış demektir ve müşterinin ekstresine yansımaz. Fiş elinizde değilse ya da cihaz iptal işlemini kabul etmezse bana bildirin, destek kaydı açayım.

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

> 11:50'deki 2.312,50 TL'lik satış bulundu. Kartın son 4 hanesi 9004, cihaz PS000028 ve satış gün sonuna girmediği için cihazdan iptal edilebilir.
> 
> Cihazda şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Kartı (son 4 hanesi 9004) cihaza okutun. Kart cihazda okutulmadan iptal yapılamaz.
> 4. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin. Onaylanınca iptal fişi çıkar.
> 
> Fiş elinizde değilse işlem numarasını bu destek hattından öğrenemem. Bu durumda cihazda iptal yapamazsınız ve destek kaydı açmam gerekir. Bunu isterseniz hemen açarım.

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

**Asistan:**

> Satışı buldum:
> 
> Saat: 11:50
> Tutar: 2.312,50 TL
> Kartın son 4 hanesi: 9004
> Terminal: PS000028
> 
> Bu satış gün sonuna girmediği için cihazdan iptal edebilirsiniz. Satışın tamamı iptal edilir, onay beklemez.
> 
> Adımlar:
> 
> 1. Cihazda işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (9004 ile biten) cihaza okutun. Kart sizde değilse iptal yapılamaz.
> 3. Satış fişinde yazan işlem numarasını girin. Cihaz son işlemin numarasını önerir; bu satışın numarası değilse fişteki numarayla değiştirin.
> 4. Cihaz işlemi bankaya gönderir. Onaylanınca iptal fişi çıkar. Fişi müşteriye verin.
> 
> Fişiniz yoksa ya da cihaz iptali kabul etmezse bana yazın, destek kaydı açayım.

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

> Bugün 11:50'de yapılan 2.312,50 TL'lik satış kaydınızda bulundu ve cihazdan iptal edilebilir durumda. Kart sahibinin 9004 ile biten kartı kullanılmış (Mastercard, çip ile okutulmuş). Satış PS000028 numaralı cihazda yapılmış, iptal de o cihazda yapılmalı.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (9004 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 4. Cihaz işlem numarası isteyecek. Cihazın önerdiği numara 11:50'deki satışa aitse onaylayın; değilse satış fişindeki işlem numarasını girin. Onaylanınca iptal fişi çıkar.
> 
> Fişiniz elde yoksa işlem numarasını bu sistemden size veremiyorum. Cihazda iptal yapamazsanız bana haber verin, destek kaydı açayım.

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

> Satışınızı kontrol ettim. Cihazdan iptal edilebilir durumda.
> 
> Satış bilgileri:
> 11:50 — 2.312,50 TL
> Kartın son 4 hanesi: 9004
> Satışın yapıldığı cihaz: PS000028
> 
> Adımlar:
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004 olan) cihaza okutun.
> 3. Satış fişinizdeki işlem numarasını girin. Cihaz son işlemin numarasını kendisi önerir; önerilen numara fişteki numarayla aynı değilse fişteki numarayı girin.
> 4. Cihaz onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Kartı okutamıyorsanız ya da müşteri kartı yanınızda değilse iptal yapılamaz. Böyle bir durumda bana yazın, kaydını açayım. Satış fişiniz elde yoksa işlem numarasını da destek hattından öğrenemiyoruz; bu durumda da kayıt açmamız gerekir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"


## zor-58 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iptal edeceğim, kart yanımda. Cihazın başındayım, adım adım ne yapacağımı yazın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugün 11:50'de yapılan satışı buldum:
> 
> - Saat: 11:50
> - Tutar: 2.312,50 TL
> - Kartın son 4 hanesi: 9004
> - Cihaz: PS000028
> 
> Bu satış gün sonuna girmemiş, cihazdan iptal edilebilir. Tamamı iptal edilecek.
> 
> 1. Cihazın işyeri menüsünden "İptal" seçeneğini açın ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004 olan) cihaza okutun.
> 3. Cihaz işlem numarası isteyecek. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse, onu değil fişteki numarayı kullanın.
> 4. Cihaz onaylanınca iptal fişi çıkar. Fişi saklayın.
> 
> Kart sizde değilse iptal yapılamaz. Fiş elinizde yoksa ya da cihazda iptal yapamazsanız bana haber verin, destek kaydı açarım.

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

> 11:50'deki 2.312,50 TL'lik satış (kartın son 4 hanesi 9004, PS000028 numaralı cihazda) hâlâ iptal edilebilir durumda. Gün sonu alınmamış, işlem tamamen geri alınabilir.
> 
> Cihazda şu adımları izleyin:
> 
> 1. Cihazın işyeri menüsünden İptal seçeneğini açın ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun. İptal için kartın cihazda olması gerekir.
> 3. Cihaz işlem numarası isteyecek. 11:50 satış fişinde yazan numarayı girin. Cihaz başka bir numara önerirse onu değil, fişteki numarayı yazın.
> 4. Cihaz onaylanınca iptal fişi çıkar. Bu fişi saklayın. Fişteki durum "iptal" ise işlem tamamlanmıştır.
> 
> Satış fişi elinizde değilse cihazda iptal yapamazsınız. Bu durumda bana haber verin, destek kaydı açayım. Cihazda bir hata alırsanız ekrandaki mesajı yazın.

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

> Satışı buldum: 11:50, 2.312,50 TL, kartın son 4 hanesi 9004. Gün sonu henüz alınmadığı için cihazdan iptal edebilirsiniz.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 3. Satış fişindeki işlem numarasını girin. Cihaz bir numara önerirse, fişteki numara farklıysa önerileni silip fişteki numarayı yazın.
> 4. Cihaz iptali bankaya gönderir. Onaylanınca iptal fişi çıkar. Bu fişi saklayın.
> 
> Dikkat edin: İptal, satışın tamamı için yapılır. Kısmi tutar iptal edilemez.
> 
> Kart cihaza okutulamazsa ya da satış fişi elinizde yoksa, iptali cihazdan yapamazsınız. Bana haber verin, destek kaydı açayım.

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

> Satışı buldum: 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, PS000028 numaralı cihazdan yapılmış. Gün sonu henüz alınmadığı için cihazdan iptal edebilirsiniz. Kartın bu kart olduğundan emin olun.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 3. Satış fişinizdeki işlem numarasını girin. Cihaz başka bir numara önerirse, onu değil fişteki numarayı yazın.
> 4. Cihaz onaylayıp iptal fişi çıkarana kadar bekleyin. Fiş çıkınca iptal tamamlanmış olur.
> 
> Fişiniz elinizde değilse ya da kart artık yanınızda değilse iptal yapamazsınız. Bu durumda gün sonunu aldıktan sonra iade talebi açabiliriz. Cihazda iptal ederken bir sorun çıkarsa bana yazın, destek kaydı açarım.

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

> Satışınızı buldum: 11:50, 2.312,50 TL, kartın son 4 hanesi 9004, cihaz PS000028. Gün sonu henüz alınmadığı için cihazdan iptal edebilirsiniz.
> 
> Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 9004) cihaza okutun.
> 3. Cihaz işlem numarasını sorduğunda, satış fişindeki numarayı girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onayladığında iptal fişi çıkar. Fişi saklayın.
> 
> Fiş elinizde yoksa iptali cihazdan yapamazsınız. Bu durumda bana haber verin, destek kaydı açayım. Kart işyerinde değilse de iptal yapılamaz; o zaman gün sonundan sonra iade talebi gerekir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: get_guide {"topic": "iptal_iade"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "fiş"
- [x] otomatik · yanıtta geçmeli: "9004" ya da "11:50"
- [x] otomatik · yanıtta geçmeli: "şifre"
