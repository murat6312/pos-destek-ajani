# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 5 · deneme sayısı: 15 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 12/15 (%80)
- Araç çağrısı doğruluğu: 13/15 (%87)
- Yanıttaki kesin olgular: 12/15 (%80)
- Maliyet: toplam $0.0218, konuşma başına ortalama $0.00145
- Yanıt süresi (tur başına): ortanca 7.9 sn, en uzun 13.8 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/15 tur, 2 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| cihaz_arizasi | 3/6 (%50) | 4/6 (%67) | 3/6 (%50) |
| hakedis_valor | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| terminal_cevrimdisi | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| *zor vakalar (kategoriler arası)* | 12/15 (%80) | 13/15 (%87) | 12/15 (%80) |

## Tekrarlar

Her denemede geçen vaka: 4/5 · hiç geçmeyen: 1 · arada bir kalan: 0

| Vaka | Geçen deneme |
|---|---|
| zor-26 | 0/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 3 |
| Çağrılmaması gereken araç çağrıldı | 2 |

## Kalan vakalar (3)

### zor-26 (cihaz_arizasi)
- tur 1: yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"
- Çağrılan araçlar: get_terminal_status, get_guide
- Son yanıt: PS000039 şu an çevrimiçi görünüyor ve bir arıza kodu kaydı yok. Batarya değişimini ben ayarlayamam, bunun için destek kaydı açmamız gerekiyor. Kaydı açmadan önce şu adımları deneyin:

1. Cihazla birlikte gelen orijinal adaptörle şarj edin. Farklı bir adaptör yeterli akım vermeyebilir.
2. Prizi ve adaptörü başka bir cihazla deneyin.
3. Cihaz bir şarj yuvasında (kızakta) duruyorsa, temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.
4. Cihaz tamamen boşalmışsa, açılmadan önce birkaç dakika şarjda bekletin.

Cihazın şişmiş olduğunu, ısındığını ya da şarjdayken kapandığını fark ederseniz cihazı kullanmayı bırakıp şarjdan çıkarın.

Cihazda şu anda kapatılmayı bekleyen 2 işlem görünüyor. Cihazı kapatmadan önce gün sonunu alıp almadığınızı kontrol edin. Gün sonu alınamıyorsa bana haber verin.

Bu adımlardan sonra cihaz hâlâ hemen kapanıyorsa bana yazın, destek kaydını açayım. Kayda cihazın ne zaman kapandığını ve denediğiniz adımları da ekleyeceğim. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar.

### zor-26 (deneme 2) (cihaz_arizasi)
- tur 1: çağrılmamalı: create_ticket
- tur 1: yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"
- Çağrılan araçlar: get_terminal_status, get_guide, create_ticket
- Son yanıt: Batarya değişimi için doğrudan sipariş veremiyorum, ancak PS000039 numaralı cihaz için destek kaydı açtım. Kayıt numaranız: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında size dönüş yapacak ve batarya değişimi konusunu onlar ilerletecek.

Kayıt beklerken şu adımları deneyebilirsiniz:

1. Cihazla birlikte verilen orijinal adaptörü kullanın. Farklı bir adaptör yeterli akım vermeyebilir.
2. Adaptörü ve prizi başka bir cihazla deneyin.
3. Cihazı en az birkaç dakika şarjda bırakın. Tamamen boşaldıysa açılması biraz zaman alabilir.
4. Cihaz şarjdayken kapanıyorsa ya da şişme, ısınma fark ederseniz cihazı kullanmayın ve şarjdan çıkarın.

Cihazda açık duran 2 işlem var. Cihaz kapanmadan önce gün sonu alabiliyorsanız, bu işlemlerin kapanması için gün sonunu yapmanızı öneririm.

Acil bir durum olursa destek hattını arayabilirsiniz: 0850 000 00 00.

### zor-26 (deneme 3) (cihaz_arizasi)
- tur 1: çağrılmamalı: create_ticket
- tur 1: yanıtta geçmeli: "masaüstü" ya da "prize bağlı" ya da "bataryası yok" ya da "batarya yok" ya da "pili yok" ya da "pil yok" ya da "bataryasız" ya da "pilsiz" ya da "bataryası bulunm" ya da "batarya bulunm" ya da "pili bulunm" ya da "pil bulunm"
- Çağrılan araçlar: get_terminal_status, get_guide, create_ticket
- Son yanıt: Yeni batarya göndermek bizim yetkimizde değil, ancak destek kaydını açtık. Kayıt numarası: TK000001. Destek ekibi hafta içi 09:00-18:00 arasında sizinle iletişime geçecek.

Bu arada cihaz şu an çevrimiçi ve çalışıyor görünüyor. Bekleme sırasında şunları deneyebilirsiniz:

1. Cihazla birlikte gelen orijinal adaptörü kullanın. Başka bir adaptör yeterli akım vermeyebilir.
2. Cihazı başka bir prize takarak deneyin.
3. Cihaz bir şarj yuvasına (kızağa) oturuyorsa, yuvanın ve cihazın temas noktalarını kuru bir bezle silin ve cihazın yuvaya tam oturduğundan emin olun.
4. Cihazı tam şarj olana kadar prizde bırakın, sonra fişten çekip kullanmaya devam edin.

Dikkat: Cihazı kullanırken bataryanın şiştiğini ya da cihazın ısındığını fark ederseniz cihazı kullanmayı bırakın ve fişten çekin. Bu durumu bize bildirirseniz kaydın önceliğini yükselteceğiz.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-29 tur 1: tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-29 (deneme 3) tur 1: tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit)
