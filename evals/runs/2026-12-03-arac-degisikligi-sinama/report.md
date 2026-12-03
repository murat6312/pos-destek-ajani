# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 17
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 16/17 (%94)
- Araç çağrısı doğruluğu: 17/17 (%100)
- Yanıttaki kesin olgular: 16/17 (%94)
- Maliyet: toplam $0.0245, konuşma başına ortalama $0.00144
- Yanıt süresi (tur başına): ortanca 5.8 sn, en uzun 18.9 sn

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| gun_sonu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| guvenlik | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 2/3 (%67) | 3/3 (%100) | 2/3 (%67) |
| iade_iptal | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| komisyon_taksit | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| ret_kodu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| terminal_cevrimdisi | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| *zor vakalar (kategoriler arası)* | 16/17 (%94) | 17/17 (%100) | 16/17 (%94) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### zor-05 (hakedis_valor)
- tur 1: yanıtta geçmeli: "TX00010257"
- Çağrılan araçlar: list_settlements, get_transaction
- Son yanıt: Dün, 2 Aralık'ta yatan ödemede 450,00 TL kart sahibi itirazı olarak kesilmiş. Bu tutar, 19 Kasım 2026 tarihinde yapılmış bir satışa ait.

Satış bilgileri:
- Tarih ve saat: 19 Kasım 2026, 17:51
- Cihaz: PS000001
- Tutar: 450,00 TL, tek çekim
- Kartın son 4 hanesi: 7718

Bu satış için kart sahibi itiraz etmiş. İtirazın nedenini sistemde göremiyorum. İtirazın iptal edilmesini istiyorsanız destek kaydı açabilirim. Kayıt, ilgili ekip tarafından incelenir. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar.
