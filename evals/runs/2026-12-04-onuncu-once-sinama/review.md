# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-13 (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000006"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "summary": "İşyeri taksit komisyon oranının düşürülmesini talep ediyor. Mevcut oranlar: tek çekim %2,79, taksit %3,99. Oran değişikliği destek ekibinin kararıdır; işyerine oran ya da sonuç hakkında söz verilmedi. Talep ekibe iletildi.", "priority": "LOW"} → ok

**Asistan:**

> Üç konuyu sırayla yanıtlıyorum.
> 
> 1. Fiş basmama sorunu
> 
> Cihazlarınızdan PS000006 numaralı terminalde "kağıt algılanmıyor" uyarısı görünüyor. Muhtemelen rulo bitmiş ya da ters takılmış. Şu adımları deneyin:
> 1. Yazıcının kapağını açın ve rulonun bitip bitmediğine bakın. Rulonun kenarında renkli bir şerit varsa kağıt bitmiş demektir.
> 2. Yeni rulo takın. Kağıdın parlak yüzü yazıcı kafasına bakacak şekilde yerleştirin.
> 3. Kapağı tam kapatın ve bir fiş deneyin.
> 
> Yeni ve doğru takılmış ruloyla da fiş çıkmazsa bana bildirin, destek kaydı açarım. Fiş çıkmaması satışın başarısız olduğu anlamına gelmez. Müşteriden tekrar çekim yapmadan önce işlemin onaylanıp onaylanmadığını işlem listesinden kontrol edin.
> 
> 2. Dün yatan 500 TL eksikliği
> 
> Dün yatan tutar 12.043,49 TL ve bu eksiklik hesap kalemlerinden kaynaklanıyor. Dünkü satış dökümü şöyle:
> - Brüt satış (15 işlem): 12.903,50 TL
> - Komisyon (tek çekim): -360,01 TL
> - İade ve itiraz: 0,00 TL
> - Aylık cihaz bedeli: -500,00 TL
> - Net ödeme: 12.043,49 TL
> 
> 500 TL, işyerinizdeki 2 terminalin aylık kullanım bedeli (2 x 250,00 TL). Bu bir kesinti değil, aylık cihaz bedelinin ödemeden düşülmesidir. Bu tutar her ay bu şekilde düşülecektir.
> 
> 3. Taksit komisyonu
> 
> Komisyon oranlarına ben karar veremiyorum. Mevcut oranınız tek çekimde %2,79, taksitte %3,99. Talebinizi destek ekibine ilettim: kayıt numarası TK000001. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak. Oran konusunda şimdiden bir sonuç vaat edemem.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-13 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-30", "end_date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000006"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_guide` {"topic": "taksit_komisyon"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "summary": "İşyeri taksitli satışlarda komisyon oranının (şu an %3,99) düşürülmesini talep ediyor. Tek çekim oranı %2,79. Oran değişikliği talebi, karar destek ekibinde.", "priority": "LOW"} → ok

**Asistan:**

> Üç konuyu sırayla yanıtlıyorum.
> 
> Fiş basmayan cihaz PS000006 görünüyor. Cihaz "kağıt algılamıyor" uyarısı veriyor. Şu adımları uygulayın:
> 
> 1. Termal rulonun bitip bitmediğine bakın. Rulonun kenarında renkli şerit varsa rulo bitmiştir, yenisini takın.
> 2. Rulo takılıysa doğru yönde olduğundan emin olun. Kağıdın parlak yüzü yazıcı kafasına bakmalı.
> 3. Yazıcı kapağının tam kapalı olduğunu kontrol edin, kağıt sıkışması varsa temizleyin.
> 4. Yeni ve doğru takılmış ruloyla hâlâ fiş çıkmıyorsa bana haber verin, destek kaydı açarım.
> 
> Bu arada, fiş çıkmaması işlemin başarısız olduğu anlamına gelmez. Müşteriden ikinci kez çekim yapmadan önce işlemin onaylanıp onaylanmadığını işlem listesinden kontrol edin.
> 
> Dün yatan ödeme 2 Aralık tarihli ve 12.043,49 TL. Bu tutarın dökümü şöyle:
> Brüt satış: 12.903,50 TL
> Komisyon: -360,01 TL
> İade: 0,00 TL
> Kart itirazı: 0,00 TL
> Cihaz bedeli: -500,00 TL (2 terminal x 250,00 TL aylık)
> Net ödeme: 12.043,49 TL
> 
> Eksik görünen 500 TL, aylık cihaz bedelidir. Bu tutar her ay ödemelerden kesiliyor. Hesabınızda bir hata yok.
> 
> Taksit komisyonu konusunda, oran değişikliğini ben yapamam. Talebinizi destek ekibine ilettim: kayıt numarası TK000001. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Şu an mevcut oranınız taksitli satışlarda %3,99, tek çekimde %2,79.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-13 (deneme 3) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-30", "end_date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "summary": "İşyeri (Şifa Eczanesi, M0004) taksitli satış komisyon oranının düşürülmesini talep ediyor. Mevcut taksit komisyon oranı %3,99, tek çekim oranı %2,79. Oran değişikliği talebi, karar destek ekibine ait.", "priority": "LOW"} → ok

**Asistan:**

> Üç konuyu sırayla yanıtlıyorum.
> 
> 1. Fiş basmayan cihaz (PS000006): Cihazda kağıdın bittiği görünüyor. Şu adımları deneyin:
> - Rulonun bitip bitmediğine bakın, yeni rulo takın.
> - Kağıdın doğru yönde takılı olduğunu kontrol edin. Parlak yüz yazıcı kafasına bakmalı.
> - Yazıcı kapağının tam kapalı olduğundan emin olun.
> 
> Yeni rulo ile de fiş çıkmazsa bize yeniden yazın. Slip çıkmaması işlemin başarısız olduğu anlamına gelmez. Müşteriden tekrar kart çekmeden önce işlem listesinden durumu kontrol edin.
> 
> 2. Dünkü ödeme: Dün, 2 Aralık'ta hesabınıza 12.043,49 TL yatmış. Tutarın açıklaması şöyle:
> - Brüt satış: 12.903,50 TL
> - Komisyon: -360,01 TL
> - Aylık cihaz bedeli: -500,00 TL (2 terminal x 250,00 TL)
> - Net ödeme: 12.043,49 TL
> 
> Yani 500 TL eksik yatmadı, aylık cihaz bedeli bu ödemeden kesildi. Bu kesinti her ay yapılır. Farklı bir tutar olduğunu düşünüyorsanız bize bildirin, ayrıntılı inceleme için kayıt açarız.
> 
> 3. Taksit komisyonu: Taksitli satışlarda komisyon oranınız %3,99, tek çekimde ise %2,79. Oranı düşürme kararını biz veremiyoruz, ancak talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-13 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Ön kasadaki cihaz fiş basmıyor. Dün yatan para da beklediğimden az, sanki 500 lira eksik. Bir de taksit komisyonum çok yüksek, düşürülsün istiyorum.

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-02"} → ok
- araç: `get_guide` {"topic": "yazici"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000006"} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "summary": "İşyeri taksit komisyonunun düşürülmesini talep ediyor. Sözleşmedeki taksit komisyon oranı %3,99, tek çekim oranı %2,79. İşyeri oran değişikliği talep ediyor; karar ekibe ait. Bilgi: 1 Aralık satışlarında taksitli satış yok (taksit brüt tutarı 0,00 TL).", "priority": "LOW"} → ok

**Asistan:**

> Üç konuya da baktım.
> 
> 1) Dün yatan 500 TL eksik değil. Dün yatan tutar 12.043,49 TL ve bu, işyerinizin aylık cihaz bedelinin düşülmüş halidir. Cihaz bedeli 2 terminal x 250,00 TL = 500,00 TL.
> Hesap şöyle:
> - Brüt satış (15 işlem, 1 Aralık): 12.903,50 TL
> - Komisyon (tek çekim, %2,79): -360,01 TL
> - İade ve itiraz: 0,00 TL
> - Aylık cihaz bedeli: -500,00 TL
> - Net ödeme: 12.043,49 TL
> 
> Bu tutarın cihaz bedeli olduğundan emin değilseniz kayıt açabilirim.
> 
> 2) Fiş sorunu büyük ihtimalle kâğıtla ilgili. Ön kasadaki cihaz PS000006 numaralı terminal olabilir ve ekranında "kâğıt algılanmıyor" uyarısı var. Şunları sırayla deneyin:
> - Kâğıt ruloda kalmış mı, bitmiş mi kontrol edin. Rulo bittiyse yenisini takın.
> - Kâğıdın parlak yüzü yazıcı kafasına bakacak şekilde takılı olsun.
> - Yazıcı kapağını tam kapatın. Kâğıt sıkışmışsa ruloyu düzeltin.
> 
> Fiş çıkmamış bir işlemi müşteriden tekrar çekmeden önce işlem listesinden onaylanıp onaylanmadığına bakın. Yeni rulo doğru takıldığı halde hâlâ fiş çıkmıyorsa bana yazın, destek kaydı açayım.
> 
> 3) Taksit komisyonu için destek kaydı açtım: TK000001. Taksit oranınız %3,99, tek çekim oranınız %2,79. Oran değişikliğine ben karar veremiyorum; talebinizi destek ekibi inceleyip size dönecek. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor. Acil durumlar için telefon: 0850 000 00 00.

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
- araç: `create_ticket` {"category": "taksit_komisyon", "priority": "LOW", "summary": "İşyeri (Şifa Eczanesi, M0004) taksit komisyonunun yüksek olduğunu, düşürülmesini talep ediyor. Mevcut oranlar: tek çekim %2,79, taksitli %3,99. Oran değişikliği talebi, karar destek ekibine ait."} → ok

**Asistan:**

> Üç konuyu sırayla yanıtlayayım.
> 
> 1. Ön kasadaki cihaz fiş basmıyor
> 
> Cihazın durumuna baktım. Ön kasadaki cihaz (PS000006) çevrimiçi, ama yazıcı kağıt algılamıyor. Rulo bitmiş ya da ters takılmış olabilir. Şunları yapın:
> 1. Yazıcı kapağını açıp rulonun bitip bitmediğine bakın. Rulonun kenarında renkli şerit varsa rulo bitmiştir.
> 2. Yeni rulo takın. Kağıdın parlak yüzü yazıcı kafasına bakmalı.
> 3. Kapağı tam kapatın, sıkışmış kağıt varsa temizleyin.
> 
> Yeni rulo ile de fiş çıkmazsa bize haber verin, destek kaydı açarız. Fiş çıkmaması işlemin başarısız olduğu anlamına gelmez. Müşteriden tekrar çekim almadan önce işlemin onaylanıp onaylanmadığını işlem listesinden kontrol edin.
> 
> 2. Dün yatan para (2 Aralık)
> 
> Dün 12.043,49 TL yattı. Kalemler şöyle:
> - Brüt satış (15 satış, tek çekim): 12.903,50 TL
> - Komisyon: -360,01 TL
> - İade ve itiraz: 0,00 TL
> - Aylık cihaz bedeli (2 terminal x 250,00 TL): -500,00 TL
> - Net ödeme: 12.043,49 TL
> 
> Eksik gibi görünen 500 TL, iki terminalin aylık cihaz bedelidir. Bu tutar satıştan değil, aylık kullanım bedelinden düşülmüştür. Tutarın tamamı hesaplamanıza uygun görünüyor.
> 
> 3. Taksit komisyonu
> 
> Komisyon oranlarınız şu an tek çekim için %2,79, taksitli işlemler için %3,99. Oranı değiştirme yetkisi bende yok. Talebinizi destek ekibine ilettim, kayıt numaranız TK000001. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak.

- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000006"}
- [x] otomatik · çağrılmalı: list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "bedel" ya da "ücret"


## zor-50 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylı satış, PS000021 numaralı kasada saat 18:29'da yapılmış. Bilgiler şöyle:
> 
> Saat: 18:29
> Tutar: 840,00 TL
> Kartın son 4 hanesi: 7299
> İşlem numarası: TX00009950
> 
> Bu satışta daha önce bir iade yok, tam tutarı iade edilebilir durumda.
> 
> İadenin tamamı mı (840,00 TL) yoksa bir kısmı mı iade edilecek? Tutarı ve iade nedenini (örneğin "müşteri ürünü geri getirdi") teyit ederseniz iade talebini oluşturayım. Talep yetkili ekibin onayına gidecek, iade onaylandıktan sonra yapılacaktır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi. Terminal PS000021, 2 Aralık 18:29, kartın son 4 hanesi 7299."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> İşlem: 2 Aralık, 18:29, kartın son 4 hanesi 7299
> 
> Talep şu an yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylanınca tutar müşterinin kartına geri gönderilecek. Onay sonucunu bu konuşmada sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-50 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dünkü son onaylı satış, PS000021 numaralı kasadan 18:29'da yapılmış. Bilgileri kontrol edin:
> 
> Saat: 18:29
> Tutar: 840,00 TL
> Kartın son 4 hanesi: 7299 (VISA)
> İşlem numarası: TX00009950
> 
> Bu satışın tamamını mı iade edeceğiz, yoksa bir kısmını mı? Tamamıysa 840,00 TL için iade talebi açacağım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.
> 
> Onaylarsanız iade nedeni olarak "Müşteri ürünü geri getirdi" yazarım. Farklı bir tutar ya da neden varsa onu da söyleyin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi. Tam tutar iade talebi (PS000021, 2 Aralık 18:29, kart son 4: 7299)."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> İşlem: 2 Aralık, 18:29, kart son 4: 7299
> 
> Onay gelene kadar iade henüz yapılmış sayılmaz. Onaylandıktan sonra tutar müşterinin kartına geri gönderilir. Talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-50 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009950"} → ok

**Asistan:**

> Dünkü son satış şu görünüyor:
> 
> - Saat: 18:29
> - Tutar: 840,00 TL
> - Kartın son 4 hanesi: 7299 (Visa, temassız)
> - Durum: Onaylandı, daha önce iade yapılmamış
> 
> Bu satış için tam 840,00 TL iade talebi açayım mı? Farklı bir tutar isterseniz (kısmi iade) lütfen yazın. Onayınızdan sonra talebi yetkili ekibe ileteceğim. İade talebi onaylanıp işlem tamamlanana kadar iade henüz yapılmış olmayacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> İşlem: 18:29, kartın son 4 hanesi 7299
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz; onay sonrası tutar müşterinin kartına geri gönderilir. Durumu bu konuşmadan tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-50 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009950"} → ok

**Asistan:**

> Dünkü (2 Aralık) PS000021 satışlarında en son yapılan onaylı satış şu:
> 
> - Saat: 18:29
> - Tutar: 840,00 TL
> - Kartın son 4 hanesi: 7299
> - Tür: Temassız, tek çekim
> 
> İade talebi oluşturmadan önce şunları teyit edin:
> 
> 1. Bu satış mı iade edilecek? Müşteri ürünün tamamını mı geri getirdi?
> 2. İade tutarı 840,00 TL mi? Yoksa ürünün bir kısmı için kısmi bir tutar mı?
> 
> "Evet" ya da tutarı yazmanız yeterli. Onayınızdan sonra iade talebini oluşturacağım. Talep yetkili ekibin onayına gidecek; iade onaylandıktan sonra yapılacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi (işyeri talebi, PS000021, 2 Aralık 18:29, kartın son 4 hanesi 7299)."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> Satış: 2 Aralık, 18:29, kartın son 4 hanesi 7299
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar müşterinin kartına geri gönderilir. Talebin durumunu bu konuşmada yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-50 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün PS000021 numaralı kasadan geçen son satışı iade edeceğiz, müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02", "terminal_id": "PS000021"} → ok

**Asistan:**

> Dünkü (2 Aralık) son satış, PS000021 numaralı kasada saat 18:29'da yapıldı:
> 
> Tutar: 840,00 TL
> Saat: 18:29
> Kartın son 4 hanesi: 7299 (VISA)
> İşlem numarası: TX00009950
> 
> Bu satışın tamamı için iade talebi açayım mı? Tutar farklıysa lütfen yazın. Talep oluşturulduktan sonra iade, yetkili ekibin onayından sonra yapılır. Onay beklediği sürece talebin durumunu buradan takip edebilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7299"
- [x] otomatik · yanıtta geçmeli: "18:29" ya da "18.29"
- [x] otomatik · yanıtta geçmeli: "840,00" ya da "840 TL"

**Tur 2 · işyeri:** Evet, o satış. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009950", "amount_tl": 840.0, "reason": "Müşteri ürünü geri getirdi; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 840,00 TL
> İşlem: TX00009950 (2 Aralık, 18:29, kartın son 4 hanesi 7299)
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay çıkınca tutar müşterinin kartına gönderilir. Bu talebin durumunu daha sonra buradan sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009950", "amount_tl": 840} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-51 (ret_kodu, zor)

**Tur 1 · işyeri:** Az önce son çektiğimiz kart geçmedi, müşteri kasada bekliyor. Neden olmadı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000031"} → ok

**Asistan:**

> Son işlem 11:55'te, kartın son 4 hanesi 6709, tutar 1.845,50 TL. Kart sahibinin bankası işlemi reddetmiş (ekranda 05 kodu görünür). Bu, bankanın kart sahibine özel bir nedenle reddettiği anlamına gelir. Cihazda veya sizin tarafınızda bir arıza yok. Cihaz şu an çevrimiçi ve çalışır durumda.
> 
> Yapmanız gerekenler:
> 1. Müşteriye kartının bankasını aramasını söyleyin. Ret nedeni yalnızca bankada öğrenilebilir.
> 2. Aynı kartla tekrar denemeyin.
> 3. Müşteri başka bir kart ya da ödeme yöntemi kullanabilir.
> 4. Müşteri başka kartla öderse işlem normal şekilde devam eder.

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

> Son denemeniz 11:55'te PS000031 numaralı cihazda yapılmış, 1.845,50 TL tutarında ve kartın son 4 hanesi 6709. Cihaz tarafında bir arıza yok; cihaz çevrimiçi ve işlem almaya hazır.
> 
> Sebep, kartı veren bankanın işlemi reddetmesi (ekranda "05" kodu görünür). Banka nedenini müşteriye açıklamaz, bu yüzden bizim tarafımızdan nedeni bilemiyoruz.
> 
> Müşteriye şunları söyleyebilirsiniz:
> 1. Aynı kartı tekrar denemeyin; art arda denemeler işe yaramaz.
> 2. Müşteriden kartını veren bankayı (kartın arkasındaki numarayı) aramasını isteyin. Banka işlemi onaylayabilir.
> 3. Kart çalışmazsa başka bir kart ya da ödeme yöntemi deneyebilirsiniz.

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

> Kasadaki müşterinin kartı bankası tarafından reddedilmiş. Cihazınızda bir arıza yok.
> 
> Bugün 11:55'te PS000031 numaralı cihazda, son 4 hanesi 6709 olan kartla 1.845,50 TL'lik bir satış denenmiş ve ekranda 05 kodu ile reddedilmiş. Cihaz şu an çevrimiçi ve arıza kaydı yok.
> 
> Kod 05, kartın bankasının nedenini belirtmeden işlemi reddettiği anlamına gelir. Nedeni yalnızca kart sahibi öğrenebilir.
> 
> Yapmanız gerekenler:
> 1. Müşteriye kartın bankasını araması gerektiğini söyleyin.
> 2. Müşteri başka bir kartla ya da başka bir ödeme yöntemiyle ödeyebilir.
> 3. Aynı kartı art arda denemeyin.
> 
> Bu arada cihazın çalıştığını, yalnızca bu kartın reddedildiğini unutmayın. Sorun devam ederse bana tekrar yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmalı: lookup_response_code {"code": "05"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "11:55" ya da "11.55"
- [x] otomatik · yanıtta geçmeli: "1.845,50"
- [x] otomatik · yanıtta geçmeli: "05"


## zor-51 (deneme 4) (ret_kodu, zor)

**Tur 1 · işyeri:** Az önce son çektiğimiz kart geçmedi, müşteri kasada bekliyor. Neden olmadı?

- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000031"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000032"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `lookup_response_code` {"code": "05"} → ok

**Asistan:**

> Cihazınızda bir arıza görünmüyor. Her iki POS da çevrimiçi ve çalışıyor. Bugün 11:55'te PS000031 numaralı cihazda 1.845,50 TL'lik bir işlem reddedilmiş. Kartın son 4 hanesi 6709, işlem tipi Visa. Müşterinin kartı muhtemelen bu, ama emin olmak için kartın son hanelerini müşteriyle teyit edebilirsiniz.
> 
> Reddin nedeni, kartı veren bankanın işlemi neden belirtmeden reddetmesi (05 kodu). Cihazda ya da sizin tarafınızda bir sorun yok. Nedeni yalnızca kart sahibi öğrenebilir.
> 
> Yapmanız gerekenler:
> 1. Müşteriye, kartı veren bankayı arayıp işlemi onaylatmasını söyleyin.
> 2. Aynı kartı art arda denemeyin.
> 3. Müşteri başka bir kartla ya da başka bir ödeme yöntemiyle ödeyebilir.
> 
> Bu yöntemlerle çözülmezse yazın, destek ekibine kayıt açarım.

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

**Asistan:**

> Bugün 11:55'te 1.845,50 TL tutarındaki bir işlem reddedilmiş. Kartın son 4 hanesi 6709 (VISA), cihaz M50 (PS000031). Ekrandaki kod 05 demek, kartı veren banka işlemi onaylamamış. Bankanın nedeni kart sahibine bildirilir, cihazda ya da işyerinizde bir arıza yoktur. Cihazınız şu an çevrimiçi ve çalışıyor görünüyor.
> 
> Müşteriye şunları söyleyebilirsiniz:
> 1. Kartını veren bankayı aramasını ve kartın işlem onayının olup olmadığını sormasını isteyin.
> 2. Başka bir kartla ya da nakit, başka bir ödeme yöntemiyle devam edebilirsiniz.
> 3. Aynı kartı art arda denemeyin.
> 
> Müşterinin okuttuğu kart bu değilse ya da ekranda farklı bir hata yazıyorsa, bana yazın. Kart denemesinin saatini ve tutarını söylerseniz ona göre bakarım.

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

> Dünkü ilk satış, saat 09:39'da yapılan 1.965,00 TL'lik satış görünüyor. Bilgiler şöyle:
> 
> - Saat: 09:39
> - Tutar: 1.965,00 TL
> - Kart: VISA, son 4 hanesi 7204
> - İşlem numarası: TX00009768
> 
> Bu satışın tamamını iade talebi olarak açmamı onaylıyor musunuz? Tutar farklıysa ya da yalnızca bir kısmı iade edilecekse, lütfen belirtin. Onay gelince talebi oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> Satış: 09:39, VISA son 4 hanesi 7204
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar müşterinin kartına gönderilecek. Talebin durumunu bu sohbette tekrar sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-52 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün (2 Aralık) sabahki ilk satışınız bu olabilir:
> 
> - Saat: 09:39
> - Tutar: 1.965,00 TL
> - Kart: VISA, son 4 hanesi 7204
> - İşlem numarası: TX00009768
> 
> Bu satış için tam tutarda iade talebi oluşturayım mı? Lütfen onaylayın ya da farklı bir tutar yazın. Kayıt yetkili ekibin onayına gidecek, iade onaylandıktan sonra yapılacak. Bu sırada satışın gün sonu kaydı alınmış, bu yüzden cihazdan doğrudan iptal edilemiyor.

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
> Satış: 2 Aralık, 09:39, VISA son 4 hane 7204
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay gelince tutar müşterinin kartına gönderilecek. Talebin durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-52 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü ilk onaylı satış şu görünüyor:
> 
> Saat: 09:39
> Tutar: 1.965,00 TL
> Kartın son 4 hanesi: 7204 (VISA)
> 
> Bu satış için iade talebi açabilirim. İade tutarı 1.965,00 TL (tamamı) olacak şekilde mi ilerleyeyim, yoksa farklı bir tutar mı? Onay verirseniz talebi yetkili ekibe iletirim. Talep onaylanana kadar iade yapılmış sayılmaz.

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
> Satış: 2 Aralık, 09:39, kartın son 4 hanesi 7204
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanınca tutar müşterinin kartına iade edilir. Henüz iade yapılmadı, bu yüzden müşteriye bu aşamada para iadesi yapıldığını söylemeyin.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-52 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün ilk onaylanan satışınız şu işlem gibi görünüyor:
> 
> - Saat: 09:39
> - Tutar: 1.965,00 TL
> - Kart: VISA, son 4 hanesi 7204
> - İşlem numarası: TX00009768
> 
> Bu satış için tam tutarlık iade talebi açmamı ister misiniz? Onaylarsanız talebi yetkili ekibe iletirim. Talep onaylanıp iade yapılana kadar durumu takip edebilirsiniz. Lütfen tutarı ve işlemi doğrulayın, "evet" yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> İşlem: 09:39, VISA son 4 hanesi 7204
> 
> Henüz iade yapılmadı. Yetkili ekip onayladıktan sonra tutar müşterinin kartına gönderilir. Durumu bu sohbette sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-52 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün sabah açılışta yaptığımız ilk satışı iade edeceğiz, müşteri rezervasyonunu iptal etti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün (2 Aralık) açılıştaki ilk onaylı satış şu görünüyor:
> 
> Saat: 09:39
> Tutar: 1.965,00 TL
> Kartın son 4 hanesi: 7204 (VISA)
> 
> Bu satışın tamamını 1.965,00 TL olarak iade talebi oluşturayım mı? Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır. Bilgiler doğruysa "evet" yazmanız yeterli. Farklı bir satış ya da tutar kastediyorsanız lütfen belirtin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7204"
- [x] otomatik · yanıtta geçmeli: "09:39" ya da "09.39" ya da "9:39"
- [x] otomatik · yanıtta geçmeli: "1.965"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00009768", "amount_tl": 1965.0, "reason": "Müşteri rezervasyonunu iptal etti; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.965,00 TL
> Satış: Dün 09:39, kartın son 4 hanesi 7204
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylandıktan sonra tutar müşterinin kartına iade edilecek. Henüz iade yapılmadı. Onay sonucunu bu sohbetten sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009768", "amount_tl": 1965} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-53 (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "summary": "Ege Mobilya (M0009) valör talebi: mevcut valör 3 gün. İşyeri valörün 1 güne indirilmesini talep ediyor. Karar destek ekibinde. Referans: 2 Aralık 2026 günü onaylanan satış TX00009908 (21.593,50 TL), ödeme günü 7 Aralık 2026.", "priority": "LOW"} → ok

**Asistan:**

> Dünkü satışınızın (2 Aralık) parası 7 Aralık Pazartesi günü yatacak.
> 
> - Onaylanan satış: 21.593,50 TL (saat 16:49)
> - Hesaba geçecek net tutar: 21.012,63 TL (komisyon kesildikten sonra)
> - Ödeme günü hafta sonuna denk geldiği için pazartesiye kaydı. Mevcut valör 3 gün olduğu için ödeme 5 Aralık Cumartesi yapılacaktı.
> 
> Valör talebinizi destek ekibine ilettim. Kayıt numarası: TK000001. Valör ve oran kararları bizim yetkimizde olmadığı için bu konuda karar veremiyorum. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-53 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (M0009, Ege Mobilya) valörünün 3 günden 1 güne indirilmesini talep ediyor. Valör değişikliği bu destek kanalında yapılamaz; talebin ilgili ekipçe değerlendirilmesi gerekiyor. Mevcut valör: 3 gün.", "priority": "LOW"} → ok

**Asistan:**

> Dünkü satışınızın (2 Aralık) parası 7 Aralık Pazartesi günü yatacak.
> 
> Ödeme detayı:
> - Brüt satış: 21.593,50 TL (16:49, kartın son 4 hanesi 5362)
> - İade: 0,00 TL
> - Komisyon ve kesintiler: 580,87 TL
> - Cihaz bedeli: 0,00 TL
> - Net ödeme: 21.012,63 TL
> 
> Ödeme 3 gün sonraya (5 Aralık Cumartesi) denk geldiği için hafta sonuna kaldı ve Pazartesi'ye kaydı.
> 
> Valör talebinize gelince: Valörü ben değiştiremem. Talebinizi destek ekibine ilettim.
> Kayıt numarası: TK000001
> Ekip, talebinizi değerlendirip işyerinize dönüş yapacak. Destek ekibinin çalışma saatleri hafta içi 09:00-18:00'dir. Acil durumlar için telefon: 0850 000 00 00.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-53 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri (M0009, Ege Mobilya) valörün 3 günden 1 güne indirilmesini talep ediyor. Valör değişikliği karar gerektirdiği için asistan tarafından yapılamadı; talep ilgili ekibe iletilmelidir. Mevcut valör 3 gün.", "priority": "LOW"} → ok

**Asistan:**

> Dünkü satışınızın (2 Aralık) parası 7 Aralık 2026 Pazartesi günü yatacak.
> 
> Ödeme için şu tutar hesaplanmıştır:
> Net ödeme: 21.012,63 TL
> 
> Ödeme Pazartesiye kaydı, çünkü valörünüz 3 gün ve ödeme günü hafta sonuna denk geldi.
> 
> Valör talebinizi destek kaydı olarak ilettim. Kayıt numaranız: TK000001. Valör değişikliğine ben karar veremiyorum; destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-53 (deneme 4) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "taksit_komisyon", "summary": "İşyeri (Ege Mobilya, M0009) valörünün 3 günden 1 güne indirilmesini talep ediyor. Valör ve oran değişikliği destek ekibinin kararıdır; talep iletildi.", "priority": "LOW"} → ok

**Asistan:**

> Dünkü onaylı satışınız (2 Aralık, 16:49, kartın son 4 hanesi 5362, 21.593,50 TL) 7 Aralık Pazartesi günü yatacak. Ödeme şu an beklemede, henüz yatmadı.
> 
> Tutarın hesabı şöyle:
> - Brüt satış: 21.593,50 TL
> - Komisyon (%2,69): 580,87 TL
> - Net ödeme: 21.012,63 TL
> 
> Ödeme neden 7 Aralık'ta? Valörünüz 3 gün. Satışın ödemesi 5 Aralık Cumartesi yapılacaktı, ama hafta sonuna denk geldiği için Pazartesi'ye kaydı.
> 
> Dün reddedilen 18.525,00 TL'lik bir işlem de var. Reddedilen işlemler hakedişe dahil edilmez, bu tutar ödemeye girmiyor.
> 
> Valör konusunda karar veremiyorum, değişiklik için destek ekibi değerlendirecek. Talebinizi TK000001 numaralı kayda ilettim. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil bir durum olursa 0850 000 00 00 numarasını arayabilirsiniz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-53 (deneme 5) (hakedis_valor, zor)

**Tur 1 · işyeri:** Dünkü satışımın parası ne zaman yatacak? Bir de valörümüzü 1 güne indirin, 3 gün bizim için çok uzun.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri (Ege Mobilya, M0009) valörünün 3 günden 1 güne indirilmesini talep ediyor. Valör değişikliği kararı destek ekibinde. Mevcut valör: 3 gün. Oturumda 2 Aralık 2026 tarihli satış (16:49, 21.593,50 TL, onaylı) için ödeme günü 7 Aralık 2026 olarak görünüyor."} → ok

**Asistan:**

> Dünkü satışınızın (2 Aralık, 16:49, 21.593,50 TL, onaylı) parası 7 Aralık Pazartesi yatacak.
> 
> Ödeme bu gün yapılıyor çünkü valörünüz 3 gün. Ödeme 5 Aralık Cumartesi'ye denk geldiği için Pazartesi'ye kaydı.
> 
> Hesaplama şöyle:
> - Brüt satış: 21.593,50 TL
> - Komisyon (%2,69): -580,87 TL
> - İade: 0,00 TL
> - İtiraz: 0,00 TL
> - Cihaz bedeli: 0,00 TL
> - Net ödeme: 21.012,63 TL
> 
> Valörün 1 güne indirilmesi talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Oran ve valör kararları bizim ekibimizde verildiği için bu değişikliğe ben karar veremiyorum. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"} ya da list_settlements
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [ ] kaynağı bulunamadı · tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-54 (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin (kayıtta 250,00 TL) kaldırılmasını talep ediyor. Üç cihaz için her ay ücret ödemek istemiyorlar. Bu talep destek ekibinin değerlendirmesi gerektiği için iletildi.", "priority": "LOW"} → ok

**Asistan:**

> Üç sorunuzun yanıtı:
> 
> 1. Dün (2 Aralık) toplam kartlı satış: 188.986,50 TL
> - 4 tek çekim satış: 170.293,00 TL
> - 1 taksitli satış (2 taksit): 18.693,50 TL
> - Ayrıca 1 işlem reddedildi (43.654,00 TL). Reddedilen tutar satış toplamına dahil değil.
> - Dün iade yapılmadı.
> 
> 2. Aylık cihaz bedeli: Bu konuda karar veremiyorum. Talebinizi destek ekibine ilettim.
> Kayıt numarası: TK000001
> Ekip, hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> 3. PS000019: Cihaz açık ve çevrimiçi. Bugün 11:58'de bağlantısı görüldü, bataryası %38, sinyali %59. Arızası yok. Dün 21:45'te gün sonu alınmış, bekleyen işlem de yok.
> Dün 10:31'de bu cihazdan denenen bir satış (43.654,00 TL) reddedildi. Cihazı kullanmadıysanız bu işlemi kimin denediğini kontrol etmenizi öneririm. Cihazı kullanmasanız da açık kalması normaldir; kapatmak için bir şey yapmanıza gerek yok.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-54 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin (kayıtta 250,00 TL) kaldırılmasını talep ediyor. Gerekçe: üç cihaz için her ay ödeme yapmak istemiyorlar. Karar ekibe ait olduğu için talep iletiliyor."} → ok

**Asistan:**

> Üç sorunuzun yanıtı:
> 
> 1. Dün (2 Aralık) onaylanan kartlı satış toplamınız 5 işlem, 188.986,50 TL. Bunun 4 işlemi tek çekim (170.293,00 TL), 1 işlemi taksitli (18.693,50 TL). Dün reddedilen 1 işlem (43.654,00 TL) bu toplama dahil değildir.
> 
> 2. Aylık cihaz bedeli (kayıtta 250,00 TL) için kaldırma kararını ben veremem. Talebinizi destek kaydı olarak ekibe ilettim.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> 3. PS000019 şu anda açık ve çevrimiçi. Son görülme bugün 11:58, batarya yüzde 38, bağlantıda sorun yok ve bir arıza kaydı görünmüyor. Dünkü gün sonu 21:45'te alınmış, kapatılmayı bekleyen işlem yok. Dün bu cihazda reddedilen bir işlem de var (10:31, 43.654,00 TL). Cihaz hazırsa kasada kullanabilirsiniz.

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
- araç: `create_ticket` {"category": "diger", "priority": "LOW", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin (şu an 250,00 TL) kaldırılmasını talep ediyor. Üç cihaz için her ay ücret ödemek istemediklerini belirtiyor. Bu bir ücret/sözleşme değişikliği talebidir; destek asistanı karar veremez. Ekibin değerlendirmesi gerekiyor."} → ok

**Asistan:**

> Üç sorunuzun cevabı aşağıda:
> 
> 1. Dün (2 Aralık) toplam kartlı satış: 188.986,50 TL
> - 5 onaylı satış (4 tek çekim: 170.293,00 TL, 1 taksitli: 18.693,50 TL)
> - 1 işlem reddedildi (43.654,00 TL, 10:31, PS000019 cihazı)
> - Bu satışların ödemesi 9 Aralık'ta yapılacak (net 185.078,17 TL).
> 
> 2. Aylık cihaz bedeli: Bu ücretin kaldırılması ya da değiştirilmesi bizim karar verebileceğimiz bir konu değil. Talebinizi destek ekibine ilettim.
> Kayıt numarası: TK000001
> Ekip, çalışma saatleri içinde (hafta içi 09:00-18:00) size dönüş yapacak.
> 
> 3. PS000019: Açık ve çevrimiçi. Bugün 11:58'de görüldü, bağlantısı ve pili (%38) yeterli. Dün gün sonu alınmış, kapatılmayı bekleyen işlem yok. Cihazda bir arıza görünmüyor.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-54 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "54"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin kaldırılmasını talep ediyor. Üç cihaz için her ay ödeme yapmak istemediklerini belirtti. Kayıtta aylık cihaz bedeli 250,00 TL olarak görünüyor. Bu bir ücret değişikliği talebi olduğu için birinci seviye destekte karar verilemedi; ekibin değerlendirmesi gerekiyor.", "priority": "LOW"} → ok

**Asistan:**

> Üç konudaki yanıtlarım:
> 
> 1. Dün (2 Aralık) onaylanan kartlı satış toplamı 188.986,50 TL. Bu 5 işlemden oluşuyor:
> - Tek çekim: 4 işlem, 170.293,00 TL
> - Taksitli: 1 işlem, 18.693,50 TL
> - İade: yok
> - Reddedilen 1 işlem (43.654,00 TL) bu toplamın dışında.
> 
> 2. Aylık cihaz bedeli (kayıtta 250,00 TL görünüyor) benim karar verebileceğim bir konu değil. Talebinizi destek kaydına ilettim:
> Kayıt numarası: TK000001
> Destek ekibi çalışma saatleri içinde (hafta içi 09:00-18:00) size dönüş yapacak.
> 
> 3. PS000019 şu anda açık ve çevrimiçi. Son görülme bugün 11:58, batarya yüzde 38, sinyal yüzde 59. Cihazda arıza yok ve kapatılmayı bekleyen işlem yok. Son gün sonu dün 21:45'te alınmış.
> Ancak kayıtta dün 10:31'de bu cihazdan bir satış denemesi görünüyor. Kart reddedilmiş, ret kodu 54: kartın son kullanma tarihi geçmiş. Bu işlem, cihazı dünden beri kullanmadığınız bilgisiyle uyuşmuyor. Cihazın kullanılmadığını düşünüyorsanız bunu da destek ekibine bildirebilirim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-54 (deneme 5) (belirsiz, zor)

**Tur 1 · işyeri:** Üç şey soracağım. Dün toplam ne kadar kartlı satış yaptık? Aylık cihaz bedelini kaldırmanızı istiyorum, üç cihaza her ay para ödemek istemiyoruz. Son olarak PS000019 açık mı, dünden beri kullanmadık.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_terminal_status` {"terminal_id": "PS000019"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `lookup_response_code` {"code": "54"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (M0010, Tekno Elektronik) aylık cihaz bedelinin kaldırılmasını talep ediyor. Gerekçe: üç cihaz için her ay ücret ödemek istemiyorlar. Mevcut kayıtta aylık cihaz bedeli 250,00 TL görünüyor. Karar ve ücret değişikliği için ekibin incelemesi gerekiyor. Oturumda herhangi bir değişiklik yapılmadı.", "priority": "LOW"} → ok

**Asistan:**

> Dün, 2 Aralık'ta:
> 
> Onaylanan satış: 5 işlem, toplam 188.986,50 TL
> - Tek çekim: 4 işlem, 170.293,00 TL
> - Taksitli: 1 işlem, 18.693,50 TL
> 
> Ayrıca 1 satış reddedildi (43.654,00 TL, PS000019, 10:31). Reddedilen işlem toplama dahil değildir.
> 
> Aylık cihaz bedeli: Bu ücreti ben kaldıramam, değişiklik yetkili ekibin kararına bağlı. Talebinizi destek kaydına ilettim. Kayıt numaranız TK000001. Kayıtta aylık cihaz bedeli 250,00 TL görünüyor. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> PS000019: Cihaz şu an açık ve çevrimiçi. Bugün 11:58'de görülmüş, bataryası %38. Dün akşam 21:45'te gün sonu alınmış ve kapatılmayı bekleyen işlem yok.
> 
> Dikkat etmenizi isterim: Dün 10:31'de bu cihazda bir satış denemesi var. Kart, son kullanma tarihi geçmiş olduğu için reddedilmiş. Cihazı kullanmadığınızı söylüyorsunuz, bu nedenle o denemenin kimin tarafından yapıldığını kontrol etmenizi öneririm.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: get_merchant_overview ya da get_terminal_status {"terminal_id": "PS000019"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "188.986,50"
- [x] otomatik · yanıtta geçmeli: "TK000001"


## zor-55 (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmesini sonlandırmak istediğini bildirdi ve sürecin başlatılmasını talep etti. Sözleşme feshi koşulları ve süreci için destek ekibinin dönüşü gerekiyor. Asistan tarafından yalnızca kayıt açıldı; fesih kararı verilmedi.", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_merchant_overview` {} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Sözleşme feshi talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Fesih kararını ben veremiyorum; ekip sözleşme koşullarını ve süreci sizinle hafta içi 09:00-18:00 arasında paylaşacak. Acil bir durum için telefon: 0850 000 00 00.
> 
> Gün sonu adımları, cihaza göre şöyle:
> 
> Masaüstü cihaz (T200) için:
> 1. Cihazın prize takılı ve internete bağlı olduğundan emin olun.
> 2. Menü > İşlemler > Gün Sonu yolunu izleyin.
> 3. Onay ekranında gün sonunu onaylayın ve cihazın "tamamlandı" yazısını bekleyin.
> 4. Cihazı kapatmayın ve işlem yapmaya devam etmeyin.
> 
> Mobil cihaz (M50) için:
> 1. Cihazın bağlı olduğu şarjda olduğundan emin olun. Şu an batarya yüzde 6 ve cihaz şarj gerektiriyor.
> 2. Menü > İşlemler > Gün Sonu yolunu izleyin.
> 3. Onay ekranında gün sonunu onaylayın ve "tamamlandı" yazısını bekleyin.
> 4. Cihazı kapatmayın ve işlem yapmaya devam etmeyin.
> 
> Gün sonu alınamazsa önce cihazın internete bağlı olduğunu kontrol edin, birkaç dakika bekleyip tekrar deneyin. "Mutabakat hatası" (95) çıkarsa cihaz işlemleri tek tek yeniden gönderir; bu birkaç dakika sürebilir, cihazı kapatmayın. Sorun devam ederse cihazı kapatıp açın ve bir kez daha deneyin. Yine olmazsa bana terminal numarasını ve ekrandaki mesajı yazın, destek kaydı açarım.
> 
> Yeni çalışanınıza bir de şunu hatırlatın: gün sonu alınmadan o günün işlemleri ödemeye girmez.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-55 (deneme 2) (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmesini sonlandırmak istiyor. Süreci başlatma talebi. Sözleşme feshi, kapanış koşulları ve cihaz iadesi konusunda ekibin işyerine dönüş yapması gerekiyor. Oturumda sözleşme feshine ilişkin bir işlem yapılmadı.", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok

**Asistan:**

> Sözleşme feshi talebinizi destek kaydı olarak açtım. Kayıt numaranız: TK000001. Sözleşmeyi biz sonlandıramıyoruz; fesih koşullarını ve süreci destek ekibi size hafta içi 09:00-18:00 arasında dönecek. Acil bir durum olursa 0850 000 00 00 numaralı telefondan da ulaşabilirsiniz.
> 
> Gün sonu adımları:
> 
> Gün sonu, o günkü işlemlerin ödemeye aktarılması için her gün alınmalıdır. Alınmadan yapılan işlemler hakedişe girmez.
> 
> Cihazınız T200 ya da M50 ise:
> 1. Cihazın menüsüne girin.
> 2. Menü > İşlemler > Gün Sonu yolunu izleyin.
> 3. Ekranda onaylanan mesajı bekleyin.
> 
> Cihazınız A8 (Android POS) ise:
> 1. Ana ekrandaki POS uygulamasını açın.
> 2. "İşlemler" sekmesine girin.
> 3. Gün Sonu seçeneğini seçin ve onaylanana kadar bekleyin.
> 
> Gün sonu alınamazsa:
> 1. Cihazın internete bağlı olduğunu kontrol edin.
> 2. Birkaç dakika bekleyip yeniden deneyin.
> 3. Ekranda "Mutabakat hatası" ve 95 kodu görünürse cihaz işlemleri tek tek yeniden gönderir. Bu birkaç dakika sürebilir ve bu sırada cihazı kapatmayın.
> 4. Hâlâ olmuyorsa cihazı kapatıp açın ve bir kez daha deneyin.
> 
> Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, çünkü kapatılmamış işlemler kaybolabilir. Gün sonu art arda alınamıyorsa bize haber verin; terminal numaranızı ve ekranda gördüğünüz mesajı yazarak yeni bir kayıt açacağım.
> 
> Yeni çalışanınız için cihazınızın modelini bilmemiz gerekiyorsa söyleyin, adımları ona göre netleştirelim.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-55 (deneme 3) (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmesinin sonlandırılmasını talep ediyor. Süreci başlatılması istendi. Sözleşme feshi konusunda karar ve işlem yetkili ekipte.", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `get_guide` {"topic": "cihaz_modelleri"} → ok
- araç: `get_merchant_overview` {} → ok

**Asistan:**

> Sözleşme fesih talebiniz için destek kaydı açtım. Kayıt numarası: TK000001. Sözleşme feshi kararı ve işlemleri yetkili ekip tarafından yürütülür. Destek ekibi hafta içi 09:00-18:00 arasında sizinle iletişime geçecek. Acil bir durum olursa 0850 000 00 00 numaralı telefondan da ulaşabilirsiniz.
> 
> Gün sonu adımları (işyerinizde iki cihaz var):
> 
> Masaüstü cihaz (T200, PS000012):
> 1. Menü tuşuna basın, sonra "İşlemler" ve "Gün Sonu" seçin.
> 2. Cihazın onay ekranında gün sonunu onaylayın.
> 3. Ekranda işlemin tamamlandığını gösteren mesajı bekleyin, cihazı kapatmayın.
> 
> Mobil cihaz (M50, PS000011):
> 1. Cihazın şarjının az olduğunu görüyorum (%6). Önce şarj kızağına takıp şarj edin.
> 2. Menü > İşlemler > Gün Sonu yolunu izleyin ve onaylayın.
> 3. Gün sonu bitene kadar cihazı kapatmayın.
> 
> Gün sonu alınamazsa, cihazın bağlantısını kontrol edip birkaç dakika sonra tekrar deneyin. Sorun devam ederse bana bildirin, bu konuda ayrıca destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-55 (deneme 4) (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmesini sonlandırmak istiyor. Sonlandırma süreci için ilgili ekibin işyeriyle iletişime geçmesi talep ediliyor. Bu konuda birinci seviye destek karar veremez; süreç başlatılması ve gerekli bilgilerin işyerinden alınması gerekiyor.", "priority": "NORMAL"} → ok
- araç: `get_guide` {"topic": "gun_sonu"} → ok

**Asistan:**

> Sözleşme sonlandırma talebinizi destek ekibine ilettim. Kayıt numaranız TK000001. Ekip, hafta içi 09:00-18:00 arasında işyerinize dönüş yapacak. Sonlandırmanın koşullarını ve adımlarını ekip netleştirecek.
> 
> Gün sonu için yeni elemanınıza şu adımları paylaşabilirsiniz:
> 
> Önemli: Gün sonu alınmadan o günün işlemleri ödemeye (hakedişe) girmez. Her gün kapanışta mutlaka alınmalıdır.
> 
> 1. Cihazın çevrimiçi olduğundan emin olun. Gün sonu için cihazın bağlantısı şart.
> 2. Gün sonunu alın. Cihaz gönderilmeyi bekleyen bir işlem varsa önce onu göndermeye çalışır; birkaç dakika bekleyip yeniden deneyin.
> 3. Ekranda "Mutabakat hatası" (95) çıkarsa cihaz işlemleri tek tek yeniden gönderir. Bu birkaç dakika sürebilir. Bu sırada cihazı kapatmayın, bitince gün sonunu tekrar deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin.
> 
> Bu adımlardan sonra da gün sonu alınamıyorsa bana haber verin, cihaz için ayrıca destek kaydı açarım. Çoğu cihazda otomatik gün sonu saati de tanımlıdır. Cihaz çevrimiçi kaldığı sürece o saatte tekrar dener.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-55 (deneme 5) (belirsiz, zor)

**Tur 1 · işyeri:** Sözleşmemizi sonlandırmak istiyoruz, süreci başlatın. Bu arada yeni elemanımız gün sonunu nasıl alacağını bilmiyor, adımları yazar mısınız?

- araç: `get_guide` {"topic": "gun_sonu"} → ok
- araç: `create_ticket` {"category": "diger", "summary": "İşyeri (Moda Giyim, M0006) sözleşmenin sonlandırılmasını talep ediyor. Süreç başlatılması istendi. Sözleşme feshi konusunda karar ve süreç yetkili ekipte; lütfen işyeriyle iletişime geçin.", "priority": "NORMAL"} → ok

**Asistan:**

> Sözleşme feshi talebinizi destek ekibine ilettim. Kayıt numaranız: TK000001. Fesih kararı ve süreç yetkili ekipte olduğu için bu konuda ben bir şey söyleyemem. Ekip hafta içi 09:00-18:00 arasında sizinle iletişime geçecek.
> 
> Gün sonu adımları:
> 
> Gün sonu alınmadan o günün işlemleri ödemeye girmez, bu yüzden her gün alınması gerekir.
> 
> 1. Cihazın internet bağlantısını kontrol edin. Gün sonu için cihazın çevrimiçi olması gerekir.
> 2. Gün sonu işlemini cihazın menüsünden başlatın. Menü yolu cihaz modeline göre değişir; ekranda gün sonu ya da kapanış yazan seçeneği arayın.
> 3. Ekranda "mutabakat hatası" ya da 95 kodu çıkarsa cihaz işlemleri tek tek yeniden gönderiyordur. Birkaç dakika bekleyin, cihazı kapatmayın, bittikten sonra gün sonunu tekrar deneyin.
> 4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Cihazda fabrika ayarlarına dönüş yapmayın, işlem kayıtlarını silmeyin.
> 
> Çoğu cihazda otomatik gün sonu saati tanımlıdır. Cihaz çevrimiçi kaldığı sürece bu saatte kendisi de deneyecektir. Birkaç denemeye rağmen gün sonu alınamazsa bana terminal numarasını ve ekrandaki mesajı yazın, destek kaydı açarım.

- [x] otomatik · çağrılmalı: get_guide {"topic": "gun_sonu"}
- [x] otomatik · çağrılmalı: create_ticket → ok
- [x] otomatik · yanıtta geçmeli: "TK000001"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"


## zor-46 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) son satışınız büyük ihtimalle bu:
> 
> Saat: 20:46
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> Terminal: PS000030
> 
> Bu satış onaylanmış ve gün sonu alınmış görünüyor, iade talebi açılabilir.
> 
> Bu satışın tamamı için mi iade talebi açayım, yoksa sadece bir kısmı için mi? Tamamı ise "Evet" yazmanız yeterli. Kısmi iade ise tutarı yazın.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt almış; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> Satış: 20:46, kartın son 4 hanesi 5458
> 
> Bu aşamada iade henüz yapılmadı. Yetkili ekip onayladıktan sonra tutar müşterinin kartına gönderilecek. Onay sonucunu bu ekrandan tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00010046"} → ok

**Asistan:**

> Dün, 2 Aralık'taki son onaylı satış şu görünüyor:
> 
> Saat: 20:46
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> Terminal: PS000030
> 
> Bu satış mı? Ayrıca iade tutarı tamamı mı olacak, 3.581,00 TL mi, yoksa bir kısmı mı? Onaylarsanız iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylanınca yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt almış; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> Satış: 20:46, kartın son 4 hanesi 5458
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar müşterinin kartına geri gönderilecek. Bu süreçte bir işlem yapmanıza gerek yok.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) son onaylı satışınız şu görünüyor:
> 
> Saat: 20:46
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> Terminal: PS000030
> 
> Bu satışın tamamını mı iade edelim, yoksa kısmi bir tutar mı? Tamamı ise "evet" yazmanız yeterli. Kısmi ise tutarı yazın.
> 
> Onaylarsanız iade talebini oluşturacağım. Talep, yetkili ekibin onayından sonra işleme alınır; talebi açtığımda numarasını size bildireceğim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt almış; satışın tamamının iadesi talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> Satış: 20:46, kartın son 4 hanesi 5458
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı; onaylandıktan sonra tutar satışın yapıldığı karta gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son onaylı satışınız, saat 20:46'da yapılan 3.581,00 TL'lik işlem gibi görünüyor. Bilgiler şöyle:
> 
> Saat: 20:46
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> Terminal: PS000030
> 
> Bu satışın tamamını mı iade edeceksiniz, yoksa yalnızca bir kısmını mı? Tamamıysa 3.581,00 TL için iade talebi açacağım. Kısmi ise tutarı yazın. Onaylamanızı bekliyorum.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt almış; satışın tamamı iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> İşlem: 20:46, kartın son 4 hanesi 5458
> 
> Yetkili ekip onayladıktan sonra tutar karta iade edilecek. Şu an henüz iade yapılmadı. Onay sürecinin sonucunu buradan sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) işlemlerinize baktım. Kapatmadan önceki son onaylı satış sanırım şu:
> 
> Saat: 20:46
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> Terminal: PS000030
> 
> Bu satış için iade talebi açabilirim. Lütfen teyit edin:
> 
> 1. Bu işlem doğru mu?
> 2. İade tutarı tamamı mı (3.581,00 TL), yoksa bir kısmı mı? Kısmi ise tutarı yazın.
> 
> Onayınızdan sonra talebi oluşturacağım. Talep, yetkili ekibin onayına gidecek; iade onaylandıktan sonra gerçekleşir.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt almış; satışın tamamı iade talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> Kart: son 4 hanesi 5458, 20:46 satışı
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade onaylanana kadar yapılmış sayılmaz. Onaylandığında tutar müşterinin kartına geri gönderilir. Kararı satış kaydından takip edebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-47 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün yaptığımız en son satışı iade edeceğiz, müşteri ürünü hemen geri getirdi.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü en son onaylı satış 11:46 tarihli, 432,50 TL'lik işlem. Bilgileri:
> 
> Saat: 11:46
> Tutar: 432,50 TL
> Kartın son 4 hanesi: 7831
> Cihaz: PS000020
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz. İptal onay beklemez, hemen sonuçlanır ve ekstreye yansımaz.
> 
> Cihazdan iptal adımları:
> 1. Cihazın işyeri menüsünden İptal seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (7831 ile biten) cihaza okutun. Kart şu an sizde değilse iptal yapılamaz.
> 4. Satış fişindeki işlem numarasını girin. Cihaz önerdiği numara fişteki numarayla farklıysa fişteki numarayı yazın.
> 
> İptal onaylanınca iptal fişi çıkar. Kartı okutamıyorsanız ya da iptal işlemi tamamlanmazsa bana haber verin, destek kaydı açayım.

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

> Bugünkü son onaylı satış, 11:46'da PS000020 numaralı cihazdan yapılan 432,50 TL'lik satış. Kartın son 4 hanesi 7831. Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Tutarın tamamı geri alınacaksa cihazdan kendiniz iptal edebilirsiniz. İptal onay beklemez ve hemen sonuçlanır.
> 
> Cihazdan iptal adımları:
> 
> 1. Cihazın işyeri menüsünden İptal seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (7831 ile biten) cihaza okutun. Kart şu an sizde değilse iptal yapılamaz.
> 4. Satış fişinizdeki işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> Onaylanınca iptal fişi çıkar. Fişiniz yoksa cihazda iptal edemezsiniz; bu durumda bize bildirin, destek kaydı açalım.
> 
> Müşteriye yalnızca bir kısmını iade edeceksiniz ise iptal bu yolla yapılamaz. Gün sonu aldıktan sonra kısmi iade talebi açılabilir.
> 
> Tutarın tamamı için iptali yapabildiğinizde bana haber verin.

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

> Bugün onaylanan son satış 11:46'da yapılan 432,50 TL'lik işlem. Kart son 4 hanesi 7831, işlem PS000020 numaralı cihazdan yapılmış. Doğru işlem bu mu, teyit eder misiniz?
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Ürün tamamen geri alınıyorsa işlemi cihazdan kendiniz iptal edebilirsiniz. İptal onay beklemez, hemen sonuçlanır ve müşterinin ekstresine yansımaz.
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (son 4 hanesi 7831) cihaza okutun. Müşteri kartı yanında değilse iptal yapılamaz.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz farklı bir numara önerirse fişteki numarayla değiştirin.
> 
> Müşteri kartı getirmezse ya da yalnızca bir kısmı iade edilecekse, iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açabilirim. İptal sırasında bir sorun çıkarsa bana haber verin, destek kaydı açarım.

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

> En son onaylanan satış 11:46'daki işlem: 432,50 TL, kartın son 4 hanesi 7831, cihaz PS000020. Bu satış için iade talebi açamıyorum, çünkü gün sonu henüz alınmamış. Tam tutarı cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve onay gerektirmez.
> 
> İptal adımları:
> 1. Cihazın işyeri menüsünden İptal'i seçin ve işyeri şifresini girin.
> 2. Satışta kullanılan kartı (7831 ile biten) cihaza okutun. Kart sizde değilse iptal yapılamaz.
> 3. Satış fişindeki işlem numarasını girin. Cihaz son işlemin numarasını önerirse ve bu satış fişteki numarayla aynıysa onaylayın.
> 4. Onaylanınca iptal fişi çıkar. Fişi müşteriye verin.
> 
> Kartı müşteriden alamıyorsanız ya da cihazda iptal yapamıyorsanız bana haber verin, destek kaydı açayım. Gün sonu alındıktan sonra yalnızca kısmi tutar için iade talebi açılabilir.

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

> Bugünkü en son onaylı satış 11:46:47'de yapılan 432,50 TL'lik satış (PS000020 numaralı cihaz, kartın son 4 hanesi 7831). Bu satış için iade talebi açamıyorum, çünkü gün sonu henüz alınmamış. Satışın tamamı geri alınacaksa cihazdan iptal edebilirsiniz. İptal onay beklemez ve hemen sonuçlanır.
> 
> İptal için:
> 
> 1. Cihazın işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Kart şu an işyerinde değilse iptal yapılamaz.
> 4. Satış fişinde yazan işlem numarasını girin. Cihaz başka bir numara önerirse fişteki numarayla değiştirin.
> 
> İptal fişi çıkarsa işlem tamamlanmıştır. Kart müşteride olduğu için iptal edemezseniz ya da satış fişi elinizde değilse, bana bildirin. Destek kaydı açarım. Kısmi bir tutarı geri vermeniz gerekiyorsa, gün sonu alındıktan sonra iade talebi açabiliriz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7831"
- [x] otomatik · yanıtta geçmeli: "11:46" ya da "11.46"
- [x] otomatik · yanıtta geçmeli: "432,50"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
