# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 50
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 49/50 (%98)
- Araç çağrısı doğruluğu: 50/50 (%100)
- Yanıttaki kesin olgular: 49/50 (%98)
- Maliyet: toplam $0.0429, konuşma başına ortalama $0.00086
- Yanıt süresi (tur başına): ortanca 4.9 sn, en uzun 11.9 sn
- Kaynağı bulunamayan değer içeren yanıt: 4/54 tur, 7 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| gun_sonu | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 5/6 (%83) | 6/6 (%100) | 5/6 (%83) |
| iade_iptal | 7/7 (%100) | 7/7 (%100) | 7/7 (%100) |
| komisyon_taksit | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| ret_kodu | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### valor-01 (hakedis_valor)
- tur 1: yanıtta geçmeli: "7 Aralık" ya da "07.12" ya da "2026-12-07"
- Çağrılan araçlar: get_merchant_overview, list_transactions, list_settlements
- Son yanıt: 2 Aralık'taki onaylı satışınız (saat 16:49, 21.593,50 TL, tek çekim) için hesap tarihi 5 Aralık 2026 olarak görünüyor. İşyerinizdeki ödeme günü 3 gün sonrasıdır.

Ancak sistemde bu satışın hakediş kaydı henüz görünmüyor. 2 .-6. Aralık aralığındaki kayıtlarda 2 Aralık satışı yer almıyor, bu yüzden tutarı ve kesinti kalemlerini kesin olarak doğrulayamıyorum.

Tahmini tutar (tek çekim komisyon oranınız %2,69 üzerinden hesaplandı):
Brüt satış: 21.593,50 TL
Komisyon: yaklaşık 580,79 TL
Tahmini net: yaklaşık 21.012,71 TL

Ödeme gününde hesabınıza bu tutar yatmazsa, ya da tutar farklı çıkarsa bana tekrar yazın. Durumu destek ekibine kayıt olarak iletebilirim. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- belirsiz-02 tur 1: tarih: 1 aralık
- valor-01 tur 1: tutar: 580,79 tl; tutar: 21.012,71 tl; tarih: 5 aralık
- komisyon-03 tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- cevrimdisi-02 tur 1: süre: 1 dakika
