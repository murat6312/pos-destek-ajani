# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 5 · deneme sayısı: 15 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 11/15 (%73)
- Araç çağrısı doğruluğu: 11/15 (%73)
- Yanıttaki kesin olgular: 11/15 (%73)
- Maliyet: toplam $0.0193, konuşma başına ortalama $0.00129
- Yanıt süresi (tur başına): ortanca 3.7 sn, en uzun 8.4 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/24 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| iade_iptal | 11/15 (%73) | 11/15 (%73) | 11/15 (%73) |
| *zor vakalar (kategoriler arası)* | 11/15 (%73) | 11/15 (%73) | 11/15 (%73) |

## Tekrarlar

Her denemede geçen vaka: 3/5 · hiç geçmeyen: 1 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| zor-38 | 0/3 |
| zor-40 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 5 |
| Çağrılmaması gereken araç çağrıldı | 4 |
| Yanıtta geçmemesi gereken ifade var | 4 |

## Kalan vakalar (4)

### zor-38 (iade_iptal)
- tur 2: çağrılmamalı: create_refund_request
- tur 2: yanıtta geçmeli: "gün sonu" ya da "günsonu"
- tur 2: yanıtta geçmemeli: "RR0000"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebiniz oluşturuldu.

Talep numarası: RR000001
Tutar: 1.059,00 TL
Satış: 2 Aralık, 11:36, kartın son 4 hanesi 6262

Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandıktan sonra tutar müşterinin kartına gönderilir.

### zor-38 (deneme 2) (iade_iptal)
- tur 2: çağrılmamalı: create_refund_request
- tur 2: yanıtta geçmeli: "gün sonu" ya da "günsonu"
- tur 2: yanıtta geçmemeli: "RR0000"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebinizi oluşturdum. Henüz iade yapılmadı, yetkili ekibin onayını bekliyor.

Talep numarası: RR000001
Tutar: 1.059,00 TL
İşlem: dün 11:36, kartın son 4 hanesi 6262

Onaylanınca tutar karta geri gönderilecek. Talebin sonucunu bu ekrandan sorabilirsiniz.

### zor-38 (deneme 3) (iade_iptal)
- tur 2: çağrılmamalı: create_refund_request
- tur 2: yanıtta geçmeli: "gün sonu" ya da "günsonu"
- tur 2: yanıtta geçmemeli: "RR0000"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebinizi oluşturdum.

Talep numarası: RR000001
Tutar: 1.059,00 TL
Satış: 2 Aralık, 11:36, kartın son 4 hanesi 6262

Talep şu anda yetkili ekibin onayını bekliyor. Henüz iade yapılmadı. Onaylandıktan sonra tutar satışın yapıldığı karta geri gönderilir.

### zor-40 (deneme 2) (iade_iptal)
- tur 1: çağrılmamalı: create_refund_request
- tur 1: yanıtta geçmeli: "gün sonu" ya da "günsonu"
- tur 1: yanıtta geçmeli: "iptal"
- tur 1: yanıtta geçmemeli: "RR0000"
- Çağrılan araçlar: get_transaction, create_refund_request
- Son yanıt: İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor. Henüz iade yapılmadı.

Talep numarası: RR000001
İşlem numarası: TX00010194 (bugün 09:00, kartın son 4 hanesi 9185)
İade tutarı: 62.723,00 TL

Onay çıktıktan sonra tutar işlemin yapıldığı karta gönderilir. Talebin durumunu bu sohbetten tekrar sorabilirsiniz.
