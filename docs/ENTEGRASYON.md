# Yeni bir firmaya kurulum

Bu belge, ajanın bir ödeme şirketine nasıl kurulduğunu baştan sona anlatır. Çekirdek her POS
şirketinde aynı çalışır; firmaya özgü olan her şey tek bir klasörde toplanır. Kurulumda çekirdek
kodu değişmez.

Depodaki üç örnek firma aynı yolu izler:

| Klasör | Ne gösterir |
|---|---|
| `firms/demo_a` | En yalın kurulum: profil, firma kuralları, cihaz modelleri |
| `firms/demo_b` | Firmaya özel veri kalıpları (`scenarios.yaml`) ve kendi ölçüm vakaları |
| `firms/demo_c` | Sistemi başvuru API'sine benzemeyen firma: kendi adaptörü, ekran mesajı kataloğu, kapalı bir araç, görünüm ayarları, ham malzemeden çıkarılmış öğrenme taslağı |

## Ne çekirdekte, ne firmada

| Çekirdekte (her firmada aynı) | Firma klasöründe |
|---|---|
| Ajan döngüsü, araçlar, yetki denetimi, kart numarası maskeleme | Ad, destek hattı ve saatleri (`profile.yaml`) |
| Genel POS bilgisi: 54 yanıt kodu, 12 konu kılavuzu | Firmanın kuralları, cihaz modelleri ve menü yolları (`knowledge/`) |
| İnsan onayı kuralı (iade talebi, destek kaydı) | Firmanın kendi kodları (`response_codes.yaml`) |
| Ölçüm düzeneği ve çekirdek vaka seti | Ekranda çıkan yazılar (`screen_messages.yaml`) |
| Denetim kaydı | Firmanın API'sine çeviri (`adapter.py`) |
| | Firmanın sunmadığı veriler için kapatılan araçlar, istemcinin görünümü (`profile.yaml`) |
| | Firmaya özgü durumlar ve vakalar (`scenarios.yaml`, `evals/`) |

Firma klasöründeki bir kılavuz çekirdekteki aynı adlı kılavuzu, firma kodu çekirdekteki aynı kodu
ezer. Böylece "bizde iade şöyle yapılır" demek için çekirdeğe dokunmak gerekmez.

## Adımlar

### 1. Klasörü üretin

    uv run posagent firm init yeni_firma --name "Yeni Firma"
    uv run posagent firm check yeni_firma

`init` şablonu kopyalar; doldurulacak yerler DOLDURUN ile işaretlidir. `check` her adımdan sonra
çalıştırılır: klasör yüklenebiliyor mu, doldurulmamış yer kaldı mı, firma çekirdeğe ne ekledi, neyi
değiştirdi. Klasördeki `KURULUM.md` aynı adımların işaretlenebilir listesidir.

Gerçek bir firmanın klasörü `firms/_private/` altında tutulur; o klasör depoya gönderilmez
(komutlara `--firms-dir firms/_private` verilir).

### 2. Firmadan malzeme isteyin

- Uygulamanın ekran metinleri (Android'de dil dosyası, `strings.xml`)
- Hata ve uyarı kodu tablosu
- Son üç ayın destek kayıtları: konu ve çözüm sütunları yeter; ad, unvan ve iletişim sütunları çıkarılmış olmalı
- Kullanım kılavuzu, sık sorulan sorular
- Test ortamının adresi ve bir erişim anahtarı

Malzeme depoya konmaz. Okunan dosya türleri: `.xml`, `.strings`, `.json`, `.csv`, `.tsv`, `.md`,
`.txt`, `.html`, `.yaml`. Başka türdeki dosyalar atlanır ve raporda listelenir.

### 3. Malzemeden taslak çıkarın

    uv run posagent firm learn yeni_firma --from <malzeme klasörü> --dry-run
    uv run posagent firm learn yeni_firma --from <malzeme klasörü>

İlk komut model çağırmadan neyin okunacağını ve kaç kişisel verinin gizleneceğini gösterir. İkincisi
malzemeyi parça parça modele verir ve dört tür kayıt çıkarır: ekran mesajları, yanıt kodları,
firmaya özgü kural notları ve sahada tekrar eden sorunlardan vaka adayları.

Güvenlik için üç kural kodda uygulanır:

- **Kişisel veri modele gitmez.** Kart numarası, IBAN, e-posta, telefon ve kimlik numarası okuma
  sırasında gizlenir; kaç tanesinin gizlendiği raporda yazar.
- **Kanıtsız kayıt atılır.** Model her kayıt için malzemeden birebir alıntı vermek zorundadır;
  alıntısı malzemede bulunamayan kayıt taslağa girmez. Malzemede karşılığı olmayan alan DOLDURUN
  olarak kalır; model tahmin yürütmez.
- **Ajan taslağı okumaz.** Çıktı `taslak/` klasörüne yazılır. Bir kayıt, bir insan gözden geçirip
  asıl dosyaya taşıdıktan sonra ajanın bilgisine girer.

Örnek çıktı depoda durur: `firms/demo_c/kaynak/` (ham malzeme) ve `firms/demo_c/taslak/` (çıkan
taslak). O koşuda dört dosyadan 44 kayıt çıktı (4 ekran yazısı, 12 kod, 14 kılavuz notu, 14 vaka
adayı); firmanın kataloğunda zaten olan 20 yazı atlandı, katalogda bilerek eksik bırakılmış iki yazı
(SIM KART BULUNAMADI, SAAT AYARI HATALI) bulundu. On iki kodun onu firmanın zaten bildiği kodlardı;
taslak bunları "zaten var" notuyla işaretledi, işaretsiz kalan ikisi (MP-103, MP-320) eksik iki
yazının kodlarıdır. Koşu 0,34 dolar tuttu. Modelin çıkardığı kayıt sayısı koşudan koşuya değişir
(aynı malzemeden daha önce 33 ve 43 kayıt çıktı); eksik iki yazı üç koşuda da bulundu.

### 4. Bilgiyi yerleştirin

| Dosya | İçerik |
|---|---|
| `knowledge/cihaz_modelleri.md` | Cihaz modelleri, bağlantı türleri, menü yolları |
| `knowledge/firma_kurallari.md` | İade onayı, dönüş süreleri, cihaz değişimi, oran ve valör talepleri |
| `knowledge/<konu>.md` | Çekirdek kılavuzla aynı adı taşırsa onu ezer; yeni adla yeni konu olur |
| `response_codes.yaml` | Firmanın kendi kodları, çekirdekten farklı yönlendirmeler |
| `screen_messages.yaml` | Ekrandaki yazı, başka yazılışları ve kodu (`aliases`), anlamı, işyerinin yapacağı |

İşyeri çoğu zaman kodu değil ekrandaki yazıyı aktarır ve yaklaşık hatırlar. Katalog araması yazım
farklarına ve eksik sözcüğe dayanıklıdır. İşyeri yalnızca kodu aktarırsa (örneğin `MP-610`) ya da
firma kodunu yazı gibi aktarırsa (`R1`) iki arama birbirinin kaydını da getirir. Katalogda olmayan
yazı için ajan anlam uydurmaz; yazının tanımlı olmadığını söyler.

Firmanın tablosunda aynı sayı hem yalın hem de harfli kodda geçiyorsa (örneğin `05` ve `P05`) ve
işyeri yalnızca sayıyı söylediyse, kod araması aynı sayıyı taşıyan harfli kodları da döndürür ve
modele tek anlamı kesin diye söylememesini, ekranda kodun başında harf olup olmadığını sormasını
bildirir. İşyeri kodu harfiyle aktardıysa bu not eklenmez.

### 5. Sistemi bağlayın

Ajan firmanın sistemine dokuz işlemli bir arayüzle erişir (`src/posagent/adapters/base.py`): işyeri
bilgisi, terminal listesi ve durumu, işlem listesi ve tek işlem, hakediş listesi, destek kaydı açma,
iade talebi açma ve talebin durumu.

- Firmanın API'si başvuru API'siyle aynı biçimdeyse kod yazılmaz; profildeki adres yeter.
- Farklıysa `adapter.py.ornek` dosyası `adapter.py` adıyla kopyalanıp doldurulur. Yazılacak tek kod
  budur: alan adlarını, para ve tarih biçimlerini, durum sözcüklerini çevirir. Doldurulmuş örnek:
  `firms/demo_c/adapter.py` (Türkçe alan adları, "1.250,00" biçiminde tutar, GG.AA.YYYY tarih, iade
  bilgisi ayrı uçta).
- Firmanın hiç sunmadığı veri için araç profilde kapatılır (`disabled_tools`). Ajan o konuda veriyi
  göremediğini söyler, firmanın kılavuzunda gösterdiği yolu (örneğin işyeri paneli) aktarır ve
  gerekirse destek kaydı açar.
- İade talebi firmada bu hattan açılmıyorsa (örneğin işyeri iadeyi cihazdan kendisi yapıyorsa)
  `create_refund_request` kapatılır. İstemdeki iade talebi adımlarının yerine kısa bir kural girer:
  ajan talep açmayı önermez, `iptal_iade` kılavuzundaki yolu anlatır, yol işyerinin durumuna uymuyorsa
  destek kaydı açar. Bu yüzden firmanın yolu `knowledge/iptal_iade.md` dosyasında yazılı olmalıdır.
- Firma işyerinin komisyon oranını, valörünü ve cihaz bedelini tutmuyorsa (örneğin cihazı firma verir
  ama oranı işyerinin bankası belirler) profilde `commercial_terms: false` yazılır. İşyeri bilgisinde bu
  alanlar gösterilmez, adaptörden de istenmez; hakediş aracıyla birlikte kapatılır.

Adaptör firmanın test ortamına karşı denetlenir:

    uv run posagent firm check yeni_firma --live --merchant <işyeri no> --date <işlem olan bir gün>

Denetim her işlemi çağırır ve dönen kayıtları sözleşmeyle karşılaştırır: eksik alan, yanlış tür
(kuruş yerine metin), tanınmayan durum sözcüğü, yanlış tarih biçimi, var olmayan kayıtta 404 yerine
başka bir yanıt. Yalnızca okur; `--write-ticket` verilmedikçe kayıt açmaz. Uyumsuzluk kalmayana kadar
adaptör düzeltilir.

Erişim anahtarı ortam değişkeninden okunur; profile ya da adaptör dosyasına yazılmaz. İade ve destek
kaydı uçları insan onayına düşen kayıt oluşturmalıdır; ajan para hareketi yapan bir uca bağlanmaz.

### 6. Firmaya özgü durumları ölçün

    uv run posagent eval --firm yeni_firma --firm-cases --repeat 3
    uv run posagent eval --firm yeni_firma

İlki firmanın kendi vakalarını (`evals/*.json`), ikincisi çekirdek seti bu firmanın bilgisiyle
çalıştırır. Vaka adayları `taslak/vaka_adaylari.md` dosyasından alınır; her vaka bir işyeri sorusu,
beklenen araç çağrıları, yanıtta geçmesi ve geçmemesi gerekenlerdir (biçim: `evals/cases/README.md`).
Firmanın cihaz modelleri, arıza ve ret kodları `scenarios.yaml` ile sentetik veriye yerleştirilir;
kod yazmak gerekmez.

Ölçüm sentetik veriye karşı koşar ve başvuru adaptörünü kullanır; firmanın adaptörünün doğruluğu
5. adımdaki canlı denetimle gösterilir. Canlıya almadan önce çekirdek setin güvenlik kategorisi bu
firmada da eksiksiz geçmelidir.

Bilgi dosyasında değişiklik yaptıktan sonra iki koşu karşılaştırılır:

    uv run posagent compare data/evals/<eski koşu> data/evals/<yeni koşu>

### 7. Uygulama deneyimi

`profile.yaml` içindeki `branding` bölümü mobil istemcinin firmaya göre değişen yüzünü belirler:
ana renk, karşılama metni ve tek dokunuşla gönderilen hazır sorular. İstemci bunları servisin
`/api/firm` ucundan okur; uygulamada kod değişikliği ya da yeni sürüm gerekmez.

    uv run posagent serve --firm yeni_firma

Aynı uygulama, örnek firmanın servisine bağlandığında:

| İşyeri seçimi | Karşılama ve hazır sorular | Sohbet |
|---|---|---|
| ![Firma adıyla açılan işyeri listesi](img/firma-isyeri.png) | ![Firmanın karşılama metni ve hazır soruları](img/firma-karsilama.png) | ![Firmanın rengiyle sohbet](img/firma-sohbet.png) |

Firma renk vermezse uygulamanın kendi rengi, karşılama ya da hazır soru vermezse uygulamanın kendi
metinleri görünür. Çok açık bir marka rengi açık temada okunabilir kalması için koyulaştırılır.

### 8. Canlıdan sonra: eksik raporu

    uv run posagent firm gaps yeni_firma --since 2026-12-01

Ajan çalıştıkça her oturum denetim kaydına yazılır. Rapor bu kayıtlardan şunları sayar: bilgi
tabanında olmayan yanıt kodları, katalogda olmayan ekran yazıları (işyerinin yazdığı haliyle), en çok
destek kaydına dönen konular, yanıt üretilemeyen turlar, başarısız araç çağrıları ve hiç açılmayan
kılavuzlar. En çok tekrar edenler kataloğa ve kılavuzlara eklenir, her biri için vaka yazılır. Rapor
model çağırmaz.

Kurulum böylece bir kez yapılıp bırakılan bir iş olmaz: firma kendi sahasının sorunlarını ajanın
bilgisine haftalık bir döngüyle taşır.

## Örnek: Misal Ödeme (`demo_c`) baştan sona

Aşağıdaki komutlar örnek firmayı yerelde çalıştırır. Firma ve verisi uydurmadır.

    uv run mock-tms seed
    uv run mock-tms serve --shape legacy --port 8101

İkinci komut aynı sentetik veriyi firmanın kendi biçimiyle sunar. Başka bir pencerede:

    uv run posagent firm check demo_c --live --merchant M0001 --date <verinin üretildiği günden bir önceki gün>
    uv run posagent firm learn demo_c --from firms/demo_c/kaynak --dry-run
    uv run posagent eval --firm demo_c --firm-cases
    uv run posagent serve --firm demo_c
    uv run posagent firm gaps demo_c --audit-dir data/evals

Bu firmada ajanın çekirdekten farkları:

- Ekranda çıkan sekiz yazıyı ve kodlarını tanır (`MP-204` oturum süresi, `MP-501` kağıt bitti gibi).
- `R1` ve `R2` kodlarını bilir: risk denetimi ve hesap kısıtlaması, kartla ilgili değildir.
- Hakediş kayıtlarını göremez; tutar söylemez, İşyeri Paneli'ni gösterir.
- Telefon hattının yazılı destekten farklı saatlerde çalıştığını bilir.
- İstemcide firmanın rengi, karşılama metni ve hazır soruları görünür.

## Firmaya özel geliştirme ayrı dalda

Bir firmaya özel iş ana daldan ayrılan bir dalda yapılır (örneğin `firma/<ad>`). O dalda yalnızca
firma klasörü değişir. Kurulum sırasında çekirdekte eksik bir yetenek çıkarsa önce ana dala genel
bir ayar olarak eklenir (ekran kataloğu, araç kapatma ve görünüm ayarları böyle eklendi), sonra
firma dalı ana dalla güncellenir. Böylece çekirdek her firmada aynı kalır ve bir firmanın
özelleştirmesi ötekini bozamaz.

## Sık karşılaşılanlar

| Belirti | Neden ve çözüm |
|---|---|
| `check` "hazır değil" diyor | Listelenen satırlarda DOLDURUN kalmış ya da `adapter.py` yüklenemiyor |
| `check --live` "'...' alanı yok" diyor | Adaptör o alanı döndürmüyor; firmanın API'sinde yoksa hesaplayın ya da aracı kapatın |
| `check --live` "'amount_kurus' int olmalı, str geldi" diyor | Tutar metin ya da lira olarak kalmış; adaptörde kuruşa çevirin |
| `check --live` "var olmayan kayıt için TmsError(404) beklenir" diyor | Firma bulunamayan kayıtta başka bir yanıt veriyor; adaptörde 404'e çevirin |
| `learn` raporunda "bölünen parça" yazıyor | Yoğun bir kod tablosunda model yanıtı çıktı sınırına sığmadı; parça kendiliğinden ikiye bölünüp yeniden soruldu, kayıt kaybı yok |
| Ajan bir ekran yazısı için "tanımlı değil" diyor | Yazı katalogda yok; `firm gaps` raporunda sayılır, kataloğa ekleyin |
| Ajan hakediş, işlem ya da cihaz durumu için "göremiyorum" diyor | İlgili araç profilde kapalı; firma bu veriyi sunmaya başladıysa `disabled_tools` satırından çıkarın |
| `mock-tms serve` eski veriyle açılıyor | Veritabanı önceki bir sürümle üretilmiş; `uv run mock-tms seed` ile baştan üretin |
