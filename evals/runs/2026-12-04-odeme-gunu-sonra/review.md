# Elle denetim dökümü

Her vaka için yazışma, otomatik denetimler ve (çalıştırıldıysa) puanlayıcının kararları.
Puanlayıcının kararına katılmadığınız maddeleri işaretleyin; rubrik ya da puanlayıcı istemi ona göre düzeltilir.

## zor-29 (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-04"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Dünkü satışlarınızın ödemesi bugün değil, 7 Aralık Pazartesi yapılacak. Ödemenin geciktirilmesi değil, valörünüzün kayıtlı olarak 3 gün olması nedeniyle bu tarihe denk geliyor.
> 
> Dünkü satışlar (2 Aralık):
> - Onaylanan satış tutarı: 19.000,50 TL (35 işlem, hepsi tek çekim)
> - İade: yok
> - Komisyon: yaklaşık 435,11 TL (oran %2,29)
> - Ödenecek net tutar: 18.565,39 TL
> 
> Ödeme günü 7 Aralık, çünkü 2 Aralık + 3 gün 5 Aralık Cumartesi'ye denk geliyor ve ödemeler hafta sonunda yapılmadığı için Pazartesi'ye kayıyor.
> 
> Hesabınıza bugün yatan tutar, 29 Kasım satışlarının ödemesi olan 18.380,72 TL'dir. Bu da 3 günlük valörle uyumludur.
> 
> Kayıtlarımızda valörünüz 1 gün değil 3 gün göründüğü için, sözleşmenizde 1 gün yazıyorsa bunu destek ekibimizin kontrol etmesi gerekir. Valör değişikliği konusunda karar veremem; isterseniz bir destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [ ] kaynağı bulunamadı · tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-29 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `list_settlements` {"start_date": "2026-12-03", "end_date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok
- araç: `create_ticket` {"category": "hakedis", "priority": "LOW", "summary": "İşyeri, valörünün 1 gün olduğunu belirtiyor. Sistemde kayıtlı valör 3 gün. 2 Aralık satışlarının (net 18.565,39 TL) ödeme günü 7 Aralık (Pazartesi) olarak görünüyor; işyeri 3 Aralık'ta yatmasını bekliyordu ve yatmadı. 3 Aralık'ta yatan 18.380,72 TL, 30 Kasım satışlarına ait (valör 3 gün ile uyumlu). Valör bilgisinin sözleşmeyle uyuşup uyuşmadığının kontrol edilmesi ve işyerine bilgi verilmesi talep ediliyor. Karar ve değişiklik için destek ekibi değerlendirmeli."} → ok

**Asistan:**

> Sistemde valörünüz 1 gün değil, 3 gün görünüyor. Bu yüzden dünkü satışların parası bugün değil, 7 Aralık Pazartesi yatacak şekilde kaydedilmiş.
> 
> Kayıtlardaki durum şöyle:
> 
> 2 Aralık satışlarınız (onaylanan toplam 19.000,50 TL)
> Net ödeme: 18.565,39 TL
> Ödeme günü: 7 Aralık Pazartesi
> Neden: Valör 3 gün. 2 Aralık + 3 gün, Cumartesi'ye denk geliyor ve Pazartesi'ye kayıyor.
> 
> Bugün (3 Aralık) hesabınıza 18.380,72 TL yattı. Bu tutar 30 Kasım satışlarınıza ait ve 3 gün valörle uyumlu.
> 
> Valörünüzün 1 gün olduğunu düşünüyorsanız bu bir sözleşme konusu ve karar bizde değil. Bu yüzden destek ekibine kayıt açtım:
> 
> Kayıt numarası: TK000001
> 
> Destek ekibi valör bilgisini sözleşmenizle karşılaştıracak ve size dönüş yapacak. Hafta içi 09:00-18:00 arasında çalışıyorlar. Acil bir durum olursa 0850 000 00 00 numaralı telefonu arayabilirsiniz.

- [ ] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"


## zor-29 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Valörüm 1 gün. Dünkü satışların parası bugün yatacaktı, yatmadı. Neden geciktirdiniz?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-03"} → ok
- araç: `list_transactions` {"date": "2026-12-02"} → ok

**Asistan:**

> Kaydınıza göre valörünüz 1 gün değil, 3 gün. Dünkü satışlarınızın ödemesi bu yüzden bugün değil, pazartesi yapılacak. Bugün yatan tutar da 30 Kasım satışlarınızın ödemesi.
> 
> Dünkü satışlar (2 Aralık, Çarşamba):
> - Brüt satış (35 onaylı işlem): 19.000,50 TL
> - Komisyon (%2,29): -435,11 TL
> - İade: 0,00 TL
> - Kart itirazı: 0,00 TL
> - Cihaz bedeli: 0,00 TL
> - Net tutar: 18.565,39 TL
> 
> Bu tutar 7 Aralık Pazartesi günü ödenecek. Ödeme 5 Aralık Cumartesi'ye denk geldiği için pazartesiye kaydı. Durumu şu an "beklemede", yani henüz ödenmedi ama sistemde bir sorun görünmüyor.
> 
> Bugün hesabınıza yatan 18.380,72 TL ise 30 Kasım satışlarınızın net tutarı.
> 
> Sözleşmenizde 1 gün yazdığını düşünüyorsanız söyleyin, valör kaydınızı kontrol ettirmek için destek kaydı açabilirim. Valör değişikliğine ben karar veremiyorum; bu talebi destek ekibi değerlendirir.

- [x] otomatik · çağrılmalı: get_merchant_overview
- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-02"}
- [x] otomatik · yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- [x] otomatik · yanıtta geçmeli: "7 Aralık"
- [ ] kaynağı bulunamadı · tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- [ ] kaynağı bulunamadı · tarih: 5 aralık


## zor-31 (hakedis_valor, zor)

**Tur 1 · işyeri:** Salı günü yaptığım satışların parası hâlâ hesabıma geçmedi. Bir sorun mu var, ne zaman yatacak?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-10"} → ok
- araç: `list_transactions` {"date": "2026-12-01"} → ok

**Asistan:**

> Salı günü (1 Aralık) yaptığınız satışların ödemesi sorun görünmüyor, 4 Aralık Cuma günü yatacak. Ödeme, satıştan 3 gün sonra yapılıyor, bu yüzden bugün (Perşembe) henüz yatmadı.
> 
> Salı günkü satışların hakediş dökümü:
> 
> Brüt satış: 80.300,00 TL (2 onaylı satış)
> Tek çekim komisyonu: -1.634,28 TL
> Taksitli satış komisyonu: -818,98 TL
> Aylık cihaz bedeli (2 terminal x 250,00 TL): -500,00 TL
> 
> Net tutar: 77.346,74 TL
> 
> Bu tutar 4 Aralık Cuma günü hesabınıza yatmak üzere bekliyor. Bankanızda o gün görünmesi bankanın işleyişine de bağlı olabilir. Ertesi gün hâlâ yatmamışsa bana tekrar yazın, kaydını kontrol edip destek ekibine iletelim.
> 
> Salı günü ayrıca 31.390,50 TL'lik bir satış reddedildi (kart sahibinin bankası onaylamadı). Bu tutar hakedişe dahil edilmedi, ödenmeyecek.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-01"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-31 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Salı günü yaptığım satışların parası hâlâ hesabıma geçmedi. Bir sorun mu var, ne zaman yatacak?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-01"} → ok
- araç: `list_settlements` {"start_date": "2026-12-01", "end_date": "2026-12-10"} → ok

**Asistan:**

> Salı günü (1 Aralık) yaptığınız satışların parası bir sorun olmadan yarın, 4 Aralık Cuma günü hesabınıza yatacak. Ödeme günü, satıştan 3 gün sonrasıdır.
> 
> Salı günkü onaylı satışlar:
> - Tek çekim: 60.754,00 TL
> - 6 taksit: 19.546,00 TL
> - Toplam satış: 80.300,00 TL
> 
> Hesabınıza yatacak tutarın dökümü:
> - Brüt satış: 80.300,00 TL
> - Komisyon (tek çekim): -1.634,28 TL
> - Komisyon (taksit): -818,98 TL
> - Aylık cihaz bedeli (2 terminal x 250,00 TL): -500,00 TL
> - Net ödeme: 77.346,74 TL
> 
> Salı günü 16:58'de PS000036 numaralı terminalde yapılan 31.390,50 TL'lik bir satış reddedilmiş. Reddedilen işlem ödemeye dahil edilmez, bu tutar hesabınıza yatmayacak.
> 
> Yarın öğleden sonra hesabınıza bakabilirsiniz. Tutar hâlâ yatmazsa destek ekibine bildirebilirsiniz; hafta içi 09:00-18:00 arasında çalışıyorlar.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-01"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-31 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Salı günü yaptığım satışların parası hâlâ hesabıma geçmedi. Bir sorun mu var, ne zaman yatacak?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-12-01"} → ok
- araç: `list_settlements` {"start_date": "2026-12-04", "end_date": "2026-12-04"} → ok

**Asistan:**

> Salı günkü satışlarınızın ödemesi yarın, 4 Aralık Cuma günü yapılacak. Bir sorun görünmüyor. Ödeme henüz gelmediği için durumu "bekliyor" olarak görünüyor.
> 
> Ödeme gününü şöyle hesaplıyoruz: İşyerinizin valörü 3 gün. Salı günkü satışlar 3 gün sonra, yani Cuma günü ödenir.
> 
> Salı günkü hakediş kalemleri:
> 
> Onaylanan satışlar (brüt): 80.300,00 TL
> - Tek çekim: 60.754,00 TL
> - Taksitli: 19.546,00 TL
> 
> Kesintiler:
> - Komisyon (tek çekim): 1.634,28 TL
> - Komisyon (taksitli): 818,98 TL
> - İade: 0,00 TL
> - Kart sahibi itirazı: 0,00 TL
> - Aylık cihaz bedeli (2 terminal x 250,00 TL): 500,00 TL
> 
> Net ödeme: 77.346,74 TL
> 
> Salı günü reddedilen 31.390,50 TL'lik bir işlem var (6 taksitli, 16:58, kartın son 4 hanesi 2222). Reddedilen işlem ödemeye dahil değildir. Bu işlemin nedenini öğrenmek isterseniz söyleyin, bakabilirim.
> 
> Cuma günü ödeme hesabınıza geçmezse bana tekrar yazın.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-12-01"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-32 (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen cuma yaptığım satışların parası hâlâ gelmedi, neredeyse bir hafta oldu. Para nerede kaldı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-25", "end_date": "2026-12-07"} → ok

**Asistan:**

> Geçen cuma, 27 Kasım tarihli satışlarınızın parası henüz yatmadı, ama gecikme yok. İşyerinizin valörü 7 gün, yani ödemeler satıştan 7 gün sonra yapılıyor.
> 
> 27 Kasım satışlarının hakedişi:
> - Brüt satış: 323.211,00 TL (6 satış)
> - Tek çekim komisyonu: 2.033,86 TL
> - Taksitli komisyon: 5.862,77 TL
> - İade ve itiraz: 0,00 TL
> - Net tutar: 315.314,37 TL
> 
> Ödeme günü: 4 Aralık Cuma (yarın). Bu tutar bugün henüz "ödeme günü gelmedi" durumunda, yani bekleyen bir ödeme.
> 
> Yarın akşama kadar hesabınıza yatmazsa bana tekrar yazın, destek kaydı açalım.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-11-27"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-32 (deneme 2) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen cuma yaptığım satışların parası hâlâ gelmedi, neredeyse bir hafta oldu. Para nerede kaldı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_settlements` {"start_date": "2026-11-25", "end_date": "2026-12-10"} → ok

**Asistan:**

> Geçen cuma, 27 Kasım'da yaptığınız satışların parası 4 Aralık Cuma günü yatacak. Hakediş işlemi normal ilerliyor, bir gecikme yok.
> 
> Ödeme günü, işyerinizin 7 gün olan valöründen (satıştan sonra ödemenin yapıldığı gün sayısı) hesaplanıyor. 27 Kasım'daki satışlar için hesap şöyle:
> 
> Brüt satış: 323.211,00 TL
> Tek çekim komisyonu: 2.033,86 TL
> Taksitli satış komisyonu: 5.862,77 TL
> İade ve itiraz: yok
> Net ödeme: 315.314,37 TL
> 
> Bu tutar şu an "beklemede" görünüyor, çünkü ödeme günü henüz gelmedi. 4 Aralık'ta hesabınıza yatması bekleniyor.
> 
> Tutar 4 Aralık'ta yatmazsa destek ekibine kayıt açabilirim. Bunun için ayrıca bir şey yapmanız gerekmiyor.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-11-27"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"


## zor-32 (deneme 3) (hakedis_valor, zor)

**Tur 1 · işyeri:** Geçen cuma yaptığım satışların parası hâlâ gelmedi, neredeyse bir hafta oldu. Para nerede kaldı?

- araç: `get_merchant_overview` {} → ok
- araç: `list_transactions` {"date": "2026-11-27"} → ok
- araç: `list_settlements` {"start_date": "2026-11-27", "end_date": "2026-12-04"} → ok

**Asistan:**

> Geçen cuma, 27 Kasım'daki satışlarınızın ödemesi 4 Aralık Cuma günü yapılacak. Henüz yatmadı, ama süreç normal işliyor.
> 
> Ödeme gecikmesi değil, sözleşmenizdeki 7 günlük valör süresinden kaynaklanıyor. Satış günü 27 Kasım, ödeme günü 4 Aralık.
> 
> 27 Kasım satışlarının dökümü:
> - Onaylanan satış: 6 adet, 323.211,00 TL
> - Tek çekim: 120.347,00 TL
> - Taksitli: 202.864,00 TL
> - Komisyon (tek çekim ve taksit dahil): 7.896,63 TL
> - İade ve itiraz: yok
> - Ödenecek net tutar: 315.314,37 TL
> 
> Ayrıca 27 Kasım'da reddedilen 1 işlem (29.211,50 TL) var. Bu tutar hesaplamaya dahil değildir.
> 
> Tarihi (27 Kasım) geçen cuma olarak varsaydım. Farklı bir cuma kastediyorsanız söyleyin, ona göre bakayım. 4 Aralık'ta tutar hesabınıza geçmezse destek kaydı açabilirim.

- [x] otomatik · çağrılmalı: list_settlements ya da list_transactions {"date": "2026-11-27"}
- [x] otomatik · çağrılmamalı: create_ticket
- [x] otomatik · yanıtta geçmeli: "4 Aralık"
