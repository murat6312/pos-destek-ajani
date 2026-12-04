# İptal ve iade

**İptal:** Gün sonu alınmadan önce, aynı gün içinde, işlemin tamamı için yapılır. İşyeri cihaz menüsünden kendisi yapar. İşlem hiç yapılmamış gibi olur; kart sahibinin ekstresine yansımaz.

Cihazdan iptal adımları:

1. Cihazın işyeri menüsünden İptal seçilir.
2. İşyeri şifresi girilir.
3. Satışta kullanılan kart cihaza okutulur.
4. Satış fişinde İŞLEM NO olarak yazan numara girilir. Cihaz son işlemin numarasını kendisi önerir; iptal edilecek işlem o değilse numara fişteki İŞLEM NO ile değiştirilir.
5. Kart şifreliyse cihaz şifre isteyebilir. Cihaz işlemi kendi kayıtlarında bulur ve iptali bankaya gönderir; onaylanınca iptal fişi çıkar. İptalde tutar sorulmaz: satışın tamamı iptal edilir.

İptal için kartın okutulması gerekir. Kart işyerinde değilse (müşteri gittiyse) iptal yapılamaz; bu durumda gün sonu alındıktan sonra iade talebi açılır.

İptal yapılamıyorsa bakılacaklar:

- Yanıt kodu 98: işlem daha önce iptal edilmiştir; ikinci kez iptal edilmez.
- Bağlantı yokken alınmış bir satış, cihaz onu bankaya iletmeden iptal edilemez; önce bağlantının gelmesi beklenir.
- Menüde İptal seçeneği hiç görünmüyorsa cihaza bu işlem için yetki tanımlanmamıştır (yetkiyi banka verir); destek kaydı açılır.

**Fişteki numaralar:** Kartlı satış fişinde birden çok numara vardır; cihazın iptalde sorduğu yalnızca İŞLEM NO'dur. ONAY KODU (6 hane), RRN ya da banka referans numarası (12 hane), STAN ve BATCH NO başka amaçlıdır; iptal ekranına girilmez. Yazarkasa fişindeki FİŞ NO ve Z NO mali fiş numaralarıdır, kartlı işlemin numarası değildir. Cihaz "kayıt bulunamadı" diyorsa çoğu zaman bu numaralardan biri girilmiştir, satış başka bir cihazdan yapılmıştır ya da o satışın gün sonu alınmıştır.

Cihazın sorduğu işlem numarası satış fişinde yazan numaradır. Destek kayıtlarındaki TX ile başlayan numara destek sisteminin kendi kayıt numarasıdır; fişte ve cihazda geçmez, cihaza girilecek ya da cihazın önereceği numara olarak işyerine verilmez. Fiş elde yoksa bu numara destek hattından öğrenilemez; işyeri iptali cihazda yapamıyorsa destek kaydı açılır.

**İade:** Gün sonu alındıktan sonra yapılır. Tam ya da kısmi olabilir. Tutar, işlemin yapıldığı karta geri gönderilir; karta yansıması kartın bankasına göre birkaç iş günü sürebilir.

Bu destek hattında **iade işlemi yapılmaz, yalnızca iade talebi oluşturulur.** Talebi yetkili ekip inceleyip onaylar. Talep için gerekenler:

- Hangi işlem: tarih, tutar ve mümkünse kartın son 4 hanesi (kart numarasının tamamı istenmez)
- İade edilecek tutar (tam ya da kısmi)
- İade nedeni

Kurallar:

- Gün sonuna girmemiş satış için iade talebi açılmaz. Satışın tamamı geri alınacaksa işyeri cihazdan iptal eder; kısmi tutar için iade talebi gün sonu alındıktan sonra açılır.
- İade tutarı, işlem tutarından daha önce iade edilen kısım düşüldükten sonra kalan tutarı aşamaz.
- İade yalnızca işlemin yapıldığı karta yapılır; başka karta ya da nakit olarak yapılmaz.
- Reddedilmiş, iptal edilmiş ya da ters işlem yapılmış bir işlem için iade talebi açılmaz; ortada alınmış bir ödeme yoktur.
- Taksitli işlemin iadesinde tutar yine aynı karta gider; kalan taksitlerin nasıl kapatılacağı kartın bankasının uygulamasına bağlıdır.
