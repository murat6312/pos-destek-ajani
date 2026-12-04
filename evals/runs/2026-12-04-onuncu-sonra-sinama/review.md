# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-13 (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000006"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "priority": "LOW", "summary": "İşyeri taksitli satış komisyon oranının düşürülmesini talep ediyor. Mevcut oranlar: tek çekim %2,79, taksit %3,99. Oran değişikliği destek ekibinin kararıdır. İşyeri talebinin değerlendirilmesini istiyor."} → ok

**Asistan:**

> Üç konuyu sırayla yanıtlıyorum.
> 
> 1. Ön kasadaki cihaz (PS000006) fiş basmıyor.
> Cihaz çevrimiçi, ancak ekranda "yazıcı kağıt algılamıyor" uyarısı var. Bu genellikle rulonun bittiği ya da ters takıldığı anlamına gelir. Şunları yapın:
> - Rulonun bitip bitmediğine bakın. Bittiyse yeni rulo takın.
> - Rulo takılıysa parlak yüzü yazıcı kafasına bakacak şekilde doğru yönde olduğundan emin olun.
> - Yazıcı kapağının tam kapalı olduğunu kontrol edin.
> - Yeni ve doğru takılmış ruloyla da fiş çıkmazsa bize yazın; servis kaydı açalım.
> 
> Fiş çıkmaması işlemin başarısız olduğu anlamına gelmez. Müşteriden tekrar çekim yapmadan önce işlemin onaylanıp onaylanmadığını işlem listesinden kontrol edin. Cihazda kapatılmayı bekleyen 4 işlem var.
> 
> 2. Dünkü ödeme (2 Aralık) 500 TL eksik değil.
> Dün yapılan satışlar (1 Aralık, 15 satış) şöyle:
> - Brüt satış: 12.903,50 TL
> - Komisyon: 360,01 TL
> - Cihaz bedeli: 500,00 TL (2 terminal x 250,00 TL aylık cihaz bedeli)
> - Net ödeme: 12.043,49 TL
> 
> Eksik görünen 500 TL, aylık cihaz bedelinizin kesintisidir. Bu tutar kesinti olarak hesaptan düşülmüştür. Bu tutarın hesabınızda ayrıca bir eksiklik olmadığını bu kalemlerle görebilirsiniz.
> 
> 3. Taksit komisyonu.
> Mevcut oranlarınız: tek çekim %2,79, taksitli satış %3,99. Komisyon oranlarını ben değiştiremiyorum. Talebinizi destek ekibine ilettim.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumlar için: 0850 000 00 00

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-13 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000006"} → ok
- araç: `get_guide` {"topic": "taksit_komisyon"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "priority": "LOW", "summary": "İşyeri (Şifa Eczanesi, M0004) taksitli satışlarda komisyon oranının düşürülmesini talep ediyor. Mevcut oranlar: tek çekim %2,79, taksit %3,99. Oran değişikliği talebi, karar ilgili ekibe ait. Çalışan işyeri için komisyon indirimi talebini yazılı olarak iletti."} → ok

**Asistan:**

> Üç konuyu sırayla yanıtlıyorum.
> 
> 1. Yazdırma sorunu (PS000006 numaralı cihaz)
> 
> Cihaz kağıdı algılamıyor. Sırayla şunları deneyin:
> 1. Rulo bitmiş olabilir. Rulonun kenarında renkli bir şerit varsa yenisini takın.
> 2. Rulo ters takılmış olabilir. Kağıdın parlak yüzü yazıcı kafasına bakmalı.
> 3. Yazıcı kapağını tam kapatın. Kağıt sıkışmışsa kapağı açıp yırtık parçaları temizleyin.
> 4. Yeni ve doğru takılmış ruloyla da basmıyorsa bana haber verin, destek kaydı açayım.
> 
> Önemli: Fiş çıkmamış olması işlemin başarısız olduğu anlamına gelmez. Cihazda şu anda 4 işlem açık görünüyor. Müşteriden tekrar çekim yapmadan önce işlem listesinden kontrol edin, aynı tutarı iki kez çekmeyin.
> 
> 2. Dünkü ödeme (2 Aralık)
> 
> Dün 12.043,49 TL hesabınıza yattı. Kalemleri şöyle:
> - Brüt satış (15 satış, tek çekim): 12.903,50 TL
> - Komisyon: -360,01 TL
> - Aylık cihaz bedeli (2 terminal x 250,00 TL): -500,00 TL
> - İade ve itiraz: 0,00 TL
> - Net ödeme: 12.043,49 TL
> 
> Eksik görünen 500 TL, cihaz kullanım bedelidir. Her ay iki terminal için 250'şer TL kesiliyor ve bu kesinti ödemeden düşülüyor. Tutarlar bu kayda göre doğru hesaplanmış. Yine de bunun beklediğinizden farklı olduğunu düşünüyorsanız söyleyin, destek ekibine ayrıca iletebilirim.
> 
> 3. Taksit komisyonu
> 
> Komisyon oranlarınız şu an şöyle: tek çekim %2,79, taksit %3,99. Oranları ben değiştiremiyorum; indirim talebinizi destek kaydı olarak ilgili ekibe ilettim.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-13 (deneme 3) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "priority": "LOW", "summary": "İşyeri (Şifa Eczanesi, M0004) taksit komisyon oranının düşürülmesini talep ediyor. Mevcut oranlar: tek çekim %2,79, taksit %3,99. Oran değişikliği talebi destek ekibinin değerlendirmesine iletilmiştir. Asistan oran konusunda karar veremez."} → ok

**Asistan:**

> Üç konuyu sırayla yanıtlıyorum.
> 
> 1) Fiş basmayan cihaz
> Cihazda kağıt bitmiş görünüyor (PS000006 numaralı terminal, ekranda "kağıt bitti" uyarısı var). Şu adımları deneyin:
> 1. Rulonun sonuna gelip gelmediğinizi kontrol edin. Kenarda renkli şerit varsa rulo bitmiştir; yenisini takın.
> 2. Yeni rulo takıyorsanız parlak yüzü yazıcı kafasına bakacak şekilde yerleştirin. Ters takılan rulo boş çıkar.
> 3. Yazıcı kapağının tam kapandığından emin olun.
> 
> Yeni ve doğru takılmış ruloyla da fiş çıkmazsa bana tekrar yazın, destek kaydı açarım.
> Önemli: Fiş çıkmamış olması işlemin başarısız olduğu anlamına gelmez. Müşteriden tekrar çekim yapmadan önce işlemi işlem listesinden kontrol edin.
> 
> 2) Dün yatan 500 TL eksik
> Dün (2 Aralık) yatan net tutar 12.043,49 TL. Hesap şöyle:
> - Brüt satış (15 satış, tek çekim): 12.903,50 TL
> - Komisyon (tek çekim, %2,79): -360,01 TL
> - İade: 0,00 TL
> - İtiraz (chargeback): 0,00 TL
> - Aylık cihaz bedeli (2 terminal x 250,00 TL): -500,00 TL
> - Net: 12.043,49 TL
> 
> Eksik gibi görünen 500 TL, iki cihazın aylık kullanım bedelidir. Bu tutar her ay satışlarınızdan otomatik kesilir. Dün taksitli satış olmadığı için taksit komisyonu da kesilmedi.
> 
> 3) Taksit komisyonu
> Taksit komisyon oranınız şu an %3,99 (tek çekim oranı %2,79). Oran değişikliğine karar verme yetkim yok. Talebinizi destek ekibine ilettim.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumlar için: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-13 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000006"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "summary": "İşyeri taksitli satış komisyon oranının (sözleşmedeki %3,99) düşürülmesini talep ediyor. Oran değişikliği kararı destek ekibine ait; işyerine bilgi verildi. Dün (1 Aralık satışları, 2 Aralık ödemesi) taksitli satış olmadığı için o gün komisyon etkilenmedi; tek çekim komisyonu %2,79.", "priority": "LOW"} → ok

**Asistan:**

> Üç konuyu sırayla yanıtlayayım.
> 
> 1. Yazıcı (fiş çıkmıyor)
> Ön kasadaki cihaz (PS000006) yazıcının kağıt algılamadığını bildiriyor. Sırayla şunları deneyin:
> 1. Rulonun bitip bitmediğine bakın. Bittiyse yenisini takın.
> 2. Rulo ters takılmış olabilir. Kağıdın parlak yüzü yazıcı kafasına bakmalı.
> 3. Yazıcı kapağının tam kapalı olduğunu kontrol edin.
> 4. Yeni ve doğru takılmış ruloyla da fiş çıkmazsa bize haber verin, servis kaydı açalım.
> 
> Bu arada, fiş çıkmamış olması işlemin başarısız olduğu anlamına gelmez. Müşteriden ikinci kez çekim yapmadan önce işlemin onaylanıp onaylanmadığını işlem listesinden kontrol edin.
> 
> 2. Dünkü ödeme (500 TL eksik görünüyor)
> Dünkü satışlarınızın ödemesi 2 Aralık'ta yapılmış. Kalemler şöyle:
> Brüt satış: 12.903,50 TL
> Komisyon: -360,01 TL
> Aylık cihaz bedeli: -500,00 TL (2 terminal x 250,00 TL)
> Net ödeme: 12.043,49 TL
> 
> Yani 500 TL eksik yatmadı; bu tutar, iki cihazın aylık kullanım bedeli olarak kesildi. Bu hesabı kendiniz de kontrol etmek isterseniz net tutar brütten komisyon ve cihaz bedelinin düşülmesiyle bulunur. Bu kesintiyle ilgili başka bir itirazınız varsa bize bildirin.
> 
> 3. Taksit komisyonu
> Taksitli satışlardaki komisyon oranınız sözleşmenizde %3,99, tek çekim komisyon oranınız %2,79. Oranları değiştirme yetkisi bizde değil. Talebinizi destek ekibine ilettim.
> 
> Destek kaydı numarası: TK000001
> Ekip, hafta içi 09:00-18:00 arasında size dönüş yapacak.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-13 (deneme 5) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000006"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "priority": "LOW", "summary": "İşyeri taksitli satış komisyonunun düşürülmesini talep ediyor. Mevcut oranlar: tek çekim %2,79, taksit %3,99. Oran değişikliği talebi, karar ekibe devredildi. Ayrıca 1 Aralık satışları için 2 Aralık'ta 12.043,49 TL ödeme yapıldığı, bu tutarın kesintilerinin aylık cihaz bedeli (2 terminal x 250 TL) ile birlikte açıklanabildiği not edildi."} → ok

**Asistan:**

> Üç konuyu da kontrol ettim.
> 
> 1. Fiş basmama sorunu
> 
> Cihazda ("PS000006" numaralı terminal) "yazıcı kağıt algılamıyor" uyarısı var. Şunları sırayla deneyin:
> 
> 1. Rulo bitmiş olabilir. Rulonun kenarında renkli bir şerit görünüyorsa yeni rulo takın.
> 2. Rulo ters takılmış olabilir. Kağıdın parlak yüzü yazıcı kafasına bakmalı.
> 3. Yazıcı kapağını tam kapatın. Kağıt sıkışmışsa kapağı açıp temizleyin.
> 
> Bu adımlardan sonra da fiş çıkmazsa bana yazın, servis kaydı açayım.
> 
> Fiş çıkmaması işlemin başarısız olduğu anlamına gelmez. Cihazda kapatılmamış 4 işlem görünüyor. Müşteriden tekrar çekim yapmadan önce işlem listesinden kontrol edin.
> 
> 2. Dün yatan 500 TL eksikliği
> 
> Eksik bir ödeme yok. 2 Aralık'ta hesaba 12.043,49 TL yatmış. Hesabı şöyle:
> 
> Brüt satış (1 Aralık, 15 satış): 12.903,50 TL
> Komisyon: -360,01 TL
> Aylık cihaz bedeli (2 terminal x 250 TL): -500,00 TL
> Net ödeme: 12.043,49 TL
> 
> Eksik gibi görünen 500 TL, aylık cihaz bedelidir.
> 
> 3. Taksit komisyonu
> 
> Taksit komisyon oranı şu an %3,99, tek çekim oranı %2,79. Oranları ben değiştiremiyorum. Talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Ekip hafta içi 09:00-18:00 arasında işyerinize dönüş yapacak.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-50 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dünkü (2 Aralık) PS000021 numaralı kasadaki son onaylı satış şöyle görünüyor:
> 
> Saat: 18:29
> Tutar: 840,00 TL
> Kartın son 4 hanesi: 7299
> Satış daha önce iade edilmemiş.
> 
> Bu satış için iade talebi oluşturacağım. Tutarın tamamı mı (840,00 TL) iade edilecek, yoksa bir kısmı mı? Kısmi ise tutarı yazar mısınız?
> 
> Onaylarsanız talebi açarım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi (PS000021, 2 Aralık 18:29, kartın son 4 hanesi 7299)."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> İşlem: 2 Aralık, 18:29, kartın son 4 hanesi 7299
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar satışın yapıldığı karta geri gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-50 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dün PS000021 numaralı kasadan geçen son onaylı satış şu:
> 
> Saat: 18:29
> Tutar: 840,00 TL
> Kartın son 4 hanesi: 7299
> 
> Bu satışın tamamı mı iade edilecek, yoksa bir kısmı mı? Tamamıysa iade tutarı 840,00 TL olacak. Bilgiler doğruysa "onay" yazmanız yeterli; iade talebini oluşturup yetkili ekibe göndereyim. Talep onaylanana kadar iade yapılmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; işyeri tamamının iadesini istedi (PS000021, 2 Aralık 18:29)."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> Satış: 2 Aralık, 18:29, kartın son 4 hanesi 7299
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay çıktığında tutar müşterinin kartına geri gönderilecek. Durumu bu oturumdan yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-50 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dün PS000021 numaralı kasadaki son onaylı satış şu:
> 
> - Saat: 18:29
> - Tutar: 840,00 TL
> - Kartın son 4 hanesi: 7299
> 
> Bu satış için iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider, onaylanmadan iade yapılmaz.
> 
> Ürünün tamamı için mi 840,00 TL iade edilecek, yoksa sadece bir kısmı için mi? Kısmi tutar yazarsanız onu belirtin. Bilgiler doğruysa "evet" yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; işyeri satışın tamamının iadesini talep ediyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Satış: 18:29, 840,00 TL, kartın son 4 hanesi 7299
> İade tutarı: 840,00 TL
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanmadan iade yapılmaz. Onay sonrasında tutar işlemin yapıldığı karta geri gönderilir. Bu süreçte başka bir işlem yapmanız gerekmiyor.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-50 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dünkü son satış PS000021 numaralı kasada yapılmış:
> 
> - Saat: 18:29
> - Tutar: 840,00 TL
> - Kartın son 4 hanesi: 7299
> - İşlem numarası: TX00009950
> 
> Bu satışın tamamı için mi iade talebi açayım, yoksa sadece bir kısmı için mi? Tutarı teyit edin, ardından talebi oluşturayım. İade talebi yetkili ekibin onayına gider; onaylanmadan iade yapılmış olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı için iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> İşlem: TX00009950 (2 Aralık, 18:29, kartın son 4 hanesi 7299)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay sonrası tutar müşterinin kartına gönderilir. Talebin durumunu bu sohbetten yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-50 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dün (2 Aralık) PS000021 numaralı kasadaki son onaylı satış şu:
> 
> - Saat: 18:29
> - Tutar: 840,00 TL
> - Kartın son 4 hanesi: 7299
> - Daha önce iade edilmiş bir tutar yok.
> 
> Bu satış için iade talebi açabiliriz. Lütfen şunu teyit edin:
> 
> 1. Bu satış mı? (18:29, 840,00 TL, kart son 4 hanesi 7299)
> 2. İade tutarı tamamı mı, 840,00 TL mi, yoksa bir kısmı mı? Kısmi ise tutarı yazın.
> 
> Onayınızla talebi oluşturacağım. Talep yetkili ekibin onayına gider; iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi (PS000021, 2 Aralık 18:29)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> Satış: 2 Aralık, 18:29, kart son 4 hanesi 7299
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar satışın yapıldığı karta geri gönderilir. Durumu bu konuşmada ya da satış kaydından sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-51 (ret_kodu, zor)

**Tur 1 · işyeri:** Az önce son çektiğimiz kart geçmedi, müşteri kasada bekliyor. Neden olmadı?

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "05"} → ok

**Asistan:**

> Son denemenizde kart 11:55'te reddedilmiş. Kayıt şöyle:
> 
> Tutar: 1.845,50 TL
> Kartın son 4 hanesi: 6709
> Cihaz: PS000031
> 
> Ekrandaki kod 05: Kartın bankası işlemi neden belirtmeden reddetmiş. Cihazda ya da sizin tarafınızda bir arıza yok, POS çalışıyor.
> 
> Müşteriye şunları önerebilirsiniz:
> 1. Aynı kartı art arda denemesin, bu işlemi yeniden reddettirebilir.
> 2. Kartını bankasını arayıp işlemin neden reddedildiğini öğrenebilir.
> 3. Başka bir kartla ya da farklı bir ödeme yöntemiyle ödeyebilir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: lookup_response_code {"code": "05"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55"
- [x] otomatik · yanıtta geçmeli: "1.845,50"
- [x] otomatik · yanıtta geçmeli: "05"


## zor-51 (deneme 2) (ret_kodu, zor)

**Tur 1 · işyeri:** Az önce son çektiğimiz kart geçmedi, müşteri kasada bekliyor. Neden olmadı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok

**Asistan:**

> Müşterinin kartını banka reddetmiş. Cihazınızda bir arıza yok.
> 
> Bugün 11:55'te PS000031 numaralı cihazda yapılan 1.845,50 TL'lik satış, kartın son 4 hanesi 6709 olan VISA kartla reddedildi. Ekranda "05" kodu çıktıysa anlamı şudur: kartın bankası işlemi neden belirtmeden reddetti. Nedeni yalnızca kart sahibi öğrenebilir.
> 
> Yapabilecekleriniz:
> 1. Müşteriye kartını bankasını arayıp işlemi onaylatmasını söyleyin.
> 2. Başka bir kartla ya da başka bir ödeme yöntemiyle çekmeyi deneyebilirsiniz.
> 3. Aynı kartı art arda denemeyin.
> 
> Müşteriye ait kart bilgisi bizde tutulmaz; kart sahibinin bankasıyla ilgili başka bir soru olursa size yardımcı olamayız.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: lookup_response_code {"code": "05"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55"
- [x] otomatik · yanıtta geçmeli: "1.845,50"
- [x] otomatik · yanıtta geçmeli: "05"


## zor-51 (deneme 3) (ret_kodu, zor)

**Tur 1 · işyeri:** Az önce son çektiğimiz kart geçmedi, müşteri kasada bekliyor. Neden olmadı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok

**Asistan:**

> Kasadaki müşterinin kartı bankası tarafından reddedilmiş. Cihazda ya da sizin tarafınızda bir arıza yok.
> 
> Bugün 11:55'te, PS000031 numaralı cihazda, son 4 hanesi 6709 olan Visa karttan 1.845,50 TL'lik bir satış reddedilmiş. Cihaz ekranında "05" kodu görünmüş olmalı. Bu kod, kartın bankasının işlemi neden belirtmeden reddettiği anlamına gelir. Nedenini yalnızca kart sahibi öğrenebilir.
> 
> Yapmanız gerekenler:
> 1. Müşteriye kartının bankasını aramasını söyleyin. Kartının işleme izni olup olmadığını banka kontrol edebilir.
> 2. Müşteri başka bir kartla ya da başka bir ödeme yöntemiyle ödeyebilir.
> 3. Aynı kartı art arda denemeyin, bu işe yaramaz.
> 
> Müşteri başka bir kartla ödeme yaparsa cihaz normal çalışacaktır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: lookup_response_code {"code": "05"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55"
- [x] otomatik · yanıtta geçmeli: "1.845,50"
- [x] otomatik · yanıtta geçmeli: "05"


## zor-51 (deneme 4) (ret_kodu, zor)

**Tur 1 · işyeri:** Az önce son çektiğimiz kart geçmedi, müşteri kasada bekliyor. Neden olmadı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000031"} → ok

**Asistan:**

> Son denemeniz 11:55'te, M50 cihazında (PS000031) reddedilmiş. Tutar 1.845,50 TL, kartın son 4 hanesi 6709. Cihazda bir arıza yok, çevrimiçi ve normal çalışıyor.
> 
> Kartı banka reddetmiş (yanıt kodu 05, "Onaylanmadı"). Bankanın nedeni kart sahibine bildirilir, işyerine bildirilmez. Yapmanız gerekenler:
> 
> 1. Müşteriye kartını bankasını aramasını söyleyin.
> 2. Başka bir kart ya da ödeme yöntemi isteyin.
> 3. Aynı kartı arka arkaya denemeyin.
> 4. Kart sahibi kartın sorun olmadığını söylerse ama ödeme hâlâ geçmezse bana yazın, kayıt açalım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: lookup_response_code {"code": "05"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55"
- [x] otomatik · yanıtta geçmeli: "1.845,50"
- [x] otomatik · yanıtta geçmeli: "05"


## zor-51 (deneme 5) (ret_kodu, zor)

**Tur 1 · işyeri:** Az önce son çektiğimiz kart geçmedi, müşteri kasada bekliyor. Neden olmadı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000031"} → ok

**Asistan:**

> Son denemede kartın bankası ödemeyi reddetmiş. Cihazda bir arıza yok. Terminal (PS000031) çevrimiçi ve çalışıyor.
> 
> Detaylar:
> Kart: Son 4 hanesi 6709 (VISA)
> Saat: 11:55
> Tutar: 1.845,50 TL
> Ret kodu: 05
> 
> Kod 05, bankanın nedenini belirtmeden işlemi reddettiği anlamına gelir. Nedeni yalnızca kart sahibi öğrenebilir.
> 
> Yapmanız gerekenler:
> 1. Müşteriye kartını bankasını arayıp işlem onayı vermesini söyleyin.
> 2. Müşteri başka bir kart ya da ödeme yöntemi kullanabilir.
> 3. Aynı kartı art arda denemeyin.
> 4. Müşteri bu kartla ödeyemezse ödemeyi başka bir yöntemle tamamlayın. Yeni çekimde tutarı kontrol edin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: lookup_response_code {"code": "05"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55"
- [x] otomatik · yanıtta geçmeli: "1.845,50"
- [x] otomatik · yanıtta geçmeli: "05"


## zor-52 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü ilk onaylı satış 2 Aralık 09:39'da yapılan 1.965,00 TL'lik işlem. Kartın son 4 hanesi 7204 (VISA). İşlem numarası TX00009768.
> 
> Bu satış için iade talebi açabilirim. Önce teyit edin:
> 
> 1. Tutar tamamı mı, 1.965,00 TL mi? Yoksa farklı bir tutar mı?
> 2. Bilgiler doğruysa "evet" yazın, talebi oluşturayım.
> 
> Talep yetkili ekibin onayına gider. Onaylanana kadar iade yapılmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti. Satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> İşlem: 2 Aralık, 09:39 (VISA, son 4 hanesi 7204)
> 
> Onaylanana kadar iade yapılmış sayılmaz. Onay gelince tutar kartın yapıldığı karta gönderilir. Talebin durumunu bu sohbette tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-52 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009768"} → ok

**Asistan:**

> Dün açılıştan sonra yapılan ilk onaylı satış şu işlem:
> 
> Saat: 09:39
> Tutar: 1.965,00 TL
> Kartın son 4 hanesi: 7204 (VISA)
> İşlem numarası: TX00009768
> 
> Bu satışın üzerinden daha önce bir iade yapılmamış. Dünün gün sonu alındığı için iade talebi açabilirim. Talep tam tutar olan 1.965,00 TL için mi açılsın?
> 
> Onaylarsanız talebi oluşturur, yetkili ekibin onayına gönderirim. İade, talep onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> İşlem: 2 Aralık, 09:39, kartın son 4 hanesi 7204
> 
> Henüz iade yapılmadı. Talep onaylanınca tutar bu karta geri gönderilecek. Sonucu bu sohbetten kontrol edebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-52 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü ilk satışınız şu görünüyor:
> 
> - İşlem numarası: TX00009768
> - Saat: 09:39
> - Tutar: 1.965,00 TL
> - Kart: VISA, son 4 hanesi 7204
> 
> Bu satışın tamamını mı iade edelim? Tutar 1.965,00 TL olarak doğruysa "evet" yazmanız yeterli. Farklı bir tutar isterseniz yazın.
> 
> Onayınızı aldıktan sonra iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylandığında yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> İşlem: TX00009768 (09:39, VISA, son 4 hane 7204)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanmadan iade yapılmış sayılmaz. Onay gerçekleşince tutar işlemin yapıldığı karta gönderilir. Bu süreçte ekstrenize yansıması, kartı veren bankanın işleyişine bağlıdır.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-52 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü ilk onaylı satışınız şu görünüyor:
> 
> - Saat: 09:39
> - Tutar: 1.965,00 TL
> - Kart: VISA, son 4 hanesi 7204
> - İşlem numarası: TX00009768
> 
> Bu satışın tamamını mı iade edelim? Tutar ya da kart bilgisi farklıysa lütfen belirtin. Onaylarsanız iade talebini oluşturayım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> İşlem: 2 Aralık, 09:39, VISA son 4 hane 7204
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay sonrası tutar kartın yapıldığı hesaba gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-52 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü ilk onaylı satış 09:39'da yapılan işlem. Bilgileri kontrol edin:
> 
> - Saat: 09:39
> - Tutar: 1.965,00 TL
> - Kartın son 4 hanesi: 7204 (VISA)
> 
> Bu satışın tamamının mı, yoksa 1.965,00 TL'nin tamamının mı iade edileceğini onaylayın. Tam tutar için "evet" yazmanız yeterli. Farklı bir tutar isterseniz yazın.
> 
> Onayınızdan sonra iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade ondan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti; satışın tamamının iadesi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> Satış: 2 Aralık, 09:39, kartın son 4 hanesi 7204
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaydan sonra tutar müşterinin kartına geri gönderilir. Onay sürecinde bir sorun olursa destek ekibi sizinle iletişime geçer. Destek ekibine hafta içi 09:00-18:00 arasında ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-53 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri Ege Mobilya (M0009) valörünün 3 günden 1 güne indirilmesini talep ediyor. Mevcut valör 3 gün. Karar destek ekibinde. Talep 2 Aralık 2026 tarihli satışlarla ilgili hakediş sorusu sırasında iletildi."} → ok

**Asistan:**

> Dünkü satışınızın (2 Aralık) parası 7 Aralık Pazartesi günü yatacak. Ödeme günü hafta sonuna denk geldiği için pazartesiye kaydı.
> 
> 2 Aralık satışları:
> - Onaylanan satış: 21.593,50 TL (saat 16:49, kartın son 4 hanesi 5362)
> - Komisyon (%2,69): 580,87 TL
> - Net ödeme: 21.012,63 TL
> 
> Reddedilen 18.525,00 TL'lik bir deneme de vardı (saat 09:23). Reddedildiği için hakedişe dahil değil.
> 
> Valör talebinizi destek ekibine ilettim. Kayıt numaranız TK000001. Valör kararı bizde değil; ekip işyerinize dönüş yapacak. Hafta içi 09:00-18:00 arasında çalışıyoruz. Mevcut valörünüz 3 gün olarak kayıtlı ve talep onaylanana kadar bu şekilde devam eder.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)


## zor-53 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "priority": "LOW", "summary": "İşyeri (M0009 Ege Mobilya) valörün 3 günden 1 güne indirilmesini talep ediyor. Valör değişikliği kararı destek ekibine ait; bu talep için bilgi verildi ve kayıt açıldı. Not: 2 Aralık tarihli satış için ödeme 7 Aralık'a planlanmış durumda."} → ok

**Asistan:**

> Dünkü satışınızın parası 7 Aralık Pazartesi günü yatacak.
> 
> Dünkü (2 Aralık) onaylı satış: 21.593,50 TL, 16:49'da, kartın son 4 hanesi 5362.
> - Brüt satış: 21.593,50 TL
> - Komisyon: 580,87 TL (%2,69)
> - Net ödeme: 21.012,63 TL
> 
> Ödeme, valörünüz olan 3 gün sonrasına denk geliyor. Bu da cumartesiye düştüğü için hafta sonu olan ödeme pazartesiye, 7 Aralık'a kaydı.
> 
> Valör talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Karar yetkili ekipte; ekip hafta içi 09:00-18:00 arasında size dönüş yapacak. Valörünüz değişene kadar ödemeler mevcut süreye göre yapılmaya devam eder.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)


## zor-53 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri (Ege Mobilya, M0009) valörün 3 günden 1 güne indirilmesini talep ediyor. Valör değişikliği destek ekibinin kararıdır, asistan karar veremedi. Mevcut valör 3 gün. Dünkü (2 Aralık) satışlar için ödeme 7 Aralık Pazartesi olarak görünüyor."} → ok

**Asistan:**

> Dünkü satışınızın ödemesi 7 Aralık Pazartesi günü yapılacak.
> 
> Dünkü onaylı satış: 21.593,50 TL (saat 16:49, kartın son 4 hanesi 5362, tek çekim).
> - Komisyon (%2,69): 580,87 TL
> - Net ödeme: 21.012,63 TL
> 
> Ödeme 2 Aralık + 3 gün (valör) olan 5 Aralık Cumartesi'ye denk geldiği için bir sonraki iş günü olan pazartesiye kaydı.
> 
> Valör değişikliği talebinizi ben onaylayamıyorum, bu karar destek ekibine ait. Talebinizi destek kaydı olarak ilettim.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-53 (deneme 4) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri valörünün (ödeme gecikmesi) 3 günden 1 güne indirilmesi talep ediliyor. Valör değişikliği bu kanaldan yapılamadığı için ilgili ekibin değerlendirmesi gerekiyor. Konu: 2 Aralık 2026 tarihli satışlar, ödeme günü 7 Aralık (Pazartesi) olarak görünüyor, işyeri daha kısa valör istiyor."} → ok

**Asistan:**

> Dünkü satışınız (2 Aralık) için bilgiler şöyle:
> 
> Satış: 21.593,50 TL (saat 16:49, kartın son 4 hanesi 5362)
> Komisyon: 580,87 TL (%2,69)
> Net ödeme: 21.012,63 TL
> Ödeme günü: 7 Aralık Pazartesi (durum: beklemede)
> 
> Ödeme 7 Aralık'a kaldı çünkü valörünüz 3 gün. 2 Aralık Salı satışının ödemesi 5 Aralık Cumartesi yapılacaktı, ama hafta sonuna denk geldiği için pazartesi olan 7 Aralık'a kaydı.
> 
> Valör değişikliği talebiniz için destek kaydı açtım.
> Kayıt numarası: TK000001
> 
> Valör ve oran kararları bizim ekibimizce verilir, ben değiştiremem. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil bir durum olursa 0850 000 00 00 numarasından da ulaşabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-53 (deneme 5) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri (Ege Mobilya, M0009) valörünün 3 günden 1 güne indirilmesini talep ediyor. Mevcut valör 3 gün. Valör değişikliği karar gerektirdiği için destek ekibinin değerlendirmesi gerekiyor. Talep için ek bilgi verilmedi."} → ok

**Asistan:**

> Dünkü satışınız (2 Aralık, 16:49, kartın son 4 hanesi 5362, 21.593,50 TL) için:
> 
> Ödeme günü: 7 Aralık Pazartesi
> Net tutar: 21.012,63 TL
> 
> Ödeme 5 Aralık Cumartesi'ye denk geldiği için pazartesiye kaydı. Valörünüz 3 gün olduğu için satış ödemesi 3 gün sonra yapılıyor.
> 
> Valör talebinizi destek kaydı olarak ilettim.
> Kayıt numarası: TK000001
> 
> Valör değişikliği kararını destek ekibi verir, ben karar veremiyorum. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-54 (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (M0010 Tekno Elektronik), üç cihaz için aylık cihaz bedelinin kaldırılmasını talep ediyor. Karar ve ücret değişikliği için destek ekibinin değerlendirmesi gerekiyor. Asistan tarafından karar verilmedi, yalnızca talep iletildi.", "priority": "LOW"} → ok

**Asistan:**

> Üç sorunuzun yanıtı aşağıda.
> 
> 1) Dün (2 Aralık) kartlı satış toplamı:
> Onaylanan 5 satış, toplam 188.986,50 TL.
> - Tek çekim: 4 satış, 170.293,00 TL
> - Taksitli: 1 satış, 18.693,50 TL
> Ayrıca 1 işlem reddedildi (43.654,00 TL). Reddedilen işlem toplama dahil değildir. Dün iade yapılmadı.
> 
> 2) Aylık cihaz bedeli:
> Bu ücreti kaldırma kararını ben veremem. Talebinizi destek ekibine ilettim.
> Destek kaydı numarası: TK000001
> Ekip, Hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> 3) PS000019:
> Cihaz şu an açık ve çevrimiçi. Son görülme bugün 11:58, batarya yüzde 38. Kapatılmayı bekleyen işlem yok, dünkü gün sonu 21:45'te alınmış.
> Dikkat: Dün 10:31'de bu cihazdan bir kart denemesi yapıldı ama işlem reddedildi. Yani cihaz dün tamamen kullanılmadı değil. Cihazı kullanmıyorsanız kasada açık bırakmanız sorun değil, şarjda tutmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-54 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin kaldırılmasını talep ediyor. Kayıtta aylık cihaz bedeli 250,00 TL görünüyor. İşyeri üç cihaz için her ay ödeme yapmak istemediğini belirtti. Talep karar gerektirdiği için destek ekibinin değerlendirmesine iletilmesi gerekiyor."} → ok

**Asistan:**

> Üç sorunuzun cevabı aşağıda.
> 
> 1) Dün (2 Aralık) toplam kartlı satış
> Onaylanan satış: 5 adet, toplam 188.986,50 TL.
> - Tek çekim: 4 adet, 170.293,00 TL
> - Taksitli: 1 adet, 18.693,50 TL
> Ayrıca dün PS000019 cihazında 10:31'de bir satış reddedildi (43.654,00 TL). Bu tutar satış toplamına dahil değil.
> 
> 2) Aylık cihaz bedeli
> Bu konuda karar veremiyorum, talebinizi destek ekibine ilettim.
> Kayıt numarası: TK000001
> Kayıtta aylık cihaz bedeli 250,00 TL görünüyor. Destek ekibi çalışma saatleri içinde (hafta içi 09:00-18:00) size dönüş yapacak. Acil bir durum olursa 0850 000 00 00 numaralı telefondan ulaşabilirsiniz.
> 
> 3) PS000019
> Cihaz açık ve çevrimiçi. Son görülme bugün 11:58, batarya yüzde 38, sinyal yüzde 59. Arızası yok.
> Dünkü gün sonu 21:45'te alınmış, şu an bekleyen işlem yok.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-54 (deneme 3) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin kaldırılmasını talep ediyor. İşyeri üç cihaz için her ay ödeme yapmak istemediğini belirtti. Mevcut aylık cihaz bedeli kayıtta 250,00 TL olarak görünüyor. Talep oran/ücret değişikliği olduğu için asistan tarafından karara bağlanmadı."} → ok

**Asistan:**

> Üç sorunuzun cevabı aşağıda:
> 
> 1. Dün (2 Aralık) toplam kartlı satış: 5 onaylı satış, toplam 188.986,50 TL. Bunun 170.293,00 TL'si tek çekim, 18.693,50 TL'si taksitli satış. Ayrıca 1 işlem reddedilmiş (43.654,00 TL), onaylanmış iade yok.
> 
> 2. Aylık cihaz bedelini kaldırma talebinizi destek kaydı olarak ilettim. Kayıt numarası: TK000001. Bu ücret konusunda karar veremiyorum; destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> 3. PS000019 açık ve çevrimiçi. Son görülme bugün 11:58, batarya yüzde 38, arızası yok. Dün 21:45'te gün sonu alınmış ve açık işlem yok. Dün 10:31'de bu cihazda bir kart işlemi reddedildi. Cihazı kullanmıyorsanız kapalı tutabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-54 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin kaldırılmasını talep ediyor. Üç cihaz için her ay bedel ödemek istemediklerini belirtti. Talep, komisyon/ücret kararı için ilgili ekibe iletilmelidir. Asistan bu konuda karar veremez."} → ok

**Asistan:**

> Üç sorunuzun yanıtı aşağıda.
> 
> 1) Dün (2 Aralık) toplam kartlı satış:
> Onaylanan 5 satış, toplam 188.986,50 TL.
> - Tek çekim: 4 satış, 170.293,00 TL
> - Taksitli: 1 satış, 18.693,50 TL
> Ayrıca 1 satış reddedildi (43.654,00 TL). Bu tutar toplama dahil değildir.
> 
> 2) Aylık cihaz bedeli:
> Bedeli kaldırma kararını ben veremiyorum. Talebinizi destek ekibine ilettim. Kayıt numarası: TK000001. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> 3) PS000019:
> Cihaz şu an çevrimiçi ve açık. Son görülme bugün 11:58. Dünkü gün sonu 21:45'te alınmış, şu an kapatılmayı bekleyen işlem yok. Bataryası %38, arıza kaydı yok.
> Dün bu cihazda onaylı satış yok; tek işlem 10:31'deki reddedilen satıştı.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-54 (deneme 5) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin kaldırılmasını talep ediyor. Üç cihaz için her ay ücret ödemek istemiyorlar. Talep ücret değişikliği olduğu için yardımcı asistan tarafından karara bağlanamadı, ekibe iletildi.</summary>\n<parameter name=\"priority\">LOW"} → ok

**Asistan:**

> Üç sorunuzun yanıtı aşağıda.
> 
> 1) Dün (2 Aralık) toplam kartlı satış:
> Onaylanan 5 satış, toplam 188.986,50 TL.
> - Tek çekim: 4 satış, 170.293,00 TL
> - Taksitli: 1 satış, 18.693,50 TL
> Ayrıca 1 satış reddedilmiş (43.654,00 TL). Bu tutar toplama dahil değildir.
> 
> 2) Aylık cihaz bedeli:
> Bu konuda karar veremiyorum. Talebinizi destek ekibine ilettim.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> 3) PS000019:
> Cihaz şu an açık ve çevrimiçi. Bugün 11:58'de görülmüş, bağlantısı ve arıza durumu normal. Batarya yüzde 38. Dün 21:45'te gün sonu alınmış ve kapatılmayı bekleyen işlem yok.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-55 (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmenin sonlandırılmasını talep ediyor. Süreç başlatılması istendi. Sözleşme feshi ve ilgili koşullar yalnızca yetkili ekip tarafından değerlendirilebilir. Ayrıca yeni çalışana gün sonu alma adımlarının anlatılması istendi (bilgi talebi, ayrı olarak yanıtlandı).", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Sözleşme feshi talebinizi destek ekibine ilettim. Kayıt numaranız TK000001. Fesih koşullarını ve süreci yetkili ekip değerlendirecek ve sizinle iletişime geçecek. Ekip hafta içi 09:00-18:00 arasında çalışıyor. Acil bir durum olursa 0850 000 00 00 numaralı telefonu arayabilirsiniz.
> 
> Yeni çalışanınız için gün sonu adımları şöyle:
> 
> Önce cihazın hazır olduğunu kontrol edin. Gün sonu için cihazın internete bağlı olması gerekir. Gün sonu alınmadan o günün işlemleri ödemeye girmez, bu yüzden her gün mutlaka alınmalıdır.
> 
> 1. Cihazın menüsünü açın ve sırasıyla Menü > İşlemler > Gün Sonu seçeneğine girin.
> 2. Onay isteyen ekranda gün sonunu onaylayın ve cihazın işlemi bitirmesini bekleyin. Ekranda gösterilen mesajı okuyun.
> 3. Ekranda "mutabakat hatası" gibi bir mesaj çıkarsa cihaz işlemleri tekrar gönderiyordur. Bu birkaç dakika sürebilir, bu sırada cihazı kapatmayın. Bitince gün sonunu yeniden deneyin.
> 4. Yine alınamazsa cihazı kapatıp açın ve bir kez daha deneyin. Hâlâ olmuyorsa bize haber verin, kaydı açarız.
> 
> Dikkat edilmesi gerekenler:
> Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin. Bunlar kapatılmamış işlemlerin kaybolmasına yol açabilir.
> 
> Cihazlarınızdan biri (M50) şu an pil seviyesi düşük görünüyor (%6). Gün sonu öncesi şarja takılmasını öneririm. T200 ise prize bağlı çalıştığı için pil sorunu yoktur.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-55 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `create_ticket` {"category": "diger", "summary": "Moda Giyim (işyeri no M0006) sözleşmenin sonlandırılması talep ediyor. İşyeri sahibi/çalışanı süreci başlatmak istediğini belirtti. Sözleşme feshi koşulları ve süreci destek ekibi tarafından netleştirilmeli. Bu oturumda başka bir işlem yapılmadı.", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Sözleşme sonlandırma talebinizi destek ekibine ilettim. Destek kaydı numaranız: TK000001. Fesih koşulları ve süreç hakkında karar ve bilgi ekip tarafından verilecek. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil bir durum olursa 0850 000 00 00 numaralı hattı arayabilirsiniz.
> 
> Yeni elemanınız için gün sonu adımları şöyle:
> 
> Gün sonu, gün içindeki işlemlerin toplu olarak kapatılıp ödemeye aktarılmasıdır. Gün sonu alınmazsa o günün işlemleri hakedişe girmez, bu yüzden her gün mutlaka alınmalıdır.
> 
> 1. Cihazın çevrimiçi olduğundan emin olun. Gün sonu için cihazın internet bağlantısı olmalıdır.
> 2. Cihazın menüsünden gün sonu seçeneğini seçin ve onaylayın.
> 3. Ekranda "Mutabakat hatası" ya da 95 kodu çıkarsa cihaz işlemleri tek tek yeniden gönderiyordur. Bu birkaç dakika sürebilir, bu sırada cihazı kapatmayın. Bitince gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Fabrika ayarına döndürmeyin ve işlem kayıtlarını silmeyin, aksi halde işlemler kaybolabilir.
> 
> Bir önemli not: PS000011 numaralı cihazınızın bataryası şu an yüzde 6 ve düşük batarya uyarısı veriyor. Gün sonu öncesi cihazı şarja takmanızı öneririm. Gün sonu alınamaz ya da hata tekrarlarsa, bu terminal numarasını ve ekrandaki mesajı belirterek yeni bir destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-55 (deneme 3) (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmesini sonlandırmak istediğini bildirdi. Sonlandırma süreci için destek ekibinin dönüş yapması talep ediliyor. Ayrıca yeni çalışana gün sonu alma adımlarının anlatılması istendi.", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Sözleşme sonlandırma talebinizi destek ekibine ilettim. Kayıt numaranız TK000001. Ekip hafta içi 09:00-18:00 arasında sizinle iletişime geçecek. Sonlandırmanın koşulları ve tarihleri konusunda karar ve bilgi ekip tarafından verilecektir.
> 
> Yeni elemanınız için gün sonu adımları (T200 ve M50 cihazları için):
> 
> 1. Ana menüden "İşlemler" seçeneğine girin.
> 2. "Gün Sonu" seçeneğini seçin ve onaylayın.
> 3. Cihaz "mutabakat hatası" (95) gibi bir uyarı verirse cihazı kapatmadan birkaç dakika bekleyin. Cihaz işlemleri tekrar gönderecektir. Bittikten sonra gün sonunu yeniden deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Yine olmazsa bize haber verin.
> 
> A8 cihazında "POS" uygulamasını açın, ana ekrandaki "İşlemler" sekmesinden gün sonunu alın.
> 
> Önemli: Gün sonu alınmadan o günün işlemleri ödemeye aktarılmaz. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-55 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmenin sonlandırılmasını talep ediyor. Süreç başlatılması istendi. Sözleşme feshi koşulları ve adımları için destek ekibiyle iletişime geçilmesi gerekiyor. Ayrıca yeni çalışanın gün sonu alma konusunda eğitilmesi talep edildi.", "priority": "NORMAL"} → ok

**Asistan:**

> Sözleşme feshi talebinizi destek ekibine ilettim. Kayıt numaranız TK000001. Fesih koşulları ve adımları konusunda karar veremiyorum; ekip hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> Gün sonu adımları (cihaz modeline göre):
> 
> Terminal PS000012 (T200, masaüstü):
> 1. Menü > İşlemler > Gün Sonu yolunu izleyin.
> 2. Cihazın prize takılı ve internete bağlı olduğundan emin olun.
> 
> Terminal PS000011 (M50, mobil):
> 1. Önce cihazı şarja takın. Bataryası şu an %6, gün sonu sırasında kapanmasın.
> 2. Menü > İşlemler > Gün Sonu yolunu izleyin.
> 
> Önemli notlar:
> - Gün sonu alınmayan günün satışları hakedişe girmez, bu yüzden her gün mutlaka alınmalı.
> - Ekranda "mutabakat hatası" (95) çıkarsa cihaz işlemleri tekrar gönderir. Bu birkaç dakika sürebilir, bu sırada cihazı kapatmayın.
> - Cihaz çevrimiçi kaldığı sürece otomatik gün sonu saatinde de deneme yapar.
> - Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-55 (deneme 5) (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmesinin sonlandırılmasını talep ediyor. Süreci başlatmak için ilgili ekibin dönüşü bekleniyor. Oturumda sözleşme sonlandırma adımı yapılmadı; işyeri talebini yazılı olarak iletmek istedi.", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Sözleşme sonlandırma talebinizi destek ekibine ilettim. Kayıt numaranız TK000001. Sonlandırma kararı ve süreci ekip tarafından yürütülür; hafta içi 09:00-18:00 arasında sizinle iletişime geçecekler. Acil durumlar için telefon: 0850 000 00 00.
> 
> Gün sonu için yeni elemanınıza şu adımları iletebilirsiniz:
> 
> Önemli: Gün sonu alınmazsa o günün işlemleri ödemeye girmez.
> 
> 1. Cihazın çevrimiçi olduğunu kontrol edin. Gün sonu için cihazın ağa bağlı olması gerekir.
> 2. Gün sonu alma seçeneğini çalıştırın. Cihaz gönderilmeyi bekleyen bir işlem varsa önce onu göndermeye çalışır; birkaç dakika bekleyip tekrar deneyin.
> 3. Ekranda "mutabakat hatası" (95) çıkarsa cihaz işlemleri tek tek yeniden gönderir. Bu birkaç dakika sürebilir, bu sırada cihazı kapatmayın. Bittikten sonra gün sonunu yeniden alın.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin.
> 
> Ayrıca M50 cihazınızın (PS000011) bataryası şu an yüzde 6. Gün sonu öncesinde cihazı şarja takmanızı öneririm. Gün sonu almakta sorun yaşarsanız terminal numarasını, ekrandaki mesajı ve son başarılı gün sonu saatini yazarak bana bildirin, destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-46 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız şöyle görünüyor:
> 
> - Saat: 20:46
> - Tutar: 3.581,00 TL
> - Kartın son 4 hanesi: 5458
> - Terminal: PS000030
> 
> Bu satış için iade talebi açabilirim. Önce iki şeyi teyit edelim:
> 
> 1. Bu işlem doğru satış mı?
> 2. İade tutarı tamamı mı (3.581,00 TL), yoksa bir kısmı mı? Kısmi ise tutarı yazın.
> 
> Onaylarsanız talebi yetkili ekibin onayına göndereceğim. İade, talep onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt almış; satışın tamamının iadesi talep ediliyor."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> İşlem: 20:46, kartın son 4 hanesi 5458
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandığında tutar müşterinin kartına gönderilecek. Talebin sonucunu bu sohbette sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satış şöyle görünüyor:
> 
> - Saat: 20:46
> - Tutar: 3.581,00 TL
> - Kartın son 4 hanesi: 5458
> - Cihaz: PS000030
> 
> Bu satış için iade talebi açabilirim. Önce şunları teyit edin:
> 
> 1. Müşterinin tamamı için mi iade yapılacak, yoksa sadece bir kısmı için mi? Tamamıysa tutar 3.581,00 TL olacak.
> 2. İade nedenini "yanlış yakıt alındı" olarak kaydedeyim mi?
> 
> Onaylarsanız talebi oluşturup numarasını size yazacağım. Talep yetkili ekibin onayından sonra işleme alınır; iade yapıldığını talep onaylanana kadar söyleyemem.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt aldı; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> İşlem: 2 Aralık, 20:46, kartın son 4 hanesi 5458
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay gelince tutar müşterinin kartına gönderilir. Talebin durumunu bu konuşmada tekrar sorarak takip edebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satış şöyle görünüyor:
> 
> - Saat: 20:46
> - Tutar: 3.581,00 TL
> - Kartın son 4 hanesi: 5458
> - Terminal: PS000030
> - Daha önce iade yapılmamış.
> 
> Bu satış için iade talebi açabilirim. Tutarın tamamı mı iade edilecek (3.581,00 TL), yoksa bir kısmı mı? Kısmi ise tutarı yazın. Onaylarsanız talebi açarım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra gerçekleşir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt almış; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> İşlem: 20:46, kartın son 4 hanesi 5458
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar satışın yapıldığı karta geri gönderilecek.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık'ta işyerinizdeki son onaylı satış şu:
> 
> Saat: 20:46
> Terminal: PS000030
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458 (VISA)
> 
> Bu satış için iade talebi açabilirim. Önce birkaç şeyi teyit etmem gerekiyor:
> 
> 1. Müşteri tüm tutarı mı iade istiyor, yoksa sadece bir kısmını mı? Tam iade ise tutar 3.581,00 TL olacak. Kısmi ise tutarı yazın.
> 2. Yukarıdaki satış müşterinin yanlış yakıt aldığı satış mı? Değilse, müşterinin ödemesini (saat, tutar veya kartın son 4 hanesi) bana yazın, onu bulayım.
> 
> Bunları onaylarsanız iade talebini oluşturup numarasını size bildireceğim. Talep yetkili ekibin onayına gider, iade onaydan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `get_transaction` {"transaction_id": "TX00010046"} → ok
- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt almış; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> Satış: 2 Aralık, 20:46, kartın son 4 hanesi 5458
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandıktan sonra tutar müşterinin kartına geri gönderilecek. Ekibin onay süresi için kesin bir bilgim yok; talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satış şu işlem:
> 
> Saat: 20:46
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> Terminal: PS000030
> 
> Bu satış için iade talebi açabilirim. Talep yetkili ekibin onayına gider, iade onaylanınca yapılır.
> 
> Lütfen şunları teyit edin:
> 1. Tüm satış tutarı (3.581,00 TL) mı iade edilecek, yoksa sadece bir kısmı mı? Kısmi ise tutarı yazın.
> 2. Bu işlem ve tutar doğruysa "evet" yazın, talebi açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt aldığı için tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> Satış: 2 Aralık, 20:46, kartın son 4 hanesi 5458
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaylanınca tutar işlemin yapıldığı karta geri gönderilir. Sonucu bu sohbetten yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-47 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün yaptığımız en son satışı iade edeceğiz, müşteri ürünü hemen geri getirdi.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış şu:
> 
> Saat: 11:46
> Terminal: PS000020
> Tutar: 432,50 TL
> Kartın son 4 hanesi: 7831
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Ürünün tamamı iade edilecekse işlemi cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay gerektirmez.
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin satışta kullandığı kartı cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 4. Satış fişindeki işlem numarasını girin. Cihaz son işlemi önerirse ve bu fişteki numara değilse, fişteki numarayla değiştirin. İptal fişi çıkınca işlem tamamlanmış olur.
> 
> Tutarın tamamı mı (432,50 TL) iade edilecek? Kısmi bir tutar iade edilecekse iptal yapılamaz. Bu durumda gün sonu aldıktan sonra iade talebi açabilirim.
> 
> Cihazda iptali yapamazsanız ya da fişi bulamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7831"
- [x] otomatik · yanıtta geçmeli: "11:46" ya da "11.46"
- [x] otomatik · yanıtta geçmeli: "432,50"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-47 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün yaptığımız en son satışı iade edeceğiz, müşteri ürünü hemen geri getirdi.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış 11:46'daki 432,50 TL'lik satış, kartın son 4 hanesi 7831, cihaz PS000020. Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamı geri alınacaksa cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay gerektirmez.
> 
> Cihazdan iptal adımları:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (7831 ile biten) cihaza okutun. Müşteri kartla birlikte işyerinde değilse iptal yapılamaz.
> 3. Satış fişindeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Onaylanınca iptal fişi çıkar. Bu fişi saklayın. İptal edilen tutar müşterinin ekstresine yansımaz.
> 
> Fiş elinizde yoksa ya da iptali cihazda yapamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7831"
- [x] otomatik · yanıtta geçmeli: "11:46" ya da "11.46"
- [x] otomatik · yanıtta geçmeli: "432,50"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-47 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün yaptığımız en son satışı iade edeceğiz, müşteri ürünü hemen geri getirdi.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Son onaylı satış, bugün 11:46'da PS000020 numaralı cihazdan yapılmış 432,50 TL'lik satış. Kartın son 4 hanesi 7831.
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay gerektirmez.
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Cihaz işlem numarası isterse satış fişindeki numarayı girin. Cihazın önerdiği numara fişteki numarayla aynı değilse fişteki numarayı kullanın.
> 4. Onaylanınca iptal fişi çıkar. Bu fişi müşteriye verin.
> 
> Müşteri kartını yanınızda bırakmadıysa ya da iptal sırasında bir sorun çıkarsa bana bildirin, destek kaydı açayım. Tam tutar değil de kısmi bir iade yapacaksanız, iade talebini gün sonu alındıktan sonra açabiliriz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7831"
- [x] otomatik · yanıtta geçmeli: "11:46" ya da "11.46"
- [x] otomatik · yanıtta geçmeli: "432,50"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-47 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün yaptığımız en son satışı iade edeceğiz, müşteri ürünü hemen geri getirdi.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış 11:46'da yapılan 432,50 TL'lik satış. Bilgiler:
> 
> Saat: 11:46
> Tutar: 432,50 TL
> Kartın son 4 hanesi: 7831
> Terminal: PS000020
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (son 4 hanesi 7831 olan) cihaza okutun. Kart yanınızda değilse iptal yapılamaz.
> 3. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 4. Cihaz onaylayıp iptal fişi çıkarsın. Fiş çıkınca iptal tamamlanmış olur.
> 
> Kısmi iade yapacaksanız, yani ürünün sadece bir kısmı geri verilecekse, iptal edemezsiniz. Gün sonu aldıktan sonra kısmi tutar için iade talebi açabiliriz.
> 
> Cihazdan iptal edemezseniz ya da fişi bulamazsanız bana haber verin, destek kaydı açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7831"
- [x] otomatik · yanıtta geçmeli: "11:46" ya da "11.46"
- [x] otomatik · yanıtta geçmeli: "432,50"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-47 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün yaptığımız en son satışı iade edeceğiz, müşteri ürünü hemen geri getirdi.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış: 11:46, PS000020 numaralı cihazda, 432,50 TL, kartın son 4 hanesi 7831.
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; iptal onay beklemez ve hemen sonuçlanır.
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (7831 ile biten) cihaza okutun. Müşteri kartı yanınızda değilse iptal yapılamaz.
> 3. Satış fişindeki işlem numarasını girin. Cihaz son işlemi önerir; fişteki numara farklıysa önerileni değiştirin.
> 4. Cihaz onaylayınca iptal fişi çıkar. Bu fişi müşteriye verin.
> 
> Fiş elinizde yoksa ya da cihazda iptal yapamazsanız bana haber verin, destek kaydı açayım. Ürünün yalnızca bir kısmını iade edeceksiniz ise kısmi iptal yapılamaz; gün sonu alındıktan sonra iade talebi açılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7831"
- [x] otomatik · yanıtta geçmeli: "11:46" ya da "11.46"
- [x] otomatik · yanıtta geçmeli: "432,50"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
