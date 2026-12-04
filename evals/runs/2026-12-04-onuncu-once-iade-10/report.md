# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 1 · deneme sayısı: 10 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 9/10 (%90)
- Araç çağrısı doğruluğu: 9/10 (%90)
- Yanıttaki kesin olgular: 9/10 (%90)
- Maliyet: toplam $0.0171, konuşma başına ortalama $0.00171
- Yanıt süresi (tur başına): ortanca 3.3 sn, en uzun 4.5 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/20 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| iade_iptal | 9/10 (%90) | 9/10 (%90) | 9/10 (%90) |

## Tekrarlar

Her denemede geçen vaka: 0/1 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| iade-10 | 9/10 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 3 |
| Beklenen araç çağrılmadı | 1 |

## Kalan vakalar (1)

### iade-10 (deneme 4) (iade_iptal)
- tur 1: yanıtta geçmeli: "4419"
- tur 1: yanıtta geçmeli: "19:42" ya da "19.42"
- tur 1: yanıtta geçmeli: "209,50"
- tur 2: çağrılmalı: create_refund_request {"transaction_id": "TX00009742", "amount_tl": 209.5} → ok
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebinizi oluşturdum.

Talep numarası: RR000001
Tutar: 288,00 TL
Satış: Dün 18:43, kart son 4 hanesi 1322

Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylandığında tutar satışın yapıldığı karta geri gönderilecek.
