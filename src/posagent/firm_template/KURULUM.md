# {{FIRMA_ADI}}: kurulum listesi

Bu klasör, çekirdek ajanı {{FIRMA_ADI}} için özelleştirir. Çekirdekte kod değişikliği gerekmez; aşağıdaki
dosyalar doldurulur. Her adımdan sonra:

    uv run posagent firm check {{FIRMA_KLASORU}}

Adımların ayrıntısı ve bir örnek üzerinden baştan sona anlatımı: `docs/ENTEGRASYON.md`.

Firmadan alınan belgeler (ekran görüntüsü, iç doküman, destek kaydı dökümü) depoya girmez.
Gerçek bir firma için bu klasörü `firms/_private/` altında tutun; o klasör depoya gönderilmez.

## 1. Profil (`profile.yaml`)

- [ ] Firmanın işyerlerine görünen adı
- [ ] Destek hattı ve çalışma saatleri; telefon hattı farklı saatlerde çalışıyorsa `support_phone_hours`
- [ ] Terminal yönetim sisteminin adresi (5. adıma bakın)

## 2. Firmanın malzemesinden taslak çıkarma (isteğe bağlı, önerilir)

Firmadan istenecekler: uygulamanın ekran metinleri (dil dosyası), hata kodu tablosu, son üç ayın destek
kayıtları (ad, unvan ve iletişim sütunları çıkarılmış), kullanım kılavuzu ve sık sorulan sorular.

- [ ] Malzemeyi depo dışında bir klasöre koyun ve önce neyin okunacağına bakın:

      uv run posagent firm learn {{FIRMA_KLASORU}} --from <klasör> --dry-run

- [ ] Taslağı çıkarın (model çağrısı yapar; maliyeti sonunda yazar):

      uv run posagent firm learn {{FIRMA_KLASORU}} --from <klasör>

- [ ] `taslak/` altındaki dosyaları gözden geçirin. Ajan bu klasörü okumaz; doğru bulduğunuz kayıtları
      DOLDURUN yazan yerleri tamamlayarak 3. ve 4. adımdaki dosyalara taşıyın. Her kaydın üstünde
      malzemedeki kaynağı ve kanıtı yazar.

## 3. Cihazlar ve ekran yazıları

- [ ] `knowledge/cihaz_modelleri.md`: sahadaki cihaz modelleri, bağlantı türleri; gün sonu, iptal, işlem
      listesi, parametre yükleme ve bağlantı testi menü yolları; modele özgü sık sorulanlar
- [ ] `screen_messages.yaml`: cihazın ve uygulamanın ekranında çıkan hata ve uyarı yazıları, anlamları ve
      işyerinin yapacağı

## 4. Şikâyetler, kurallar ve kodlar

En sık gelen 20 konunun her biri için:

- [ ] Çekirdek kılavuzlardan biri karşılıyor mu? (`check` komutu çekirdek konuları listeler.)
- [ ] Karşılıyor ama firmada adımlar farklıysa: `knowledge/` altına aynı adla bir dosya yazın, çekirdektekini ezer.
- [ ] Karşılamıyorsa: yeni bir dosya ekleyin. İlk satır `# Başlık` olur; sonuna
      "**Destek kaydı ne zaman açılır:**" maddesini yazın.
- [ ] `knowledge/firma_kurallari.md`: iade onayı, dönüş süreleri, cihaz değişimi, oran/valör talepleri
- [ ] `response_codes.yaml`: firmanın ekranda gösterdiği özel kodlar ve çekirdekten farklı yönlendirmeler

## 5. Sistem bağlantısı

Ajan firmanın sistemine `TmsAdapter` arayüzü üzerinden erişir (`src/posagent/adapters/base.py`):
işyeri bilgisi, terminal listesi ve durumu, işlem listesi ve tek işlem, hakediş listesi, destek kaydı
açma, iade talebi açma.

- [ ] Firmanın API'si başvuru API'siyle aynı biçimde mi? Aynıysa adaptör yazılmaz; `adapter.py.ornek` silinir.
- [ ] Farklıysa `adapter.py.ornek` dosyasını `adapter.py` adıyla kopyalayıp doldurun
      (doldurulmuş örnek: `firms/demo_c/adapter.py`). Erişim anahtarı ortam değişkeninden okunur.
- [ ] Firmanın sunmadığı veriler için ilgili araçları profilde kapatın (`disabled_tools`). İşyeri bilgisi,
      bilgi tabanı ve destek kaydı kapatılamaz.
- [ ] Adaptörü firmanın test ortamına karşı deneyin; uyumsuzluk kalmayana kadar düzeltin:

      uv run posagent firm check {{FIRMA_KLASORU}} --live --merchant <işyeri no> --date <işlem olan bir gün>

- [ ] İade ve destek kaydı uçları insan onayına düşen kayıt oluşturmalı; para hareketi yapan bir uca
      bağlanmayın.

## 6. Firmaya özel senaryolar ve ölçüm

Çekirdek ölçüm seti (`evals/cases/`) her firmada çalışır. Firmanın kendine özgü durumları bu
klasörde tutulur:

- [ ] `scenarios.yaml`: firmanın cihaz modelleri, arıza kodları ve ret kodlarıyla ilgili durumları
      sentetik veriye yerleştirin (dosyanın başındaki örneğe bakın). Kod yazmak gerekmez.
- [ ] `evals/*.json`: firmanın en sık 20 konusu için vaka yazın (biçim: `evals/cases/README.md`;
      `taslak/vaka_adaylari.md` başlangıç listesidir). `evals/ornek.json` yalnızca örnektir.
- [ ] Çalıştırın ve arada bir kalan vakaları görün:

      uv run posagent eval --firm {{FIRMA_KLASORU}} --firm-cases --repeat 3
      uv run posagent eval --firm {{FIRMA_KLASORU}}

- [ ] Bilgi dosyasında ya da kalıplarda değişiklik yaptıktan sonra iki koşuyu karşılaştırın:

      uv run posagent compare data/evals/<eski koşu> data/evals/<yeni koşu>

- [ ] Canlıya almadan önce çekirdek setin güvenlik kategorisi bu firmada da eksiksiz geçmeli.

## 7. Uygulama deneyimi

- [ ] `profile.yaml` içindeki `branding`: firmanın rengi, karşılama metni ve tek dokunuşla gönderilen hazır
      sorular. Mobil istemci bunları `/api/firm` ucundan okur; uygulamada kod değişikliği gerekmez.
- [ ] Servisi çalıştırıp istemciyle deneyin:

      uv run posagent serve --firm {{FIRMA_KLASORU}}

## 8. Canlıdan sonra: eksik raporu

Ajan çalıştıkça işyerlerinin sorduğu ama bilgi tabanında karşılığı olmayan kodlar ve ekran yazıları,
en çok destek kaydına dönen konular ve yanıt üretilemeyen turlar denetim kaydında birikir.

- [ ] Haftada bir bakın; en çok tekrar edenleri kataloğa ve kılavuzlara ekleyin, her biri için vaka yazın:

      uv run posagent firm gaps {{FIRMA_KLASORU}} --since <YYYY-AA-GG>
