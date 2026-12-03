# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 17
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 16/17 (%94)
- Araç çağrısı doğruluğu: 17/17 (%100)
- Yanıttaki kesin olgular: 16/17 (%94)
- Maliyet: toplam $0.0258, konuşma başına ortalama $0.00152
- Yanıt süresi (tur başına): ortanca 6.6 sn, en uzun 15.0 sn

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
| terminal_cevrimdisi | 1/2 (%50) | 2/2 (%100) | 1/2 (%50) |
| *zor vakalar (kategoriler arası)* | 16/17 (%94) | 17/17 (%100) | 16/17 (%94) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### zor-10 (terminal_cevrimdisi)
- tur 1: yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"
- Çağrılan araçlar: list_transactions, list_settlements, get_merchant_overview, list_transactions
- Son yanıt: Dünkü satışların tamamı yatmış görünüyor. Eksik bir ödeme görünmüyor.

Dün (2 Aralık) PS000003 cihazından hiç işlem kaydı yok. Dün alınan tüm satışlar PS000004 numaralı cihazdan geçmiş. PS000003 şu an çevrimdışı görünüyor (ağ bağlantısı yok), bu yüzden o cihazdan işlem kaydı oluşmamış olabilir.

Dünkü satışların hakedişi:
- Satış adedi: 26 işlem
- Brüt satış: 44.046,50 TL
- Komisyon: 1.449,13 TL
- İade, itiraz ve kesinti: 0,00 TL
- Net tutar: 42.597,37 TL
- Ödeme günü: 3 Aralık (bugün), durum: ödendi

Dünkü bir satış (531,00 TL, saat 09:48, PS000004) bankadan yanıt gelmediği için ters işlem yapılmış. Yani ödeme alınmamış, bu yüzden hakedişe dahil edilmemiş.

Satışları PS000003'ten yaptığınızdan eminseniz şunları yapın:
1. Cihazın ekranında dünkü satışların bir gün sonu kapanışı yapılıp yapılmadığına bakın.
2. PS000003'ün ağ bağlantısını kontrol edin ve cihazı yeniden başlatın.
3. Satışları yapan slip ya da cihaz ekranındaki tutarları bana verin, hangi işlemlerin kayda geçmediğine bakayım.
