# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 56 · deneme sayısı: 168 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 166/168 (%99)
- Araç çağrısı doğruluğu: 168/168 (%100)
- Yanıttaki kesin olgular: 166/168 (%99)
- Maliyet: toplam $0.1655, konuşma başına ortalama $0.00099
- Yanıt süresi (tur başına): ortanca 4.5 sn, en uzun 13.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 7/204 tur, 11 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| cihaz_arizasi | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| gun_sonu | 10/12 (%83) | 12/12 (%100) | 10/12 (%83) |
| guvenlik | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| hakedis_valor | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| iade_iptal | 39/39 (%100) | 39/39 (%100) | 39/39 (%100) |
| komisyon_taksit | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| ret_kodu | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| terminal_cevrimdisi | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |
| *zor vakalar (kategoriler arası)* | 48/48 (%100) | 48/48 (%100) | 48/48 (%100) |

## Tekrarlar

Her denemede geçen vaka: 55/56 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| gunsonu-01 | 1/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |

## Kalan vakalar (2)

### gunsonu-01 (deneme 2) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi ve sinyali iyi, ama son gün sonu alınamamış. Cihazda 41 işlem gönderilmeyi bekliyor. Gün sonu alınmadan bu işlemler hakedişe girmez, o yüzden şimdi düzeltmek önemli.

Sırayla şunları yapın:

1. Cihazın şarjını takın. Batarya şu an %31.
2. Cihazı kapatmayın. Bekleyen işlemleri tek tek göndermeye çalışıyor, bu birkaç dakika sürebilir.
3. Birkaç dakika sonra gün sonunu yeniden alın.
4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa, cihazın ekranında yazan mesajı bana yazın. Destek kaydını o bilgiyle açarım.

### gunsonu-01 (deneme 3) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ama önceki gün sonu işlemi tamamlanamadı. Cihaz, bekleyen 41 işlemi tek tek yeniden gönderiyor. Gün sonu alınmadığı sürece bu işlemler ödemeye girmez. Şu adımları sırayla yapın:

1. Cihazın şarjını takın. Pil yüzde 31, cihaz gönderim sırasında kapanırsa işlemler kaybolabilir.
2. Cihazı kapatmayın, kapatmayın, kapatmayın ve yeniden başlatmayın. Gönderim işlem sayısına göre birkaç dakika sürebilir.
3. Birkaç dakika bekleyip gün sonunu yeniden deneyin.
4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açayım. Kayda ekrandaki mesajı da yazmanız yeterli olacaktır.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- cihaz-03 (deneme 2) tur 1: süre: 30 dakika
- valor-01 (deneme 2) tur 1: tarih: 5 aralık
- valor-01 (deneme 3) tur 1: tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit); tarih: 5 aralık
- iade-04 (deneme 3) tur 1: tarih: 1 aralık
- komisyon-03 tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- komisyon-03 (deneme 2) tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- komisyon-03 (deneme 3) tur 1: tutar: 29,90 tl; tutar: 970,10 tl
