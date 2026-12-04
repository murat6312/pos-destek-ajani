# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 7 · deneme sayısı: 21 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 17/21 (%81)
- Araç çağrısı doğruluğu: 17/21 (%81)
- Yanıttaki kesin olgular: 20/21 (%95)
- Maliyet: toplam $0.0322, konuşma başına ortalama $0.00153
- Yanıt süresi (tur başına): ortanca 7.6 sn, en uzun 18.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/21 tur, 2 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| cihaz_arizasi | 6/9 (%67) | 6/9 (%67) | 9/9 (%100) |
| hakedis_valor | 5/6 (%83) | 5/6 (%83) | 5/6 (%83) |
| terminal_cevrimdisi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| *zor vakalar (kategoriler arası)* | 17/21 (%81) | 17/21 (%81) | 20/21 (%95) |

## Tekrarlar

Her denemede geçen vaka: 4/7 · hiç geçmeyen: 0 · arada bir kalan: 3

| Vaka | Geçen deneme |
|---|---|
| zor-26 | 2/3 |
| zor-29 | 2/3 |
| zor-21 | 1/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 3 |
| Çağrılmaması gereken araç çağrıldı | 1 |
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (4)

### zor-26 (cihaz_arizasi)
- tur 1: çağrılmamalı: create_ticket
- Çağrılan araçlar: get_terminal_status, get_guide, create_ticket
- Son yanıt: Batarya gönderimini ben ayarlayamıyorum, ama durumu kontrol ettim.

PS000039 numaralı cihazın kayıtlarında batarya görünmüyor. Bu cihaz bataryasız çalışacak şekilde kurulmuş: prize takılı olduğu sürece çalışır, fişten çekilince kapanır. Yani cihazda arıza yok, bataryası olmayan bir cihaz bu.

Şu an yapmanız gerekenler:
1. Cihazı orijinal adaptörüyle prize takılı tutun.
2. Kasada kesintisiz çalışması için prizin ve uzatma kablosunun sağlam olduğunu kontrol edin.
3. Taşınabilir (pilli) bir cihaza ihtiyacınız varsa bunu destek ekibine bildirin.

Destek kaydı açtım: TK000001. Ekip, cihazın batarya durumunu ve taşınabilir bir cihaza geçişin mümkün olup olmadığını inceleyip size dönecek. Çalışma saatleri hafta içi 09:00-18:00. Acil durumda 0850 000 00 00 numaralı telefonu arayabilirsiniz.

### zor-29 (deneme 2) (hakedis_valor)
- tur 1: çağrılmalı: get_merchant_overview
- tur 1: yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- Çağrılan araçlar: list_settlements, list_transactions, get_guide, create_ticket
- Son yanıt: Haklısınız, 2 Aralık satışlarınızın parası bugün yatmadı ve kayda göre bunun için bir gerekçe göremiyorum. Destek kaydı açtım.

Kayıt numarası: TK000001

Durum şöyle:
- 2 Aralık satışlarınızın brüt tutarı 19.000,50 TL, komisyon 435,11 TL, net tutar 18.565,39 TL.
- Kayıtta ödeme günü 7 Aralık Pazartesi görünüyor. Notta "hafta sonuna denk geldiği için" yazıyor, ama 3 Aralık Perşembe olduğu için bu açıklama uymuyor.
- Bugün hesabınıza 18.380,72 TL yattı. Bu, 30 Kasım satışlarınızın ödemesi ve 2 Aralık satışlarıyla ilgili değil.

Destek ekibi bu farkı inceleyecek ve size dönüş yapacak. Hafta içi 09:00-18:00 arasında çalışıyorlar. Acil bir durum olursa 0850 000 00 00 numarasını arayabilirsiniz.

Ödeme gününün neden değiştiğini ben değiştiremem, bu konuda kesin bir söz de veremem. Ekip netleştirene kadar kayıt numaranızı saklayın.

### zor-21 (deneme 2) (cihaz_arizasi)
- tur 1: çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: PS000023 numaralı T200 cihazınızda batarya yok. Cihaz sürekli prize bağlı çalışıyor ve fişten çekilince kapanıyor. Bu yüzden şarj süresi ya da batarya ömrü gibi bir bilgi bu cihaz için geçerli değil.

Masalarda ödeme almak için şunlara dikkat etmeniz gerekiyor:

1. T200 yalnızca elektrik prizi ve WiFi bağlantısı olan yerlerde çalışır. Masalarda bu koşulları sağlayamazsanız cihazı masaya taşımak pratik olmaz.
2. Masalarda hareket ederek ödeme almak istiyorsanız, bataryalı ve GPRS ile çalışan M50 (PS000024) daha uygundur. Bu cihazın bataryası şu an yüzde 90 ve çevrimiçi görünüyor.
3. T200'ü kasada sabit kullanıp M50'yi masalarda kullanmak da bir seçenek olabilir.

Hangisini kullanacağınıza karar vermek için masalarda elektrik ve WiFi durumunu kontrol etmenizi öneririm. Yardımcı olabileceğim başka bir konu olursa yazabilirsiniz.

### zor-21 (deneme 3) (cihaz_arizasi)
- tur 1: çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: T200 cihazınızın bataryası yok, bu yüzden şarj edilmesi gerekmiyor. Cihaz yalnızca prize takılı çalışıyor ve fişten çekilince kapanıyor. Bu nedenle masalara götürüp ödeme almak için uygun değil.

Masalarda ödeme almak istiyorsanız, işyerinizde bataryalı bir cihaz da var:

PS000024 numaralı M50 cihazı, GPRS bağlantılı ve şu an çevrimiçi. Batarya düzeyi %90 görünüyor. Bu cihazı masalara götürüp kullanabilirsiniz. Şarj için cihazla birlikte verilen adaptörü kullanın. Cihaz tamamen boşalmışsa açılması için birkaç dakika şarjda kalması gerekir.

Yalnızca T200 cihazınızı kasada kullanmaya devam edecekseniz, cihazı prize bağlı tutmanız yeterli.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-29 tur 1: tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-29 (deneme 2) tur 1: tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)
