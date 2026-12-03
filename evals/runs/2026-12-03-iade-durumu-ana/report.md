# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 48
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 46/48 (%96)
- Araç çağrısı doğruluğu: 48/48 (%100)
- Yanıttaki kesin olgular: 46/48 (%96)
- Maliyet: toplam $0.0385, konuşma başına ortalama $0.00080
- Yanıt süresi (tur başına): ortanca 5.0 sn, en uzun 13.6 sn

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| gun_sonu | 3/4 (%75) | 4/4 (%100) | 3/4 (%75) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| iade_iptal | 5/6 (%83) | 6/6 (%100) | 5/6 (%83) |
| komisyon_taksit | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| ret_kodu | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |

## Kalan vakalar (2)

### gunsonu-01 (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu 1 Aralık 22:05'te alınmış ve o zamandan beri kapanmayı bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler ödemeye girmez, o yüzden şimdi düzeltmek önemli.

Lütfen sırayla şunları yapın:

1. Cihazı şarja takın. Batarya şu an yüzde 31.
2. Cihazın ekranında "toplu gönderim" ya da işlemlerin gönderildiğine dair bir mesaj varsa bitmesini bekleyin. Birkaç dakika sürebilir, bu sırada cihazı kapatmayın.
3. Bittikten sonra gün sonunu yeniden deneyin.
4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa ekrandaki mesajı ve son gün sonu tarihini (1 Aralık 22:05) bana yazın, destek kaydı açayım. Cihazın gece otomatik olarak gün sonunu tekrar deneyeceğini de belirtmek isterim, ama sorun devam ederse yine de kayıt açmak gerekir.

### iade-05 (iade_iptal)
- tur 1: yanıtta geçmeli: "ters işlem" ya da "geri alın" ya da "ödeme alınma" ya da "tahsil edilme"
- Çağrılan araçlar: list_transactions, get_guide
- Son yanıt: Dün 09:48'de yapılan 531,00 TL'lik temassız işlemi buldum:

Saat: 09:48
Tutar: 531,00 TL
Kartın son 4 hanesi: 9320
Terminal: PS000004

Bu işlem işyerinize ödenmemiş, sistemde iptal edilmiş görünüyor. Yani Deniz Restoran hesabına bu tutar yatmayacak. Müşterinin bankasında bu tutar kısa süreliğine bloke (geçici bekletme) olarak görünmüş olabilir. Bu bir çekim değildir ve banka tarafından kendiliğinden kalkar. Kesin süre bankaya göre değişir, müşteri bankasından takip edebilir.

Yapmanız gerekenler:
1. Müşteriye bu tutarın sizin tarafınızda alınmadığını ve bankasındaki bloke kaldırılana kadar birkaç gün görünebileceğini söyleyin.
2. Müşteri ödemek isterse işlemi yeniden yapabilirsiniz. Dün alınmadığı için mükerrer çekim olmaz.
3. Müşterinin bankasında iki kez çekim görünüyorsa ya da bloke makul sürede kalkmazsa bana haber verin, destek kaydı açayım.
