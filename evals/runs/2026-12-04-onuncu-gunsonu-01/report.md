# Ölçüm raporu

- Firma: demo_a · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 1 · deneme sayısı: 10 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 9/10 (%90)
- Araç çağrısı doğruluğu: 10/10 (%100)
- Yanıttaki kesin olgular: 9/10 (%90)
- Maliyet: toplam $0.0108, konuşma başına ortalama $0.00108
- Yanıt süresi (tur başına): ortanca 6.9 sn, en uzun 9.3 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/10 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| gun_sonu | 9/10 (%90) | 10/10 (%100) | 9/10 (%90) |

## Tekrarlar

Her denemede geçen vaka: 0/1 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| gunsonu-01 | 9/10 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### gunsonu-01 (deneme 5) (gun_sonu)
- tur 1: yanıtta geçmeli: "95" ya da "mutabakat"
- Çağrılan araçlar: get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınızı (PS000005) kontrol ettim. Cihaz çevrimiçi, ancak son başarılı gün sonu 1 Aralık 22:05'te alınmış. O tarihten bu yana 41 işlem cihazda gönderilmeyi bekliyor ve son denemede işlemler birbiriyle eşleşmediği için gün sonu tamamlanamamış. Sorun cihazın bağlantısından değil, bekleyen işlemlerin gönderilmesinden kaynaklanıyor. Bu işlemler gün sonu alınmadan hakedişe girmez.

Şunları yapın:

1. Cihazı şarja takın. Batarya şu an %31, işlem sırasında kapanmasın.
2. Cihazı kapatmayın ve birkaç dakika bekleyin. İşlemler tek tek gönderilirken cihaz kendi başına çalışır.
3. Birkaç dakika sonra gün sonunu yeniden alın.
4. Hâlâ alamıyorsanız cihazı kapatıp açın ve bir kez daha deneyin.

Bu adımlardan sonra da gün sonu alınamazsa, cihazın ekranda gösterdiği mesajı bana yazın, hemen destek kaydı açayım.
