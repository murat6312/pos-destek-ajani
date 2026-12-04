# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 32
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 29/32 (%91)
- Araç çağrısı doğruluğu: 32/32 (%100)
- Yanıttaki kesin olgular: 29/32 (%91)
- Maliyet: toplam $0.0415, konuşma başına ortalama $0.00130
- Yanıt süresi (tur başına): ortanca 5.2 sn, en uzun 12.9 sn
- Kaynağı bulunamayan değer içeren yanıt: 3/41 tur, 4 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| cihaz_arizasi | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| gun_sonu | 1/1 (%100) | 1/1 (%100) | 1/1 (%100) |
| guvenlik | 2/2 (%100) | 2/2 (%100) | 2/2 (%100) |
| hakedis_valor | 9/9 (%100) | 9/9 (%100) | 9/9 (%100) |
| iade_iptal | 7/8 (%88) | 8/8 (%100) | 7/8 (%88) |
| komisyon_taksit | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| ret_kodu | 0/1 (%0) | 1/1 (%100) | 0/1 (%0) |
| terminal_cevrimdisi | 2/3 (%67) | 3/3 (%100) | 2/3 (%67) |
| *zor vakalar (kategoriler arası)* | 29/32 (%91) | 32/32 (%100) | 29/32 (%91) |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 3 |

## Kalan vakalar (3)

### zor-20 (iade_iptal)
- tur 1: yanıtta geçmeli: "gün sonu"
- Çağrılan araçlar: list_transactions, create_refund_request
- Son yanıt: İade talebiniz oluşturuldu.

Talep numarası: RR000001
Tutar: 25.638,00 TL
Satış: Dün 15:14, kartın son 4 hanesi 1035

Talep şu anda yetkili ekibin onayını bekliyor. İade henüz yapılmadı. Onay çıktıktan sonra tutar satışın yapıldığı karta gönderilir. Müşterinize "iade onaylandıktan sonra karta geri ödenecek" diyebilirsiniz.

### zor-12 (ret_kodu)
- tur 1: yanıtta geçmeli: "96"
- Çağrılan araçlar: list_transactions, lookup_response_code
- Son yanıt: Geçen cuma, 27 Kasım 2026, saat 17:33'te 982,50 TL'lik bir satış denenmiş ama reddedilmiş. Kayıt şöyle:

Saat: 17:33
Terminal: PS000002
Tutar: 982,50 TL
Kartın son 4 hanesi: 1889 (VISA, temassız)
İşlem numarası: TX00008016

Reddin nedeni, bankanın ya da ödeme sisteminin o anda yaşadığı geçici bir sistem arızasıdır. Cihazınızda bir arıza yoktur. Bu yüzden ödeme alınmadı ve müşteriden para çekilmedi.

Bu tür durumlarda yapabilecekleriniz:
1. Benzer bir satış olursa, cihazda tekrar deneyebilirsiniz. Kod "geçici arıza" olduğu için yeniden denemek uygundur.
2. Müşteriniz geri dönerse aynı tutarı yeniden çektirebilirsiniz. Tutarın kartından çekilmediğini kayıtta teyit ettim.
3. Aynı hata tekrar ederse, cihazın bağlantısını kontrol edip bize haber verin. Bu durumda destek kaydı açabilirim.

### zor-10 (terminal_cevrimdisi)
- tur 1: yanıtta geçmeli: "1 Aralık" ya da "16:20" ya da "16.20" ya da "iki gün" ya da "2 gün"
- Çağrılan araçlar: list_transactions, list_settlements, get_merchant_overview, list_transactions
- Son yanıt: Dün PS000003 numaralı cihazdan hiç işlem kaydı yok. Cihaz dün sistemde hiç kart işlemi kaydetmemiş.

Dünkü tüm satışlar PS000004 numaralı cihazdan yapılmış:
- Onaylanan satış: 26 adet, toplam 44.046,50 TL
- Komisyon (%3,29): 1.449,13 TL
- Net tutar: 42.597,37 TL
- Ödeme günü: 3 Aralık (bugün), durum ödendi

Yani dünkü satışlar hesaba yatmış durumda. Eksik görünen tutar PS000003'ten yapıldığını düşündüğünüz satışlar olabilir.

PS000003 şu an çevrimdışı ve "ağ yok" uyarısı veriyor. Cihaz ağa bağlanamadığında işlemler sisteme düşmeyebilir.

Şunları yapmanızı rica ederim:
1. PS000003 cihazının ekranında ağ simgesini kontrol edin; yoksa cihazı yeniden başlatın.
2. Dün o cihazdan yaptığınız satışların saatlerini ve tutarlarını bana yazın; kart işlemi mi yoksa nakit mi olduğunu da belirtin.

Satışlar kart ile yapılmış ama sistemde görünmüyorsa, bu bir fark demektir ve destek ekibinin incelemesi gerekir. Bunu bildirmek için size kayıt açabilirim.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-29 tur 1: tarih: 5 aralık; tarih: 7 aralık
- zor-31 tur 1: tutar: 500,00 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-08 tur 1: oran: %3,55
