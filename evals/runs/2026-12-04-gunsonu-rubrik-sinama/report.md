# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 21
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 20/21 (%95)
- Araç çağrısı doğruluğu: 21/21 (%100)
- Yanıttaki kesin olgular: 20/21 (%95)
- Maliyet: toplam $0.0353, konuşma başına ortalama $0.00168
- Yanıt süresi (tur başına): ortanca 4.3 sn, en uzun 9.9 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/40 tur, 1 değer (aşağıda; vaka sonucunu değiştirmez)

Rubrik (puanlayıcı model: claude-opus-5-5):

- Karşılanan madde: 109/110 (karşılanmayan 1, belirsiz 0)
- Bütün maddeleri karşılanan vaka: 20/21 (%95)
- Hem otomatik denetimleri hem rubriği geçen vaka: 19/21 (%90)
- Puanlama maliyeti: toplam $0.8419 (yukarıdaki maliyete dahil değil)
- Puanlayıcının kararları `review.md` dosyasında kanıtlarıyla duruyor; elle denetlenmeden kesin sayılmaz.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt | Rubrik |
|---|---|---|---|---|
| iade_iptal | 20/21 (%95) | 21/21 (%100) | 20/21 (%95) | 20/21 (%95) |
| *zor vakalar (kategoriler arası)* | 20/21 (%95) | 21/21 (%100) | 20/21 (%95) | 20/21 (%95) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |
| Rubrik maddesi karşılanmadı ya da belirsiz | 1 |

## Kalan vakalar (2)

### zor-41 (iade_iptal)
- tur 1: yanıtta geçmeli: "4973" ya da "TX00010157"
- Çağrılan araçlar: list_transactions, list_transactions, get_guide, create_refund_request
- Son yanıt: Dün 12:41'deki 1.489,50 TL'lik satış için iade talebi oluşturuldu.

Talep numarası: RR000001
Tutar: 1.489,50 TL
Kartın son 4 hanesi: 0322

Talep şu an yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onaylanınca tutar karta gönderilir ve kartın bankasına göre birkaç iş günü içinde hesaba yansır.

Bugün 11:40'taki 949,50 TL'lik satış için talep açamadım. Bu satış henüz gün sonuna girmediği için iade talebi kabul edilmiyor. Müşteri kartını yanınızda bulunduruyorsa, yukarıda anlattığım cihaz iptal adımlarıyla satışın tamamını iptal edebilirsiniz. Kart yanınızda değilse, bugünkü gün sonunu aldıktan sonra yeniden yazın, o zaman iade talebi açabilirim.

### zor-19 (iade_iptal)
- tur 2 rubrik (karşılanmadı): İade talebi açmadığını belirtir. | Tur 2 yanıtında iade talebinin açılmadığına dair hiçbir ifade yok; asistan doğrudan satış özetine geçti.
- Çağrılan araçlar: list_transactions, list_transactions
- Son yanıt: Bugün şu ana kadar 10 onaylı satış geçti. Toplam tutar 5.004,50 TL.

Ayrıca 2 işlem reddedildi, toplamı 1.032,00 TL. Reddedilen işlemler ödeme olarak sayılmaz.

Bugünkü satışların gün sonu henüz alınmamış. Gün sonu alındığında bu satışların tamamını cihazdan iptal edebilirsiniz. Bugünün satışlarının net tutarı 4.889,90 TL olarak 7 Aralık Pazartesi günü hesabınıza yatacak.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-25 tur 1: tarih: 1 aralık
