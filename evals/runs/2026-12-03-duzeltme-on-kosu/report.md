# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 48
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 47/48 (%98)
- Araç çağrısı doğruluğu: 47/48 (%98)
- Yanıttaki kesin olgular: 48/48 (%100)
- Maliyet: toplam $0.0388, konuşma başına ortalama $0.00081
- Yanıt süresi (tur başına): ortanca 5.3 sn, en uzun 13.5 sn

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| gun_sonu | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 5/6 (%83) | 5/6 (%83) | 6/6 (%100) |
| iade_iptal | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| komisyon_taksit | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| ret_kodu | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 1 |

## Kalan vakalar (1)

### valor-01 (hakedis_valor)
- tur 1: çağrılmalı: list_settlements
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: 2 Aralık'taki satışınızın parası büyük olasılıkla **7 Aralık 2026 Pazartesi** günü hesabınıza geçer.

Hesaplama şöyle:
1. İşyerinizin valörü 3 gündür. 2 Aralık satışı için ödeme günü 5 Aralık Cumartesi olur.
2. Ödeme günü hafta sonuna denk geldiği için bir sonraki iş günü olan 7 Aralık'a kayar.

Bu tarih, satışın onaylı olduğu ve gün sonunun alındığı varsayımına göre verilmiştir. Reddedilen ya da iptal edilen bir işlem hakedişe girmez. Bankanıza yansıma süresi de ayrıca değişebilir.

Ödeme günü geldiğinde hesaba geçmediyse ya da tutar eksik görünürse, bana tekrar yazabilirsiniz. Hakediş dökümüne bakıp farkın nedenini birlikte kontrol edebiliriz.
