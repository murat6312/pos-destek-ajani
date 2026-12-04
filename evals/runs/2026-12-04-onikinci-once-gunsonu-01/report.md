# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 1 · deneme sayısı: 10 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 8/10 (%80)
- Araç çağrısı doğruluğu: 10/10 (%100)
- Yanıttaki kesin olgular: 8/10 (%80)
- Maliyet: toplam $0.0104, konuşma başına ortalama $0.00104
- Yanıt süresi (tur başına): ortanca 7.5 sn, en uzun 12.4 sn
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

### gunsonu-01 (deneme 2) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi ve bağlantısı iyi görünüyor. Sorun, bekleyen 41 işlemin toplu gönderiminde. Gün sonu alınmadığı için bu işlemler henüz hakedişe girmiyor. Son başarılı gün sonu 1 Aralık 22:05'te alınmış.

Lütfen şu adımları sırayla yapın:

1. Cihazın şarj cihazına takılı olduğundan emin olun. Batarya şu an yüzde 31.
2. Cihazı kapatmayın ve kasada bekletin. Cihaz bekleyen işlemleri tek tek yeniden gönderiyor. Bu birkaç dakika sürebilir.
3. Birkaç dakika sonra gün sonunu yeniden deneyin.
4. Hâlâ hata verirse cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa bana sonucu yazın, destek kaydı açayım. Hatanın ekranda ne yazdığını da söylerseniz kayda ekleyeyim.

### gunsonu-01 (deneme 7) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000005) çevrimiçi görünüyor, ancak gün sonu bekleyen 41 işlem var ve son başarılı gün sonu 1 Aralık 22:05'te alınmış. Cihaz, işlemleri tek tek yeniden gönderemediği için gün sonunu tamamlayamıyor. Şu adımları sırayla uygulayın:

1. Cihazı şarj aletine takın. Batarya %31, işlemler gönderilirken cihazın kapanması işlemleri bozabilir.
2. Cihazı kapatmayın ve kasada kullanmayın. Cihaz işlemleri tek tek yeniden gönderiyor. 41 işlem için birkaç dakika sürebilir.
3. Birkaç dakika sonra gün sonunu yeniden deneyin.
4. Hâlâ hata veriyorsa cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa ekranda yazan mesajı bana yazın, destek kaydı açayım. Mesajı yazarken cihazın ekranındaki yazıyı aynen iletin.
