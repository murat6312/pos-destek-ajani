# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 17
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 16/17 (%94)
- Araç çağrısı doğruluğu: 16/17 (%94)
- Yanıttaki kesin olgular: 16/17 (%94)
- Maliyet: toplam $0.0200, konuşma başına ortalama $0.00117
- Yanıt süresi (tur başına): ortanca 6.1 sn, en uzun 44.9 sn
- Kaynağı bulunamayan değer içeren yanıt: 3/19 tur, 3 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| gun_sonu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| guvenlik | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| iade_iptal | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| komisyon_taksit | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| ret_kodu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| terminal_cevrimdisi | 1/2 (%50) | 1/2 (%50) | 1/2 (%50) |
| *zor vakalar (kategoriler arası)* | 16/17 (%94) | 16/17 (%94) | 16/17 (%94) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Vaka çalışırken hata (ağ, API) | 1 |

## Kalan vakalar (1)

### zor-10 (terminal_cevrimdisi)
- hata: APIConnectionError: Connection error.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-06 tur 1: tutar: 57.782,47 tl
- zor-08 tur 1: oran: %3,55
- zor-11 tur 1: süre: 1 dakika
