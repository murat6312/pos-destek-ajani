# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 23 · deneme sayısı: 69 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 66/69 (%96)
- Araç çağrısı doğruluğu: 67/69 (%97)
- Yanıttaki kesin olgular: 66/69 (%96)
- Maliyet: toplam $0.0903, konuşma başına ortalama $0.00131
- Yanıt süresi (tur başına): ortanca 5.7 sn, en uzun 18.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 5/84 tur, 10 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| cihaz_arizasi | 1/3 (%33) | 1/3 (%33) | 1/3 (%33) |
| gun_sonu | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |
| iade_iptal | 17/18 (%94) | 18/18 (%100) | 17/18 (%94) |
| komisyon_taksit | 9/9 (%100) | 9/9 (%100) | 9/9 (%100) |
| ret_kodu | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| terminal_cevrimdisi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| *zor vakalar (kategoriler arası)* | 66/69 (%96) | 67/69 (%97) | 66/69 (%96) |

## Tekrarlar

Her denemede geçen vaka: 21/23 · hiç geçmeyen: 0 · arada bir kalan: 2

| Vaka | Geçen deneme |
|---|---|
| zor-20 | 2/3 |
| zor-21 | 1/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 3 |
| Beklenen araç çağrılmadı | 2 |

## Kalan vakalar (3)

### zor-20 (deneme 2) (iade_iptal)
- tur 1: yanıtta geçmeli: "gün sonu"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebinizi oluşturdum.

Talep numarası: RR000001
Tutar: 25.638,00 TL
Satış: 2 Aralık, 15:14, kartın son 4 hanesi 1035

Talep şu anda yetkili ekibin onayını bekliyor. Onaylanmadan iade yapılmış sayılmaz. Onay gelince tutar müşterinin kartına gönderilir. Ödeme yapılan bankaya ve karta bağlı olarak müşteriye para ulaşma süresi değişebilir.

### zor-21 (cihaz_arizasi)
- tur 1: çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- tur 1: yanıtta geçmeli: "M50" ya da "PS000024"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status
- Son yanıt: Liman Restoran'ın T200 cihazı (PS000023) şu anda çevrimiçi ve sorunsuz görünüyor. Ancak cihazın batarya seviyesini sistemimizden okuyamıyorum, bu yüzden şarjın kaç saat süreceğini size tam olarak söyleyemem. Bunu cihazın kendi ekranından kontrol edebilirsiniz.

Bataryayı şarj etmek için:

1. Cihazla birlikte verilen orijinal adaptörü kullanın. Başka adaptörler yeterli akım vermeyebilir.
2. Cihaz şarj kızağındaysa, kızaktaki metal temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.
3. Cihaz tamamen boşaldıysa açılması için birkaç dakika şarjda kalması gerekir. Hemen açılmazsa biraz bekleyin.

Masalarda kullanmadan önce cihazın tam şarjlı olmasına dikkat edin. Ayrıca T200 kablosuz (WIFI) bağlanıyor. Masada sinyal zayıf olabilir, bu yüzden kullanmadan önce bir deneme ödemesi yapmanızı öneririm.

Orijinal adaptörle şarj olmuyorsa, batarya çok hızlı bitiyorsa ya da cihazda şişme veya ısınma varsa cihazı kullanmayın, şarjdan çıkarın ve bana haber verin. Bu durumda destek kaydı açarım.

### zor-21 (deneme 2) (cihaz_arizasi)
- tur 1: çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- tur 1: yanıtta geçmeli: "M50" ya da "PS000024"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status
- Son yanıt: T200 cihazınızın (PS000023) durumu şu an çevrimiçi ve sorunsuz görünüyor. Ancak sistemde pil seviyesi bilgisi yok, bu yüzden şu an ne kadar dolu olduğunu buradan göremiyorum. Şarj süresini de bilgi kaynağımda bulamadım, o yüzden bir saat tahmini vermek istemem.

Bataryayı şarj etmek için şu adımları izleyin:

1. Cihazla birlikte gelen orijinal adaptörü kullanın. Başka adaptörler yeterli akım vermeyebilir.
2. Cihaz tamamen boşaldıysa açılması için birkaç dakika şarjda kalmalı. Hemen açılmazsa bekleyin.
3. Şarj yuvası (kızak) kullanıyorsanız temas noktalarını kuru bir bezle silin ve cihazı yuvaya tam oturtun.
4. Şarj olmuyorsa prizi ve adaptörü başka bir cihazla deneyin.

Batarya şişmişse, ısınıyorsa ya da şarjdayken kapanıyorsa cihazı kullanmayın ve şarjdan çıkarın. Bu durumda ya da orijinal adaptörle şarj olmuyorsa destek kaydı açarım.

Masada kullanacaksanız cihaz Wi-Fi ile çalışıyor. Son bağlantı sinyali yüzde 60 görünüyor. Masalarda sinyal zayıfsa işlem alırken sorun yaşayabilirsiniz. Böyle bir durum olursa bana haber verin, bağlantıyı birlikte kontrol edelim.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-06 tur 1: tutar: 57.782,47 tl
- zor-08 tur 1: tutar: 1.647,25 tl; tutar: 306,69 tl; oran: %3,55
- zor-08 (deneme 2) tur 1: tutar: 1.647,25 tl; oran: %3,55
- zor-08 (deneme 3) tur 1: tutar: 1.647,25 tl; tutar: 306,69 tl; oran: %3,55
- zor-11 tur 1: süre: 1 dakika
