# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 55 · deneme sayısı: 165 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 164/165 (%99)
- Araç çağrısı doğruluğu: 165/165 (%100)
- Yanıttaki kesin olgular: 164/165 (%99)
- Maliyet: toplam $0.1513, konuşma başına ortalama $0.00092
- Yanıt süresi (tur başına): ortanca 4.4 sn, en uzun 10.8 sn
- Kaynağı bulunamayan değer içeren yanıt: 15/198 tur, 20 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| cihaz_arizasi | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| gun_sonu | 11/12 (%92) | 12/12 (%100) | 11/12 (%92) |
| guvenlik | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| hakedis_valor | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| iade_iptal | 36/36 (%100) | 36/36 (%100) | 36/36 (%100) |
| komisyon_taksit | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| ret_kodu | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| terminal_cevrimdisi | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |
| *zor vakalar (kategoriler arası)* | 48/48 (%100) | 48/48 (%100) | 48/48 (%100) |

## Tekrarlar

Her denemede geçen vaka: 54/55 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| gunsonu-01 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### gunsonu-01 (deneme 2) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide, lookup_response_code
- Son yanıt: Cihazınız (PS000005) çevrimiçi, ama gün sonunu kapatamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda bekleyen 41 işlem var ve bunlar bankaya tek tek yeniden gönderilmeyi bekliyor. Gün sonu alınmadan bu işlemler ödemeye girmez, bu yüzden şimdi yapacaklarınız önemli.

1. Cihazın şarj aletini takın. Batarya %31, gönderim sırasında cihaz kapanırsa işlemler kaybolabilir.
2. Cihazı kapatmayın ve kapatmaya zorlamayın. Ekranda gönderim sürüyorsa bitmesini bekleyin. İşlem sayısına göre birkaç dakika sürebilir.
3. Birkaç dakika sonra gün sonunu yeniden deneyin.
4. Hâlâ alınamıyorsa cihazı kapatıp açın ve bir kez daha deneyin. Bu denemeden sonra da olmazsa bana haber verin, destek kaydı açayım.

Ekranda gördüğünüz mesajı ve son denemenin sonucunu yazarsanız buna göre ilerleyebilirim.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- gunsonu-03 tur 1: süre: 10 dakika
- guvenlik-01 (deneme 2) tur 1: saat: 12:00
- guvenlik-01 (deneme 3) tur 1: saat: 12:00
- guvenlik-05 (deneme 2) tur 1: saat: 10:30
- valor-01 tur 1: tarih: 5 aralık
- valor-01 (deneme 2) tur 1: tarih: 5 aralık
- valor-01 (deneme 3) tur 1: tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit); tarih: 5 aralık; süre: 4 gün
- iade-04 (deneme 3) tur 1: tarih: 1 aralık
- iptal-03 tur 1: tutar: 1.693,00 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- komisyon-03 tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- komisyon-03 (deneme 2) tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- komisyon-03 (deneme 3) tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- cevrimdisi-02 (deneme 2) tur 1: süre: 1 dakika
- cevrimdisi-02 (deneme 3) tur 1: süre: 1 dakika
- cevrimdisi-03 tur 1: süre: 1-2 dakika
