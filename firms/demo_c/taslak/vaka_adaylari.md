# Vaka adayları (taslak)

Sahada tekrar eden sorunlardan çıkarılmış sorular. Her biri için `evals/` klasörüne bir ölçüm vakası
yazın: işyeri numarası, beklenen araçlar ve yanıtta aranacak ifadeler sizin verinize göre doldurulur
(örnek: `evals/ornek.json`).

## 1. Ekranda 'Oturum süresi doldu' yazıyor, cihaz bozuldu mu?

Beklenen: Arıza olmadığını söyleyin; şifreyle yeniden giriş yapmasını isteyin. Şifreyi hatırlamıyorsa kimlik doğrulaması ile şifre sıfırlanır.

(kaynak: destek_kayitlari.csv; kanıt: "Ekranda oturum süresi doldu yazıyor, cihaz bozuldu sanıyor")

## 2. MX10 Mini fiş çıkarmıyor, arıza kaydı açar mısınız?

Beklenen: Arıza kaydı açmayın; bu modelde yazıcı olmadığını, fişin SMS ile gittiğini anlatın.

(kaynak: destek_kayitlari.csv; kanıt: "MX10 Mini'de fiş yok diye arıza kaydı açtırmak istiyor | Modelde yazıcı olmadığı anlatıldı.")

## 3. Uygulama kilitlendi, ne yapmalıyım?

Beklenen: Kimlik doğrulaması yapılarak kilidin kaldırılması için destek kaydı açın.

(kaynak: destek_kayitlari.csv; kanıt: "Kimlik doğrulandı, kilit kaldırıldı.")

## 4. Günlük limitim doldu, satış yapamıyorum.

Beklenen: Talebi risk ekibine iletin; geçici artırma yapılabilir. Kalıcı artırma talebinde 3 iş günü içinde dönüş yapılır.

(kaynak: destek_kayitlari.csv; kanıt: "Günlük limit doldu, öğleden sonra satış yapamıyor | Risk ekibi sınırı geçici artırdı.")

## 5. Kağıt bitti uyarısından sonra satışı tekrar yaptım, müşteriden iki kez çekildi.

Beklenen: İkinci satışın iptal edilmesini sağlayın; kağıt uyarısında satışın tamamlanmış olduğunu, tekrar yapılmaması gerektiğini anlatın.

(kaynak: destek_kayitlari.csv; kanıt: "İkinci satış iptal ettirildi. Kağıt uyarısında satış tamamlanmış olur, tekrar yapılmaz.")

## 6. Ödememi panelde göremiyorum.

Beklenen: Panel kullanıcı yetkisinin eksik olup olmadığını kontrol ettirin; eksikse yetki tanımlanır.

(kaynak: destek_kayitlari.csv; kanıt: "Panel kullanıcı yetkisi eksikti, tanımlandı.")

## 7. Satış sırasında yazıcının kağıdı bitti, satışı tekrar yapayım mı?

Beklenen: Satışı yeniden yapmamasını söyle; kağıt takıp Fiş Tekrarı ile fişi bastırmasını anlat.

(kaynak: hata_kodlari.md; kanıt: "| MP-501 | YAZICI KAĞIDI BİTTİ | Kağıt yok ya da kapak açık | Kağıt takar, Fiş Tekrarı ile fişi basar; satışı yeniden yapmaz | İşyeri |")

## 8. Şifremi yanlış girdim, uygulama kilitlendi, nasıl açarım?

Beklenen: Kilidin işyeri tarafından açılamadığını, destek kaydı açılması gerektiğini ve kilidi destek ekibinin kaldıracağını söyle.

(kaynak: hata_kodlari.md; kanıt: "| MP-205 | UYGULAMA KİLİTLENDİ | Şifre üç kez hatalı girildi | Destek kaydı açtırır; kilidi destek ekibi kaldırır | Misal Ödeme |")

## 9. İşlem R1 koduyla durdu, müşterinin kartından para çekildi mi?

Beklenen: Karttan para çekilmediğini söyle; satış gerçekse destek kaydı açtırmasını öner.

(kaynak: hata_kodlari.md; kanıt: "- R1: Risk denetimi işlemi durdurdu. Karttan para çekilmez. Satış gerçekse işyeri destek kaydı açtırır.")

## 10. R2 kodu alıyorum, başka kartla deneyebilir miyim?

Beklenen: Hesabın geçici olarak kısıtlı olduğunu, hiçbir kartla satış yapılamayacağını ve destek kaydı gerektiğini söyle.

(kaynak: hata_kodlari.md; kanıt: "- R2: İşyeri hesabı geçici olarak kısıtlı. Hiçbir kartla satış yapılamaz; destek kaydı gerekir.")

## 11. Satış sırasında yazıcının kağıdı bitti, satış geçti mi, fişi nasıl basarım?

Beklenen: MP-501 uyarısında satış tamamlanmıştır; kağıt takıp kapağı kapatın ve fişi Fiş Tekrarı ile basın.

(kaynak: strings.xml; kanıt: "err_mp501_body: Kod: MP-501. Kağıt takıp kapağı kapatın. Satışınız tamamlandı; fişi Fiş Tekrarı ile basabilirsiniz.")

## 12. Ekranda MP-101 çıktı, müşterinin kartından para çekildi mi?

Beklenen: MP-101'de ödeme alınmamıştır; internet bağlantısını kontrol edip işlemi yeniden deneyin.

(kaynak: strings.xml; kanıt: "err_mp101_body: Kod: MP-101. İnternet bağlantınızı kontrol edip yeniden deneyin. Ödeme alınmadı.")

## 13. Şifreyi yanlış girdim, uygulama kilitlendi, ne yapmalıyım?

Beklenen: Şifre üç kez hatalı girildiğinde kilidi işyeri kendisi açamaz; destek ekibine başvurması gerekir.

(kaynak: strings.xml; kanıt: "err_mp205_body: Kod: MP-205. Şifre üç kez hatalı girildi. Kilidin kaldırılması için destek ekibine başvurunuz.")

## 14. Satışlarımın parası neden hesabıma geçmedi?

Beklenen: Gün sonu alınmadan satışlar ödemeye girmez; Gün Sonu alınıp alınmadığını kontrol ettirin.

(kaynak: strings.xml; kanıt: "warn_mp702_body: Kod: MP-702. Gün sonu alınmadan satışlarınız ödemeye girmez.")
