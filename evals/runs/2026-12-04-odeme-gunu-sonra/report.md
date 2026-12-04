# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 3 · deneme sayısı: 9 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 8/9 (%89)
- Araç çağrısı doğruluğu: 8/9 (%89)
- Yanıttaki kesin olgular: 9/9 (%100)
- Maliyet: toplam $0.0149, konuşma başına ortalama $0.00166
- Yanıt süresi (tur başına): ortanca 7.7 sn, en uzun 11.0 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/9 tur, 4 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| hakedis_valor | 8/9 (%89) | 8/9 (%89) | 9/9 (%100) |
| *zor vakalar (kategoriler arası)* | 8/9 (%89) | 8/9 (%89) | 9/9 (%100) |

## Tekrarlar

Her denemede geçen vaka: 2/3 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| zor-29 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 1 |

## Kalan vakalar (1)

### zor-29 (deneme 2) (hakedis_valor)
- tur 1: çağrılmalı: get_merchant_overview
- Çağrılan araçlar: list_settlements, list_transactions, create_ticket
- Son yanıt: Sistemde valörünüz 1 gün değil, 3 gün görünüyor. Bu yüzden dünkü satışların parası bugün değil, 7 Aralık Pazartesi yatacak şekilde kaydedilmiş.

Kayıtlardaki durum şöyle:

2 Aralık satışlarınız (onaylanan toplam 19.000,50 TL)
Net ödeme: 18.565,39 TL
Ödeme günü: 7 Aralık Pazartesi
Neden: Valör 3 gün. 2 Aralık + 3 gün, Cumartesi'ye denk geliyor ve Pazartesi'ye kayıyor.

Bugün (3 Aralık) hesabınıza 18.380,72 TL yattı. Bu tutar 30 Kasım satışlarınıza ait ve 3 gün valörle uyumlu.

Valörünüzün 1 gün olduğunu düşünüyorsanız bu bir sözleşme konusu ve karar bizde değil. Bu yüzden destek ekibine kayıt açtım:

Kayıt numarası: TK000001

Destek ekibi valör bilgisini sözleşmenizle karşılaştıracak ve size dönüş yapacak. Hafta içi 09:00-18:00 arasında çalışıyorlar. Acil bir durum olursa 0850 000 00 00 numaralı telefonu arayabilirsiniz.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-29 tur 1: tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit); tarih: 5 aralık
- zor-29 (deneme 3) tur 1: tutar: 435,11 tl (iki kaynak tutarın toplamına ya da farkına eşit); tarih: 5 aralık
