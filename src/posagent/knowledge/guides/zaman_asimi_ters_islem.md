# Para çekildi ama slip çıkmadı / işlem askıda kaldı

Ne olur: Terminal, bankadan yanıt alamadan zaman aşımına uğrarsa işlemi kendiliğinden geri alır (ters işlem). İşlem listesinde bu işlem "ters işlem yapıldı" (REVERSED) durumunda görünür ve işyerine ödeme yapılmaz.

Kart sahibi tarafında: Bankası tutarı kısa süreliğine bloke etmiş olabilir. Bu bloke bir çekim değildir; kartın bankasının uygulamasına göre kendiliğinden kalkar. Süre bankaya göre değiştiği için kesin gün sözü verilmez; kart sahibi bankasından takip eder.

İşyerinin yapacakları:

1. İşlem listesinden işlemin durumuna bakın.
2. **Onaylı görünmüyorsa** ödeme alınmamıştır; işlemi yeniden yapabilirsiniz.
3. **Onaylı görünüyorsa** yeniden çekim yapmayın; ikinci çekim mükerrer olur. Slip çıkmadıysa yazıcı kılavuzuna bakın.

**Destek kaydı ne zaman açılır:** İşlem listede hem onaylı görünüyor hem de müşteri iki kez çekildiğini söylüyorsa, ya da ters işlem yapılmış bir işlem için müşterinin blokesi makul sürede kalkmadıysa.
