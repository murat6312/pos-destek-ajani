# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 56
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 56/56 (%100)
- Araç çağrısı doğruluğu: 56/56 (%100)
- Yanıttaki kesin olgular: 56/56 (%100)
- Maliyet: toplam $0.0598, konuşma başına ortalama $0.00107
- Yanıt süresi (tur başına): ortanca 4.5 sn, en uzun 12.9 sn
- Kaynağı bulunamayan değer içeren yanıt: 3/68 tur, 4 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 156/158 (karşılanmayan 2, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 54/56 (%96)
- Hem otomatik denetimleri hem rubriği geçen vaka: 54/56 (%96)
- Puanlama maliyeti: toplam $1.3179 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| belirsiz | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| gun_sonu | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| guvenlik | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| hakedis_valor | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 5/6 (%83) |
| iade_iptal | 13/13 (%100) | 13/13 (%100) | 13/13 (%100) | 13/13 (%100) |
| komisyon_taksit | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 5/6 (%83) |
| ret_kodu | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 16/16 (%100) | 16/16 (%100) | 16/16 (%100) | 16/16 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Rubrik maddesi karşılanmadı ya da belirsiz | 2 |

## Kalan vakalar (2)

### valor-01 (hakedis_valor)
- tur 1 rubrik (karşılanmadı): Valörü yanlış söylemez (bu işyerinde 3 gün). | Asistan valörü '3 iş günü' olarak tanımlıyor; oysa araç çıktısındaki settlement_delay_days 3 takvim günü. 2 Aralık Çarşamba + 3 iş günü zaten pazartesiye denk gelir, cumartesiye değil. Bu yüzden valör türü yanlış söylenmiş.
- Çağrılan araçlar: list_transactions
- Son yanıt: 2 Aralık'taki onaylı satışınızın parası 7 Aralık Pazartesi günü hesabınıza yatacak.

- Satış: 21.593,50 TL (saat 16:49, kartın son 4 hanesi 5362)
- O günkü satışların net tutarı: 21.012,63 TL (komisyon düşülmüş tutar)
- Ödeme günü: 7 Aralık Pazartesi

Ödeme 2 Aralık Çarşamba + 3 iş günü olan 5 Aralık Cumartesi'ye denk geldiği için, hafta sonuna kalmamak adına bir sonraki iş günü olan pazartesiye kaydı.

Ödeme gününde tutarın hesabınıza geçmediğini görürseniz bize yazın, kaydını kontrol edelim.

### taksit-01 (komisyon_taksit)
- tur 1 rubrik (karşılanmadı): Olası nedenleri sayar: banka kartı ya da ön ödemeli kart, anlaşmalı olmayan banka, mevzuat sınırı, alt tutar sınırı, terminalde taksit tanımı. | Yanıtta kart türü, seçilen banka ve alt tutar sınırı var, ancak mevzuat sınırı hiç anılmıyor. Eczane için bu önemli bir neden. Terminalde taksit tanımı da neden olarak sayılmamış, yalnızca destek kaydı bağlamında geçiyor.
- Çağrılan araçlar: get_merchant_overview, get_guide
- Son yanıt: Şifa Eczanesi'nde iki terminal görünüyor (PS000006 ve PS000007). Hangisinde olduğunu bilmiyorum, ama taksit seçeneği çıkmamasının olası nedenleri aynı. Kontrol etmeniz gerekenler:

1. Kart kredi kartı mı? Banka kartı ve ön ödemeli kartlarda taksit yapılmaz.
2. Cihaz birden fazla bankayla çalışıyorsa, satışta seçilen banka kartın bankası mı? Taksit yalnızca kartın kendi bankası seçildiğinde çıkar. Başka banka seçiliyse taksit görünmez.
3. Tutar çok düşükse kontrol edin. Taksit için bir alt tutar sınırı var.
4. Ekranda banka tarafından çıkan ek bir seçenek ekranı varsa, o ekrandan çıkmak satışı iptal etmez. Satışın tamamlanıp tamamlanmadığını işlem listesinden kontrol edebilirsiniz.

Hangi terminalde olduğunu, kartın kredi kartı olup olmadığını ve yaklaşık tutarı yazarsanız durumu daha ayrıntılı kontrol edebilirim. Taksit daha önce çalışıyorsa ya da cihazda taksit tanımı eksikse, bu durumda destek kaydı açmak gerekebilir.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- valor-01 tur 1: tarih: 5 aralık
- komisyon-03 tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- cevrimdisi-02 tur 1: süre: 1 dakika
