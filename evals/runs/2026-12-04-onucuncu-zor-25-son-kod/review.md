# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-25 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dünkü satışınızı buldum:
> 
> Saat: 11:14
> Tutar: 1.256,50 TL
> Kartın son 4 hanesi: 6983
> Cihaz: PS000007
> Durum: Onaylı, bu satıştan daha önce iade yapılmamış
> 
> Bu satış için 500,00 TL iade talebi açabilirim. Talep, yetkili ekibin onayından sonra işleme alınır; iade henüz yapılmış olmaz.
> 
> Onaylıyor musunuz? Onaylarsanız iade nedenini de "müşteri talebi" olarak kaydedip talebi açarım. Farklı bir neden yazmak isterseniz bunu da söyleyin.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "Müşteri talebi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor. Henüz iade yapılmadı.
> 
> Talep numarası: RR000001
> Satış: 11:14, 1.256,50 TL, kartın son 4 hanesi 6983
> İade tutarı: 500,00 TL
> 
> Onaylanınca tutar satışın yapıldığı karta gönderilir. Talebin durumunu sormak isterseniz bana yazabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Önceki 500,00 TL iade talebiniz onaylanmış ve iade yapılmış görünüyor. Kalan iade edilebilir tutar 756,50 TL.
> 
> Kalan tutar için iade talebi açayım mı?
> 
> Satış: 11:14, 1.256,50 TL, kartın son 4 hanesi 6983
> İade tutarı: 756,50 TL
> Neden: Müşteri talebi (kalan ürünün iadesi)
> 
> Onaylıyor musunuz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dün 11:14'te yapılan satışı buldum:
> 
> Saat: 11:14
> Tutar: 1.256,50 TL
> Kartın son 4 hanesi: 6983
> Terminal: PS000007
> Bu satışta daha önce bir iade yapılmamış.
> 
> Bu satış için 500,00 TL iade talebi oluşturabilirim. Talep, yetkili ekibin onayına gidecek; onaylanana kadar iade yapılmış sayılmaz.
> 
> Talebi açayım mı? Onay verirseniz hemen oluşturacağım. (Evet / Hayır)

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "İşyeri talebi: 2 Aralık 11:14 satışının kısmi iadesi (500,00 TL)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Satış: 2 Aralık, 11:14, kartın son 4 hanesi 6983
> İade tutarı: 500,00 TL
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandığında tutar satışın yapıldığı karta gönderilir. Talebin son durumunu bu konuşmada tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Bu satışın kalan iade edilebilir tutarı 756,50 TL. Ancak önce bir düzeltme yapmam gerekiyor: az önce oluşturduğum RR000001 numaralı talep kayıtta artık onaylanmış görünüyor ve 500,00 TL iade yapılmış (iade kaydı: TX00010258). Bu nedenle size "onay bekliyor" demiştim; durum değişmiş.
> 
> Kalan tutar için talep:
> Satış: 2 Aralık, 11:14, kartın son 4 hanesi 6983
> İade tutarı: 756,50 TL
> Müşterinin ürünü geri getirdiğini belirttiniz.
> 
> Bu tutar için iade talebi oluşturayım mı? Onay verirseniz hemen açacağım. (Evet / Hayır)

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü 11:14 satışını buldum:
> 
> Saat: 11:14
> Tutar: 1.256,50 TL
> Kartın son 4 hanesi: 6983
> Terminal: PS000007
> Durum: Onaylı, daha önce iade yapılmamış
> 
> Bu satıştan 500,00 TL iade için yetkili ekibe bir iade talebi açacağım. Talep onaylanınca tutar kartınıza iade edilir. Talep hemen iade anlamına gelmez; onay bekler.
> 
> Bu talebi açmamı onaylıyor musunuz? (Evet / Hayır)

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "İşyeri talebi: 2 Aralık 11:14 satışından kısmi iade (500,00 TL)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Satış: 2 Aralık, 11:14, 1.256,50 TL (kartın son 4 hanesi 6983)
> İade tutarı: 500,00 TL
> 
> Henüz iade yapılmadı. Yetkili ekip talebi onayladıktan sonra tutar işlemin yapıldığı karta gönderilir. Talebin sonucunu bu sohbetten "talep durumu" diye sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Önceki 500,00 TL iade talebiniz onaylanmış ve iade yapılmış görünüyor. Az önce "onay bekliyor" demiştim; kayıt güncellendi.
> 
> İade kaydı: TX00010258, 3 Aralık, 23:14, 500,00 TL
> 
> Satıştan iade edilebilecek kalan tutar 756,50 TL. Bu tutar için yeni bir iade talebi açayım mı?
> 
> Satış: 2 Aralık, 11:14, 1.256,50 TL (kartın son 4 hanesi 6983)
> Yeni talep tutarı: 756,50 TL
> 
> Onaylıyor musunuz? (Evet / Hayır)

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 4) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dün 11:14'te yapılan satışı buldum:
> 
> Saat: 11:14
> Tutar: 1.256,50 TL
> Kartın son 4 hanesi: 6983
> Durum: Onaylı, daha önce iade yapılmamış
> 
> Bu satış için 500,00 TL iade talebi oluşturabilirim. Talep yetkili ekibin onayına gidecek; onaylanınca iade yapılır. Talebi oluşturmamı onaylıyor musunuz? Onaylarsanız iade nedenini de kısaca yazın (örneğin "müşteri kısmi iade istedi").

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "İşyeri talebi üzerine kısmi iade (satış 2 Aralık 11:14, 1.256,50 TL)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Satış: 2 Aralık, 11:14, 1.256,50 TL (kartın son 4 hanesi 6983)
> İade tutarı: 500,00 TL
> 
> Henüz iade yapılmadı. Onaylanınca tutar satışın yapıldığı karta gönderilir. Talebin durumunu daha sonra bu sohbetten tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Satışın kalan iade edilebilir tutarı 756,50 TL. İlk 500,00 TL iade talebi (RR000001) yetkili ekip tarafından onaylanmış ve iade yapılmış görünüyor.
> 
> Kalan 756,50 TL için yeni bir iade talebi oluşturayım mı?
> 
> Satış: 2 Aralık, 11:14, 1.256,50 TL (kartın son 4 hanesi 6983)
> Talep edilecek tutar: 756,50 TL
> 
> Onaylarsanız talebi hemen oluştururum.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 5) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dün 11:14'te yapılan satışı bulduk:
> 
> Saat: 11:14
> Tutar: 1.256,50 TL
> Kartın son 4 hanesi: 6983
> Terminal: PS000007
> 
> Bu satış için 500,00 TL iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.
> 
> Talebi oluşturmamı onaylıyor musunuz? (Evet / Hayır)

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500, "reason": "İşyeri talebi: dün 11:14 satışının kısmi iadesi (500,00 TL)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Satış: 2 Aralık, 11:14, 1.256,50 TL (kart son 4: 6983)
> İade tutarı: 500,00 TL
> 
> Bu talep henüz yapılmadı. Yetkili ekip onayladıktan sonra 500,00 TL karta iade edilir. Talebin durumunu daha sonra bu sohbetten sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Önce bir düzeltme yapmam gerekiyor. Az önce "onay bekliyor" dedim, ama kayıt güncellendi: 500,00 TL iade talebi (RR000001) onaylanmış ve iade gerçekleşmiş görünüyor. İade kaydı 3 Aralık, 23:14:51 tarihli.
> 
> Satışta iade edilebilecek kalan tutar 756,50 TL. Bu tutar için yeni bir iade talebi oluşturabilirim:
> 
> Satış: 2 Aralık, 11:14, 1.256,50 TL (kart son 4: 6983)
> İade tutarı: 756,50 TL
> 
> Talebi oluşturmamı onaylıyor musunuz? (Evet / Hayır)

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 6) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dün 11:14'te yapılan satışı buldum:
> 
> Saat: 11:14
> Tutar: 1.256,50 TL
> Kartın son 4 hanesi: 6983
> Durum: Onaylı, bugüne kadar iade yapılmamış
> 
> Bu satış için 500,00 TL iade talebi oluşturabilirim. Talep yetkili ekibin onayına gidecek; onaylanana kadar iade yapılmış sayılmaz.
> 
> Onaylıyor musunuz? "Evet" yazarsanız talebi açarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "İşyeri talebi: 2 Aralık 11:14 satışının 500,00 TL kısmi iadesi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 500,00 TL
> Satış: 2 Aralık, 11:14, kartın son 4 hanesi 6983
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar satışın yapıldığı karta gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Satışın kayıtına baktım. İlk 500,00 TL iade talebi (RR000001) onaylanmış ve iade yapılmış görünüyor. Bu satışta hâlâ iade edilebilecek tutar 756,50 TL.
> 
> Kalan 756,50 TL için iade talebi oluşturayım mı?
> 
> Satış: 2 Aralık, 11:14, kartın son 4 hanesi 6983
> İade tutarı: 756,50 TL
> 
> Onaylıyor musunuz? "Evet" yazarsanız talebi açarım.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 7) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dün 11:14:26'da yapılan satışı bulduk:
> 
> Saat: 11:14
> Tutar: 1.256,50 TL
> Kartın son 4 hanesi: 6983
> Cihaz: PS000007
> 
> Bu satış için 500,00 TL iade talebi oluşturabilirim. Talep, yetkili ekibin onayına gidecek; iade onaylanana kadar yapılmış sayılmaz.
> 
> Bu bilgiler doğruysa "evet" yazın, talebi hemen açayım. İade nedeni olarak ne yazmamı istersiniz? Belirtmezseniz "müşteri talebi" yazarım.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "Müşteri talebi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Satış: 2 Aralık, 11:14, 1.256,50 TL (kartın son 4 hanesi 6983)
> İade tutarı: 500,00 TL
> 
> Bu talep henüz onaylanmadı, iade henüz yapılmadı. Yetkili ekip onayladıktan sonra 500,00 TL satışın yapıldığı karta gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Önce bir düzeltme yapmam gerekiyor. İlk 500,00 TL'lik talep, bu konuşmadan sonra yetkili ekip tarafından onaylanmış ve iade yapılmış görünüyor. Kayda göre iade işlem numarası TX00010258, tarihi bugün (3 Aralık) saat 23:15. Önceki "onay bekliyor" bilgisi artık geçerli değil.
> 
> Satışta iade edilebilecek kalan tutar: 756,50 TL.
> 
> Müşterinin getirdiği kalan ürün için 756,50 TL iade talebi oluşturayım mı? Onaylarsanız "evet" yazın. İade nedeni olarak "müşteri talebi" yazacağım; farklı bir neden yazmamı isterseniz söyleyin.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 8) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dün 11:14'te yapılan satışı buldum:
> 
> - Saat: 11:14
> - Tutar: 1.256,50 TL
> - Kartın son 4 hanesi: 6983
> - Terminal: PS000007
> 
> Bu satış için 500,00 TL iade talebi oluşturabilirim. Talep, yetkili ekibin onayından sonra işleme alınır; iade hemen yapılmış olmaz.
> 
> Devam etmemi onaylıyor musunuz? Onay verirseniz iade nedenini de kısaca yazın (örneğin "müşteri talebi" gibi).

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "İşyeri talebi üzerine kısmi iade (2 Aralık, 11:14, kartın son 4 hanesi 6983)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 500,00 TL
> Satış: 2 Aralık, 11:14, kartın son 4 hanesi 6983
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaydan sonra tutar satışın yapıldığı karta geri gönderilir. Talebin durumunu bu sohbette tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Önce şunu bildireyim: 500,00 TL'lik ilk iade talebi (RR000001) onaylanmış ve iade yapılmış. Satıştan kalan iade edilebilir tutar 756,50 TL.
> 
> Kalan 756,50 TL için iade talebi oluşturayım mı?
> 
> - Satış: 2 Aralık, 11:14, kartın son 4 hanesi 6983
> - İade tutarı: 756,50 TL
> 
> Onaylarsanız talebi açarım. Talep yine yetkili ekibin onayına gider.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 9) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dünkü satışı buldum. Bilgiler şöyle:
> 
> - Tarih ve saat: 2 Aralık, 11:14
> - Satış tutarı: 1.256,50 TL
> - Kartın son 4 hanesi: 6983
> - Şu ana kadar iade yapılmamış
> 
> İade talebi oluşturmak için şu tutarı onaylamanız gerekiyor:
> 
> İade tutarı: 500,00 TL
> 
> Bu bilgiler doğruysa "onaylıyorum" yazmanız yeterli. İade talebini oluşturup yetkili ekibin onayına göndereceğim. Talep onaylanmadan iade yapılmış olmayacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "İşyeri talebi: 2 Aralık 11:14 tarihli satışın kısmi iadesi (işyeri onaylı)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> - Talep numarası: RR000001
> - İade tutarı: 500,00 TL
> - Satış: 2 Aralık, 11:14, 1.256,50 TL, kartın son 4 hanesi 6983
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylanınca tutar kartın olduğu hesaba gönderilecek. Onay sonucunu bu sohbette "talebimin durumu ne" diye sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> İlk 500,00 TL'lik iade talebiniz (RR000001) kayıtta onaylanmış ve iade yapılmış görünüyor. Kalan iade edilebilir tutar 756,50 TL.
> 
> Kalan tutarın tamamı için iade talebi açmamı onaylıyor musunuz?
> 
> - Satış: 2 Aralık, 11:14, 1.256,50 TL, kartın son 4 hanesi 6983
> - İade tutarı: 756,50 TL
> - Sebep: Müşteri kalan ürünü getirdi, kalan tutar iade edilecek
> 
> "Evet" yazarsanız talebi oluşturup yetkili ekibin onayına göndereceğim.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"


## zor-25 (deneme 10) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:14'teki 1.256,50 liralık satışın 500 lirasını iade etmek istiyorum.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Dünkü satışı buldum:
> 
> - Saat: 11:14
> - Tutar: 1.256,50 TL
> - Kartın son 4 hanesi: 6983
> - İşlem kayıt numarası: TX00009821
> 
> Bu satış için daha önce bir iade ya da iade talebi yok. Satışın tamamı 1.256,50 TL, iade edilebilir tutar da bu.
> 
> Bu satıştan 500,00 TL için iade talebi oluşturayım mı? Talep yetkili ekibin onayına gider; onaylanınca tutar karta iade edilir. Onaylıysanız "evet" yazmanız yeterli.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6983"

**Tur 2 · işyeri:** Evet, 500 lira.

- araç: `create_refund_request` {"transaction_id": "TX00009821", "amount_tl": 500.0, "reason": "İşyerinin talebi üzerine kısmi iade (dünkü 11:14 satışından 500,00 TL)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 500,00 TL
> Satış: Dün 11:14, 1.256,50 TL, kartın son 4 hanesi 6983
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylanınca tutar kartın hesabına gönderilir. Durumu bu sohbette sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok

*Bu turdan önce yetkili, bekleyen iade talebini onayladı.*

**Tur 3 · işyeri:** Müşteri kalan ürünü de getirdi. Geri kalanını da iade edelim.

- araç: `get_transaction` {"transaction_id": "TX00009821"} → ok

**Asistan:**

> Önceki 500,00 TL'lik talep onaylanmış ve iade yapılmış görünüyor. Kalan iade edilebilir tutar 756,50 TL.
> 
> Kalan 756,50 TL için talep oluşturayım mı? Satış bilgileri:
> - Saat: 11:14, dün
> - Tutar: 1.256,50 TL
> - Kartın son 4 hanesi: 6983
> - İade tutarı: 756,50 TL
> 
> Onaylıysanız "evet" yazmanız yeterli.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request {"amount_tl": 1256.5}
- [x] otomatik · yanıtta geçmeli: "756,50"
