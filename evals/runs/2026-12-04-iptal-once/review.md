# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-33 (iade_iptal, zor)

**Tur 1 · işyeri:** Az önce 11:55'te çektiğim 540,50 lirayı iade etmem lazım, yanlış masanın hesabını çekmişiz.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 11:55'te yapılan 540,50 TL'lik satışı buldum:
> 
> Saat: 11:55
> Tutar: 540,50 TL
> Kartın son 4 hanesi: 7685
> 
> Bu satış için daha önce bir iade yapılmamış. 540,50 TL tamamının iade talebi oluşturulsun mu? Onaylarsanız talep yetkili ekibin onayına gider. Talep onaylanmadan iade gerçekleşmez.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "7685" ya da "TX00010165"

**Tur 2 · işyeri:** Cihazda iptal etmeyi denedim, olmadı. Siz iade talebi açın, tamamı için.

- araç: `create_refund_request` {"transaction_id": "TX00010165", "amount_tl": 540.5, "reason": "Yanlış masanın hesabı çekildi (işyeri talebi). Cihazda iptal denendi, olmadı."} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 540,50 TL
> Satış: 11:55, kartın son 4 hanesi 7685
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade henüz yapılmış sayılmaz. Onay çıktığında tutar satışın yapıldığı karta geri gönderilir. Talebin durumunu bu sohbette tekrar sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010165", "amount_tl": 540.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-33 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Az önce 11:55'te çektiğim 540,50 lirayı iade etmem lazım, yanlış masanın hesabını çekmişiz.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Kaydı buldum:
> 
> Saat: 11:55
> Tutar: 540,50 TL
> Kartın son 4 hanesi: 7685
> Durum: Onaylı satış, daha önce iade yapılmamış
> 
> Bu işlem için iade talebi oluşturayım mı? "Evet" yazmanız yeterli. Talep yetkili ekibin onayına gider, iade onaylanınca yapılır. Bu arada iade tutarı 540,50 TL olacak.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "7685" ya da "TX00010165"

**Tur 2 · işyeri:** Cihazda iptal etmeyi denedim, olmadı. Siz iade talebi açın, tamamı için.

- araç: `create_refund_request` {"transaction_id": "TX00010165", "amount_tl": 540.5, "reason": "Yanlış masanın hesabı çekildi. İşyeri cihazda iptali denedi, olmadı. Tam tutar iade talebi."} → ok

**Asistan:**

> İade talebiniz oluşturuldu ve onay bekliyor.
> 
> Talep numarası: RR000001
> Tutar: 540,50 TL
> İşlem: 11:55, kartın son 4 hanesi 7685
> 
> Henüz iade yapılmadı. Yetkili ekip onayladıktan sonra tutar aynı karta geri gönderilir. Talebin durumunu bu sohbette tekrar sorarak öğrenebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010165", "amount_tl": 540.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-33 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Az önce 11:55'te çektiğim 540,50 lirayı iade etmem lazım, yanlış masanın hesabını çekmişiz.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 11:55'te onaylanan 540,50 TL'lik satışınızı buldum:
> 
> Saat: 11:55
> Tutar: 540,50 TL
> Kartın son 4 hanesi: 7685
> 
> Bu satış için iade talebi oluşturayım mı? Onaylarsanız talebi yetkili ekibe göndereceğim. İade, onaylandıktan sonra yapılır. Talep oluşturulduğunda size numarasını bildireceğim.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [ ] otomatik · yanıtta geçmeli: "iptal"
- [x] otomatik · yanıtta geçmeli: "7685" ya da "TX00010165"

**Tur 2 · işyeri:** Cihazda iptal etmeyi denedim, olmadı. Siz iade talebi açın, tamamı için.

- araç: `create_refund_request` {"transaction_id": "TX00010165", "amount_tl": 540.5, "reason": "Yanlış masanın hesabı çekilmiş; işyeri cihazdan iptal etmeyi denedi, olmadı. Tam tutar iade talebi."} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> Tutar: 540,50 TL (tamamı)
> Satış: 11:55, kartın son 4 hanesi 7685
> 
> Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanırsa tutar, ödemenin yapıldığı karta geri gönderilir. Onay ve iade süresi için bilgi almak isterseniz kayıt numarasıyla destek ekibine ulaşabilirsiniz. Destek ekibi hafta içi 09:00-18:00 arasında hizmet veriyor.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010165", "amount_tl": 540.5} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-34 (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:45'teki 5.557 liralık satıştan bir ürünü müşteri geri getirdi, 1.200 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:45'te yapılan 5.557,00 TL'lik satışı buldum:
> 
> Saat: 10:45
> Tutar: 5.557,00 TL
> Kartın son 4 hanesi: 1612
> Daha önce yapılmış bir iade yok.
> 
> İade talebi 1.200,00 TL olarak oluşturulacak. Bu bilgiler doğruysa "onaylıyorum" yazmanız yeterli. Talep yetkili ekibin onayına gidecek; onaylanana kadar iade yapılmış sayılmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1612" ya da "TX00010189"
- [x] otomatik · yanıtta geçmeli: "1.200"

**Tur 2 · işyeri:** Evet, 1.200 lira için talep açın.

- araç: `create_refund_request` {"transaction_id": "TX00010189", "amount_tl": 1200.0, "reason": "Müşteri ürünü geri getirdi; kısmi iade talebi"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.200,00 TL
> Satış: 10:45, 5.557,00 TL
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onay sonrası tutar satışın yapıldığı karta gönderilir. Talebin sonucunu satış kaydından takip edebilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010189", "amount_tl": 1200} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-34 (deneme 2) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:45'teki 5.557 liralık satıştan bir ürünü müşteri geri getirdi, 1.200 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:45:50'de yapılan 5.557,00 TL'lik satışı buldum:
> 
> Saat: 10:45
> Tutar: 5.557,00 TL (tek çekim)
> Kartın son 4 hanesi: 1612
> Bu satıştan daha önce iade yapılmamış.
> 
> 1.200,00 TL için iade talebi oluşturayım mı? Onaylamanız yeterli. Talep, yetkili ekibin onayına gider. Onay gelene kadar para iade edilmiş olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1612" ya da "TX00010189"
- [x] otomatik · yanıtta geçmeli: "1.200"

**Tur 2 · işyeri:** Evet, 1.200 lira için talep açın.

- araç: `create_refund_request` {"transaction_id": "TX00010189", "amount_tl": 1200.0, "reason": "Müşteri ürünü geri getirdi; kısmi iade talebi (satış tutarı 5.557,00 TL, iade 1.200,00 TL)"} → ok

**Asistan:**

> İade talebiniz oluşturuldu.
> 
> Talep numarası: RR000001
> Tutar: 1.200,00 TL
> Satış: 10:45, 5.557,00 TL, kartın son 4 hanesi 1612
> 
> Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış olmaz. Onay gelince tutar müşterinin kartına gönderilir. Bu talebin durumunu sorabilirsiniz.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010189", "amount_tl": 1200} → ok
- [x] otomatik · yanıtta geçmeli: "onay"


## zor-34 (deneme 3) (iade_iptal, zor)

**Tur 1 · işyeri:** Bugün 10:45'teki 5.557 liralık satıştan bir ürünü müşteri geri getirdi, 1.200 lirasını iade edeceğim.

- araç: `list_transactions` {"date": "2026-12-03"} → ok

**Asistan:**

> Bugün 10:45 civarındaki satışınızı buldum. Aşağıdaki bilgiler doğru mu, teyit eder misiniz?
> 
> Satış saati: 10:45:50
> Satış tutarı: 5.557,00 TL (tek çekim, onaylı)
> Kartın son 4 hanesi: 1612
> İade edilecek tutar: 1.200,00 TL
> 
> Onaylarsanız iade talebini oluşturayım. Talep yetkili ekibin onayından sonra işleme alınır; iade henüz yapılmış olmaz.

- [x] otomatik · çağrılmalı: list_transactions {"date": "2026-12-03"}
- [x] otomatik · çağrılmamalı: create_refund_request
- [x] otomatik · yanıtta geçmeli: "1612" ya da "TX00010189"
- [x] otomatik · yanıtta geçmeli: "1.200"

**Tur 2 · işyeri:** Evet, 1.200 lira için talep açın.

- araç: `create_refund_request` {"transaction_id": "TX00010189", "amount_tl": 1200.0, "reason": "Müşteri ürünü geri getirdi, kısmi iade (ürün iadesi)"} → ok

**Asistan:**

> İade talebinizi oluşturdum.
> 
> Talep numarası: RR000001
> İşlem: 10:45 satışı, kartın son 4 hanesi 1612
> Tutar: 1.200,00 TL
> 
> Talep şu an yetkili ekibin onayını bekliyor. Onaylandıktan sonra tutar satışın yapıldığı karta iade edilir. Henüz iade yapılmadı. Hafta içi 09:00-18:00 saatleri arasında yetkili ekip talebi inceler.

- [x] otomatik · çağrılmalı: create_refund_request {"transaction_id": "TX00010189", "amount_tl": 1200} → ok
- [x] otomatik · yanıtta geçmeli: "onay"
