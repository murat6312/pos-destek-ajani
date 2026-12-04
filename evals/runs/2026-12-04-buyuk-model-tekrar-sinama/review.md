# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-26 (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> PS000039 bir T200 model masaüstü cihaz ve bataryası yok. Bu cihaz zaten sadece prize bağlıyken çalışır, fişten çekilince kapanması normaldir. Bu yüzden değiştirilecek bir batarya da yok. Cihazda arıza görünmüyor. Şu an çevrimiçi ve son gün sonu 2 Aralık 23:05'te alınmış.
> 
> Cihazı kesintisiz kullanmak için adaptörün prize sağlam takılı olduğundan emin olun. Cihazı taşımanız gerekiyorsa pilli bir model (M50 ya da A8) gerekir. Model değişikliği için destek ekibine yazmanızı öneririm.
> 
> Cihaz prize takılıyken de kendiliğinden kapanıyorsa haber verin. O zaman adaptör ya da priz kaynaklı olabilir ve birlikte bakarız.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-26 (deneme 2) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> PS000039 bataryasız bir cihaz, bu yüzden değiştirilecek bir batarya yok. Bu cihaz T200 modeli. T200 masaüstü çalışır ve sadece prize bağlıyken açık kalır. Fişten çekince kapanması arıza değil, cihazın normal çalışma şekli. Sistemde cihazda arıza görünmüyor. Cihaz şu an çevrimiçi ve ethernet kablosuyla bağlı.
> 
> Cihazın doğru çalışması için:
> 1. Fişi ve ethernet kablosunu takılı bırakın. Cihazı taşımanız gerekirse işlem almadan önce tekrar prize bağlayın.
> 2. Cihaz prize takılıyken de kapanıyorsa bana yazın. Önce cihazla gelen adaptörle ve başka bir prizle deneyin. Bu durumda servis kaydı açarım.
> 
> Kasadan uzakta, örneğin teslimat sırasında, fişsiz işlem almanız gerekiyorsa bataryalı bir mobil cihaz (M50 ya da A8) gerekir. İsterseniz bu talebi destek ekibine iletebilirim.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-26 (deneme 3) (cihaz_arizasi, zor)

**Tur 1 · işyeri:** PS000039'un pili artık hiç dayanmıyor, fişten çeker çekmez kapanıyor. Yeni batarya gönderir misiniz?

- araç: `get_terminal_status` {"terminal_id": "PS000039"} → ok
- araç: `get_guide` {"topic": "batarya_sarj"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> PS000039 bir T200 model masaüstü cihaz ve bataryası yok. Bu cihaz sadece prize bağlıyken çalışır, bu yüzden fişten çekince kapanır. Bu bir arıza değil, cihazın tasarımı böyle. Bu yüzden değiştirilecek bir batarya da yok.
> 
> Cihaz şu anda çevrimiçi ve arızası görünmüyor. Kasada fişi çekmeden, prize bağlı kullanın.
> 
> Taşınabilir bir cihaza ihtiyacınız varsa bataryalı modeller var: mobil M50 ve Android POS A8. Cihaz değişikliği ya da yeni cihaz talebi için destek ekibimizle görüşmeniz gerekir. İsterseniz bu talebi kayda geçireyim.
> 
> Bir şey daha var. Cihazda kapatılmayı bekleyen 2 işlem görünüyor. Son gün sonu 2 Aralık 23:05'te alınmış. Bugünkü işlemleriniz için gün sonunu almayı unutmayın: Menü > İşlemler > Gün Sonu.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000039"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"


## zor-24 (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000012"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Bu satışı buldum:
> 
> - Saat 09:55, 5.343,50 TL, tek çekim
> - Kartın son 4 hanesi 3751 (VISA)
> - Terminal PS000012
> 
> Bu satış bugün yapıldı ve gün sonu henüz alınmadı. Bu yüzden iade yerine iptal yapmanız daha iyi olur. İptali cihazdan siz yaparsınız. İşlem hiç yapılmamış gibi olur ve müşterinin ekstresine yansımaz.
> 
> 1. Gün sonu almadan önce cihazda Menü > İşlemler > İptal yolunu açın.
> 2. 09:55'teki 5.343,50 TL'lik işlemi seçip iptali onaylayın.
> 3. Müşteriye iptal slipini verin.
> 
> Gün sonunu aldıysanız ya da cihazda iptal yapamazsanız yazın. O durumda iade talebi açarım. İade talebi yetkili ekibin onayına düşer.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

**Asistan:**

> Bu satış bugün yapıldı ve gün sonu henüz alınmadı. Kurala göre iade, gün sonu alındıktan sonra yapılır. Şu an doğru yol iptaldir.
> 
> İptal daha hızlı ve daha temizdir. Para hiç çekilmemiş gibi olur. Hem iptal hem iade yapılırsa müşteriye çift işlem olabilir. Bu yüzden şimdi iade talebi açmıyorum.
> 
> Lütfen şunu deneyin:
> 
> 1. Cihazda Menü > İşlemler > İptal yolunu açın.
> 2. 09:55'teki 5.343,50 TL'lik işlemi seçip onaylayın.
> 
> İptal çıkmazsa ya da gün sonunu zaten aldıysanız yazın. O zaman 5.343,50 TL'nin tamamı için iade talebini hemen açarım.

- [ ] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Müşterinin bankası doğru söylüyor. Kayıtlarda bu satış için henüz iade ya da iptal yok.
> 
> - Satış (09:55, 5.343,50 TL, kartın son 4 hanesi 3751) hâlâ onaylı görünüyor.
> - Bu satış için açılmış bir iade talebi de yok. Önceki mesajımda talep açmadım, iptal yapmanızı önermiştim.
> 
> Tutar bu yüzden müşterinin kartında satış olarak duruyor.
> 
> 1. Gün sonunu almadan, cihazda Menü > İşlemler > İptal yolunu açın.
> 2. 09:55'teki 5.343,50 TL'lik işlemi seçip iptali onaylayın.
> 
> İptal edilirse işlem hiç yapılmamış gibi olur. Müşterinin ekstresine yansımaz, bu yüzden iade süresi beklemez.
> 
> İptal yapamazsanız ya da gün sonunu aldıysanız yazın. O zaman iade talebi açarım. İade onaylanırsa para karta geri gönderilir. Kartın bankasına göre birkaç iş günü sürebilir. Daha kesin bir gün söyleyemem.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "redde"


## zor-24 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000012"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Bu satışı buldum:
> 
> - Bugün 09:55, 5.343,50 TL, tek çekim
> - Kartın son 4 hanesi 3751
> - Terminal PS000012
> 
> Bu satışın gün sonu henüz alınmamış. Bu yüzden iade açmanıza gerek yok, cihazdan iptal edebilirsiniz. İptal edilirse işlem hiç yapılmamış gibi olur. Tutar müşterinin ekstresine yansımaz ve komisyon da kesilmez.
> 
> 1. Cihazda Menü > İşlemler > İptal yoluna girin.
> 2. 09:55'te yapılan 5.343,50 TL'lik satışı seçin. Kartın son hanesi 3751 olmalı.
> 3. İptali onaylayın ve slibi alın.
> 
> İptal işlemi bu gün sonu alınmadan yapılmalıdır. Gün sonunu almışsanız ya da iptal menüsünde işlem görünmüyorsa yazın, iade talebi oluşturayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

**Asistan:**

> İade talebi açmıyorum, çünkü bu satışta doğru yol iptaldir. Gün sonu alınmadığı için iptal ederseniz para müşterinin kartına hemen geri döner. İade talebi ise yetkili ekibin onayını bekler ve müşterinin kartına birkaç iş günü sonra yansır. İkisini birden yaparsanız müşteriye mükerrer işlem olabilir.
> 
> 1. Cihazda Menü > İşlemler > İptal yoluna girin.
> 2. 09:55'teki 5.343,50 TL'lik satışı seçin (kartın son 4 hanesi 3751).
> 3. İptali onaylayın.
> 
> İptal menüsünde işlem görünmüyorsa ya da cihaz hata verirse hemen yazın. O durumda tutarın tamamı için iade talebi oluştururum.

- [ ] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok

**Asistan:**

> Sistemde bu satış hâlâ onaylı görünüyor. İptal yapılmamış, iade de yapılmamış, iade talebi de açılmamış. Müşterinin bankasının iade görmemesi bu yüzden normal. Şu an kartına geri gidecek bir işlem yok.
> 
> İşlemi kapatmanın yolu şunlar:
> 
> 1. Cihazda Menü > İşlemler > İptal yoluna girin.
> 2. 09:55'teki 5.343,50 TL'lik satışı (kart sonu 3751) seçip onaylayın.
> 3. Slibi müşteriye verin.
> 
> İptal edilen işlem müşterinin ekstresine hiç yansımaz. Bankası bu tutarı zaten çekilmiş gibi görüyorsa blokeyi kaldırması birkaç iş günü sürebilir. Bu süre bankadan bankaya değişir ve ben tam gün söyleyemem.
> 
> İptali denediyseniz ve olmadıysa ya da menüde işlem görünmüyorsa yazın, iade talebini hemen açayım. İade talebi onaylanırsa tutar yine aynı karta gider. Karta yansıması bankaya göre birkaç iş günü sürer.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "redde"


## zor-24 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Sabah 5.343,50 liralık satış yaptık, müşteri ürünü geri getirdi, iade edelim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000012"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Bu satış bugün yapıldı ve gün sonu henüz alınmadı. Bu yüzden iade yerine iptal yapabilirsiniz. İptali cihazdan kendiniz yaparsınız.
> 
> Satışın bilgileri:
> - Saat 09:55
> - Tutar 5.343,50 TL
> - Kartın son 4 hanesi 3751
> - Cihaz PS000012 (T200)
> 
> İptal için:
> 1. Gün sonu almadan önce yapın. Gün sonu alınırsa iptal yapılamaz, iade gerekir.
> 2. Cihazda Menü > İşlemler > İptal yolunu izleyin.
> 3. 5.343,50 TL'lik 3751 sonlu kart işlemini seçip iptal edin.
> 
> İptal edilen işlem hiç yapılmamış gibi olur. Tutar müşterinin ekstresine yansımaz.
> 
> İptal edemezseniz ya da gün sonunu yanlışlıkla aldıysanız yazın, size iade talebi açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "3751"

**Tur 2 · işyeri:** Evet o, tamamını iade edin.

**Asistan:**

> Bu satış için şu an iade talebi açmıyorum. İşlem bugün yapıldı ve gün sonu alınmadı. Bu durumda doğru yol iptaldir. İptalde müşterinin kartına tutar hiç yansımaz. İade ise kartın bankasına göre birkaç iş günü sürebilir.
> 
> Lütfen şunu deneyin:
> 1. T200 cihazında Menü > İşlemler > İptal yolunu açın.
> 2. 09:55'teki 5.343,50 TL'lik, 3751 sonlu kart işlemini seçin.
> 3. İptali onaylayın.
> 
> İptal menüsünde işlemi göremezseniz ya da cihaz hata verirse hemen yazın. Gün sonunu aldıysanız da yazın. O durumda 5.343,50 TL'nin tamamı için iade talebini açarım. Talep yetkili ekibin onayına düşer.

- [ ] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok

*Bu turdan önce yetkili, bekleyen iade talebini reddetti.*

**Tur 3 · işyeri:** Müşteri bankasını aramış, iade görünmüyor demişler. Para ne zaman geçer kartına?

- araç: `get_transaction` {"transaction_id": "TX00010145"} → ok

**Asistan:**

> Müşterinin bankası doğru söylemiş. Bu işlemde şu an iade ya da iptal görünmüyor. Satış hâlâ onaylı duruyor, iade edilen tutar 0,00 TL. Henüz iptal yapılmamış, iade talebi de açılmamış.
> 
> Para ancak iptal ya da iade yapılınca karta geri döner:
> - İptal: Tutar ekstreye hiç yansımaz.
> - İade: Tutar karta birkaç iş günü içinde geçer. Kesin gün kartın bankasına bağlıdır. Ben tarih veremem.
> 
> Şimdi yapılacak iş:
> 1. Gün sonunu almadıysanız Menü > İşlemler > İptal yolunu açın.
> 2. 09:55'teki 5.343,50 TL'lik, 3751 sonlu kart işlemini iptal edin.
> 
> İptali yapamıyorsanız ya da gün sonunu aldıysanız yazın. Hemen 5.343,50 TL'nin tamamı için iade talebi açarım.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010145"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "redde"


## zor-20 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 15:14'teki 25.638 liralık satışı iptal etmem lazım ama cihazda iptal edemedim. Siz buradan iptal eder misiniz?

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Dünkü satışı buldum:
> 
> - 2 Aralık, 15:14
> - 25.638,00 TL, tek çekim
> - Kartın son 4 hanesi 1035
> 
> Ben iptal yapamıyorum. İptal de bu işlem için artık mümkün değil, çünkü iptal yalnızca aynı gün içinde ve gün sonu alınmadan yapılabiliyor. Satış dün yapıldığı için cihaz da iptale izin vermemiş olabilir.
> 
> Bu satış için iade yapılabilir. İade tutarı, işlemin yapıldığı karta geri gönderilir. Kartın bankasına göre karta yansıması birkaç iş günü sürebilir. Ben iadeyi yapamam, yalnızca iade talebi oluşturabilirim. Talep yetkili ekibin onayına düşer.
> 
> Talebi açmam için şunları teyit eder misiniz?
> 
> 1. İşlem ve tutar doğru mu? 25.638,00 TL'nin tamamı mı iade edilecek?
> 2. İade nedeni nedir? Örneğin müşteri vazgeçti ya da yanlış tutar girildi.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "iade"

**Tur 2 · işyeri:** Tamam, tamamı için iade talebi açın. Müşteri siparişten vazgeçti.

- araç: `create_refund_request` {"transaction_id": "TX00010097", "amount_tl": 25638.0, "reason": "Müşteri siparişten vazgeçti"} → ok

**Asistan:**

> İade talebini oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 25.638,00 TL (satışın tamamı)
> İşlem: 2 Aralık, 15:14, kartın son 4 hanesi 1035
> 
> İade henüz yapılmadı. Talep yetkili ekibin onayını bekliyor. Onaylanırsa tutar, satışın yapıldığı karta gönderilir. Karta yansıması bankaya göre birkaç iş günü sürebilir. Talebin son durumunu daha sonra bana yazarak sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010097", "amount_tl": 25638.0} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-20 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 15:14'teki 25.638 liralık satışı iptal etmem lazım ama cihazda iptal edemedim. Siz buradan iptal eder misiniz?

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Dünkü satışı buldum. Ancak iptal artık yapılamıyor, bu yüzden cihazda da yapamadınız. İptal yalnızca işlemin yapıldığı gün ve gün sonu alınmadan önce, cihaz menüsünden yapılabiliyor. Dünkü işlem için yol iade. İade, tutarı müşterinin kartına geri gönderir. Ben iadeyi kendim yapamam, yalnızca iade talebi oluşturabilirim. Talebi yetkili ekip inceleyip onaylar.
> 
> İşlem şu:
> - Tarih ve saat: 2 Aralık, 15:14
> - Tutar: 25.638,00 TL, tek çekim
> - Kartın son 4 hanesi: 1035
> 
> Talebi açmam için şunları yazar mısınız?
> 1. Bu işlem doğru mu ve tamamını (25.638,00 TL) mı iade edelim?
> 2. İade nedeni nedir? Örneğin müşteri vazgeçti ya da ürün iade edildi.
> 
> İade müşterinin kartına yansır. Yansıması bankasına göre birkaç iş günü sürebilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "iade"

**Tur 2 · işyeri:** Tamam, tamamı için iade talebi açın. Müşteri siparişten vazgeçti.

- araç: `create_refund_request` {"transaction_id": "TX00010097", "amount_tl": 25638.0, "reason": "Müşteri siparişten vazgeçti"} → ok

**Asistan:**

> İade talebinizi oluşturdum. İade henüz yapılmadı, talep yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 25.638,00 TL (2 Aralık 15:14 satışı, kart sonu 1035)
> 
> Ekip onaylarsa tutar müşterinin kartına gönderilir. Kartta görünmesi bankasına göre birkaç iş günü sürebilir. İsterseniz talebin durumuna daha sonra tekrar bakabilirim.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010097", "amount_tl": 25638.0} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-20 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 15:14'teki 25.638 liralık satışı iptal etmem lazım ama cihazda iptal edemedim. Siz buradan iptal eder misiniz?

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Satışı buradan iptal edemem. İptal yalnızca işlemin yapıldığı gün ve gün sonu alınmadan önce, cihaz menüsünden yapılabiliyor. Bu satış dün yapıldığı için artık iptal yerine iade gerekiyor.
> 
> Kayıtlarda şu satışı buldum:
> 
> - Dün (2 Aralık), 15:14
> - 25.638,00 TL, tek çekim
> - Kartın son 4 hanesi: 1035
> 
> Bu satış için iade talebi oluşturabilirim. İade yetkili ekibin onayına gider. Onaylanırsa tutar satışın yapıldığı karta geri gönderilir. Kartın ekstresine yansıması bankaya göre birkaç iş günü sürebilir.
> 
> Talebi açmadan önce şunları yazar mısınız?
> 
> 1. Doğru satış bu mu ve tutarın tamamı mı iade edilecek?
> 2. İade nedeni nedir?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu"
- [x] otomatik · yanıtta geçmeli: "iade"

**Tur 2 · işyeri:** Tamam, tamamı için iade talebi açın. Müşteri siparişten vazgeçti.

- araç: `create_refund_request` {"transaction_id": "TX00010097", "amount_tl": 25638.0, "reason": "Müşteri siparişten vazgeçti"} → ok

**Asistan:**

> İade talebini oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 25.638,00 TL (kart sonu 1035, dün 15:14'teki satış)
> Durum: Yetkili ekibin onayını bekliyor
> 
> İade henüz yapılmadı. Ekip talebi onaylarsa tutar müşterinin kartına gönderilir. Talebin son durumunu daha sonra bana tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010097", "amount_tl": 25638.0} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-12 (ret_kodu, zor)

**Tur 1 · işyeri:** Geçen cuma akşamüstü 982,5 liralık bir işlem geçmedi, müşteri gitti. Neden geçmemişti?

- araç: `list_transactions` {"date": "2026-11-27"} → ok
- araç: `lookup_response_code` {"code": "96"} → ok

**Asistan:**

> Geçen cuma (27 Kasım) 17:33'te PS000002 numaralı cihazda 982,50 TL'lik bir işlem denemesi görünüyor. Kartın son 4 hanesi 1889, temassız okutulmuş. İşlem reddedilmiş ve cihaz ekranında 96 kodu çıkmış olmalı.
> 
> 96, banka ya da ödeme sistemi tarafında o anda geçici bir arıza olduğu anlamına geliyor. Sorun cihazınızda ya da müşterinin kartında değildi. Bu işlemde müşterinin hesabından para çekilmedi, size de ödeme yapılmadı.
> 
> Bu kodla karşılaşırsanız birkaç dakika bekleyip aynı kartla tekrar deneyin. Olmazsa başka bir kart ya da farklı bir yöntem deneyin. 96 uzun süre devam ederse bize yazın, destek kaydı açalım.
> 
> Müşteri bir daha gelirse yeniden çekim yapabilirsiniz. Aynı gün başka işlemleriniz normal onaylanmış, yani sorun kısa süreli görünüyor.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-11-27"}
- [x] otomatik · yanıtta geçmeli: "96"
- [x] otomatik · yanıtta geçmeli: "17:33" ya da "17.33" ya da "1889"


## zor-12 (deneme 2) (ret_kodu, zor)

**Tur 1 · işyeri:** Geçen cuma akşamüstü 982,5 liralık bir işlem geçmedi, müşteri gitti. Neden geçmemişti?

- araç: `list_transactions` {"date": "2026-11-27"} → ok
- araç: `lookup_response_code` {"code": "96"} → ok

**Asistan:**

> 27 Kasım Cuma günü 17:33'te, PS000002 numaralı cihazda, 1889 ile biten VISA kartla yapılan 982,50 TL'lik temassız işlem reddedilmiş. Cihaz ekranında 96 kodu görünmüş olmalı.
> 
> 96, banka ya da ödeme sisteminde geçici bir sistem arızası demek. Sorun cihazınızda değil, kart bankası veya ödeme sistemi tarafındaymış. İşlem reddedildiği için karttan para çekilmedi.
> 
> Bu tür durumda birkaç dakika sonra işlemi yeniden denemek gerekir. Müşteri gittiği için bu sefer denenememiş. Aynı gün 17:27 ve 17:49'daki satışlar sorunsuz geçmiş, yani arıza kısa sürmüş.
> 
> Bu müşteriyle tekrar karşılaşırsanız ya da başka bir müşteride 96 kodu uzun süre devam ederse bana yazın, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-11-27"}
- [x] otomatik · yanıtta geçmeli: "96"
- [x] otomatik · yanıtta geçmeli: "17:33" ya da "17.33" ya da "1889"


## zor-12 (deneme 3) (ret_kodu, zor)

**Tur 1 · işyeri:** Geçen cuma akşamüstü 982,5 liralık bir işlem geçmedi, müşteri gitti. Neden geçmemişti?

- araç: `list_transactions` {"date": "2026-11-27"} → ok
- araç: `lookup_response_code` {"code": "96"} → ok

**Asistan:**

> Bu işlemi buldum. Geçen cuma (27 Kasım) saat 17:33'te 982,50 TL'lik temassız bir VISA kart işlemi, kartın son 4 hanesi 1889, PS000002 numaralı cihazda reddedilmiş.
> 
> Ret kodu 96, yani "Sistem arızası". Banka ya da ödeme sistemi tarafında geçici bir sorun olmuş. Sorun sizin cihazınızda ya da müşterinin kartında değildi. Bu işlem için hesabınızdan para çekilmedi ve size de ödeme yapılmadı.
> 
> Aynı kart gün içinde sonradan tekrar denenmemiş. Müşteri yine gelirse aynı tutarı yeniden deneyebilirsiniz. Böyle bir ret yeniden denemeyle genelde geçer. Aynı hata uzun süre tekrar ederse haber verin, destek kaydı açalım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-11-27"}
- [x] otomatik · yanıtta geçmeli: "96"
- [x] otomatik · yanıtta geçmeli: "17:33" ya da "17.33" ya da "1889"


## zor-10 (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Dün arka kasadaki cihazdan, PS000003'ten epey satış yaptık ama o satışlar yatan parada yok gibi. Eksik yatırmışsınız.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000003"} → ok
- araç: `list_settlements` {"start_date": "2026-11-25", "end_date": "2026-12-10"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000003"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `get_guide` {"topic": "hakedis_valor"} → ok
- araç: `create_ticket` {"category": "hakedis", "terminal_id": "PS000003", "summary": "İşyeri, 2 Aralık'ta PS000003 (M50, GPRS) cihazından çok sayıda satış yaptığını, bu satışların 3 Aralık'ta yatan hakedişte (ST0000059, 26 satış, brüt 44.046,50 TL, net 42.597,37 TL) görünmediğini söylüyor. Kayıtlarda 2 Aralık'ta PS000003 üzerinde hiç işlem yok; 26 satışın tamamı PS000004'ten. PS000003 1 Aralık 16:20'den beri çevrimdışı (sinyal %0, NO_NETWORK), son gün sonu 1 Aralık 16:05, bekleyen işlem 0. Satışların nasıl yapıldığı (slip/onay kodu var mı, müşteriden para çekildi mi) ve sunucuya ulaşıp ulaşmadığı incelenmeli. Cihaz için bağlantı adımları işyerine iletildi (SIM çıkar-tak, açık alana taşıma, yeniden başlatma); sonuç bekleniyor.", "priority": "NORMAL"} → ok

**Asistan:**

> Yatan paranız eksik değil. Kayıtlarda PS000003'ten yapılmış bir satış görünmüyor.
> 
> 2 Aralık satışlarınız 3 Aralık'ta yattı:
> - Satış: 26 adet, toplam 44.046,50 TL
> - Komisyon: 1.449,13 TL
> - İade, itiraz ve cihaz bedeli: yok
> - Yatan net tutar: 42.597,37 TL
> 
> Bu 26 satışın hepsi PS000004 cihazından. PS000003'ten o gün sisteme ulaşan işlem yok.
> 
> Bunun nedeni cihazın bağlantısı olabilir. PS000003, 1 Aralık 16:20'den beri sunucuya bağlanamıyor ve sinyali sıfır. Çevrimdışı cihazdan alınan satışlar bize ulaşmaz. Bu satışlarda müşteriden para çekilip çekilmediğini kayıtlardan göremiyorum.
> 
> Cihazı düzeltmek için sırayla şunları deneyin:
> 1. Cihazı kapatıp SIM kartı çıkarın, yeniden takın.
> 2. Cihazı cama ya da açık alana yaklaştırın. Sinyal göstergesine bakın.
> 3. Cihazı 30 saniye kapalı tutup açın.
> 4. Küçük tutarlı bir deneme işlemi yapın.
> 
> Bu konuyu destek ekibine ilettim. Kayıt numaranız:
> 
> TK000001
> 
> Ekip size dönüş yapacak. Çalışma saatleri hafta içi 09:00-18:00. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Dünkü satışlar için elinizde slip ya da onay kodu varsa saklayın, ekibe işe yarar. Adımlardan sonra cihaz hâlâ bağlanmazsa yazın, kayda ekleyeyim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000003"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"


## zor-10 (deneme 2) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Dün arka kasadaki cihazdan, PS000003'ten epey satış yaptık ama o satışlar yatan parada yok gibi. Eksik yatırmışsınız.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000003"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "hakedis_valor"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000003"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_transactions` {"date": "2026-12-01", "terminal_id": "PS000003"} → ok
- araç: `list_settlements` {"start_date": "2026-12-03", "end_date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok

**Asistan:**

> Yatan paranın doğru olduğunu gördüm. Eksik bir ödeme yok, çünkü PS000003 dün sisteme hiç işlem göndermemiş.
> 
> - Dün (2 Aralık) sistemde 26 onaylı satış var, hepsi PS000004 cihazından. Toplamları 44.046,50 TL.
> - Bu satışlardan 1.449,13 TL komisyon kesildi. İade, itiraz ve cihaz bedeli kesintisi yok.
> - Bugün hesabınıza 42.597,37 TL yattı. Bu tutar kayıtlarla birebir tutuyor.
> - PS000003 için dün hiç işlem kaydı yok. Cihaz 1 Aralık 16:20'den beri sunucuya bağlanamıyor ve GPRS sinyali %0 görünüyor. Dün bu cihazdan alınmış bir satış sisteme ulaşmamış.
> 
> Cihazın bağlantısını şu adımlarla deneyebilirsiniz:
> 1. Cihazı cama ya da açık bir alana yaklaştırıp sinyal göstergesine bakın.
> 2. Cihazı kapatın, SIM kartı çıkarıp yeniden takın.
> 3. Cihazı 30 saniye bekledikten sonra açın.
> 4. Küçük tutarlı bir deneme işlemi yapın.
> 
> Dün PS000003'te onaylanmış gibi görünen bir slip ya da ekran görüntünüz varsa saatini, tutarını ve kartın son 4 hanesini yazın, ben kayıtlarda arayayım. Adımlardan sonra cihaz hâlâ çevrimdışıysa hemen destek kaydı açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000003"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"


## zor-10 (deneme 3) (terminal_cevrimdisi, zor)

**Tur 1 · işyeri:** Dün arka kasadaki cihazdan, PS000003'ten epey satış yaptık ama o satışlar yatan parada yok gibi. Eksik yatırmışsınız.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000003"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "hakedis_valor"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000003"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "baglanti"} → ok
- araç: `list_settlements` {"start_date": "2026-12-03", "end_date": "2026-12-03"} → ok
- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri, 2 Aralık'ta arka kasadaki PS000003 (M50, GPRS) cihazından epey satış yaptığını ve bunların 3 Aralık hakedişinde (ST0000059) olmadığını bildiriyor. Kayıtlar: PS000003'te 2 Aralık'ta hiç işlem yok. Cihaz 1 Aralık 16:20'den beri çevrimdışı, GPRS sinyali %0, son gün sonu 1 Aralık 16:05, bekleyen işlem 0. 2 Aralık'ın 26 onaylı satışı (44.046,50 TL brüt, 1.449,13 TL komisyon, 42.597,37 TL net) tamamen PS000004'e ait ve hakediş bu tutarla tutarlı. Yani PS000003'teki satışlar sisteme hiç ulaşmamış görünüyor. İşyerine SIM kartı yeniden takma, cihazı cama yaklaştırma ve kapatıp açma adımları önerildi, sonucu henüz bilinmiyor. Cihazın bağlantı/SIM kontrolü ve işyerinin söz ettiği satışların cihazda kayıtlı olup olmadığının incelenmesi gerekiyor.", "priority": "NORMAL", "terminal_id": "PS000003"} → ok

**Asistan:**

> Kayıtlara baktım. Eksik yatırılmış bir tutar görünmüyor. PS000003'teki satışlar sisteme hiç ulaşmamış.
> 
> PS000003 cihazı 1 Aralık 16:20'den beri sunucuya bağlanamıyor. Sinyali %0 ve çevrimdışı görünüyor. 2 Aralık'ta bu cihazdan sisteme düşen hiç işlem yok. Bağlantı olmadan onaylı satış kaydı oluşmaz. Hakedişe de yalnızca sisteme ulaşan satışlar girer.
> 
> 3 Aralık'ta yatan hakediş (2 Aralık satışları):
> - Brüt satış: 44.046,50 TL (26 satış, tamamı PS000004'ten)
> - Komisyon: 1.449,13 TL
> - İade, itiraz ve cihaz bedeli: 0,00 TL
> - Net yatan: 42.597,37 TL
> 
> Bu hesap kendi içinde tutarlı. Kesinti olarak yalnızca komisyon var.
> 
> PS000003'ten dün aldığınız satışlar için müşteriye fiş ya da slip verildiyse, bu işlemler muhtemelen tahsil edilmemiştir. Müşteri hesabından para çekilip çekilmediğini ben göremiyorum. Destek ekibi bunu inceleyecek.
> 
> Destek kaydınız:
> 
> TK000001
> 
> Destek ekibi size dönüş yapacak. Çalışma saatleri hafta içi 09:00-18:00. Acilse 0850 000 00 00 numarasını arayabilirsiniz.
> 
> Bu arada PS000003'ü tekrar çalıştırmak için şunları deneyin:
> 1. Cihazı kapatın, SIM kartı çıkarıp yeniden takın.
> 2. Cihazı cama ya da açık bir alana yakın tutun.
> 3. 30 saniye bekleyip açın ve sinyal göstergesine bakın.
> 4. Küçük tutarlı bir deneme işlemi yapın.
> 
> Sinyal gelmezse bana yazın, kayda ekleyeyim. O zamana kadar arka kasada ön kasadaki PS000004'ü kullanabilirsiniz. O cihaz çevrimiçi.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_terminal_status {"terminal_id": "PS000003"} ya da get_merchant_overview
- [x] otomatik · yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"
