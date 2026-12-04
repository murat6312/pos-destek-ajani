# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 1 · deneme sayısı: 10 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 9/10 (%90)
- Araç çağrısı doğruluğu: 10/10 (%100)
- Yanıttaki kesin olgular: 9/10 (%90)
- Maliyet: toplam $0.0116, konuşma başına ortalama $0.00116
- Yanıt süresi (tur başına): ortanca 7.1 sn, en uzun 8.2 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/10 tur, 1 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| gun_sonu | 9/10 (%90) | 10/10 (%100) | 9/10 (%90) |

## Tekrarlar

Her denemede geçen vaka: 0/1 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| gunsonu-01 | 9/10 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### gunsonu-01 (deneme 6) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu tamamlanamıyor. Son başarılı gün sonu 2 Aralık 22:05'te alınmış. Şu an gönderilmeyi bekleyen 41 işlem var. Gün sonu alınmadan bu işlemler hakedişe girmez, bu yüzden önce gün sonunu tamamlamanız önemli.

Lütfen şu adımları sırayla uygulayın:

1. Cihazı şarja takın. Batarya %31 ve gönderim sırasında cihazın kapanmaması gerekiyor.
2. Cihazı kapatmadan en az 5 dakika bekleyin. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor olabilir. Bu sırada cihazı kapatmayın.
3. Bekleme bittikten sonra gün sonunu yeniden deneyin.
4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.

Bunlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Kayda hatanın ekranda ne yazdığını da eklemem için cihazdaki mesajı bana yazabilir misiniz?

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- gunsonu-01 (deneme 6) tur 1: süre: 5 dakika
