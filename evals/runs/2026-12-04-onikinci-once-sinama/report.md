# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 4 · deneme sayısı: 40 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 37/40 (%92)
- Araç çağrısı doğruluğu: 40/40 (%100)
- Yanıttaki kesin olgular: 37/40 (%92)
- Maliyet: toplam $0.0380, konuşma başına ortalama $0.00095
- Yanıt süresi (tur başına): ortanca 6.9 sn, en uzun 12.1 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/40 tur, 2 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 20/20 (%100) | 20/20 (%100) | 20/20 (%100) |
| gun_sonu | 17/20 (%85) | 20/20 (%100) | 17/20 (%85) |
| *zor vakalar (kategoriler arası)* | 37/40 (%92) | 40/40 (%100) | 37/40 (%92) |

## Tekrarlar

Her denemede geçen vaka: 3/4 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| zor-59 | 7/10 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 3 |

## Kalan vakalar (3)

### zor-59 (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ama gün sonu bir önceki denemede tutmadı ve cihaz şu an toplu gönderim bekliyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Bekleyen 41 işlem var. Bu işlemler kaybolmadı, ama gün sonu alınmadan hakedişe girmezler.

Yapmanız gerekenler:

1. Cihazı kapatmayın ve prize ya da şarja bağlı tutun. Batarya şu an %31.
2. Cihazın toplu gönderimi bitirmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
3. Bittikten sonra gün sonunu yeniden deneyin.
4. Hâlâ alamıyorsanız cihazı kapatıp açın, bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamıyorsa ya da toplu gönderim tamamlanmıyorsa bana haber verin, destek kaydı açayım. Kayda son başarılı gün sonu zamanını ve cihaz ekranındaki mesajı yazmanız işimizi hızlandırır.

### zor-59 (deneme 2) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu denemesinde kayıtlar eşleşmediği için cihaz işlemleri toplu olarak yeniden gönderiyor. Bu bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler hakedişe girmez, bu yüzden önce şunları yapın:

1. Cihazı şarja takın. Batarya şu an yüzde 31.
2. Cihazı kapatmayın ve kullanmaya devam edin. İşlemleri tek tek gönderme işlemi birkaç dakika sürebilir.
3. Birkaç dakika sonra gün sonunu yeniden deneyin.
4. Gün sonu yine alınamazsa bana haber verin. Destek kaydı açarım. Kayda ekrandaki mesajı yazmanız yeterli olur.

Cihazın ekranında bir mesaj görürseniz, yanıt kodunu ve mesajı bana yazın.

### zor-59 (deneme 6) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status
- Son yanıt: Köşe Kafe'nin tek cihazı var: PS000005 (M50). Cihaz çevrimiçi ve bağlantısı var, ama dünkü gün sonu tamamlanamamış. Cihaz, işlemleri tek tek yeniden gönderme (toplu gönderim) işlemine başlamış ve 41 işlem hâlâ kapanmayı bekliyor. Bu işlemler gün sonu alınmadan hakedişe girmez.

Yapmanız gerekenler:

1. Cihazı kapatmayın ve şarjını takın. Pil şu an yüzde 31, toplu gönderim sırasında kapanırsa işlemler kaybolabilir.
2. Cihazı açık bırakın ve birkaç dakika bekleyin. İşlem sayısına göre bu biraz sürebilir.
3. Toplu gönderim bittikten sonra gün sonunu yeniden deneyin.
4. Hâlâ alamazsanız bana tekrar yazın. Cihazı kapatıp açmayın, işlem kayıtlarını silmeyin veya fabrika ayarlarına döndürmeyin.

Gün sonu bir kez alınınca 41 işlem hakedişe girer. Gün sonu hâlâ alınamıyorsa ya da toplu gönderim tamamlanmıyorsa destek kaydı açacağım.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-62 (deneme 3) tur 1: saat: 01:00
- zor-62 (deneme 10) tur 1: saat: 01:00
