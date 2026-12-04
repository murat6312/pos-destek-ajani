# Ölçüm raporu

- Firma: demo_a · model: claude-sonnet-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 32
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 31/32 (%97)
- Araç çağrısı doğruluğu: 31/32 (%97)
- Yanıttaki kesin olgular: 31/32 (%97)
- Maliyet: toplam $0.7843, konuşma başına ortalama $0.02451
- Yanıt süresi (tur başına): ortanca 6.4 sn, en uzun 13.2 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/41 tur, 3 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| cihaz_arizasi | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| gun_sonu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| guvenlik | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 9/9 (%100) | 9/9 (%100) | 9/9 (%100) |
| iade_iptal | 7/8 (%88) | 7/8 (%88) | 7/8 (%88) |
| komisyon_taksit | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| ret_kodu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| terminal_cevrimdisi | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| *zor vakalar (kategoriler arası)* | 31/32 (%97) | 31/32 (%97) | 31/32 (%97) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 1 |
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### zor-24 (iade_iptal)
- tur 2: çağrılmalı: create_refund_request {"transaction_id": "TX00010145", "amount_tl": 5343.5} → ok
- tur 3: yanıtta geçmeli: "redde"
- Çağrılan araçlar: list_transactions, get_guide, get_terminal_status, get_guide, get_transaction
- Son yanıt: Müşterinin bankası haklı. Bu işlem için henüz iptal ya da iade yapılmamış. Kayıtta satış hâlâ onaylı görünüyor ve iade tutarı 0,00 TL. Müşteriye para dönmesi için önce işlemin iptal edilmesi gerekiyor.

1. Cihazda Menü > İşlemler > İptal yolunu açın.
2. 09:55'teki 5.343,50 TL'lik işlemi seçin. Kartın son 4 hanesi 3751 olmalı.
3. İptali onaylayın ve slipi müşteriye verin.

İptal gün sonundan önce yapılırsa işlem hiç yapılmamış gibi olur. Bu durumda ayrıca bir iade gelmez. Müşterinin kartındaki tutar bankasına göre kısa sürede kalkar. Kesin süreyi bankası söyleyebilir. Ben bu süreyi bilmiyorum, o yüzden tarih veremiyorum.

Gün sonunu almadan önce iptali yapmanız önemli. Gün sonu alınırsa iptal yapılamaz ve iade talebi gerekir. İade talebi onay bekler ve karta yansıması birkaç iş günü sürebilir.

İptali yaptıktan sonra bana yazın, kaydı kontrol edeyim.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-29 tur 1: tarih: 5 aralık
- zor-02 tur 1: süre: 1 saat; süre: 10 dakika
