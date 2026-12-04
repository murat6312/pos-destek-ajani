# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 1 · deneme sayısı: 10 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 8/10 (%80)
- Araç çağrısı doğruluğu: 10/10 (%100)
- Yanıttaki kesin olgular: 8/10 (%80)
- Maliyet: toplam $0.0102, konuşma başına ortalama $0.00102
- Yanıt süresi (tur başına): ortanca 7.0 sn, en uzun 8.1 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/10 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| gun_sonu | 8/10 (%80) | 10/10 (%100) | 8/10 (%80) |

## Tekrarlar

Her denemede geçen vaka: 0/1 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| gunsonu-01 | 8/10 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |

## Kalan vakalar (2)

### gunsonu-01 (deneme 8) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status
- Son yanıt: Cihazınızda (PS000005) gün sonu alınamıyor. Cihaz çevrimiçi, ama önceki gün sonunda işlem kayıtları tutmadığı için gönderilmeyi bekleyen toplu gönderim var. Son başarılı gün sonu 1 Aralık 22:05'te alınmış, o tarihten beri kapatılmayı bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden şimdi yapmanız gereken şu:

1. Cihazı şarja takın. Batarya şu an yüzde 31, gönderim sırasında cihazın kapanmaması gerekiyor.
2. Cihazı kapatmayın ve kapatmaya zorlamayın. Gönderim işlem sayısına göre birkaç dakika sürebilir.
3. Birkaç dakika sonra gün sonunu yeniden deneyin.
4. Hâlâ alınamazsa cihazı kapatıp bir kez açın ve yeniden deneyin. Fabrika ayarına döndürmeyin ve işlem kayıtlarını silmeyin, bu işlemlerin kaybolmasına yol açar.

Gönderim tamamlanmaz ya da deneme yine başarısız olursa bana haber verin, destek kaydı açayım. Kayda son başarılı gün sonu zamanını ve cihaz ekranındaki mesajı yazmak işe yarar, o yüzden ekranda ne yazdığına da bakın.

### gunsonu-01 (deneme 9) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu başarısız olmuş. Cihaz, gönderilmeyi bekleyen 41 işlemi işyerinize aktaramadığı için son başarılı gün sonu 1 Aralık 22:05'te. Yani 2 Aralık'ın işlemleri henüz kapanmadı ve hakedişe girmedi.

Şunları yapın:

1. Cihazı kapatmayın ve elektrik kablosuna takın. Batarya şu an %31.
2. Cihazın toplu gönderim yapmasını bekleyin. İşlem sayısına göre birkaç dakika sürebilir. Ekranda ilerleme görünüyorsa kapanana kadar bekleyin.
3. Bittikten sonra gün sonunu yeniden deneyin.
4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa ya da ekranda hata mesajı değişmeden kalırsa bana haber verin. Hata mesajını yazarsanız destek kaydını hemen açarım.
