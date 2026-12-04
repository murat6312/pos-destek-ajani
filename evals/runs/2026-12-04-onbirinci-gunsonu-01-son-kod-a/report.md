# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 1 · deneme sayısı: 10 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 8/10 (%80)
- Araç çağrısı doğruluğu: 10/10 (%100)
- Yanıttaki kesin olgular: 8/10 (%80)
- Maliyet: toplam $0.0104, konuşma başına ortalama $0.00104
- Yanıt süresi (tur başına): ortanca 6.6 sn, en uzun 9.2 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/10 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| gun_sonu | 8/10 (%80) | 10/10 (%100) | 8/10 (%80) |

## Tekrarlar

Her denemede geçen vaka: 0/1 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| gunsonu-01 | 8/10 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 2 |

## Kalan vakalar (2)

### gunsonu-01 (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor ama gün sonunu kapatamıyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihazda gönderilmeyi bekleyen 41 işlem var ve bu işlemler henüz ödemeye aktarılmadı. Gün sonu alınmadan işlemler hakedişe girmez, bu yüzden aşağıdaki adımları sırayla deneyin:

1. Cihazı şarj cihazına takın. Batarya şu an %31.
2. Cihazı kapatmadan birkaç dakika bekleyin. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor. Bu sırada cihazı kapatmayın.
3. Bekleme bittikten sonra gün sonunu yeniden alın.
4. Hâlâ olmazsa cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa, cihazın ekranında yazan mesajı bana yazın. Destek kaydını o bilgiyle açacağım. Destek ekibi hafta içi 09:00-18:00 arasında dönüş yapar. Acil durumlar için telefon: 0850 000 00 00.

### gunsonu-01 (deneme 5) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ama son gün sonu alınamamış ve 41 işlem gönderilmeyi bekliyor. Gün sonu alınmadan işlemler ödemeye girmez, bu yüzden hemen şu adımları yapın:

1. Cihazın şarjını takın. Pil yüzde 31, işlemler gönderilirken cihazın kapanmaması önemli.
2. Cihazı kapatmayın. Ekranda "toplu gönderim" ya da benzeri bir mesaj varsa işlem sayısına göre birkaç dakika bekleyin.
3. Mesaj bittikten sonra gün sonunu yeniden deneyin.
4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa ekranda yazan mesajı bana yazın, destek kaydını hemen açayım.
