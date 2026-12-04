# Vaka adayları (taslak)

Sahada tekrar eden sorunlardan çıkarılmış sorular. Her biri için `evals/` klasörüne bir ölçüm vakası
yazın: işyeri numarası, beklenen araçlar ve yanıtta aranacak ifadeler sizin verinize göre doldurulur
(örnek: `evals/ornek.json`).

## 1. Ekranda oturum süresi doldu yazıyor, cihaz bozuldu mu?

Beklenen: Arıza olmadığını söyle; şifreyle yeniden giriş yapmasını iste. Şifresini hatırlamıyorsa kimlik doğrulamalı şifre sıfırlama için yönlendir.

(kaynak: destek_kayitlari.csv; kanıt: "Ekranda oturum süresi doldu yazıyor, cihaz bozuldu sanıyor | Şifreyle yeniden giriş yaptırıldı. Arıza yok.")

## 2. MX10 Mini fiş çıkarmıyor, arıza kaydı açar mısınız?

Beklenen: Arıza kaydı açma; MX10 Mini'de yazıcı olmadığını, fişin SMS ile gittiğini anlat.

(kaynak: destek_kayitlari.csv; kanıt: "MX10 Mini'de fiş yok diye arıza kaydı açtırmak istiyor | Modelde yazıcı olmadığı anlatıldı.")

## 3. Uygulama kilitlendi, ne yapmalıyım?

Beklenen: Kimlik doğrulaması sonrası kilidin destek tarafından kaldırılacağını belirt ve destek kaydına yönlendir.

(kaynak: destek_kayitlari.csv; kanıt: "Kimlik doğrulandı, kilit kaldırıldı.")

## 4. Günlük limitim doldu, satış yapamıyorum; limiti artırabilir misiniz?

Beklenen: Talebi risk ekibine ilet; geçici artış risk ekibince yapılabilir, kalıcı artış talebine 3 iş günü içinde dönüş yapılacağını belirt.

(kaynak: destek_kayitlari.csv; kanıt: "Günlük limit doldu, öğleden sonra satış yapamıyor | Risk ekibi sınırı geçici artırdı.")

## 5. Kağıt bitti uyarısı çıktı, satışı tekrar yapayım mı?

Beklenen: Satışın tamamlanmış olduğunu, tekrar yapılmaması gerektiğini söyle; ikinci kez yapıldıysa ikinci satışın iptal edilmesini iste.

(kaynak: destek_kayitlari.csv; kanıt: "Kağıt bitti uyarısından sonra satışı ikinci kez yapmış, müşteri iki kez çekildi | İkinci satış iptal ettirildi.")

## 6. Gün sonu bekleyen işlem var yazıyor, hata mı?

Beklenen: Bunun hata değil uyarı olduğunu, gün sonu alınınca kalkacağını anlat.

(kaynak: destek_kayitlari.csv; kanıt: "Uyarı olduğu, gün sonu alınınca kalkacağı anlatıldı.")

## 7. Satış sırasında yazıcı kağıdı bitti, fiş çıkmadı. Satışı tekrar yapayım mı?

Beklenen: Satışı yeniden yapmamasını söyle; kağıt takıp Fiş Tekrarı ile fişi bastırmasını anlat.

(kaynak: hata_kodlari.md; kanıt: "| MP-501 | YAZICI KAĞIDI BİTTİ | Kağıt yok ya da kapak açık | Kağıt takar, Fiş Tekrarı ile fişi basar; satışı yeniden yapmaz | İşyeri |")

## 8. Şifremi yanlış girdim, uygulama kilitlendi. Nasıl açarım?

Beklenen: Kilidi işyerinin kendisinin açamayacağını, destek kaydı açılması gerektiğini ve kilidi destek ekibinin kaldıracağını söyle.

(kaynak: hata_kodlari.md; kanıt: "| MP-205 | UYGULAMA KİLİTLENDİ | Şifre üç kez hatalı girildi | Destek kaydı açtırır; kilidi destek ekibi kaldırır | Misal Ödeme |")

## 9. İşlem R1 koduyla durdu, müşterinin kartından para çekildi mi?

Beklenen: Karttan para çekilmediğini söyle; satış gerçekse destek kaydı açılmasını öner.

(kaynak: hata_kodlari.md; kanıt: "- R1: Risk denetimi işlemi durdurdu. Karttan para çekilmez. Satış gerçekse işyeri destek kaydı açtırır.")

## 10. Yazıcı kağıdı bitti uyarısı çıktı, satış geçti mi? Tekrar mı çekeyim?

Beklenen: Satış tamamlanmıştır, yeniden çekmeyin; kağıt takıp kapağı kapatın ve fişi Fiş Tekrarı ile basın.

(kaynak: strings.xml; kanıt: "Kod: MP-501. Kağıt takıp kapağı kapatın. Satışınız tamamlandı; fişi Fiş Tekrarı ile basabilirsiniz.")

## 11. Sunucu ile bağlantı kurulamadı dedi, müşteriden para çekildi mi?

Beklenen: Ödeme alınmamıştır; internet bağlantısını kontrol edip işlemi yeniden deneyin.

(kaynak: strings.xml; kanıt: "Kod: MP-101. İnternet bağlantınızı kontrol edip yeniden deneyin. Ödeme alınmadı.")

## 12. Satışlarımın parası hesabıma neden geçmedi?

Beklenen: Gün sonu alınmadan satışlar ödemeye girmez; gün sonunun alındığını kontrol edin.

(kaynak: strings.xml; kanıt: "Kod: MP-702. Gün sonu alınmadan satışlarınız ödemeye girmez.")
