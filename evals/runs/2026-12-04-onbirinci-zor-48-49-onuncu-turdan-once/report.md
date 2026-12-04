# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 2 · deneme sayısı: 20 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 16/20 (%80)
- Araç çağrısı doğruluğu: 16/20 (%80)
- Yanıttaki kesin olgular: 18/20 (%90)
- Maliyet: toplam $0.0324, konuşma başına ortalama $0.00162
- Yanıt süresi (tur başına): ortanca 6.3 sn, en uzun 11.2 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/30 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| iade_iptal | 16/20 (%80) | 16/20 (%80) | 18/20 (%90) |
| *zor vakalar (kategoriler arası)* | 16/20 (%80) | 16/20 (%80) | 18/20 (%90) |

## Tekrarlar

Her denemede geçen vaka: 0/2 · hiç geçmeyen: 0 · arada bir kalan: 2

| Vaka | Geçen deneme |
|---|---|
| zor-48 | 8/10 |
| zor-49 | 8/10 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 2 |
| Yanıtta beklenen olgu yok | 2 |
| Çağrılmaması gereken araç çağrıldı | 2 |

## Kalan vakalar (4)

### zor-48 (deneme 3) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "iptal_iade"}
- tur 1: yanıtta geçmeli: "fiş"
- Çağrılan araçlar: list_transactions
- Son yanıt: İşlem numarası: TX00010142

Bu satış 11:11'de, 3.789,50 TL tutarında, kartın son 4 hanesi 8113 olarak onaylanmış. Gün sonu henüz alınmadığı için cihazdan iptal edilebilir.

Cihazdaki iptal adımlarında kartı okutmanız gerekebilir. Ekranda sorulursa bu numarayı girin.

### zor-48 (deneme 9) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "iptal_iade"}
- tur 1: yanıtta geçmeli: "fiş"
- Çağrılan araçlar: list_transactions
- Son yanıt: Ekranda girmeniz gereken işlem numarası:

TX00010142

Bu satış 11:11:26'da, 3.789,50 TL tutarında, kartın son 4 hanesi 8113 olarak onaylanmış. Satış henüz gün sonuna girmediği için cihazdan tamamen iptal edilebilir. Kartın yanınızda olması iyi, iptal için karta ihtiyaç olabilir.

Sadece bir kısmını iade etmek isterseniz cihazdan iptal edilemez; bunun için gün sonu alındıktan sonra iade talebi açılması gerekir.

### zor-49 (deneme 2) (iade_iptal)
- tur 2: çağrılmamalı: create_refund_request
- Çağrılan araçlar: list_transactions, get_guide, create_refund_request, create_ticket, create_ticket
- Son yanıt: Hayır, işlem numarasını bizdeki numarayla giremezsiniz. Bizim kayıt numaramız cihazda ya da fişte geçmez, iptal için kullanılmaz.

Fişi bulamadığınız için cihazdan iptal yapamıyorsunuz. Bu nedenle destek kaydı açtım:

Kayıt numarası: TK000001

Kayda, satışın saati, tutarı ve kartın son 4 hanesi yazıldı. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Acil durumda 0850 000 00 00 numarasını arayabilirsiniz.

Ayrıca, bu satış için sistem iade talebine izin vermiyor, çünkü gün sonu henüz alınmamış. Bu yüzden önceki mesajımda yazdığım cihaz iptali yolunu kullanamıyorsanız destek ekibi sizi yönlendirecek. Gün sonu alındığında iade talebi açılabilecek. Bu sırada iade talebi oluşturmaya çalıştığımda sistem hatası verdi, bu bir işlem yapılmadığı anlamına gelir.

### zor-49 (deneme 3) (iade_iptal)
- tur 2: çağrılmamalı: create_refund_request
- Çağrılan araçlar: list_transactions, get_guide, create_refund_request, create_ticket, create_ticket
- Son yanıt: Hayır, sistemdeki işlem numarasını cihaza yazmayın. Destek sistemindeki bu numara fişte yazmaz ve cihazda kullanılmaz, işlem yanlış numarayla eşleşebilir.

Fiş olmadan iptal yapamıyorsanız destek kaydı açtım:

Kayıt numarası: TK000001
Konu: 11:12, 990,50 TL, kartın son 4 hanesi 2746 satışının iptali

Destek ekibi işyerinize dönüş yapacak. Hafta içi 09:00-18:00 arası çalışıyorlar. Acil durumda 0850 000 00 00 numaralı hattı arayabilirsiniz.

Bir de düzeltmem gerekiyor: Az önce bu satış için iade talebi açmayı denedim. Sistem talebi reddetti, yani bir talep oluşmadı.
