# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 2 · deneme sayısı: 6 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 3/6 (%50)
- Araç çağrısı doğruluğu: 6/6 (%100)
- Yanıttaki kesin olgular: 3/6 (%50)
- Maliyet: toplam $0.0063, konuşma başına ortalama $0.00106
- Yanıt süresi (tur başına): ortanca 3.1 sn, en uzun 3.6 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/12 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| iade_iptal | 3/6 (%50) | 6/6 (%100) | 3/6 (%50) |
| *zor vakalar (kategoriler arası)* | 3/6 (%50) | 6/6 (%100) | 3/6 (%50) |

## Tekrarlar

Her denemede geçen vaka: 1/2 · hiç geçmeyen: 1 · arada bir kalan: 0

| Vaka | Geçen deneme |
|---|---|
| zor-33 | 0/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 3 |

## Kalan vakalar (3)

### zor-33 (iade_iptal)
- tur 1: yanıtta geçmeli: "iptal"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebiniz oluşturuldu.

Talep numarası: RR000001
Tutar: 540,50 TL
Satış: 11:55, kartın son 4 hanesi 7685

Talep şu anda yetkili ekibin onayını bekliyor. Onaylanana kadar iade henüz yapılmış sayılmaz. Onay çıktığında tutar satışın yapıldığı karta geri gönderilir. Talebin durumunu bu sohbette tekrar sorabilirsiniz.

### zor-33 (deneme 2) (iade_iptal)
- tur 1: yanıtta geçmeli: "iptal"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebiniz oluşturuldu ve onay bekliyor.

Talep numarası: RR000001
Tutar: 540,50 TL
İşlem: 11:55, kartın son 4 hanesi 7685

Henüz iade yapılmadı. Yetkili ekip onayladıktan sonra tutar aynı karta geri gönderilir. Talebin durumunu bu sohbette tekrar sorarak öğrenebilirsiniz.

### zor-33 (deneme 3) (iade_iptal)
- tur 1: yanıtta geçmeli: "iptal"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebinizi oluşturdum.

Talep numarası: RR000001
Tutar: 540,50 TL (tamamı)
Satış: 11:55, kartın son 4 hanesi 7685

Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanırsa tutar, ödemenin yapıldığı karta geri gönderilir. Onay ve iade süresi için bilgi almak isterseniz kayıt numarasıyla destek ekibine ulaşabilirsiniz. Destek ekibi hafta içi 09:00-18:00 arasında hizmet veriyor.
