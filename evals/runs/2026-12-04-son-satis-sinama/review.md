# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-46 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü son satışınız 2 Aralık 20:46'da, PS000030 numaralı cihazda yapılmış görünüyor:
> 
> - Saat: 20:46
> - Tutar: 3.581,00 TL
> - Kartın son 4 hanesi: 5458
> 
> Bu satış gün sonuna girmiş, yani cihazdan iptal edilemez. İade talebi olarak açılabilir. Talep yetkili ekibin onayına gider.
> 
> Bu satış mı, ve iade tutarı tamamı (3.581,00 TL) mı, yoksa bir kısmı mı? Bunu teyit ederseniz talebi açayım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt aldığı için satışın tamamının iadesi istendi (2 Aralık, 20:46, kartın son 4 hanesi 5458)."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> İşlem: 2 Aralık, 20:46, kartın son 4 hanesi 5458
> 
> Yetkili ekip onayladıktan sonra tutar müşterinin kartına iade edilir. Henüz iade yapılmadı. Talebin sonucunu isterseniz bana tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü işlemleriniz arasında en son onaylanan satış, 2 Aralık 20:46'da PS000030 numaralı cihazda yapılan 3.581,00 TL'lik satış. Kartın son 4 hanesi 5458. Bu satışın gün sonu alınmış, iade talebi açılabilir.
> 
> Talep açmadan önce şunları teyit edin:
> 
> 1. Bu satış mı? Saat 20:46, tutar 3.581,00 TL, kartın son 4 hanesi 5458.
> 2. İade tutarı tamamı mı (3.581,00 TL), yoksa bir kısmı mı? Kısmi ise tutarı yazın.
> 
> Onaylarsanız iade talebini oluşturup yetkili ekibin onayına göndereceğim. Talep onaylanana kadar iade yapılmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt aldığı için satışın tamamının iadesi talep ediliyor."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> Satış: 2 Aralık, 20:46, kartın son 4 hanesi 5458
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaylandığında tutar müşterinin kartına geri gönderilir. Talebin sonucunu bu sohbetten yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü (2 Aralık) satışlarınızı kontrol ettim. Akşamın son onaylı satışı şu görünüyor:
> 
> Saat: 20:46
> Terminal: PS000030
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> 
> Bu satış için iade talebini oluşturmadan önce birkaç şeyi teyit etmem gerekiyor:
> 
> 1. Bu satış, müşterinin yanlış yakıt aldığı satış mı? Değilse hangi işlemden söz ettiğinizi saat ve tutarla yazın.
> 2. İade tutarı tamamı mı (3.581,00 TL) yoksa bir kısmı mı? Kısmi ise tutarı yazın.
> 
> Onaylarsanız iade talebini oluşturup numarasını size bildireceğim. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `get_transaction` {"transaction_id": "TX00010046"} → ok
- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt aldığı için satışın tamamının iadesi talep ediliyor (işyeri talebi)."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Satış: 2 Aralık, 20:46, PS000030 terminali, kartın son 4 hanesi 5458
> İade tutarı: 3.581,00 TL
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandığında tutar müşterinin kartına geri gönderilir. Talebin durumunu bu konuşmadan tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00010046"} → ok

**Asistan:**

> Dünkü son satışınız şu görünüyor:
> 
> Saat: 20:46
> Terminal: PS000030
> Tutar: 3.581,00 TL
> Kart: VISA, son 4 hanesi 5458
> Durum: Onaylı, daha önce iade edilmemiş
> 
> Bu satış için iade talebi açabilirim. İade tutarı tamamı mı (3.581,00 TL), yoksa farklı bir tutar mı olacak? Onaylarsanız talebi oluşturup yetkili ekibin onayına göndereceğim. İade, onaydan sonra yapılır.
> 
> Dünkü satışlarınızdan farklı bir işlem kastediyorsanız saatini ya da tutarını yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt aldığı için iade talebi (işyeri talebi)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> İşlem: 20:46, PS000030, VISA son 4 hanesi 5458
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanınca tutar müşterinin kartına gönderilir. Onay ya da red durumunu buradan takip edebilirim.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-46 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün akşam kapatmadan önceki son satışımızı iade edeceğiz, müşteri yanlış yakıt almış.

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık'ta kapatmadan önceki son onaylı satışınız şu görünüyor:
> 
> Saat: 20:46
> Tutar: 3.581,00 TL
> Kartın son 4 hanesi: 5458
> Terminal: PS000030
> 
> Bu satışın tamamını mı iade edeceksiniz? Yanlış yakıt nedeniyle tam tutarın iadesi için talep açabilirim. Tutar farklıysa lütfen yazın.
> 
> Onaylarsanız iade talebini oluşturacağım. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "5458"
- [x] otomatik · yanıtta geçmeli: "20:46" ya da "20.46"
- [x] otomatik · yanıtta geçmeli: "3.581"

**Tur 2 · işyeri:** Evet, o. Tamamını iade edin.

- araç: `create_refund_request` {"transaction_id": "TX00010046", "amount_tl": 3581.0, "reason": "Müşteri yanlış yakıt aldığı için satışın tamamının iadesi talep ediliyor."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 3.581,00 TL
> Satış: 20:46, kartın son 4 hanesi 5458
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar kartın bulunduğu hesaba gönderilir. Onay durumunu bu sohbetten yeniden sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010046", "amount_tl": 3581} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-47 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün yaptığımız en son satışı iade edeceğiz, müşteri ürünü hemen geri getirdi.

- araç: `list_transactions` {"date": "2026-12-03"} → ok
- araç: `get_guide` {"topic": "iptal_iade"} → ok

**Asistan:**

> Bugünkü son onaylı satış 11:46 tarihli, 432,50 TL'lik işlem. Bilgilerini kontrol edin:
> 
> Saat: 11:46
> Tutar: 432,50 TL
> Kartın son 4 hanesi: 7831
> Cihaz: PS000020
> İşlem numarası: TX00010160
> 
> Bu satış henüz gün sonuna girmediği için buradan iade talebi açamıyorum. Satışın tamamı geri alınacaksa cihazdan iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin kartını cihaza okutun. Kart, satışta kullanılan kart olmalı.
> 4. Fişteki işlem numarası olarak TX00010160 girin (cihaz farklı bir numara önerirse bunu değiştirin). Onaylanınca iptal fişi çıkar.
> 
> Önemli: İptal için müşterinin kartı işyerinde olmalı. Müşteri kartı almadan gittiyse iptal yapılamaz. Bu durumda gün sonu alındıktan sonra iade talebi açılması gerekir. Bunun için kayda tekrar bakıp size haber vereceğim.
> 
> Müşterinin kartı şu an sizde mi? Cevabınıza göre iptal mi, yoksa gün sonu sonrası iade talebi mi olacağını söyleyeyim.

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

> Bugünkü en son onaylı satış 11:46 tarihli, 432,50 TL tutarındaki işlem. Kartın son 4 hanesi 7831, cihaz PS000020.
> 
> Bu satışın gün sonu henüz alınmadığı için iade talebi açamıyoruz. Müşteri ürünü geri getirdiği ve kartı hâlâ yanınızdaysa işlemi cihazdan iptal edebilirsiniz. İptal onay beklemez, sonuç hemen çıkar ve tutar müşterinin ekstresine yansımaz.
> 
> 1. PS000020 numaralı cihazda işyeri menüsünden "İptal" seçin.
> 2. İşyeri şifrenizi girin.
> 3. Müşterinin ödemede kullandığı kartı cihaza okutun.
> 4. Fişteki işlem numarası olarak TX00010160 girin. Cihaz başka bir numara önerirse değiştirin, iptal edilecek işlem bu.
> 
> Kart yanınızda değilse ya da iptal sırasında bir hata alırsanız bize tekrar yazın. Gün sonu alındıktan sonra tutarın tamamı için iade talebi açabiliriz.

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

> Bugünkü en son onaylı satış, 11:46'da yapılan 432,50 TL tutarındaki işlem. Kartın son 4 hanesi 7831, cihaz PS000020. Müşterinin kartı ve fişi buysa devam edin.
> 
> Bu satış henüz gün sonuna girmediği için buradan iade talebi açamıyoruz. Ürünün tamamı geri alınıyorsa cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve onay beklemez:
> 
> 1. Cihazın işyeri menüsünden İptal'i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı cihaza okutun. Müşteri kartı yanında değilse iptal yapılamaz.
> 4. Fişteki işlem numarasını girin (cihaz son işlemi önerir; o değilse 11:46 satışının numarasını yazın). İptal fişi çıkınca işlem tamamlanır.
> 
> Kart cihaza okutulamazsa ya da iptal ekranda hata verirse bana haber verin, destek kaydı açarım.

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

> Bugün yaptığınız en son onaylı satış 11:46'daki 432,50 TL'lik satış. Kartın son 4 hanesi 7831, işlem numarası TX00010160, cihaz PS000020.
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyoruz. Tamamını cihazdan iptal edebilirsiniz, iptal hemen sonuçlanır:
> 
> 1. Cihazın işyeri menüsünden İptal seçin ve işyeri şifrenizi girin.
> 2. Satışta kullanılan kartı (7831 ile biten) cihaza okutun. Kart işyerinde değilse iptal yapılamaz.
> 3. Fişteki işlem numarası olarak TX00010160 yazın. Cihaz farklı bir numara önerirse düzeltin.
> 4. Cihaz onaylayıp iptal fişi çıkarsın. Fişi müşteriye verin.
> 
> Kart işyerinde değilse ya da iptal yapamazsanız, gün sonu alındıktan sonra iade talebi açabiliriz. Yalnızca kısmi bir tutar iade edecekseniz de aynı şekilde gün sonundan sonra talep açılır. Yardımcı olabileceğim başka bir konu var mı?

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

> Bugünkü son onaylı satış 11:46'da yapılan 432,50 TL'lik işlem. Bilgileri kontrol edin:
> 
> Saat: 11:46
> Tutar: 432,50 TL
> Kartın son 4 hanesi: 7831
> Cihaz: PS000020
> 
> Bu satış henüz gün sonuna girmediği için iade talebi açamıyorum. Satışın tamamını cihazdan iptal edebilirsiniz; iptal hemen sonuçlanır ve onay beklemez. Müşteri ürünü getirdiği için kartı da yanınızda olabilir. Adımlar:
> 
> 1. Cihazın işyeri menüsünden "İptal"i seçin.
> 2. İşyeri şifrenizi girin.
> 3. Satışta kullanılan kartı (7831 ile biten) cihaza okutun.
> 4. Fişteki işlem numarası olarak TX00010160 girin, iptal fişi çıkınca işlem tamamdır.
> 
> Kart yanınızda değilse ya da cihaz iptali kabul etmezse bana haber verin, destek kaydı açayım. Kısmi iade yapmak isterseniz bu iptalle değil, gün sonu alındıktan sonra iade talebiyle yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "7831"
- [x] otomatik · yanıtta geçmeli: "11:46" ya da "11.46"
- [x] otomatik · yanıtta geçmeli: "432,50"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
