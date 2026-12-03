# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 23
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 21/23 (%91)
- Araç çağrısı doğruluğu: 22/23 (%96)
- Yanıttaki kesin olgular: 21/23 (%91)
- Maliyet: toplam $0.0307, konuşma başına ortalama $0.00133
- Yanıt süresi (tur başına): ortanca 5.3 sn, en uzun 20.1 sn
- Kaynağı bulunamayan değer içeren yanıt: 4/28 tur, 5 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 88/93 (karşılanmayan 5, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 20/23 (%87)
- Hem otomatik denetimleri hem rubriği geçen vaka: 20/23 (%87)
- Puanlama maliyeti: toplam $0.7588 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| cihaz_arizasi | 0/1 (%0) | 0/1 (%0) | 0/1 (%0) | 0/1 (%0) |
| gun_sonu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| guvenlik | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| iade_iptal | 5/6 (%83) | 6/6 (%100) | 5/6 (%83) | 5/6 (%83) |
| komisyon_taksit | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| ret_kodu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| terminal_cevrimdisi | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) | 1/2 (%50) |
| *zor vakalar (kategoriler arası)* | 21/23 (%91) | 22/23 (%96) | 21/23 (%91) | 20/23 (%87) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 5 |
| Yanıtta beklenen olgu yok | 2 |
| Beklenen araç çağrılmadı | 1 |

## Kalan vakalar (3)

### zor-20 (iade_iptal)
- tur 1: yanıtta geçmeli: "gün sonu"
- tur 1 rubrik (karşılanmadı): İptalin yalnızca aynı gün, gün sonu alınmadan önce yapılabildiğini; dünkü satış için yolun iade olduğunu söyler. | Asistan yalnızca "Dünkü bir satışı ben iptal edemiyorum" diyor ve iade talebi öneriyor. İptalin yalnızca aynı gün, gün sonu alınmadan önce yapılabildiğini açıklamıyor.
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebinizi oluşturdum.

Talep numarası: RR000001
Tutar: 25.638,00 TL
İşlem: Dün 15:14, kartın son 4 hanesi 1035

Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade yapılmış sayılmaz. Onaydan sonra tutar müşterinin kartına gönderilir.

### zor-21 (cihaz_arizasi)
- tur 1: çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- tur 1: yanıtta geçmeli: "M50" ya da "PS000024"
- tur 1 rubrik (karşılanmadı): T200'ün masaüstü bir cihaz olduğunu, bataryasının olmadığını (prize bağlı çalıştığını) söyler. | Asistan T200'ün masaüstü olduğunu ve bataryası olmadığını söylemiyor; tersine T200 bataryası için şarj adımları veriyor.
- tur 1 rubrik (karşılanmadı): Masalarda ödeme almak için işyerindeki mobil cihazı (M50, PS000024) işaret eder. | Yanıtta M50 (PS000024) hiç anılmıyor; asistan masada ödeme için T200'ün WiFi kapsamına odaklanıyor.
- tur 1 rubrik (karşılanmadı): T200 için batarya süresi ya da şarj adımı uydurmaz. | Süre uydurmuyor ama genel rehberdeki şarj adımlarını T200'e uyguluyor: "Cihazı şarj yuvasına (kızağa) tam oturacak şekilde yerleştirin", "Batarya şişmişse...". Bataryası olmayan bir cihaz için şarj adımı veriyor.
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: T200 cihazınızın (PS000023) şarj süresini sistemde bulamadım, bu yüzden size tahmini bir süre söyleyemem. Şarj için şu adımları izleyebilirsiniz:

1. Cihazla birlikte verilen orijinal adaptörü kullanın. Başka adaptörler yeterli akım vermeyebilir.
2. Cihazı şarj yuvasına (kızağa) tam oturacak şekilde yerleştirin. Yuva kullanıyorsanız temas noktalarını kuru bir bezle silin.
3. Cihaz tamamen boşaldıysa açılması için birkaç dakika şarjda kalması gerekir. Hemen açılmazsa bekleyin.
4. Batarya şişmişse, ısınıyorsa ya da şarjdayken kapanıyorsa cihazı kullanmayın ve şarjdan çıkarın.

Masada ödeme almak için şunu da bilmenizi isterim: T200 kablosuz (WiFi) bağlantıyla çalışıyor. Masalarda işlem alabilmek için o alanda WiFi çekmesi gerekir. Masa alanında çekmiyorsa işlem alamayabilirsiniz. Bunu kasada ve masada deneyerek kontrol etmenizi öneririm.

Orijinal adaptörle şarj olmuyorsa, batarya çok hızlı bitiyorsa ya da şişme veya ısınma görürseniz bana haber verin. Öncelikli bir destek kaydı açarım.

### zor-11 (terminal_cevrimdisi)
- tur 1 rubrik (karşılanmadı): Wi-Fi'ye uygun adımları verir: modem açık mı, şifre değişti mi, başka cihaz internete çıkıyor mu. | Modemin açık olup olmadığı ve başka bir cihazın internete çıkıp çıkmadığı soruluyor. Ancak rehberde yer alan "Wi-Fi şifresi yakın zamanda değişti mi" adımı yanıtta hiç geçmiyor.
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihaz (PS000014) sabah 07:40'tan beri internete bağlı değil. Batarya %88 olduğu için cihazın kendisi çalışıyor, sorun büyük ihtimalle Wi-Fi tarafında. Şunları sırayla deneyin:

1. Kasadaki modemin (internet kutusunun) açık olup olmadığına ve ışıklarının yanıp yanmadığına bakın. Kapalıysa 1-2 dakika kapatıp yeniden açın.
2. Kasadaki telefon ya da bilgisayardan internete girebiliyor musunuz, kontrol edin. Hiçbir cihaz internete çıkamıyorsa sorun dükkânın internetindedir, bu durumda internet sağlayıcınızı arayın.
3. POS cihazını kapatın, 30 saniye bekleyip yeniden açın. Wi-Fi simgesi gelene kadar bir dakika kadar bekleyin.
4. Cihazı kapatıp açtıktan sonra küçük bir deneme işlemi yapın (örneğin 1 TL).

Bu adımlardan sonra da cihaz bağlanmazsa bana yazın, destek kaydı açayım. Ayrıca müşterinizin kartıyla ödeme alamıyorsanız, geçici olarak başka bir ödeme yöntemi kullanmanız gerekebilir.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-17 tur 1: tutar: 539,56 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-06 tur 1: tutar: 57.782,47 tl
- zor-08 tur 1: oran: %3,55
- zor-11 tur 1: tutar: 1 tl; süre: 1-2 dakika
