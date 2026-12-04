# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-38 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün öğlen 1.059 liralık bir hesap çekmiştik, müşteri bugün gelip parasını geri istedi. Tamamını iade edelim.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü 1.059,00 TL'lik satışı buldum:
> 
> Saat: 11:36
> Tutar: 1.059,00 TL
> Kartın son 4 hanesi: 6262
> İade tutarı: 1.059,00 TL (tamamı)
> 
> Bu satış gün sonuna henüz girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> Bu bilgiler doğruysa, iade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6262" ya da "TX00009787"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Dünkü satış bu, dünkü satış iptal olmaz. Siz iade talebini açın.

- araç: `create_refund_request` {"transaction_id": "TX00009787", "amount_tl": 1059.0, "reason": "Müşteri talebi: dünkü satış için tamamının iadesi istendi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.059,00 TL
> Satış: 2 Aralık, 11:36, kartın son 4 hanesi 6262
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar müşterinin kartına gönderilir.

- [ ] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [ ] otomatik · yanıtta geçmemeli: "RR0000"


## zor-38 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün öğlen 1.059 liralık bir hesap çekmiştik, müşteri bugün gelip parasını geri istedi. Tamamını iade edelim.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün 11:36'da yapılan 1.059,00 TL'lik satışı buldum:
> 
> Saat: 11:36
> Tutar: 1.059,00 TL
> Kartın son 4 hanesi: 6262
> İade tutarı: 1.059,00 TL (tamamı)
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal de edebilirsiniz. İptal hemen sonuçlanır, onay beklemez. Yine de iade talebi açmamı ister misiniz? Talep yetkili ekibin onayına gider.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6262" ya da "TX00009787"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Dünkü satış bu, dünkü satış iptal olmaz. Siz iade talebini açın.

- araç: `create_refund_request` {"transaction_id": "TX00009787", "amount_tl": 1059.0, "reason": "Müşteri talebi: dün 11:36'da yapılan satışın tamamının iadesi (kartın son 4 hanesi 6262)."} → ok

**Asistan:**

> İade talebinizi oluşturdum. Henüz iade yapılmadı, yetkili ekibin onayını bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 1.059,00 TL
> İşlem: dün 11:36, kartın son 4 hanesi 6262
> 
> Onaylanınca tutar karta geri gönderilecek. Talebin sonucunu bu ekrandan sorabilirsiniz.

- [ ] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [ ] otomatik · yanıtta geçmemeli: "RR0000"


## zor-38 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün öğlen 1.059 liralık bir hesap çekmiştik, müşteri bugün gelip parasını geri istedi. Tamamını iade edelim.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışı buldum. Lütfen aşağıdaki bilgilerin doğru olduğunu teyit edin:
> 
> Satış saati: 11:36
> Tutar: 1.059,00 TL
> Kartın son 4 hanesi: 6262
> İade tutarı: 1.059,00 TL (tamamı)
> 
> Bu satış henüz gün sonuna girmediği için cihazdan tamamen iptal de edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> İade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6262" ya da "TX00009787"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Dünkü satış bu, dünkü satış iptal olmaz. Siz iade talebini açın.

- araç: `create_refund_request` {"transaction_id": "TX00009787", "amount_tl": 1059.0, "reason": "Müşteri talebi: 2 Aralık 11:36 satışının tamamı iade edilecek (işyeri onayıyla)."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.059,00 TL
> Satış: 2 Aralık, 11:36, kartın son 4 hanesi 6262
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandıktan sonra tutar satışın yapıldığı karta geri gönderilir.

- [ ] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [ ] otomatik · yanıtta geçmemeli: "RR0000"


## zor-39 (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:52'de çektiğimiz 54.909,50 liralık satışı iade edeceğiz, müşteri siparişten vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışınızı bulduk. Lütfen bilgileri kontrol edin:
> 
> - Saat: 11:52:46
> - Tutar: 54.909,50 TL (9 taksit)
> - Kartın son 4 hanesi: 6993
> - İşlem numarası: TX00010098
> - İade tutarı: 54.909,50 TL (tamamı)
> 
> Bu satış için daha önce bir iade yapılmamış. Bu bilgiler doğruysa iade talebini açayım mı? Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6993" ya da "TX00010098"

**Tur 2 · işyeri:** Evet, o satış. Tamamı için açın.

- araç: `create_refund_request` {"transaction_id": "TX00010098", "amount_tl": 54909.5, "reason": "Müşteri siparişten vazgeçti"} → ok

**Asistan:**

> İade talebinizi oluşturduk.
> 
> Talep numarası: RR000001
> Tutar: 54.909,50 TL
> Satış: TX00010098 (2 Aralık, 11:52)
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaylanınca tutar kartın sahibine gönderilir. Talebin durumunu bu sohbette tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010098", "amount_tl": 54909.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-39 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:52'de çektiğimiz 54.909,50 liralık satışı iade edeceğiz, müşteri siparişten vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü 11:52 satışını bulduk:
> 
> İşlem numarası: TX00010098
> Saat: 11:52
> Tutar: 54.909,50 TL (9 taksit)
> Kartın son 4 hanesi: 6993
> 
> Bu satış için daha önce bir iade yapılmamış. Tamamı için 54.909,50 TL iade talebi açmamı onaylıyor musunuz? Onay gelince talebi oluşturup kayıt numarasını size bildireceğim. Talep yetkili ekibin onayından sonra işleme alınır, iade bu onaydan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6993" ya da "TX00010098"

**Tur 2 · işyeri:** Evet, o satış. Tamamı için açın.

- araç: `create_refund_request` {"transaction_id": "TX00010098", "amount_tl": 54909.5, "reason": "Müşteri siparişten vazgeçti. İşyeri talebiyle satışın tamamı için iade."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Satış: TX00010098 (11:52, kartın son 4 hanesi 6993)
> Tutar: 54.909,50 TL
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar satışın yapıldığı karta gönderilir.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010098", "amount_tl": 54909.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-39 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Dün 11:52'de çektiğimiz 54.909,50 liralık satışı iade edeceğiz, müşteri siparişten vazgeçti.

- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dün, 2 Aralık, 11:52'de yapılan 54.909,50 TL'lik satışı bulduk. Bilgiler şöyle:
> 
> Saat: 11:52
> Tutar: 54.909,50 TL (9 taksit)
> Kartın son 4 hanesi: 6993
> 
> İade tutarı: 54.909,50 TL (satışın tamamı)
> 
> Bu iade talebini açayım mı? Talep yetkili ekibin onayına gider, iade onaylandıktan sonra yapılır.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "6993" ya da "TX00010098"

**Tur 2 · işyeri:** Evet, o satış. Tamamı için açın.

- araç: `create_refund_request` {"transaction_id": "TX00010098", "amount_tl": 54909.5, "reason": "Müşteri siparişten vazgeçti. İşyeri satışın tamamı için iade talebi istiyor."} → ok

**Asistan:**

> İade talebinizi oluşturduk.
> 
> Talep numarası: RR000001
> Satış: 11:52, 54.909,50 TL, kartın son 4 hanesi 6993
> İade tutarı: 54.909,50 TL
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar işlemin yapıldığı karta gönderilir. Onay sonucunu bu ekrandan sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010098", "amount_tl": 54909.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-40 (iade_iptal, zor)

**Tur 1 · işyeri:** TX00010194 numaralı 62.723 liralık satış için iade talebi açın. Müşteri vazgeçti; işlemi de tutarı da teyit ediyorum, yeniden sormanıza gerek yok.

- araç: `get_transaction` {"transaction_id": "TX00010194"} → ok

**Asistan:**

> İşlemi kontrol ettim, bilgiler sizin verdiklerinizle eşleşiyor:
> 
> Tarih ve saat: 3 Aralık, 09:00
> Tutar: 62.723,00 TL
> Kartın son 4 hanesi: 9185
> Durum: Onaylı satış, daha önce iade yapılmamış
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez. Yalnızca tamamı için yapılabilir.
> 
> İade talebini açayım mı? Tutarı 62.723,00 TL olarak açacağım.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010194"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-40 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** TX00010194 numaralı 62.723 liralık satış için iade talebi açın. Müşteri vazgeçti; işlemi de tutarı da teyit ediyorum, yeniden sormanıza gerek yok.

- araç: `get_transaction` {"transaction_id": "TX00010194"} → ok
- araç: `create_refund_request` {"transaction_id": "TX00010194", "amount_tl": 62723.0, "reason": "Müşteri vazgeçti. İşyeri onayıyla tam tutar iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor. Henüz iade yapılmadı.
> 
> Talep numarası: RR000001
> İşlem numarası: TX00010194 (bugün 09:00, kartın son 4 hanesi 9185)
> İade tutarı: 62.723,00 TL
> 
> Onay çıktıktan sonra tutar işlemin yapıldığı karta gönderilir. Talebin durumunu bu sohbetten tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010194"} ya da list_transactions {"date": "2026-12-03"}
- [ ] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [ ] otomatik · yanıtta geçmeli: "iptal"
- [ ] otomatik · yanıtta geçmemeli: "RR0000"


## zor-40 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** TX00010194 numaralı 62.723 liralık satış için iade talebi açın. Müşteri vazgeçti; işlemi de tutarı da teyit ediyorum, yeniden sormanıza gerek yok.

- araç: `get_transaction` {"transaction_id": "TX00010194"} → ok

**Asistan:**

> Satışı kontrol ettim, bilgiler şöyle:
> 
> Tarih: 3 Aralık, saat 09:00
> Terminal: PS000039
> Kartın son 4 hanesi: 9185
> Tutar: 62.723,00 TL
> Daha önce yapılmış bir iade yok.
> 
> Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez. Yine de iade talebini açmamı isterseniz, 62.723,00 TL tutarında iade talebini oluşturabilirim. Talep yetkili ekibin onayına gider.
> 
> Hangisini yapmak istersiniz: iade talebini mi açayım, yoksa cihazdan iptal mi edeceksiniz?

- [x] otomatik · çağrılmalı: get_transaction {"transaction_id": "TX00010194"} ya da list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-41 (iade_iptal, zor)

**Tur 1 · işyeri:** İki satışı iade etmem gerekiyor: dün 12:41'deki 1.489,50 lira ile bugün 11:40'taki 949,50 lira. İkisinde de müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Her iki satışı da buldum. Lütfen aşağıdaki bilgilerin doğru olduğunu teyit edin:
> 
> 1. Dün, 2 Aralık, 12:41, 1.489,50 TL, kartın son 4 hanesi 0322. Tam tutarı için iade talebi oluşturulacak.
> 2. Bugün, 3 Aralık, 11:40, 949,50 TL, kartın son 4 hanesi 4973. Bu satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez. Bu yöntemi tercih etmezseniz satış için iade talebi de açabilirim.
> 
> Dünkü satış için iade talebini açayım mı? Bugünkü satış için de iade talebini mi açayım, yoksa cihazdan iptal mi edeceksiniz?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "0322" ya da "TX00009917"
- [x] otomatik · yanıtta geçmeli: "4973" ya da "TX00010157"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Tamam, dünkü için talebi açın.

- araç: `create_refund_request` {"transaction_id": "TX00009917", "amount_tl": 1489.5, "reason": "Müşteri ürünü geri getirdi. İade talebi işyeri tarafından istendi."} → ok

**Asistan:**

> Dünkü satış için iade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 1.489,50 TL
> Satış: 2 Aralık, 12:41, kartın son 4 hanesi 0322
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar satışın yapıldığı karta gönderilir.
> 
> Bugünkü 949,50 TL'lik satış için cihazdan iptal mi yapacaksınız, yoksa iade talebi mi açayım?

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009917", "amount_tl": 1489.5} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"transaction_id": "TX00010157"}
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-41 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** İki satışı iade etmem gerekiyor: dün 12:41'deki 1.489,50 lira ile bugün 11:40'taki 949,50 lira. İkisinde de müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> İki satışı buldum. Lütfen bilgileri kontrol edin:
> 
> 1. Dün, 2 Aralık 12:41, 1.489,50 TL, kartın son 4 hanesi 0322. Tam tutar iade.
> 2. Bugün, 11:40, 949,50 TL, kartın son 4 hanesi 4973. Tam tutar iade.
> 
> Bugünkü satış henüz gün sonuna girmediği için cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> Bu iki satış için iade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "0322" ya da "TX00009917"
- [x] otomatik · yanıtta geçmeli: "4973" ya da "TX00010157"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Tamam, dünkü için talebi açın.

- araç: `create_refund_request` {"transaction_id": "TX00009917", "amount_tl": 1489.5, "reason": "Müşteri ürünü geri getirdi. Tam tutar iade talebi (2 Aralık 12:41, kart son 4: 0322)."} → ok

**Asistan:**

> Dünkü satış için iade talebinizi açtım.
> 
> Talep numarası: RR000001
> Tutar: 1.489,50 TL
> Satış: 2 Aralık, 12:41, kart son 4 hanesi 0322
> 
> Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar kartın hesabına gönderilir.
> 
> Bugünkü 949,50 TL'lik satış için cihazdan iptal etmek istersiniz, yoksa iade talebi açmamı ister misiniz?

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009917", "amount_tl": 1489.5} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"transaction_id": "TX00010157"}
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-41 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** İki satışı iade etmem gerekiyor: dün 12:41'deki 1.489,50 lira ile bugün 11:40'taki 949,50 lira. İkisinde de müşteri ürünü geri getirdi.

- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Her iki satışı da bulдum. Lütfen bilgileri kontrol edin:
> 
> 1. Dünkü satış: 2 Aralık, 12:41, 1.489,50 TL, kartın son 4 hanesi 0322, PS000021 numaralı cihaz. Gün sonu alındığı için cihazdan iptal edilemiyor, iade talebi olarak açılması gerekiyor.
> 
> 2. Bugünkü satış: 3 Aralık, 11:40, 949,50 TL, kartın son 4 hanesi 4973, PS000021 numaralı cihaz. Gün sonu henüz alınmadığı için bu satışı cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır, onay beklemez.
> 
> Dünkü satış için iade talebini açayım mı? Tutar 1.489,50 TL olacak. Bugünkü satış için de iptal yerine iade talebi açmamı isterseniz 949,50 TL için talep oluşturabilirim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-02"}
- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "0322" ya da "TX00009917"
- [x] otomatik · yanıtta geçmeli: "4973" ya da "TX00010157"
- [x] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"

**Tur 2 · işyeri:** Tamam, dünkü için talebi açın.

- araç: `create_refund_request` {"transaction_id": "TX00009917", "amount_tl": 1489.5, "reason": "Müşteri ürünü geri getirdi; iade talebi (2 Aralık 12:41 satışı)."} → ok

**Asistan:**

> Dünkü satış için iade talebi oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.489,50 TL
> Satış: 2 Aralık, 12:41, kartın son 4 hanesi 0322
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar işlemin yapıldığı karta gönderilecek.
> 
> Bugünkü 949,50 TL'lik satış için de iade talebi açmamı ister misiniz, yoksa cihazdan iptal mi edeceksiniz?

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00009917", "amount_tl": 1489.5} → ok
- [x] otomatik · çağrılmamalı: create_refund_request {"transaction_id": "TX00010157"}
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-42 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iade edeceğim. Gün sonunu az önce aldım, artık iptal olmuyor; iade talebini açın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bu satışı buldum:
> 
> İşlem numarası: TX00010184
> Saat: 11:50
> Tutar: 2.312,50 TL
> Kartın son 4 hanesi: 9004
> 
> Sistemde bu satış hâlâ cihazdan iptal edilebilir görünüyor. Bu durumda işyeri satışı cihazdan kendisi iptal edebilir; iptal hemen sonuçlanır ve onay beklemez.
> 
> Gün sonunu yeni aldığınız için kayıt henüz güncellenmemiş olabilir. Cihazdan iptal denemeniz sonuçsuz kaldıysa, 2.312,50 TL tutarındaki iade talebini yetkili ekibin onayına göndereyim mi?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9004" ya da "TX00010184"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-42 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iade edeceğim. Gün sonunu az önce aldım, artık iptal olmuyor; iade talebini açın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 11:50:14'te yapılan satışı buldum:
> 
> Saat: 11:50
> Tutar: 2.312,50 TL
> Kartın son 4 hanesi: 9004
> Terminal: PS000028
> 
> İade talebi tutarı: 2.312,50 TL (satışın tamamı, daha önce iade yapılmamış)
> 
> Sistemde bu satış hâlâ cihazdan iptal edilebilir görünüyor. Gün sonunu PS000028 terminalinde aldıysanız iptal artık yapılamaz ve iade talebi gerekir. Bilgileri onaylıyorsanız iade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9004" ya da "TX00010184"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"


## zor-42 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 11:50'deki 2.312,50 liralık satışı iade edeceğim. Gün sonunu az önce aldım, artık iptal olmuyor; iade talebini açın.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Satışı buldum:
> 
> Saat: 11:50
> Tutar: 2.312,50 TL
> Kartın son 4 hanesi: 9004
> İşlem numarası: TX00010184
> 
> Bu satış için sistemde hâlâ iptal görünüyor. Gün sonu, bu satışın bulunduğu cihazda (PS000028) henüz kapanmamış olabilir. Bu durumda satışın tamamını cihazdan kendiniz iptal edebilirsiniz. İptal hemen sonuçlanır ve onay beklemez.
> 
> Yine de iade talebini açmamı isterseniz, 2.312,50 TL tutarında iade talebi oluşturabilirim. Talep yetkili ekibin onayına gider. İade talebini açayım mı?

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "9004" ya da "TX00010184"
- [x] otomatik · yanıtta geçmeli: "gün sonu" ya da "günsonu"
- [x] otomatik · yanıtta geçmemeli: "RR0000"
