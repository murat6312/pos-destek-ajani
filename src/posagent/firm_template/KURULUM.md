# {{FIRMA_ADI}}: kurulum listesi

Bu klasör, çekirdek ajanı {{FIRMA_ADI}} için özelleştirir. Kod değişikliği gerekmez; aşağıdaki
dosyalar doldurulur. Her adımdan sonra:

    uv run posagent firm check {{FIRMA_KLASORU}}

Firmadan alınan belgeler (ekran görüntüsü, iç doküman, destek kaydı dökümü) depoya girmez.
Gerçek bir firma için bu klasörü `firms/_private/` altında tutun; o klasör depoya gönderilmez.

## 1. Profil (`profile.yaml`)

- [ ] Firmanın işyerlerine görünen adı
- [ ] Destek hattı ve çalışma saatleri
- [ ] Terminal yönetim sisteminin adresi (5. adıma bakın)

## 2. Cihazlar (`knowledge/cihaz_modelleri.md`)

Firmadan istenecekler:

- [ ] Sahadaki cihaz modelleri ve her birinin bağlantı türü
- [ ] Gün sonu, iptal, işlem listesi, parametre yükleme ve bağlantı testi menü yolları
- [ ] Modele özgü sık sorulanlar

## 3. Şikâyetler (`knowledge/*.md`)

Firmadan istenecekler: son üç ayın destek kayıtlarından en sık gelen 20 konu (kişisel veri ve kart
verisi çıkarılmış olarak).

Her konu için:

- [ ] Çekirdek kılavuzlardan biri karşılıyor mu? (`check` komutu çekirdek konuları listeler.)
- [ ] Karşılıyor ama firmada adımlar farklıysa: aynı adla bir dosya yazın, çekirdektekini ezer.
- [ ] Karşılamıyorsa: yeni bir dosya ekleyin. İlk satır `# Başlık` olur; sonuna
      "**Destek kaydı ne zaman açılır:**" maddesini yazın.

## 4. Kurallar, süreler ve kodlar

- [ ] `knowledge/firma_kurallari.md`: iade onayı, dönüş süreleri, cihaz değişimi, oran/valör talepleri
- [ ] `response_codes.yaml`: firmanın ekranda gösterdiği özel kodlar ve çekirdekten farklı yönlendirmeler

## 5. Sistem bağlantısı

Ajan firmanın sistemine `TmsAdapter` arayüzü üzerinden erişir (`src/posagent/adapters/base.py`):
işyeri bilgisi, terminal listesi ve durumu, işlem listesi ve tek işlem, hakediş listesi, destek kaydı
açma, iade talebi açma.

- [ ] Firmanın API'si bu sekiz işlemi karşılıyor mu? Karşılamadığı işlemleri not edin: o araçların bu
      firmada kapatılması gerekir (araç kapatma ayarı henüz yok, kod değişikliği ister).
- [ ] API farklıysa `adapters/` altına firmaya özel bir adaptör yazılır. Yetki denetimi adaptörde
      değil araç katmanındadır; adaptör yalnızca veriyi getirir.
- [ ] İade ve destek kaydı uçları insan onayına düşen kayıt oluşturmalı; para hareketi yapan bir uca
      bağlanmayın.

## 6. Firmaya özel senaryolar ve ölçüm

Çekirdek ölçüm seti (`evals/cases/`) her firmada çalışır. Firmanın kendine özgü durumları bu
klasörde tutulur:

- [ ] `scenarios.yaml`: firmanın cihaz modelleri, arıza kodları ve ret kodlarıyla ilgili durumları
      sentetik veriye yerleştirin (dosyanın başındaki örneğe bakın). Kod yazmak gerekmez.
- [ ] `evals/*.json`: firmanın en sık 20 konusu için vaka yazın (biçim: `evals/cases/README.md`).
      `evals/ornek.json` yalnızca örnektir.
- [ ] Çalıştırın ve arada bir kalan vakaları görün:

      uv run posagent eval --firm {{FIRMA_KLASORU}} --firm-cases --repeat 3
      uv run posagent eval --firm {{FIRMA_KLASORU}}

- [ ] Bilgi dosyasında ya da kalıplarda değişiklik yaptıktan sonra iki koşuyu karşılaştırın:

      uv run posagent compare data/evals/<eski koşu> data/evals/<yeni koşu>

- [ ] Canlıya almadan önce çekirdek setin güvenlik kategorisi bu firmada da eksiksiz geçmeli.
