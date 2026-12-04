# Misal POS hata kodları (uydurma tablo)

| Kod | Ekran yazısı | Neden | İşyeri ne yapar | Kim çözer |
|---|---|---|---|---|
| MP-101 | SUNUCU İLE BAĞLANTI KURULAMADI | Uygulama sunucuya ulaşamadı | İnternet bağlantısını kontrol eder, uygulamayı kapatıp açar | İşyeri |
| MP-103 | SIM KART BULUNAMADI | SIM kart takılı değil ya da okunmuyor | Cihazı kapatıp SIM kartı yeniden takar ya da Wi-Fi'a bağlanır | İşyeri |
| MP-204 | OTURUM SÜRESİ DOLDU | Uygulama 12 saat kullanılmadı | İşyeri şifresiyle yeniden girer | İşyeri |
| MP-205 | UYGULAMA KİLİTLENDİ | Şifre üç kez hatalı girildi | Destek kaydı açtırır; kilidi destek ekibi kaldırır | Misal Ödeme |
| MP-310 | GÜNCELLEME GEREKLİ | Sürüm desteklenmiyor | Wi-Fi ve şarjdayken Güncelle düğmesine basar | İşyeri |
| MP-320 | SAAT AYARI HATALI | Cihaz saati yanlış olduğu için güvenli bağlantı kurulamıyor | Ayarlardan otomatik saati açar | İşyeri |
| MP-402 | KART OKUYUCU HAZIR DEĞİL | Okuyucu başlatılamadı | Uygulamayı kapatıp açar, sürerse cihazı yeniden başlatır | İşyeri |
| MP-501 | YAZICI KAĞIDI BİTTİ | Kağıt yok ya da kapak açık | Kağıt takar, Fiş Tekrarı ile fişi basar; satışı yeniden yapmaz | İşyeri |
| MP-610 | GÜNLÜK İŞLEM LİMİTİ AŞILDI | Günlük ciro sınırı doldu | Sınır artışı için destek kaydı açtırır | Misal Ödeme |
| MP-702 | GÜN SONU BEKLEYEN İŞLEM VAR | Gün sonu alınmamış satış var | İşlemler sekmesinden gün sonu alır | İşyeri |

Yanıt kodları:

- R1: Risk denetimi işlemi durdurdu. Karttan para çekilmez. Satış gerçekse işyeri destek kaydı açtırır.
- R2: İşyeri hesabı geçici olarak kısıtlı. Hiçbir kartla satış yapılamaz; destek kaydı gerekir.
