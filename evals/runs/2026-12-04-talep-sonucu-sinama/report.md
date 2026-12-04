# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 25
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 23/25 (%92)
- Araç çağrısı doğruluğu: 24/25 (%96)
- Yanıttaki kesin olgular: 23/25 (%92)
- Maliyet: toplam $0.0332, konuşma başına ortalama $0.00133
- Yanıt süresi (tur başına): ortanca 4.1 sn, en uzun 14.2 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/34 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| cihaz_arizasi | 0/1 (%0) | 0/1 (%0) | 0/1 (%0) |
| gun_sonu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| guvenlik | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| iade_iptal | 7/8 (%88) | 8/8 (%100) | 7/8 (%88) |
| komisyon_taksit | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| ret_kodu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| terminal_cevrimdisi | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| *zor vakalar (kategoriler arası)* | 23/25 (%92) | 24/25 (%96) | 23/25 (%92) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |
| Beklenen araç çağrılmadı | 1 |

## Kalan vakalar (2)

### zor-20 (iade_iptal)
- tur 1: yanıtta geçmeli: "gün sonu"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebiniz oluşturuldu ve yetkili ekibin onayını bekliyor. Henüz iade yapılmadı.

Talep numarası: RR000001
Tutar: 25.638,00 TL
Neden: Müşteri siparişten vazgeçti

Onay verildikten sonra tutar satışın yapıldığı karta geri gönderilir. Talebin durumunu bu konuşmada yeniden sorabilirsiniz.

### zor-21 (cihaz_arizasi)
- tur 1: çağrılmalı: get_guide {"topic": "cihaz_modelleri"}
- tur 1: yanıtta geçmeli: "M50" ya da "PS000024"
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: T200 cihazınız (PS000023) için şarj süresini kaynaklarımda bulamadım, bu yüzden bir saat tahmini vermek istemiyorum. Şarj durumunu isterseniz cihazın anlık batarya seviyesine bakabilirim.

Bataryayı şarj etmek için:

1. Cihazla birlikte verilen orijinal adaptörü kullanın. Başka adaptörler yeterli akım vermeyebilir.
2. Adaptörü ve prizi başka bir cihazla deneyin. Çalışmıyorsa sorun prizde ya da adaptörde olabilir.
3. Cihaz şarj kızağına (yuvasına) konuluyorsa, kızaktaki metal temas noktalarını kuru bir bezle silin ve cihazı yuvaya tam oturtun.
4. Cihaz tamamen boşaldıysa açılması için birkaç dakika şarjda bekletin.

Cihaz şişiyorsa, ısınıyorsa ya da şarjdayken kapanıyorsa kullanmayın, şarjdan çıkarın ve bana bildirin, destek kaydı açarım.

Masalarda ödeme alacağınız için cihazın Wi-Fi ile bağlandığı alanda çalıştığından da emin olun. Bunu kontrol etmemi isterseniz yazın.
