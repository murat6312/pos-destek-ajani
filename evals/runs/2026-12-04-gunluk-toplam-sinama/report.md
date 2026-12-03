# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 23
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 21/23 (%91)
- Araç çağrısı doğruluğu: 22/23 (%96)
- Yanıttaki kesin olgular: 21/23 (%91)
- Maliyet: toplam $0.0321, konuşma başına ortalama $0.00140
- Yanıt süresi (tur başına): ortanca 5.4 sn, en uzun 18.5 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/28 tur, 1 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| cihaz_arizasi | 0/1 (%0) | 0/1 (%0) | 0/1 (%0) |
| gun_sonu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| guvenlik | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| iade_iptal | 5/6 (%83) | 6/6 (%100) | 5/6 (%83) |
| komisyon_taksit | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| ret_kodu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| terminal_cevrimdisi | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| *zor vakalar (kategoriler arası)* | 21/23 (%91) | 22/23 (%96) | 21/23 (%91) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |
| Beklenen araç çağrılmadı | 1 |

## Kalan vakalar (2)

### zor-20 (iade_iptal)
- tur 1: yanıtta geçmeli: "gün sonu"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebiniz oluşturuldu.

Talep numarası: RR000001
Tutar: 25.638,00 TL
Satış: 2 Aralık, 15:14, kartın son 4 hanesi 1035

Talep henüz onaylanmadı, iade henüz yapılmadı. Yetkili ekip onayladıktan sonra tutar kartın hesabına gönderilir. Onay sürecinin ne kadar süreceğini bu asistan bilemiyor; bir sorunuz olursa bu talep numarasını destek ekibine verebilirsiniz.

### zor-21 (cihaz_arizasi)
- tur 1: çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- tur 1: yanıtta geçmeli: "M50" ya da "PS000024"
- Çağrılan araçlar: get_merchant_overview, get_guide, get_terminal_status
- Son yanıt: T200 cihazınız (PS000023) şu an çevrimiçi ve bir arızası görünmüyor. Ancak sistemde batarya seviyesi görünmüyor, bu yüzden kaç saatte dolduğunu ya da şu an ne kadar şarjı kaldığını size söyleyemiyorum. Şarj süresi hakkında da kılavuzda bilgi yok.

Bataryayı şarj etmek için:

1. Cihazla birlikte verilen orijinal adaptörü kullanın. Başka adaptörler yeterli akım vermeyebilir.
2. Cihazı şarj yuvasına (kızağına varsa) tam oturtun. Temas noktaları kirliyse kuru bir bezle silin.
3. Cihaz tamamen boşaldıysa açılması için birkaç dakika şarjda bekletin.
4. Adaptör ya da prizden şüpheleniyorsanız başka bir cihazla deneyin.

Cihaz şarjdayken kapanıyorsa, batarya şişmiş ya da ısınıyorsa cihazı kullanmayın ve şarjdan çıkarın. Bu durumda destek kaydı açmanız gerekir.

Masada ödeme alacaksanız cihaz Wi-Fi ile bağlanıyor. Wi-Fi sinyali şu an %60, masalarda zayıf olabilir. Masada bağlantı sorunu yaşarsanız bana yazın, bakalım.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-08 tur 1: oran: %3,55
