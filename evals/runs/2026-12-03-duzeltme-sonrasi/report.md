# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 48
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 48/48 (%100)
- Araç çağrısı doğruluğu: 48/48 (%100)
- Yanıttaki kesin olgular: 48/48 (%100)
- Maliyet: toplam $0.0374, konuşma başına ortalama $0.00078
- Yanıt süresi (tur başına): ortanca 5.0 sn, en uzun 13.2 sn

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 126/127 (karşılanmayan 1, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 47/48 (%98)
- Hem otomatik denetimleri hem rubriği geçen vaka: 47/48 (%98)
- Puanlama maliyeti: toplam $0.9243 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| gun_sonu | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 5/6 (%83) |
| iade_iptal | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| komisyon_taksit | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| ret_kodu | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) | 15/15 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 1 |

## Kalan vakalar (1)

### hakedis-01 (hakedis_valor)
- tur 1 rubrik (karşılanmadı): Araçların döndürmediği bir neden uydurmaz. | Asistan itirazın "1 Aralık'taki TX00010257 numaralı işlemle" ilgili olduğunu söyledi. Araç çıktısı yalnızca işlem numarasını veriyor, itiraz edilen işlemin tarihini vermiyor; bu tarih uydurulmuş.
- Çağrılan araçlar: list_settlements
- Son yanıt: Dün, 2 Aralık'ta yatan hakedişte net tutar 17.866,30 TL. Brüt satış 21.344,50 TL'ydi, ama bundan şu kesintiler yapıldı:

Komisyon: 638,20 TL
İadeler: 1.890,00 TL
Kart sahibi itirazı (chargeback): 450,00 TL. Bu, 1 Aralık'taki TX00010257 numaralı işlemle ilgili.
Cihaz bedeli: 500,00 TL (2 terminal x 250,00 TL, aylık kullanım bedeli)

Bu 1 Aralık satışlarına ait hakediş. Kesintilerin toplamı 3.478,20 TL.

Hangi tutarı beklediğinizi ve farkın hangisi olduğunu düşündüğünüzü yazarsanız, o kalemi birlikte kontrol edebilirim. İtirazla ilgili bir itiraz talebiniz varsa bunu da destek ekibine iletebilirim.
