# Öğrenilen notlar (taslak)

Bu dosya `posagent firm learn` çıktısıdır; ajan okumaz. Notları gözden geçirin ve doğru olanları
`knowledge/firma_kurallari.md` dosyasına ya da ilgili konunun kılavuzuna kendi cümlelerinizle taşıyın.

## fiş tekrarı

- Fiş Tekrarı menüsünde Son işlem ve Son gün sonu seçenekleri vardır.
  (kaynak: strings.xml; kanıt: "reprint_options: Son gün sonu")

## gün sonu

- Gün sonu, uygulamadaki İşlemler sekmesinden alınır.
  (kaynak: hata_kodlari.md; kanıt: "| MP-702 | GÜN SONU BEKLEYEN İŞLEM VAR | Gün sonu alınmamış satış var | İşlemler sekmesinden gün sonu alır | İşyeri |")
- Gün sonu alınmadan satışlar ödemeye girmez.
  (kaynak: strings.xml; kanıt: "Kod: MP-702. Gün sonu alınmadan satışlarınız ödemeye girmez.")

## güncelleme

- Güncelleme, cihaz Wi-Fi'a bağlı ve şarjdayken Güncelle düğmesiyle yapılır.
  (kaynak: hata_kodlari.md; kanıt: "| MP-310 | GÜNCELLEME GEREKLİ | Sürüm desteklenmiyor | Wi-Fi ve şarjdayken Güncelle düğmesine basar | İşyeri |")

## günlük limit

- Günlük limitin kalıcı artırılması talebi risk ekibine iletilir ve 3 iş günü içinde dönüş yapılır.
  (kaynak: destek_kayitlari.csv; kanıt: "Talep risk ekibine iletildi, 3 iş günü içinde dönüş.")
- Günlük ciro sınırının artırılması için destek kaydı açtırılması gerekir.
  (kaynak: hata_kodlari.md; kanıt: "| MP-610 | GÜNLÜK İŞLEM LİMİTİ AŞILDI | Günlük ciro sınırı doldu | Sınır artışı için destek kaydı açtırır | Misal Ödeme |")
- Günlük ciro sınırı gece yarısı sıfırlanır.
  (kaynak: strings.xml; kanıt: "Günlük ciro sınırınıza ulaştınız. Sınır gece yarısı sıfırlanır.")

## hakediş paneli

- Panel kullanıcısının yetkisi eksikse ödemeler panelde görünmez; yetki tanımlanınca görünür.
  (kaynak: destek_kayitlari.csv; kanıt: "Panel kullanıcı yetkisi eksikti, tanımlandı.")

## kağıt uyarısı

- Kağıt bitti uyarısı çıktığında satış tamamlanmış sayılır, satış tekrar yapılmaz.
  (kaynak: destek_kayitlari.csv; kanıt: "Kağıt uyarısında satış tamamlanmış olur, tekrar yapılmaz.")

## mx10 mini fiş

- MX10 Mini modelinde yazıcı yoktur, fiş müşteriye SMS ile gider.
  (kaynak: destek_kayitlari.csv; kanıt: "MX10 Mini'de yazıcı yok. Fiş SMS ile gidiyor.")

## oturum süresi

- Uygulama 12 saat kullanılmazsa oturum kapanır ve işyeri şifresiyle yeniden giriş gerekir.
  (kaynak: hata_kodlari.md; kanıt: "| MP-204 | OTURUM SÜRESİ DOLDU | Uygulama 12 saat kullanılmadı | İşyeri şifresiyle yeniden girer | İşyeri |")

## uygulama kilidi

- Şifre üç kez yanlış girildiğinde uygulama kilitlenir ve kilit kimlik doğrulamasından sonra kaldırılır.
  (kaynak: destek_kayitlari.csv; kanıt: "Uygulama kilitlendi, şifreyi üç kez yanlış girmiş.")

## yazıcı

- Kağıt bitince kağıt takılıp fiş Fiş Tekrarı ile basılır; satış yeniden yapılmaz.
  (kaynak: hata_kodlari.md; kanıt: "| MP-501 | YAZICI KAĞIDI BİTTİ | Kağıt yok ya da kapak açık | Kağıt takar, Fiş Tekrarı ile fişi basar; satışı yeniden yapmaz | İşyeri |")

## şifre kilidi

- Şifre üç kez hatalı girilirse uygulama kilitlenir ve kilidi yalnızca destek ekibi kaldırır.
  (kaynak: hata_kodlari.md; kanıt: "| MP-205 | UYGULAMA KİLİTLENDİ | Şifre üç kez hatalı girildi | Destek kaydı açtırır; kilidi destek ekibi kaldırır | Misal Ödeme |")
- Şifre üç kez hatalı girilirse uygulama kilitlenir ve kilit destek ekibince kaldırılır.
  (kaynak: strings.xml; kanıt: "Şifre üç kez hatalı girildi. Kilidin kaldırılması için destek ekibine başvurunuz.")
