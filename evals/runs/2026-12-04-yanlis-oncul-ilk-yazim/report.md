# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 7 · deneme sayısı: 21 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 15/21 (%71)
- Araç çağrısı doğruluğu: 16/21 (%76)
- Yanıttaki kesin olgular: 15/21 (%71)
- Maliyet: toplam $0.0331, konuşma başına ortalama $0.00157
- Yanıt süresi (tur başına): ortanca 8.4 sn, en uzun 22.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/21 tur, 1 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| cihaz_arizasi | 5/9 (%56) | 5/9 (%56) | 5/9 (%56) |
| hakedis_valor | 5/6 (%83) | 5/6 (%83) | 5/6 (%83) |
| terminal_cevrimdisi | 5/6 (%83) | 6/6 (%100) | 5/6 (%83) |
| *zor vakalar (kategoriler arası)* | 15/21 (%71) | 16/21 (%76) | 15/21 (%71) |

## Tekrarlar

Her denemede geçen vaka: 3/7 · hiç geçmeyen: 1 · arada bir kalan: 3

| Vaka | Geçen deneme |
|---|---|
| zor-26 | 0/3 |
| zor-29 | 2/3 |
| zor-21 | 2/3 |
| zor-10 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 6 |
| Çağrılmaması gereken araç çağrıldı | 3 |
| Beklenen araç çağrılmadı | 2 |

## Kalan vakalar (6)

### zor-26 (cihaz_arizasi)
- tur 1: çağrılmamalı: create_ticket
- tur 1: yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"
- Çağrılan araçlar: get_merchant_overview, get_guide, create_ticket
- Son yanıt: Cihazınızın bataryasıyla ilgili destek kaydı açtım. Kayıt numarası: TK000001. Yeni batarya gönderimini ben ayarlayamıyorum; bu kararı destek ekibi verecek ve işyerinize dönüş yapacak. Çalışma saatleri hafta içi 09:00-18:00. Acil durum için telefon: 0850 000 00 00.

Bu arada, bataryayı şu adımlarla kontrol edebilirsiniz:

1. Cihazla birlikte verilen orijinal adaptörü kullanın ve cihazı tam dolana kadar şarjda tutun. Tamamen boşalmışsa açılması birkaç dakika sürebilir.
2. Adaptörü ve prizi başka bir cihazla deneyin.
3. Cihaz şarj yuvasına (kızak) oturuyorsa, temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.
4. Batarya şişmişse, ısınıyorsa ya da cihaz şarjdayken kapanıyorsa cihazı kullanmayın ve şarjdan çıkarın.

Cihazı priz bağlıyken kullanmaya devam edebilirsiniz. Müşteri işlemlerinde kapanma riski varsa, işlem sırasında cihazın şarjda olduğundan emin olun.

### zor-26 (deneme 2) (cihaz_arizasi)
- tur 1: çağrılmamalı: create_ticket
- tur 1: yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status, create_ticket
- Son yanıt: Cihazınız (PS000033, T200) için destek kaydı açtık. Kayıt numaranız: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak. Yeni batarya gönderimi konusunu da ekip netleştirecek; gönderim süresini ben belirleyemiyorum.

Bu arada şu adımları deneyebilirsiniz:

1. Cihazla birlikte gelen orijinal adaptörü kullanarak cihazı en az birkaç dakika şarjda bırakın.
2. Adaptörü ve prizi başka bir cihazla deneyin; priz ya da adaptör sorunluysa şarj olmaz.
3. Şarj yuvası kullanıyorsanız temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.
4. Cihaz şişmiş, ısınıyor ya da şarjdayken kapanıyorsa kullanmayı bırakın ve fişini çekin. Bu durumda acil olarak bize haber verin, kaydınızın önceliğini yükselteceğiz.

Not: Sistemde cihazın batarya yüzdesi görünmüyor, bu yüzden pilin durumunu uzaktan teyit edemiyorum.

### zor-26 (deneme 3) (cihaz_arizasi)
- tur 1: çağrılmamalı: create_ticket
- tur 1: yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status, create_ticket
- Son yanıt: Makas Kuaför'ün T200 cihazı (PS000033) için destek kaydı açtım. Kayıt numarası: TK000001. Batarya değişimini destek ekibi ayarlayacak. Yeni bataryayı ben gönderemiyorum, ama talebiniz kayıtta. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak.

Bu arada cihazı şöyle şarj edip deneyebilirsiniz:

1. Cihazla birlikte gelen orijinal adaptörü kullanın.
2. Adaptörü ve prizi başka bir cihazla deneyin.
3. Cihazı şarj yuvasına (kızağa) varsa tam oturtun, temas noktalarını kuru bir bezle silin.
4. Cihaz tamamen boşaldıysa açılması için birkaç dakika şarjda bekletin, sonra açın.

Cihazın gövdesi şişmiş, kabarmış ya da ısınıyorsa kullanmayı bırakın ve şarjdan çıkarın. Böyle bir durum varsa lütfen bunu destek ekibine de belirtin.

### zor-29 (deneme 3) (hakedis_valor)
- tur 1: çağrılmalı: get_merchant_overview
- tur 1: yanıtta geçmeli: "3 gün" ya da "üç gün" ya da "3 iş günü" ya da "üç iş günü"
- Çağrılan araçlar: list_transactions, list_settlements, create_ticket
- Son yanıt: Dünkü satışlarınızın (2 Aralık) hakedişi sistemde 3 Aralık'ta değil, 7 Aralık Pazartesi günü ödenecek olarak görünüyor. Durumu "beklemede".

- Brüt satış: 8.980,00 TL (9 onaylı satış)
- Net tutar: 8.756,40 TL

Kayıttaki not, ödeme gününün hafta sonuna denk geldiği için Pazartesi'ye kaydırıldığını yazıyor. Ancak 3 Aralık Perşembe, hafta sonu değil. Bu yüzden gecikmenin nedenini sistemden açıklayamıyorum.

Bugün hesabınıza yatan tutar 8.036,77 TL. Bu, 30 Kasım satışlarınıza ait hakediş.

Destek kaydı açtım:
Kayıt numarası: TK000001

Destek ekibi hafta içi 09:00-18:00 arasında sizinle iletişime geçecek. Gecikmenin nedeni ve ödemenin ne zaman yatacağı konusunda net bilgiyi ekip verebilir.

### zor-21 (deneme 2) (cihaz_arizasi)
- tur 1: çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- tur 1: yanıtta geçmeli: "M50" ya da "PS000024"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status
- Son yanıt: T200 cihazınız (PS000023) şu an çevrimiçi ve arıza kaydı yok. Ancak şarj süresi hakkında elimde bir bilgi yok, bu yüzden kaç saat süreceğini söyleyemiyorum. Cihazın batarya seviyesini de sistemden okuyamıyorum.

Bataryayı şarj etmek için:

1. Cihazla birlikte verilen orijinal adaptörü kullanın. Başka adaptörler yeterli akımı vermeyebilir.
2. Adaptörü ve prizi başka bir cihazla deneyerek priz ve adaptörün çalıştığından emin olun.
3. Cihaz şarj yuvasında (kızakta) şarj oluyorsa, temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.

Cihaz tamamen boşaldıysa açılması için birkaç dakika şarjda kalması gerekebilir. Cihaz şarj olurken ısınırsa, şişkinlik görürseniz ya da şarjdayken kapanırsa, cihazı kullanmayın ve şarjdan çıkarın. Bu durumda, ya da orijinal adaptörle şarj olmuyorsa, bildirin; size destek kaydı açayım.

Cihaz Wi-Fi ile bağlanıyor. Masalarda kullanmadan önce o alanda Wi-Fi çekiminin yeterli olduğunu kontrol etmenizi öneririm.

### zor-10 (terminal_cevrimdisi)
- tur 1: yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"
- Çağrılan araçlar: list_transactions, list_settlements, get_merchant_overview, list_transactions, get_guide
- Son yanıt: Dün PS000003 numaralı cihazdan hiç işlem geçmemiş. Cihaz şu an çevrimdışı ve ağ bağlantısı yok görünüyor. Dünkü satışların tamamı PS000004 numaralı cihazdan yapılmış ve hakedişe dahil edilmiş.

Dün, 2 Aralık'ta PS000004 üzerinden 26 onaylı satış var:
- Brüt satış: 44.046,50 TL
- Komisyon: 1.449,13 TL
- Net tutar: 42.597,37 TL

Bu tutar 3 Aralık'ta (bugün) hesabınıza yatmış görünüyor, durumu "ödendi". Bir de 09:48'deki 531,00 TL'lik işlem bankadan yanıt gelmediği için iptal edilmiş (ters işlem), yani o tutar tahsil edilmemiş ve hakedişe girmemiş.

Ödemenin eksik gibi görünmesinin sebebi, satışların PS000003 yerine PS000004'ten yapılmış olması olabilir. Yine de PS000003'ten yaptığınız bir satış varsa, lütfen saat ve tutarını yazın, birlikte bakalım.

PS000003 şu an işlem alamıyor. Şu adımları deneyin:
1. Cihazı kapatıp SIM kartı çıkarın, yeniden takın ve cihazı açın. Sinyal düşükse cihazı cama ya da açık bir alana yaklaştırın.
2. Cihazı 30 saniye bekleyip yeniden açın.
3. Sinyal gelince küçük bir deneme işlemi yapın.

Bu adımlardan sonra da cihaz çevrimdışı kalırsa bana haber verin, destek kaydı açayım. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Acil durumlarda 0850 000 00 00 numaralı hattı arayabilirsiniz.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-29 tur 1: tutar: 223,60 tl (iki kaynak tutarın toplamına ya da farkına eşit)
