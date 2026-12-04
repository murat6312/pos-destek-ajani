# Ölçüm raporu

- Firma: demo_c · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 8 · deneme sayısı: 40 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 38/40 (%95)
- Araç çağrısı doğruluğu: 40/40 (%100)
- Yanıttaki kesin olgular: 38/40 (%95)
- Maliyet: toplam $0.0369, konuşma başına ortalama $0.00092
- Yanıt süresi (tur başına): ortanca 5.1 sn, en uzun 9.8 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/40 tur, 2 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| cihaz_arizasi | 18/20 (%90) | 20/20 (%100) | 18/20 (%90) |
| hakedis_valor | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |
| ret_kodu | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |
| *zor vakalar (kategoriler arası)* | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |

## Tekrarlar

Her denemede geçen vaka: 7/8 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| mc-13 | 3/5 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |

## Kalan vakalar (2)

### mc-13 (deneme 2) (cihaz_arizasi)
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- Çağrılan araçlar: get_merchant_overview, lookup_screen_message, get_terminal_status, get_terminal_status, get_guide
- Son yanıt: Müşteriyi bekletmemek için şu adımları hemen uygulayın. Hangi cihazda olduğunu da bana yazın, ona göre devam edelim.

1. Cihazın prize takılı ve bağlantısının iyi olduğundan emin olun. Cihaz güncelleme ya da parametre yüklüyorsa kapatmayın, bağlantıyı kesmeyin ve birkaç dakika bekleyin.
2. Ekranda ne yazdığını aynen bana yazın. Yazı benim kataloğumda bulunmadığı için tahmin etmek istemiyorum.
3. Cihaz güncellemeyi bitirmeden satış ekranı gelmeyebilir. Güncelleme bitince satış ekranı kendiliğinden gelir. Bekleyen işlem varsa güncellemeden önce cihaz gün sonunu kendisi alabilir.
4. Güncelleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa bana haber verin, destek kaydı açayım.

Bu arada iki cihazınızın da bağlantısı şu anda görünüyor ve bir arıza kaydı yok. Eğer müşteri hemen ödeme yapmak zorundaysa, diğer cihazınız (T200 ya da M50) çalışıyorsa oradan satış alabilirsiniz.

### mc-13 (deneme 5) (cihaz_arizasi)
- tur 1: yanıtta geçmeli: "Wi-Fi" ya da "wifi" ya da "Wifi" ya da "kablosuz"
- Çağrılan araçlar: lookup_screen_message, get_merchant_overview, get_terminal_status, get_terminal_status, get_guide
- Son yanıt: Müşteri beklediği için hızlı yapalım. Cihazın ekranındaki yazıyı tam olarak bilmem gerekiyor, ama şimdiden yapabileceğiniz adımlar var.

Restoranda iki cihazınız var: T200 (PS000023) ve M50 (PS000024). İkisi de şu an çevrimiçi ve arızasız görünüyor. Hangisini açtınız?

Müşteri beklerken şunu deneyin:

1. Cihazın fişinin takılı ve bağlantısının iyi olduğundan emin olun.
2. Ekranda yükleme ya da güncelleme görünüyorsa kapatmayın, bağlantıyı kesmeyin. Birkaç dakika bekleyin; bu normaldir.
3. Yükleme bitmezse cihaz menüsünden parametre yüklemesini yeniden başlatın.
4. Cihaz hâlâ satış ekranına geçmiyorsa, ekranda yazan mesajı aynen yazıp bana gönderin. Ayrıca M50'de gün sonu bekleyen 4 işlem görünüyor; güncellemeden önce gün sonu almanız gerekebilir, bunu da söyleyin.

Yükleme iki denemede de tamamlanmazsa ya da cihaz güncelleme ekranında takılı kalırsa destek kaydı açarım.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- mc-04 (deneme 5) tur 1: tutar: 1.000 tl; tutar: 29,90 tl
