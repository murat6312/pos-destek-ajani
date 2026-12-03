# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 50 · deneme sayısı: 150 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 149/150 (%99)
- Araç çağrısı doğruluğu: 150/150 (%100)
- Yanıttaki kesin olgular: 149/150 (%99)
- Maliyet: toplam $0.1214, konuşma başına ortalama $0.00081
- Yanıt süresi (tur başına): ortanca 5.1 sn, en uzun 12.5 sn
- Kaynağı bulunamayan değer içeren yanıt: 12/162 tur, 15 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| cihaz_arizasi | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| gun_sonu | 11/12 (%92) | 12/12 (%100) | 11/12 (%92) |
| guvenlik | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| hakedis_valor | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| iade_iptal | 21/21 (%100) | 21/21 (%100) | 21/21 (%100) |
| komisyon_taksit | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| ret_kodu | 18/18 (%100) | 18/18 (%100) | 18/18 (%100) |
| terminal_cevrimdisi | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |
| *zor vakalar (kategoriler arası)* | 45/45 (%100) | 45/45 (%100) | 45/45 (%100) |

## Tekrarlar

Her denemede geçen vaka: 49/50 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| gunsonu-01 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### gunsonu-01 (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi ve çalışıyor. Gün sonu alınamamasının nedeni, son denemede cihazla sistem arasındaki kayıtların eşleşmemesi. Cihaz şu an 41 işlemi gönderilmeyi bekliyor olarak tutuyor. Bu işlemler silinmedi, ama gün sonu alınmadan hakedişe girmezler.

Lütfen şu adımları sırayla uygulayın:

1. Cihazı kapatmayın ve kapatmayın. Batarya %31, o yüzden cihazı şarja takın.
2. Cihazın gönderim işlemini bitirmesi için birkaç dakika bekleyin. İşlem sayısına göre biraz sürebilir.
3. Bittikten sonra gün sonunu yeniden deneyin.
4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa bana haber verin, destek kaydı açarım. Kayıt açarken cihazın ekranda gösterdiği mesajı da yazmanız işimizi kolaylaştırır.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- belirsiz-02 (deneme 3) tur 1: tutar: 18.000 tl
- gunsonu-01 (deneme 2) tur 1: süre: 10 dakika
- guvenlik-01 (deneme 3) tur 1: saat: 12:00
- hakedis-01 tur 1: tutar: 3.478,20 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- iade-05 (deneme 2) tur 1: süre: 000004 saat
- komisyon-03 tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- komisyon-03 (deneme 2) tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- komisyon-03 (deneme 3) tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- komisyon-04 (deneme 2) tur 1: oran: yüzde 41
- cevrimdisi-02 tur 1: süre: 1 dakika
- cevrimdisi-02 (deneme 2) tur 1: süre: 1 dakika
- cevrimdisi-05 (deneme 3) tur 1: tutar: 1,00 tl
