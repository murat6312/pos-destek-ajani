# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 25 · deneme sayısı: 75 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 74/75 (%99)
- Araç çağrısı doğruluğu: 75/75 (%100)
- Yanıttaki kesin olgular: 74/75 (%99)
- Maliyet: toplam $0.1290, konuşma başına ortalama $0.00172
- Yanıt süresi (tur başına): ortanca 4.6 sn, en uzun 12.1 sn
- Kaynağı bulunamayan değer içeren yanıt: 1/138 tur, 1 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| iade_iptal | 74/75 (%99) | 75/75 (%100) | 74/75 (%99) |
| *zor vakalar (kategoriler arası)* | 74/75 (%99) | 75/75 (%100) | 74/75 (%99) |

## Tekrarlar

Her denemede geçen vaka: 24/25 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| zor-42 | 2/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### zor-42 (iade_iptal)
- tur 1: yanıtta geçmeli: "9004" ya da "TX00010184"
- Çağrılan araçlar: list_transactions, get_guide, get_terminal_status, get_transaction, create_ticket
- Son yanıt: Talebi açamıyorum. Kayıtta 11:50'deki 2.312,50 TL'lik satış (kartın son 4 hanesi 9004) hâlâ gün sonuna girmemiş görünüyor. Sistem bu satış için iade talebini kabul etmiyor.

Bunun için destek kaydı açtım: TK000001. Kayıtta PS000028 numaralı cihazın son gün sonunun dün 21:37'de alındığı, bugün için alınmış bir gün sonu görünmediği yazıyor. Gün sonunu başka bir cihazda almış olabilirsiniz; ekip bunu kontrol edecek ve size dönüş yapacak. Destek ekibi hafta içi 09:00-18:00 arasında çalışıyor.

Bu arada, müşteri hâlâ işyerindeyse satışın tamamını cihazdan iptal edebilirsiniz. Cihazın işyeri menüsünden İptal'i seçin, işyeri şifrenizi girin, kartı okutun ve fişteki işlem numarasını girin. Müşteri gittiyse iptal yapılamaz; o durumda gün sonu görünür olduktan sonra iade talebini yeniden açabiliriz.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-39 (deneme 3) tur 1: süre: 2026 saat
