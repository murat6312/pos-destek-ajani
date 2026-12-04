# Para çekildi ama slip çıkmadı / işlem askıda kaldı

Ne olur: Terminal, bankadan yanıt alamadan zaman aşımına uğrarsa işlemi kendiliğinden geri alır (ters işlem). İşlem listesinde bu işlem "ters işlem yapıldı" (REVERSED) durumunda görünür ve işyerine ödeme yapılmaz.

Kart sahibi tarafında: Bankası tutarı kısa süreliğine bloke etmiş olabilir. Bu bloke bir çekim değildir; kartın bankasının uygulamasına göre kendiliğinden kalkar. Süre bankaya göre değiştiği için kesin gün sözü verilmez; kart sahibi bankasından takip eder.

**Ters işlem bankaya ulaşana kadar cihaz yeni satışa geçmez.** Bağlantı o anda koptuysa cihaz geri alma kaydını gönderemez; ekranda "tekrar deneyiniz" benzeri bir yazı çıkar ve bunun fişi basılır. Cihaz bağlantı geldikçe kaydı kendiliğinden yeniden gönderir; kayıt ulaşınca satış yeniden açılır. Bu sırada yapılacak şey bağlantıyı düzeltmektir (bkz. bağlantı kılavuzu); cihazı sıfırlamak ya da kayıt silmek gerekmez.

İşyerinin yapacakları:

1. İşlem listesinden işlemin durumuna bakın.
2. **Onaylı görünmüyorsa** ödeme alınmamıştır; işlemi yeniden yapabilirsiniz.
3. **Onaylı görünüyorsa** yeniden çekim yapmayın; ikinci çekim mükerrer olur. Slip çıkmadıysa yazıcı kılavuzuna bakın.

**Destek kaydı ne zaman açılır:** İşlem listede hem onaylı görünüyor hem de müşteri iki kez çekildiğini söylüyorsa, ya da ters işlem yapılmış bir işlem için müşterinin blokesi makul sürede kalkmadıysa.
