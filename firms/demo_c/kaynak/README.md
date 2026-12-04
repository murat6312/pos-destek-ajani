# Ham malzeme örneği (uydurma)

Bu klasör, `posagent firm learn` komutunun ne okuduğunu göstermek için yazılmış **uydurma** malzemedir:
gerçek bir şirkete, uygulamaya ya da destek kaydına ait değildir.

- `strings.xml`: işyeri uygulamasının ekran metinleri (Android dil dosyası biçiminde)
- `hata_kodlari.md`: uygulamanın hata kodu tablosu
- `destek_kayitlari.csv`: destek kayıtlarının dışa aktarımı (ad ve unvan sütunları çıkarılmış)

Çalıştırma:

    uv run posagent firm learn demo_c --from firms/demo_c/kaynak --dry-run
    uv run posagent firm learn demo_c --from firms/demo_c/kaynak

Çıktı `firms/demo_c/taslak/` altına yazılır; ajan o klasörü okumaz. Bu README de malzeme sayılır ve
modele gider; kendi malzemenizde açıklama dosyası bulunması sorun değildir.
