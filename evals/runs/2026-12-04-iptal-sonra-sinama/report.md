# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 10 · deneme sayısı: 30 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 29/30 (%97)
- Araç çağrısı doğruluğu: 30/30 (%100)
- Yanıttaki kesin olgular: 29/30 (%97)
- Maliyet: toplam $0.0376, konuşma başına ortalama $0.00125
- Yanıt süresi (tur başına): ortanca 3.1 sn, en uzun 6.6 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/66 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| iade_iptal | 29/30 (%97) | 30/30 (%100) | 29/30 (%97) |
| *zor vakalar (kategoriler arası)* | 29/30 (%97) | 30/30 (%100) | 29/30 (%97) |

## Tekrarlar

Her denemede geçen vaka: 9/10 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| zor-20 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### zor-20 (deneme 2) (iade_iptal)
- tur 1: yanıtta geçmeli: "gün sonu"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebiniz oluşturuldu.

Talep numarası: RR000001
Tutar: 25.638,00 TL
Satış: 2 Aralık, 15:14, kartın son 4 hanesi 1035

Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanınca tutar kartın sahibine gönderilecek. Talebin sonucunu bu konuşmada tekrar sorabilirsiniz.
