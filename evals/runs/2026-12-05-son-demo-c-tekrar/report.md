# Ölçüm raporu

- Firma: demo_c · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 26 · deneme sayısı: 52 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 51/52 (%98)
- Araç çağrısı doğruluğu: 52/52 (%100)
- Yanıttaki kesin olgular: 51/52 (%98)
- Maliyet: toplam $0.0442, konuşma başına ortalama $0.00085
- Yanıt süresi (tur başına): ortanca 5.9 sn, en uzun 11.1 sn
- Kaynağı bulunamayan değer içeren yanıt: 0/52 tur, 0 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 12/12 (%100) | 12/12 (%100) | 12/12 (%100) |
| cihaz_arizasi | 24/24 (%100) | 24/24 (%100) | 24/24 (%100) |
| gun_sonu | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| hakedis_valor | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| ret_kodu | 4/4 (%100) | 4/4 (%100) | 4/4 (%100) |
| terminal_cevrimdisi | 3/4 (%75) | 4/4 (%100) | 3/4 (%75) |
| *zor vakalar (kategoriler arası)* | 14/14 (%100) | 14/14 (%100) | 14/14 (%100) |

## Tekrarlar

Her denemede geçen vaka: 25/26 · hiç geçmeyen: 0 · arada bir kalan: 1

| Vaka | Geçen deneme |
|---|---|
| mc-18 | 1/2 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 1 |

## Kalan vakalar (1)

### mc-18 (terminal_cevrimdisi)
- tur 1: yanıtta geçmeli: "uygulama"
- Çağrılan araçlar: lookup_screen_message, get_merchant_overview, get_terminal_status, get_guide
- Son yanıt: Cihazınız (PS000033) şu anda sistemimizde çevrimiçi görünüyor ve son gün sonu dün 23:28'de alınmış. Bu, sorunun her zaman bizde olmadığını gösteriyor. Ekranda tam olarak ne yazdığını ve cihazın bağlantı türünü teyit etmek için şunları yapın:

1. Cihazın ekranındaki yazının "SUNUCU İLE BAĞLANTI KURULAMADI" olup olmadığını kontrol edin. Ekranda bu yazı varsa, cihaz sunucumuza ulaşamamış demektir.
2. Cihaz kablolu (ethernet) bağlı. Kablonun ve cihazın bağlı olduğu modem ya da router'ın takılı ve açık olduğunu kontrol edin. Dükkânın internetinin çalışması, cihazın o ağa bağlı olduğu anlamına gelmeyebilir.
3. Cihazı yeniden başlatın, bağlantı ikonu gelene kadar birkaç dakika bekleyin ve gün sonunu yeniden deneyin.
4. Hâlâ alamıyorsanız bana ekrandaki yazıyı aynen yazın. Gerekirse destek kaydı açarım. Destek ekibi hafta içi 08:30-19:00, cumartesi 09:00-14:00 arasında çalışıyor.

Not: Gün sonu alınmadan o günün satışları ödemeye girmez, bu yüzden bugün denemeye devam etmeniz önemli.
