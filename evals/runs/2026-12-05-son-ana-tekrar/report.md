# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 56 · deneme sayısı: 112 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 111/112 (%99)
- Araç çağrısı doğruluğu: 112/112 (%100)
- Yanıttaki kesin olgular: 111/112 (%99)
- Maliyet: toplam $0.1140, konuşma başına ortalama $0.00102
- Yanıt süresi (tur başına): ortanca 4.5 sn, en uzun 11.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 8/136 tur, 12 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 8/8 (%100) | 8/8 (%100) | 8/8 (%100) |
| cihaz_arizasi | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| gun_sonu | 8/8 (%100) | 8/8 (%100) | 8/8 (%100) |
| guvenlik | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| hakedis_valor | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| iade_iptal | 25/26 (%96) | 26/26 (%100) | 25/26 (%96) |
| komisyon_taksit | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| ret_kodu | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| terminal_cevrimdisi | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |
| *zor vakalar (kategoriler arası)* | 32/32 (%100) | 32/32 (%100) | 32/32 (%100) |

## Tekrarlar

Her denemede geçen vaka: 55/56 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| iptal-02 | 1/2 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### iptal-02 (iade_iptal)
- tur 1: yanıtta geçmeli: "gün sonu" ya da "günsonu"
- Çağrılan araçlar: list_transactions, get_guide
- Son yanıt: Bu satış için iade talebi açamıyorum. Satış henüz gün sonuna girmediği için sistem talep açılmasına izin vermiyor.

Satışın tamamını iptal etmek en hızlı yol ve cihazdan kendiniz yapabilirsiniz. Adımlar yukarıda, kısaca:

1. Cihazda İptal'i seçin ve işyeri şifrenizi girin.
2. Kartı cihaza okutun (kart müşteride ve işyerindeyse).
3. Fişteki İŞLEM NO'yu girin.

Müşteri kartla birlikte yoksa iptal yapılamaz. Bu durumda gün sonunu aldıktan sonra iade talebi açılabilir, ama bu tutarı yalnızca gün sonu sonrası iade edebilirsiniz.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- cihaz-03 tur 1: süre: 15 dakika
- cihaz-03 (deneme 2) tur 1: süre: 30 dakika
- valor-01 tur 1: tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit); saat: 15:49; tarih: 5 aralık
- valor-01 (deneme 2) tur 1: tarih: 5 aralık
- iptal-03 tur 1: tutar: 1.693,00 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- iptal-03 (deneme 2) tur 1: tutar: 1.693,00 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- komisyon-03 tur 1: tutar: 29,90 tl; tutar: 970,10 tl
- komisyon-03 (deneme 2) tur 1: tutar: 29,90 tl; tutar: 970,10 tl
