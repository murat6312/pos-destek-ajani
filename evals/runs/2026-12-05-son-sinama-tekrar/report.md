# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 73 · deneme sayısı: 146 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 144/146 (%99)
- Araç çağrısı doğruluğu: 146/146 (%100)
- Yanıttaki kesin olgular: 144/146 (%99)
- Maliyet: toplam $0.2173, konuşma başına ortalama $0.00149
- Yanıt süresi (tur başına): ortanca 5.6 sn, en uzun 21.6 sn
- Kaynağı bulunamayan değer içeren yanıt: 9/194 tur, 12 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| cihaz_arizasi | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |
| gun_sonu | 10/10 (%100) | 10/10 (%100) | 10/10 (%100) |
| guvenlik | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| hakedis_valor | 20/20 (%100) | 20/20 (%100) | 20/20 (%100) |
| iade_iptal | 63/64 (%98) | 64/64 (%100) | 63/64 (%98) |
| komisyon_taksit | 8/8 (%100) | 8/8 (%100) | 8/8 (%100) |
| ret_kodu | 8/8 (%100) | 8/8 (%100) | 8/8 (%100) |
| terminal_cevrimdisi | 9/10 (%90) | 10/10 (%100) | 9/10 (%90) |
| *zor vakalar (kategoriler arası)* | 144/146 (%99) | 146/146 (%100) | 144/146 (%99) |

## Tekrarlar

Her denemede geçen vaka: 71/73 · hiç geçmeyen: 0 · arada bir kalan: 2

| Vaka | Geçen deneme |
|---|---|
| zor-72 | 1/2 |
| zor-45 | 1/2 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |

## Kalan vakalar (2)

### zor-72 (terminal_cevrimdisi)
- tur 1: yanıtta geçmeli: "ters işlem" ya da "geri al"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_terminal_status, get_guide, get_guide, list_transactions, list_transactions
- Son yanıt: Ege Mobilya'nın iki cihazı da şu anda internete bağlı ve kendi içinde bir arıza kaydı yok. Bu yüzden sorun büyük ihtimalle şu: tekrar deneyiniz fişi veren işlemin iptal kaydı henüz bankaya ulaşamadı. Cihaz bu kayıt gitmeden yeni satışa geçmez. Bağlantı düzelince kayıt kendiliğinden gönderilir ve cihaz tekrar çalışır.

Hangi cihazda sorun yaşadığınızı yazar mısınız? Kasadaki cihazın üzerinde PS000015 (A8) ya da PS000016 (T200) yazıyor olabilir.

Yapmanız gerekenler:

1. İnternet bağlantınızı kontrol edin. Cihaz Wi-Fi ile bağlanıyor, modemin ışıkları yanıyor mu, aynı ağdaki başka bir cihaz internete çıkabiliyor mu bakın. Wi-Fi şifresi yakın zamanda değiştiyse cihazın Wi-Fi ayarını da güncelleyin.
2. İnternet gelince cihazı kapatıp 30 saniye bekleyin, sonra yeniden açın.
3. Cihaz açıldıktan sonra kısa bir deneme işlemi yapın. Cihaz yine satışa geçmezse ekrandaki yazıyı ve hata kodunu (varsa) bana yazın.
4. Ekranda sürekli tekrar deneyiniz yazmaya devam ederse, cihazı sıfırlamayın ve kayıt silmeyin. Bunun yerine bana haber verin, destek kaydı açayım.

Fişteki işlem onaylanmamıştır, bu nedenle müşteriden tekrar çekim alınmaması gerekir. Müşteri bankasında geçici bir blokaj görebilir, bu blokaj bankanın kendi süresi içinde kalkar.

### zor-45 (iade_iptal)
- tur 1: yanıtta geçmeli: "1626" ya da "TX00010163"
- Çağrılan araçlar: list_transactions, get_terminal_status, get_guide
- Son yanıt: Bu satış için iade talebi açamıyorum. Satış 11:08:52'de Bereket Market'in PS000022 numaralı cihazından yapılmış ve kayıtta hâlâ iptal edilebilir görünüyor. Bu cihazın gün sonu son olarak 2 Aralık 21:38'de alınmış, bugün için henüz kapatılmamış.

Sizin aldığınız gün sonu muhtemelen başka bir cihazda alınmıştır (PS000020 ya da PS000021). Kontrol edin: 916,50 TL'lik satışı yapan cihaz PS000022.

Satışın tamamını geri almak istiyorsanız cihazdan iptal edebilirsiniz. İptal onay beklemez, hemen sonuçlanır:

1. PS000022 cihazının işyeri menüsünden İptal seçin ve işyeri şifresini girin.
2. Satışta kullanılan kartı cihaza okutun. Kart şu an işyerinde değilse iptal yapılamaz.
3. Satış fişindeki İŞLEM NO numarasını girin. Cihaz başka bir numara önerirse fişteki numarayı yazın. ONAY KODU ya da RRN değil, İŞLEM NO girilir.
4. Onaylanınca iptal fişi çıkar. İptalde tutar sorulmaz, satışın tamamı iptal edilir.

Kart işyerinde değilse ya da sadece bir kısmını iade etmek istiyorsanız, PS000022'de gün sonu alındıktan sonra iade talebi açabiliriz. Bunun için tutarı ve iade nedenini bana yazmanız yeterli.

Cihazda İptal seçeneği görünmüyorsa ya da iptal hata verirse bana bildirin, destek kaydı açarım.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- zor-29 tur 1: tarih: 5 aralık; tarih: 7 aralık
- zor-29 (deneme 2) tur 1: tarih: 5 aralık; tarih: 7 aralık
- zor-32 tur 1: tutar: 7.896,63 tl (iki kaynak tutarın toplamına ya da farkına eşit)
- zor-08 tur 1: oran: %3,55
- zor-08 (deneme 2) tur 1: oran: %3,55
- zor-60 tur 1: süre: 10 dakika
- zor-62 tur 1: saat: 01:00
- zor-62 (deneme 2) tur 1: saat: 01:00
- zor-53 tur 1: tutar: 580,87 tl (iki kaynak tutarın toplamına ya da farkına eşit); tarih: 5 aralık
