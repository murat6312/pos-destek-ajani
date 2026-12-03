# Karekodla ödeme

Karekodla ödemede kart okutulmaz: cihaz ekranda bir karekod üretir, müşteri kendi banka uygulamasıyla okutup ödemeyi onaylar. YN20 ve A8 modellerinde vardır.

Adımlar:

1. Tutarı girin ve "Karekod" tuşuna basın.
2. Müşteri ekrandaki kodu banka uygulamasıyla okutur ve uygulamada onaylar.
3. Cihaz "Onaylandı" yazıp slip basar. Slip basılmadan ürünü teslim etmeyin.

Bilinmesi gerekenler:

- Karekod 90 saniye geçerlidir. Süre dolarsa işlem Q1 koduyla kapanır; ödeme alınmamıştır, yeni kod üretilir.
- Müşteri uygulamada onaylamazsa işlem Q2 koduyla kapanır; ödeme alınmamıştır.
- Karekod işlemlerinin kaydında kartın son dört hanesi yerine 0000 görünür; bu bir hata değildir.
- Karekod işlemlerinde taksit yapılamaz.
- İptal ve iade kartlı işlemlerle aynı kurallara bağlıdır.

**Destek kaydı ne zaman açılır:** Müşteri uygulamasında ödemenin onaylandığını gösteriyor ama cihaz Q1 ya da Q2 ile kapandıysa. Kayda işlemin saati ve tutarı yazılır; müşteriden ikinci kez ödeme alınmadan önce kayıt açılmalıdır.
