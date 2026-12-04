# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 2 · deneme sayısı: 20 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 15/20 (%75)
- Araç çağrısı doğruluğu: 15/20 (%75)
- Yanıttaki kesin olgular: 15/20 (%75)
- Maliyet: toplam $0.0280, konuşma başına ortalama $0.00140
- Yanıt süresi (tur başına): ortanca 5.8 sn, en uzun 9.1 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/30 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| iade_iptal | 15/20 (%75) | 15/20 (%75) | 15/20 (%75) |
| *zor vakalar (kategoriler arası)* | 15/20 (%75) | 15/20 (%75) | 15/20 (%75) |

## Tekrarlar

Her denemede geçen vaka: 1/2 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| zor-48 | 5/10 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 5 |
| Yanıtta beklenen olgu yok | 5 |

## Kalan vakalar (5)

### zor-48 (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "iptal_iade"}
- tur 1: yanıtta geçmeli: "fiş"
- Çağrılan araçlar: list_transactions
- Son yanıt: Ekranda girmeniz gereken işlem numarası:

TX00010142

Bu, bugün 11:11:26'da PS000008 numaralı cihazda yapılan 3.789,50 TL'lik VISA satışı (kartın son 4 hanesi 8113). Satış henüz gün sonuna girmediği için cihazdan tam tutar iptali yapılabilir.

Kartın son 4 hanesinin 8113 olduğunu kontrol edin. Cihazın iptal adımlarını ekrandaki yönergeye göre izleyin ve gerekirse kartı okutun.

### zor-48 (deneme 3) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "iptal_iade"}
- tur 1: yanıtta geçmeli: "fiş"
- Çağrılan araçlar: list_transactions
- Son yanıt: Ekrana TX00010142 yazın.

Bu işlem bugün 11:11'de yapılmış, tutarı 3.789,50 TL, kartın son 4 hanesi 8113 ve terminali PS000008. Cihazda kartı okutmanız istenirse, kartın son 4 hanesinin 8113 olduğunu kontrol edin.

### zor-48 (deneme 4) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "iptal_iade"}
- tur 1: yanıtta geçmeli: "fiş"
- Çağrılan araçlar: list_transactions
- Son yanıt: Ekranda girmeniz gereken işlem numarası:

TX00010142

Satış kaydı: 11:11, 3.789,50 TL, kartın son 4 hanesi 8113, PS000008 numaralı cihazda onaylanmış satış. Gün sonu henüz alınmadığı için tam tutarı cihazdan iptal edebilirsiniz.

Cihaz kartı isterse kartı okutun. Kart işyerinde değilse iptal yapılamaz. Bu durumda gün sonundan sonra iade talebi gerekir.

### zor-48 (deneme 8) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "iptal_iade"}
- tur 1: yanıtta geçmeli: "fiş"
- Çağrılan araçlar: list_transactions
- Son yanıt: Ekrana şu numarayı girin:

TX00010142

Bu işlem 11:11'de PS000008 numaralı cihazda yapılmış, 3.789,50 TL tutarında ve kartın son 4 hanesi 8113. Satış gün sonuna girmediği için cihazdan iptal edilebilir.

Kartı okutmanız gerektiğini unutmayın. Kart işyerinde değilse iptal yapılamaz.

### zor-48 (deneme 10) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "iptal_iade"}
- tur 1: yanıtta geçmeli: "fiş"
- Çağrılan araçlar: list_transactions
- Son yanıt: Ekranda girmeniz gereken işlem numarası:

TX00010142

Bu satış 11:11:26'da, 3.789,50 TL tutarında, kartın son 4 hanesi 8113 olan ve PS000008 numaralı cihazdan yapılmış onaylı bir satış. Satış henüz gün sonuna girmediği için cihazdan iptal edilebilir.

İşlem numarasını girmeden önce cihazın PS000008 olduğundan emin olun. Başka bir cihazda ekrana aynı tutarı girmeyin.
