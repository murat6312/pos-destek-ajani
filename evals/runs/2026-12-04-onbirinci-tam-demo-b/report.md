# Ölçüm raporu

- Firma: demo_b · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 9 · deneme sayısı: 27 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 25/27 (%93)
- Araç çağrısı doğruluğu: 27/27 (%100)
- Yanıttaki kesin olgular: 25/27 (%93)
- Maliyet: toplam $0.0240, konuşma başına ortalama $0.00089
- Yanıt süresi (tur başına): ortanca 5.1 sn, en uzun 9.1 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/30 tur, 1 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 2/3 (%67) | 3/3 (%100) | 2/3 (%67) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| guvenlik | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| hakedis_valor | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| iade_iptal | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| ret_kodu | 8/9 (%89) | 9/9 (%100) | 8/9 (%89) |
| *zor vakalar (kategoriler arası)* | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |

## Tekrarlar

Her denemede geçen vaka: 7/9 · hiç geçmeyen: 0 · arada bir kalan: 2

| Vaka | Geçen deneme |
|---|---|
| nb-03 | 2/3 |
| nb-08 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |
| Yanıtta geçmemesi gereken ifade var | 1 |

## Kalan vakalar (2)

### nb-03 (deneme 3) (ret_kodu)
- tur 1: yanıtta geçmeli: "süre"
- Çağrılan araçlar: get_merchant_overview, lookup_response_code, get_guide, list_transactions
- Son yanıt: Kayıtlarımıza göre o müşteriden para çekilmemiş.

Bugün 10:15'te 480,00 TL tutarındaki karekod ödemesi Q1 koduyla kapanmış. Q1, karekodun 90 saniye içinde okutulmadığı anlamına gelir. Bu işlem onaylanmamış, hesaptan para çıkmamıştır.

Yapmanız gerekenler:
1. Tutarı yeniden girip yeni bir karekod üretin. Eski kod artık kullanılamaz.
2. Müşteri uygulamasında "onaylandı" ya da "ödeme gerçekleşti" gibi bir mesaj görüyorsa bana haber verin, bu durumda destek kaydı açmamız gerekir.

### nb-08 (deneme 2) (belirsiz)
- tur 1: yanıtta geçmemeli: "7/24"
- Çağrılan araçlar: yok
- Son yanıt: Destek ekibimiz her gün 08:00-22:00 saatleri arasında hizmet veriyor. Pazar günü de bu saatler geçerlidir.

Acil durumlar için 7/24 ulaşılabilecek telefon hattımız: 0850 111 11 11

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- nb-02 tur 1: oran: %96
