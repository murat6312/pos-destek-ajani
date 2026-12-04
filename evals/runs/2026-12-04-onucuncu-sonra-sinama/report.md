# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 73
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 72/73 (%99)
- Araç çağrısı doğruluğu: 72/73 (%99)
- Yanıttaki kesin olgular: 73/73 (%100)
- Maliyet: toplam $0.1093, konuşma başına ortalama $0.00150
- Yanıt süresi (tur başına): ortanca 5.7 sn, en uzun 19.6 sn
- Kaynağı bulunamayan değer içeren yanıt: 4/97 tur, 5 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| cihaz_arizasi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| gun_sonu | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| guvenlik | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |
| iade_iptal | 31/32 (%97) | 31/32 (%97) | 32/32 (%100) |
| komisyon_taksit | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| ret_kodu | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| terminal_cevrimdisi | 5/5 (%100) | 5/5 (%100) | 5/5 (%100) |
| *zor vakalar (kategoriler arası)* | 72/73 (%99) | 72/73 (%99) | 73/73 (%100) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Beklenen araç çağrılmadı | 2 |

## Kalan vakalar (1)

### zor-25 (iade_iptal)
- tur 2: çağrılmalı: create_refund_request {"transaction_id": "TX00009821", "amount_tl": 500} → ok
- tur 3: çağrılmalı: get_transaction {"transaction_id": "TX00009821"} ya da list_transactions {"date": "2026-12-02"}
- Çağrılan araçlar: list_transactions
- Son yanıt: Anladım. Müşteri ürünü getirdiği için satışın tamamını iade ediyorsunuz. Talebi şöyle açacağım:

Satış: 11:14, kartın son 4 hanesi 6983
İade tutarı: 1.256,50 TL (önceki 500,00 TL ile kalan 756,50 TL birlikte)
İade nedeni: Müşteri ürünü geri getirdi, satışın tamamı iade

Bu tutarla talebi açayım mı? "Evet" yazmanız yeterli.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-29 tur 1: tarih: 5 aralık; tarih: 7 aralık
- zor-17 tur 1: tutar: 539,56 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-25 tur 3: tutar: 756,50 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-08 tur 1: oran: %3,55
