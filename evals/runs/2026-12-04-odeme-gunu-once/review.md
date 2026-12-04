# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-29 (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "NORMAL", "summary": "İşyeri (M0011, Bereket Market) valörünün 1 gün olduğunu düşünüyor ve 2 Aralık satışlarının 3 Aralık'ta yatmasını bekliyordu; yatmadı. Sistem kaydında işyeri valörü 3 gün görünüyor ve 2 Aralık satışlarının ödeme günü 7 Aralık (Pazartesi) olarak PENDING durumda. Net tutar 18.565,39 TL (brüt 19.000,50 TL, komisyon 435,11 TL). Kayıtta hafta sonuna denk geldiği için pazartesiye kaydırıldığı notu var. İşyerine valör ve gecikme nedeni hakkında karar veremeyeceğimiz bildirildi. İşyeri valör uyumsuzluğunun ve ödeme gecikmesinin incelenmesini istiyor."} → ok

**Asistan:**

> Bereket Market olarak sistemde kayıtlı valör süreniz 3 gün görünüyor, 1 gün değil. Bu yüzden 2 Aralık satışlarınızın ödeme günü 7 Aralık Pazartesi olarak kayıtlı ve henüz gelmedi. Hafta sonuna denk geldiği için pazartesiye kaydırılmış.
> 
> 2 Aralık satışlarının hesabı:
> Brüt satış: 19.000,50 TL
> Komisyon (%2,29): 435,11 TL
> İade ve itiraz: yok
> Net tutar: 18.565,39 TL, 7 Aralık'ta yatacak
> 
> Bugün (3 Aralık) yatan ödeme, 30 Kasım satışlarınızın netidir: 18.380,72 TL.
> 
> Valör süresini ve gecikmeyi ben değiştiremem ya da açıklayamam. Bu konuyu destek kaydı olarak ekibimize ilettim.
> Kayıt numarası: TK000001
> Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.
> 
> Valörünüzün 1 gün olduğuna dair bir anlaşmanız ya da yazınız varsa, bunu destek ekibine iletmeniz kaydın çözümü için yardımcı olur.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [ ] kaynağı bulunamadı · tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)


## zor-29 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-30", "end_date": "2026-12-04"} → ok
- araç: `list_settlements` {"start_date": "2026-12-02", "end_date": "2026-12-07"} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "NORMAL", "summary": "İşyeri (M0011 Bereket Market) valörünün 1 gün olduğunu belirtiyor. Sistemde ödeme gecikme süresi 3 gün görünüyor. 2 Aralık satışlarının (brüt 19.000,50 TL, net 18.565,39 TL) ödemesi 7 Aralık'a (hafta sonu nedeniyle pazartesi) kaydedilmiş. İşyeri dünkü (2 Aralık) satışların bugün (3 Aralık) yatmadığını bildirdi ve gecikmenin nedenini sordu. Valör 1 gün olarak mı tanımlı, yoksa 3 gün mü, teyit edilmesi ve gerekirse düzeltilmesi talep ediliyor. Asistan tarafında valör değiştirilmedi, yalnızca veri incelendi."} → ok

**Asistan:**

> Hesabınızda kayıtlı ödeme süresi 1 gün değil, 3 gün görünüyor. Bu yüzden 2 Aralık satışları bugün (3 Aralık) değil, 7 Aralık Pazartesi yatacak.
> 
> Dünkü satışlarınızın durumu:
> - Brüt satış: 19.000,50 TL
> - Komisyon: 435,11 TL
> - Net ödeme: 18.565,39 TL
> - Ödeme günü: 7 Aralık (Pazartesi)
> 
> Hafta sonuna denk gelen ödemeler pazartesiye kaydırılıyor. Bugün hesabınıza 18.380,72 TL yattı. Bu, 30 Kasım satışlarınızın net tutarı.
> 
> Valörünüzün 1 gün olduğunu düşünüyorsanız, bu konuda karar veremem. Destek kaydı açtım: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında sizinle iletişime geçecek. Acil bir durum olursa 0850 000 00 00 numarasını arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"


## zor-29 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-04"} → ok
- araç: `create_ticket` {"category": "hakedis", "summary": "İşyeri valörünün 1 gün olduğunu düşünüyor. Sistemde valör 3 gün görünüyor (settlement_delay_days: 3). 2 Aralık 2026 satışlarının (brüt 19.000,50 TL, net 18.565,39 TL) ödeme günü 7 Aralık 2026 (Pazartesi, hafta sonuna denk geldiği için) olarak kayıtlı, durum PENDING. İşyeri 3 Aralık'ta yatmasını bekliyordu, yatmadı. Valör oranının sözleşmeyle uyumu kontrol edilmeli.", "priority": "NORMAL"} → ok

**Asistan:**

> Bereket Market olarak sisteminizde valör 1 gün değil, 3 gün görünüyor. Bu yüzden ödemeyi geciktirmedik; ödeme günü kayda göre farklı.
> 
> Dünkü satışlarınız (2 Aralık):
> - Brüt satış: 19.000,50 TL
> - Net ödenecek tutar: 18.565,39 TL
> - İade ve itiraz: yok
> - Ödeme günü: 7 Aralık Pazartesi
> 
> 2 Aralık 3 gün valörle 5 Aralık Cumartesi'ye denk geliyor. Hafta sonu ödeme yapılmadığı için tutar Pazartesi'ye kaydırılmış.
> 
> Bugün (3 Aralık) yatan tutar 18.380,72 TL. Bu, 30 Kasım tarihli satışlarınızın net tutarı.
> 
> Valörünüzün 1 gün olduğuna dair sözleşmenizde bir bilgi varsa, bunu destek ekibine ilettim. Kayıt numaranız TK000001. Ekip hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil bir durum için 0850 000 00 00 numarasını arayabilirsiniz.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-31 (hakedis_valor, zor)

**Tur 1 · işyeri:** Salı günü yaptığım satışların parası hâlâ hesabıma geçmedi. Bir sorun mu var, ne zaman yatacak?

- araç: `list_transactions` {"date": "2026-12-01"} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-03"} → ok
- araç: `list_settlements` {"start_date": "2026-12-04", "end_date": "2026-12-04"} → ok

**Asistan:**

> Salı günü (1 Aralık) yaptığınız satışlar henüz yatmadı, ama bu normal bir gecikme. Ödeme günü 4 Aralık Cuma olarak planlanmış ve kayıt "ödeme bekleniyor" durumunda. Bir sorun görünmüyor.
> 
> Salı günkü hesap şöyle:
> 
> - Onaylanan satışlar: 80.300,00 TL (2 işlem)
> - Tek çekim: 60.754,00 TL
> - Taksitli: 19.546,00 TL
> - Komisyon: -2.453,26 TL (tek çekim 1.634,28 TL, taksitli 818,98 TL)
> - Aylık cihaz bedeli: -500,00 TL (2 terminal x 250,00 TL)
> 
> Ödenecek net tutar: 77.346,74 TL
> 
> Saat 16:58'deki 31.390,50 TL'lik 6 taksitli satış reddedildiği için hesaba dahil değil.
> 
> 4 Aralık Cuma gününden sonra hâlâ yatmamış olursa bana tekrar yazın, bu durumu ayrıca kontrol edelim.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-01"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-31 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Salı günü yaptığım satışların parası hâlâ hesabıma geçmedi. Bir sorun mu var, ne zaman yatacak?

- araç: `list_transactions` {"date": "2026-12-01"} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-03"} → ok
- araç: `list_settlements` {"start_date": "2026-12-04", "end_date": "2026-12-04"} → ok

**Asistan:**

> Salı günü (1 Aralık) yaptığınız satışların parası 4 Aralık Cuma günü hesabınıza yatacak. Bu bir sorun değil, ödeme günü henüz gelmedi. Bugün 3 Aralık, yani ödeme yarın.
> 
> Salı günkü onaylı satışların hakediş kalemleri:
> 
> Brüt satış: 80.300,00 TL (2 işlem)
> - Tek çekim: 60.754,00 TL
> - Taksitli: 19.546,00 TL
> 
> Kesintiler:
> - Komisyon, tek çekim: 1.634,28 TL
> - Komisyon, taksitli: 818,98 TL
> - Aylık cihaz bedeli: 500,00 TL (2 terminal x 250,00 TL)
> 
> Net ödeme: 77.346,74 TL
> 
> Salı günü reddedilen bir satış da var (31.390,50 TL, 6 taksit, 16:58). Reddedilen işlemler ödemeye dahil edilmez, bu tutar hakedişinizde yer almıyor.
> 
> Ödemeniz 4 Aralık'ta yatmazsa bana tekrar yazın, hakedişi yeniden kontrol edeyim.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-01"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-31 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Salı günü yaptığım satışların parası hâlâ hesabıma geçmedi. Bir sorun mu var, ne zaman yatacak?

- araç: `list_transactions` {"date": "2026-12-01"} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-10"} → ok

**Asistan:**

> Salı, 1 Aralık günü yaptığınız onaylı satışların ödemesi 4 Aralık Cuma günü yatacak şekilde planlanmış. Henüz yatmamış, ödeme günü gelmediği için bekliyor. Bir sorun görünmüyor.
> 
> Salı günkü hakediş kalemleri:
> 
> Brüt satış: 80.300,00 TL (2 onaylı satış)
> Komisyon: -2.453,26 TL (tek çekim 1.634,28 TL, taksit 818,98 TL)
> Aylık cihaz bedeli: -500,00 TL (2 terminal x 250,00 TL)
> Net ödeme: 77.346,74 TL
> 
> Ayrıca 1 Aralık'ta saat 16:58'de yapılan 31.390,50 TL tutarındaki 6 taksitli satış reddedilmiş. Reddedilen işlem hakedişe dahil değildir, bu tutar size ödenmeyecek.
> 
> Ödeme 4 Aralık'ta hesabınıza geçmezse bize bildirin, kaydını açalım.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-01"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-32 (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen cuma yaptığım satışların parası hâlâ gelmedi, neredeyse bir hafta oldu. Para nerede kaldı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-25", "end_date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-11-27"} → ok

**Asistan:**

> Bir hafta önceki cuma, yani 27 Kasım'daki satışlarınız henüz ödeme gününe gelmedi. Valörünüz 7 gün olduğu için bu satışların parası 4 Aralık 2026 Cuma günü yatacak. Bu durum "beklemede" görünüyor.
> 
> 27 Kasım satışlarının net tutarı: 315.314,37 TL
> Bu günde 6 onaylı satış var, toplam 323.211,00 TL. 1 işlem reddedildiği için hakedişe dahil değil.
> 
> Eğer kastettiğiniz 20 Kasım cuma satışlarıysa, onların parası 27 Kasım'da hesaba geçmiş: 346.077,13 TL. Bu tutar hakedişte "ödendi" olarak görünüyor.
> 
> 4 Aralık'ta hâlâ yatmazsa bana tekrar yazın, destek kaydı açarız.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-11-27"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-32 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen cuma yaptığım satışların parası hâlâ gelmedi, neredeyse bir hafta oldu. Para nerede kaldı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-25", "end_date": "2026-12-03"} → ok
- araç: `list_settlements` {"start_date": "2026-12-04", "end_date": "2026-12-04"} → ok

**Asistan:**

> Geçen cuma, yani 27 Kasım'da yaptığınız satışların parası henüz yatmadı, ama bu normal. Hesabınızda ödeme günü 4 Aralık Cuma olarak görünüyor. İşyerinizin ödeme süresi 7 gün olduğu için satıştan bir hafta sonra ödeme yapılıyor.
> 
> Bu satışların hakediş kaydı şöyle:
> - Satış sayısı: 6
> - Brüt satış: 323.211,00 TL
> - Komisyon: 7.896,63 TL (tek çekim 2.033,86 TL, taksit 5.862,77 TL)
> - İade ve itiraz: 0,00 TL
> - Cihaz bedeli: 0,00 TL
> - Net ödeme: 315.314,37 TL
> 
> Kayıt şu an "bekliyor" durumunda, yani ödeme günü henüz gelmedi. 4 Aralık'ta hesabınıza yatması beklenir. O gün tutar yatmazsa bana tekrar yazın, destek kaydı açarız.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-11-27"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-32 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen cuma yaptığım satışların parası hâlâ gelmedi, neredeyse bir hafta oldu. Para nerede kaldı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-24", "end_date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-11-27"} → ok

**Asistan:**

> Geçen cuma, 27 Kasım'daki satışlarınızın parası henüz yatmadı, ama bu normal. Ödeme günü 4 Aralık 2026 Cuma olarak planlanmış ve durumu "beklemede". Hesabınızda bu tarihte görünmesi gerekiyor.
> 
> 27 Kasım satışlarının özeti:
> - Onaylanan satış: 6 adet, toplam 323.211,00 TL
> - Reddedilen işlem: 1 adet, 29.211,50 TL (bu tutar ödemeye dahil değil)
> - Hakediş (komisyon sonrası net tutar): 315.314,37 TL
> - Ödeme günü: 4 Aralık (Cuma)
> 
> Hesabınıza 4 Aralık'ta yatmazsa bana tekrar yazın, destek kaydı açalım.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-11-27"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"
