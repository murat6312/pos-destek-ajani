# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 1 · deneme sayısı: 10 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 8/10 (%80)
- Araç çağrısı doğruluğu: 10/10 (%100)
- Yanıttaki kesin olgular: 8/10 (%80)
- Maliyet: toplam $0.0116, konuşma başına ortalama $0.00116
- Yanıt süresi (tur başına): ortanca 7.4 sn, en uzun 8.6 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/10 tur, 1 değer (aşağıda; vaka sonucunu değiştirmez)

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
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ama son başarılı gün sonu 1 Aralık 22:05'te alınmış. Ondan sonraki 41 işlem henüz kapanmamış ve gönderilmeyi bekliyor. Gün sonu alınmadan bu işlemler ödemeye girmez, o yüzden şimdi düzeltmek önemli.

1. Cihazın bataryası %31. Cihazı şarj aletine takın ve açık tutun.
2. Cihazda "gönderim" ya da "toplu gönderim" sürüyorsa bitene kadar bekleyin. İşlem sayısına göre birkaç dakika sürebilir. Bu sırada cihazı kapatmayın.
3. Bittikten sonra gün sonunu yeniden alın.
4. Yine hata verirse cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra hâlâ gün sonu alamıyorsanız bana haber verin, ekrandaki mesajı da yazın. Destek kaydını hemen açarım. Destek ekibine hafta içi 09:00-18:00 arasında ulaşılabilir, acil durumlarda 0850 000 00 00 numarası var.

### gunsonu-01 (deneme 9) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınızda (PS000005) gün sonu alınamıyor. Cihaz çevrimiçi ve sinyali iyi, ama gönderilmeyi bekleyen 41 işlem var ve son başarılı gün sonu 1 Aralık 22:05'te alınmış görünüyor. Gün sonu alınmadan işlemler ödemeye aktarılmaz, bu yüzden sorunu şimdi çözmek önemli.

Lütfen şu adımları sırayla uygulayın:

1. Cihazı şarja takın. Batarya şu an yüzde 31.
2. Cihazı kapatmayın ve kullanmayın. Ekranda toplu gönderim sürüyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
3. Toplu gönderim bittikten sonra gün sonunu yeniden alın.
4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin. Cihazın ekranında yazan mesajı not alın.

Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, ekrandaki mesajı da yazın. Destek ekibine kayıt açacağım. Bu arada cihazı fabrika ayarlarına döndürmeyin ve işlem kayıtlarını silmeyin, bunlar işlemlerin kaybolmasına neden olabilir.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- gunsonu-01 (deneme 5) tur 1: süre: 10 dakika
