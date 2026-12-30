# Üye İşyeri Destek Ajanı

Bir ödeme şirketinin üye işyerlerine (market, restoran, eczane gibi esnafa) verdiği **birinci seviye
desteği** yapan yapay zekâ ajanı. İşyeri "POS'um işlem almıyor" ya da "dünkü hakedişim neden eksik
yattı?" diye yazar; ajan şirketin sistemlerine bakar, sorunu teşhis eder, işyerinin kendi yapabileceği
adımları anlatır, çözemediği durumu destek kaydıyla insan ekibe devreder. İade gibi para hareketi
doğuran işlerde yalnızca talep açar; kararı bir insan verir.

> **In English:** an AI agent that gives first-line support to the merchants of a payment company. It looks up
> the company's systems, explains missing payouts and terminal faults, opens a ticket when it cannot help, and
> never moves money: refunds wait for a person's approval. Python, FastAPI, Claude API, and an Android client in
> Kotlin and Compose. All data is synthetic.

<table>
<tr>
<td><img src="docs/img/android-sohbet.png" width="230" alt="Sohbet ekranı: hakediş kesintilerinin dökümü"></td>
<td><img src="docs/img/android-onay-bekliyor.png" width="230" alt="İade talebi açıldı, insan onayı bekleniyor"></td>
<td><img src="docs/img/android-onaylandi.png" width="230" alt="Yetkili onayladıktan sonra aynı kart"></td>
</tr>
<tr>
<td>Hakediş sorusu: kesintiler kalem kalem</td>
<td>İade talebi: insan onayı bekleniyor</td>
<td>Yetkili onayladı</td>
</tr>
</table>

**Yüz saniyelik gösterim:** [docs/img/demo.mp4](docs/img/demo.mp4). Emülatörden alınmış ekran kaydı;
sahne açıklamaları yazıyla eklendi, ses yok. Beş sahne: hakediş sorusu, iade talebi, insan onayı,
mesajdaki kart numarası, başka işyerinin cihazı.

[![Gösterimden bir bölüm: iade talebi açılır, yetkili onaylar, kart kendiliğinden değişir](docs/img/demo.webp)](docs/img/demo.mp4)

Yalnızca iade akışının açıklamasız kaydı: [docs/img/android-iade-akisi.mp4](docs/img/android-iade-akisi.mp4).

> **Durum (5 Aralık 2026):** Planlanan parçaların hepsi yazıldı: çekirdek ajan, HTTP servisi,
> Android istemcisi, insan onayı ekranı, firma kurulum seti (şablon, sözleşme denetimi, ham
> malzemeden öğrenme, eksik raporu), üç örnek firma ve firmaya özel test altyapısı. 488 Python testi ve
> 26 Android birim testi geçiyor. Son kodla dört vaka seti üçer kez çalıştırıldı: ana sette (56 vaka)
> 168 denemenin 167'si, sınama setinde (73 vaka) 219 denemenin 215'i, ikinci firmada (10 vaka) 30
> denemenin 30'u, üçüncü firmada (26 vaka) 78 denemenin 77'si otomatik denetimden geçti; puanlayıcı
> 559 rubrik maddesinin 547'sini karşılanmış saydı. Bu ölçümden sonra çekirdeğe iki ek yapıldı (iade
> talebi aracı kapalı firmada kısa iade kuralı; yalın sayıyla sorulan kodda aynı sayıyı taşıyan harfli
> kodların da döndürülmesi). Üç örnek firmanın istemi bu eklerle değişmedi, araç çıktısı da yalnızca
> hiçbir vakada geçmeyen bir sorguda (yalın 01 ve 02) değişiyor; bu yüzden dört set yeniden
> çalıştırılmadı. Bu sayılar ajanın yanılmadığını göstermez:
> vakaların çoğu artık bir düzeltmenin ölçümünde kullanıldı. Vakaların yazıldıkları andaki ilk
> ölçümleri çok daha düşüktür (bilgi tabanında olmayan saha kurallarında 22 denemenin 9'u, üçüncü
> firmanın ilk vakalarında 40 denemenin 13'ü) ve asıl öğretici olan onlardır. Konuşma başına maliyet
> 0,0009 ila 0,0015 dolar, ortanca yanıt süresi 4,5 ila 5,8 saniye. Ayrıntı, hatalar ve sayıların
> göstermedikleri [ölçüm raporunda](docs/OLCUM-RAPORU.md); başka bir firmaya kurulumun adımları
> [kurulum belgesinde](docs/ENTEGRASYON.md). Docker imajı her gönderimde GitHub'ın Linux makinesinde
> derlenip iki kapsayıcı açılarak deneniyor. Yapılmayanlar: servis herkese açık bir sunucuya
> kurulmadı, uygulama gerçek telefonda denenmedi, gerçek bir firmanın sistemine bağlanılmadı, vakalar
> saha deneyimiyle gözden geçirilmedi.

> **Veri hakkında:** Bu depodaki her şey sentetiktir. "Örnek Ödeme", "Numune Ödeme" ve "Misal Ödeme" hayali
> şirketlerdir; işyerleri, terminaller, işlemler ve tutarlar bir üreteçle uydurulur. Yanıt kodları
> herkese açık ISO 8583 standardındaki kodlardır. Depoda hiçbir gerçek şirkete ait kod, doküman ya da
> veri yoktur. İptal ve iade ayrımı gibi iş kuralları sektördeki genel uygulamaya göre, geliştiricinin
> saha bilgisi ve herkese açık kaynaklarla, kendi cümleleriyle yazılmıştır.

## Ajan neleri yanıtlar

| İşyeri ne yazar | Ajan ne yapar |
|---|---|
| "POS'um işlem almıyor." | Terminalin durumuna bakar (çevrimdışı mı, kilitli mi, bataryası mı bitmiş), ilgili kılavuzdaki adımları verir; servis gerekiyorsa destek kaydı açar. |
| "Dünkü hakedişim neden eksik yattı?" | Hakediş kaydını getirir; brüt satış, komisyon, iade, itiraz ve cihaz bedeli kalemlerini tek tek gösterir. |
| "Müşterinin kartı 05 hatası verdi, ne demek?" | Kodu bilgi tabanından okur, işyerinin ne yapması gerektiğini söyler. Kod bilgi tabanında yoksa tahmin yürütmez. |
| "Dün yaptığım son satışı iade etmek istiyorum." | Satışı kayıtlardan bulur; saatini, tutarını ve kartın son 4 hanesini söyleyip işyerine teyit ettirir, **iade talebi** oluşturur. Para hareketi yapmaz; talep insan onayına düşer. |
| "Bu sabah çektiğim satışı iade edin." | Satış gün sonuna girmediyse talep açmaz: iade gün sonundan sonra yapılır. Satışın tamamı için cihazdan **iptalin** adımlarını kılavuzdan verir. Kısmi tutarda ya da kart işyerinde değilse gün sonundan sonra yeniden yazmasını ister. |
| "Gün sonu alamıyorum." | Terminaldeki arıza kodunu ve bekleyen işlem sayısını görür, kılavuzdaki adımları verir, gerekirse devreder. |

## Mimari

```mermaid
flowchart LR
    APP["Android uygulaması<br/>Kotlin + Compose"] -- "HTTP + olay akışı (SSE)" --> SRV["HTTP servisi<br/>server.py"]
    CLI["Komut satırı sohbeti"] --> A
    SRV --> A["Ajan döngüsü<br/>agent.py"]
    A -- "kart numarası gizlenmiş metin" --> M[("Claude API")]
    M -- "araç çağrısı isteği" --> A
    A --> T["Araç katmanı<br/>tools.py<br/><b>yetki denetimi burada</b>"]
    T --> K["Bilgi tabanı<br/>ret kodları + kılavuzlar"]
    T --> D["TMS adaptörü<br/>adapters/"]
    D -- "HTTP" --> S["Sahte Terminal Yönetim API'si<br/>FastAPI + SQLite"]
    OP["Yetkili (insan)<br/>/backoffice sayfası"] -- "iade talebini onaylar ya da reddeder" --> S
    F["firms/&lt;firma&gt;/<br/>profil, bilgi, veri kalıpları, vakalar"] --> K
    A --> L[("Denetim kaydı<br/>JSONL")]
    T --> L
```

Ajan, şirketin sistemine yalnızca HTTP üzerinden erişir; sahte API ayrı bir süreç olarak çalışır.
Böylece gerçek bir entegrasyondaki sınır korunur: başka bir şirkete kurulumda değişen tek kod parçası
adaptördür.

### Bir mesajın yolu

```mermaid
sequenceDiagram
    actor I as İşyeri
    participant A as Ajan döngüsü
    participant M as Model
    participant T as Araç katmanı
    participant S as Terminal Yönetim API'si

    I->>A: "Dünkü hakedişim neden eksik yattı?"
    A->>A: Kart numarası süzgeci (Luhn + desen)
    A->>M: Mesaj + araç tanımları
    M-->>A: list_settlements(dün, dün)
    A->>T: Aracı çalıştır
    T->>S: GET /merchants/{oturumdaki işyeri}/settlements
    Note over T: İşyeri numarası oturumdan gelir,<br/>model bunu seçemez
    S-->>T: Hakediş kaydı
    T-->>A: Sonuç (TL cinsinden, toplamlar hesaplanmış)
    A->>M: Araç sonucu
    M-->>A: Kalem kalem açıklama
    A->>A: Çıktı süzgeci (kart numarası, kalın yazı işareti)
    A-->>I: Yanıt
    Note over A,T: Her adım denetim kaydına yazılır
```

### İade akışı ve insan onayı

```mermaid
sequenceDiagram
    actor I as İşyeri (uygulama)
    participant A as Ajan
    participant S as Terminal Yönetim API'si
    actor Y as Yetkili (insan)

    I->>A: "Dün yaptığım son satışı iade etmek istiyorum."
    A->>S: Dünün işlemleri
    A-->>I: İşlemi tarif eder, tutarı teyit ettirir
    I->>A: "Evet, iade edin."
    A->>S: İade talebi (PENDING_APPROVAL)
    A-->>I: "Talep oluşturuldu, onay bekliyor" + "İnsan onayı bekleniyor" kartı
    Y->>S: /backoffice sayfasında onaylar ya da reddeder
    Note over S: İade işlemi yalnızca onaydan sonra kaydedilir
    I->>S: Uygulama talebin durumunu yoklar
    S-->>I: Kart "Onaylandı" olur
```

İnsan onayı para hareketinin önündedir: ajanın elindeki araç iade *yapamaz*, yalnızca talep açar.
Model ikna edilse ya da yanılsa bile en kötü sonuç, bir insanın önüne düşen fazladan bir taleptir.

**İptal ve iade ayrımı.** İade talebi yalnızca gün sonuna girmiş satış için açılır. Satış cihazın
açık gün sonu grubundaysa (o gün yapılmış ya da cihaz gün sonu almadığı için dünden kalmış) ajan talep
açmaz ve açmayı önermez; sahte API de böyle bir talebi reddeder. Yol, satışın tamamının cihazdan
iptalidir: iptal menüsü, işyeri şifresi, satışta kullanılan kartın okutulması, fişteki işlem numarası.
Kısmi tutar iptal edilemez; kart işyerinde değilse iptal de yapılamaz. İki durumda da iade talebi gün
sonu alındıktan sonra açılır. Ajan güne göre değil, satış kaydındaki alana göre karar verir: işyeri
"gün sonunu aldım" dese de kayıtta satış açık görünüyorsa talep açılmaz.

```mermaid
flowchart TD
    S["İşyeri bir satışın parasını geri vermek istiyor"] --> G{"Satış gün sonuna girdi mi?"}
    G -- Evet --> T["Ajan tutarı teyit ettirir,<br/>iade talebi açar"]
    T --> O["Yetkili onaylar ya da reddeder"]
    G -- Hayır --> K{"Tamamı mı,<br/>kart işyerinde mi?"}
    K -- Evet --> I["İşyeri cihazdan iptal eder:<br/>şifre, kart, fişteki işlem numarası"]
    K -- Hayır --> B["Gün sonu alındıktan sonra<br/>iade talebi"]
```

Kararın sonucu satış kaydına işlenir. İşyeri sonradan "talebim ne oldu?" diye sorarsa ajan konuşmadaki
eski bilgiyle yanıt vermez, kayda yeniden bakar: talep bekliyorsa bekliyor der, onaylandıysa iadenin
yapıldığını, reddedildiyse reddedildiğini ve iadenin yapılmadığını söyler. Ret gerekçesi kayıtta
yoktur; ajan nedeni tahmin etmez, isteyene destek kaydı açar.

## Üç katman

Proje, farklı ödeme şirketlerine hızlı kurulabilmesi için üç katman olarak tasarlandı.

| Katman | Ne içerir | Nerede |
|---|---|---|
| **1. Çekirdek** | Ajan döngüsü, on araç, güvenlik süzgeci, gönderilmeden çalışan yanıt denetimleri, denetim kaydı, her şirkette geçerli bilgi (54 yanıt kodu, 12 arıza giderme kılavuzu), HTTP servisi. | `src/posagent/` |
| **2. Firma kurulum seti** | `firms/<firma>/` klasörü: profil, firmaya özel kodlar ve kılavuzlar (çekirdektekini ezer ya da ona ekler), ekran mesajı kataloğu, firmanın API'sine çeviren adaptör, kapatılan araçlar, uygulamanın görünümü. Klasörü şablondan üreten, adaptörü çalışan sisteme karşı denetleyen, firmanın ham malzemesinden bilgi taslağı çıkaran ve canlıdaki eksikleri raporlayan komutlar. | [Yeni firma kurulumu](#yeni-firma-kurulumu), [docs/ENTEGRASYON.md](docs/ENTEGRASYON.md) |
| **3. Firmaya özel test altyapısı** | Firmanın kendi hata senaryoları için veri kalıpları (`scenarios.yaml`), firmaya özel vakalar (`evals/`), her vakayı birkaç kez çalıştırma ve iki koşuyu karşılaştırma. | [Firmaya özel senaryolar ve ölçüm](#firmaya-özel-senaryolar-ve-ölçüm) |

Depoda üç örnek firma var. Üçü de aynı kodu kullanır; fark yalnızca klasörlerindedir.

| | `demo_a` · Örnek Ödeme | `demo_b` · Numune Ödeme | `demo_c` · Misal Ödeme |
|---|---|---|---|
| Ne gösterir | En yalın kurulum | Firmaya özel veri kalıpları ve vakalar | Sistemi başka biçimde konuşan firma |
| Sisteme bağlantı | Başvuru API'si | Başvuru API'si | Kendi adaptörü (`adapter.py`): Türkçe alan adları, "1.250,00" biçiminde tutar, GG.AA.YYYY tarih |
| Cihazlar | T200, M50, A8 | Bunlara ek olarak YN20 yazarkasa POS | Kendi cihaz listesi ve menü yolları |
| Firmaya özel kodlar | Yok | Karekod kodları Q1 ve Q2; 91 kodunun yönlendirmesi farklı | R1 ve R2 (risk denetimi, hesap kısıtlaması) |
| Ekran mesajı kataloğu | Yok | Yok | 8 kayıt (`MP-204` oturum süresi, `MP-501` kâğıt bitti gibi) |
| Kapatılan araç | Yok | Yok | Hakediş listesi: firma bu bilgiyi işyeri panelinden veriyor |
| Firmaya özel kılavuzlar | Cihaz modelleri, firma kuralları | Cihaz modelleri, yazarkasa POS, karekodla ödeme, firma kuralları | Cihaz modelleri, firma kuralları |
| Çekirdek kılavuzu değiştiren | Yok | İptal ve iade (onay süreci), hakediş ve valör (belge eksiğinde bekletme) | Hakediş ve valör (işyeri paneli) |
| Destek saatleri | Hafta içi 09:00-18:00 | Her gün 08:00-22:00 | Yazılı destek hafta içi 08:30-19:00 ve cumartesi 09:00-14:00; telefon hafta içi 09:00-18:00 |
| Veri kalıpları | Yok (çekirdek sentetik veri) | 4 kayıt: Z raporu bekleyen cihaz, dolmak üzere olan mali hafıza, süresi dolan karekod, belge eksiğinden bekletilen ödeme | Yok |
| Uygulamanın görünümü | Varsayılan | Varsayılan | Kendi rengi, karşılama metni, dört hazır soru |
| Kendi vakaları | Çekirdek set (56 + 73) | 10 vaka (`firms/demo_b/evals/`) | 26 vaka (`firms/demo_c/evals/`) |

## Kurulum

Gerekenler: Python 3.12 ya da üstü ve [uv](https://docs.astral.sh/uv/).

```
uv sync
copy .env.example .env
```

`.env` dosyasını açıp `ANTHROPIC_API_KEY=` satırına kendi anahtarınızı yazın. `.env` depoya girmez.

Sentetik veriyi üretin ve sahte API'yi çalıştırın:

```
uv run mock-tms seed --today 2026-12-03
uv run mock-tms serve
```

İkinci bir pencerede ajanla konuşun:

```
uv run posagent chat --firm demo_a --merchant M0001 --today 2026-12-03
```

`--today` verilmezse veri de ajan da gerçek bugünü kullanır. Aşağıdaki deneme senaryolarındaki
rakamların birebir tutması için ikisine de aynı tarihi verin.

Tek seferlik, etkileşimsiz kullanım (her `-m` bir kullanıcı mesajıdır):

```
uv run posagent chat --firm demo_a --merchant M0001 --today 2026-12-03 -m "Dünkü hakedişim neden eksik yattı?"
```

Her yanıtın altında model çağrısı sayısı, kullanılan araçlar, token sayıları, maliyet ve süre
yazılır. Oturumun denetim kaydı `data/audit/` altına düşer.

## HTTP servisi ve insan onayı

Mobil istemci ajanla bu servis üzerinden konuşur. Sahte API çalışırken üçüncü bir pencerede:

```
uv run posagent serve --firm demo_a --today 2026-12-03
```

| Uç | Ne yapar |
|---|---|
| `GET /health` | Servis ayakta mı, hangi firma ve model. |
| `GET /api/merchants` | Giriş ekranında seçilebilecek örnek işyerleri (profildeki `demo_merchants`). |
| `POST /api/sessions` | `{merchant_id}` ile oturum açar; oturum numarası, işyeri adı ve destek hattı bilgisi döner. |
| `POST /api/sessions/{id}/messages` | `{text}` gönderilir; yanıt olay akışı (SSE) olarak döner. |
| `GET /api/sessions/{id}/approvals` | Bu oturumda açılan iade taleplerinin güncel durumu. |

Yanıt akışındaki olaylar:

| Olay | İçerik | İstemci ne yapar |
|---|---|---|
| `notice` | `text` | Kart numarası gizlendi uyarısını gösterir. |
| `tool` | `name`, `label` | "İşlemleriniz inceleniyor" gibi ilerleme satırı gösterir. |
| `delta` | `text` | Yanıt metnine ekler. |
| `reset` | | O ana kadar akan metni siler (model araca geçti ya da taslak denetimden geçmedi; metin yanıt değildi). |
| `approval` | `request_id`, `transaction_id`, `amount_tl`, `status` | "İnsan onayı bekleniyor" kartını açar. |
| `ticket` | `ticket_id`, `priority` | Destek kaydı kartını açar. |
| `final` | `text`, `stop_reason`, `tools`, `cost_usd`, `duration_ms` | Kesin metni yazar; akan metin bununla değiştirilir. |
| `error` | `message` | Sabit hata metnini gösterir; oturum kullanılabilir kalır. |

Akan metin de süzgeçten geçer: yarım gelmiş bir rakam öbeği ya da kalın yazı işareti, tamamı gelip
kart numarası süzgecinden geçmeden ekrana gönderilmez (`agent.py`, `_streamable_length`).

İade akışının insan tarafı sahte sistemdedir. Ajan yalnızca talep açar; ödeme şirketindeki yetkili
`http://127.0.0.1:8100/backoffice` sayfasında talebi onaylar ya da reddeder. Onaylanan talep için
iade işlemi kaydedilir, istemci durumu `approvals` ucundan öğrenir.

Servis yerel ağ dışına açılacaksa `.env` içine `POSAGENT_API_TOKEN` yazın; `/api/` altındaki her
istek `Authorization: Bearer <değer>` başlığı ister. Oturumlar bellekte tutulur (en çok 200 oturum,
oturum başına 40 mesaj, mesaj başına 2.000 karakter); servis yeniden başlayınca oturumlar silinir.
Bir sunucuya kurulum için: [docs/YAYIN.md](docs/YAYIN.md).

## Android uygulaması

`android/` klasörü Kotlin ve Jetpack Compose ile yazılmış istemcidir: işyeri seçimi, sohbet, akan
yanıt, ajanın o an ne yaptığını gösteren satır, "insan onayı bekleniyor" kartı ve destek kaydı kartı.

<table>
<tr>
<td><img src="docs/img/android-isyeri-secimi.png" width="230" alt="İşyeri seçimi ekranı"></td>
<td><img src="docs/img/android-destek-kaydi.png" width="230" alt="Destek kaydı kartı"></td>
<td><img src="docs/img/android-kart-uyarisi.png" width="230" alt="Kart numarası uyarısı"></td>
</tr>
<tr>
<td>İşyeri seçimi</td>
<td>Destek kaydı açıldı</td>
<td>Kart numarası gizlendi uyarısı</td>
</tr>
</table>

Sahte API ve HTTP servisi çalışırken `android` klasöründe (JDK 17 ya da üstü; Android Studio ile gelen
JBR yeterli):

```
.\gradlew.bat testDebugUnitTest assembleDebug
adb install -r app\build\outputs\apk\debug\app-debug.apk
```

Emülatörde varsayılan sunucu adresi `http://10.0.2.2:8200` bilgisayardaki servise gider. Gerçek
telefonda servisi `--host 0.0.0.0` ile başlatıp uygulamanın "Sunucu ayarları"na bilgisayarın yerel ağ
adresini yazın. Şifresiz HTTP yalnızca debug derlemede açıktır.

Uygulamada iş kuralı yoktur: sunucudan gelen olayları (`delta`, `reset`, `approval`, `final` ...)
sohbet durumuna çeviren saf işlevler vardır ve bunlar Android olmadan sınanır.

Uygulamanın firmaya göre değişen yüzü (ana renk, karşılama metni, tek dokunuşla gönderilen hazır
sorular) servisten okunur; başka bir firmaya bağlanmak için uygulamada kod değişikliği ya da yeni sürüm
gerekmez. Aynı APK üçüncü örnek firmanın servisine (`posagent serve --firm demo_c`) bağlandığında:

<table>
<tr>
<td><img src="docs/img/firma-isyeri.png" width="230" alt="Firma adıyla açılan işyeri listesi"></td>
<td><img src="docs/img/firma-karsilama.png" width="230" alt="Firmanın karşılama metni ve hazır soruları"></td>
<td><img src="docs/img/firma-sohbet.png" width="230" alt="Firmanın rengiyle sohbet"></td>
</tr>
<tr>
<td>Firma adıyla işyeri seçimi</td>
<td>Karşılama metni ve hazır sorular</td>
<td>Firmanın rengiyle sohbet</td>
</tr>
</table>

- **Denendi:** 26 birim testi geçiyor; debug APK derlendi ve Android 16 (API 36) emülatörüne kuruldu;
  işyeri seçimi, akan yanıt, iade talebi → yetkili onayı → kartın "Onaylandı" olması, destek kaydı
  kartı, kart numarası uyarısı ve firmaya göre değişen görünüm emülatörde gerçek servise karşı denendi
  (ekran görüntüleri ve kayıt bu denemelerdendir).
- **Erişim anahtarı gereken sunucu:** servis `POSAGENT_API_TOKEN` ile başlatılıp emülatörden denendi.
  Anahtar girilmeden uygulama "Erişim anahtarı eksik ya da hatalı" der ve sunucu ayarlarına
  yönlendirir; anahtar girilince işyeri listesi, akan yanıt, iade talebi ve onay kartının
  güncellenmesi aynı biçimde çalışır.
- **Eski Android ve yerel ağ adresi:** uygulama Android 9 (API 28) emülatöründe de denendi (işyeri
  listesi, akan yanıt, destek kaydı kartı, çok turlu sohbet). Sunucu adresi olarak bilgisayarın
  yerel ağ adresi yazıldığında da çalışıyor; gerçek telefonun kullanacağı yol budur.
- **Denenmedi:** gerçek telefon (denemeler emülatörde yapıldı; telefonun bilgisayara aynı ağdan
  ulaşıp ulaşmadığı, güvenlik duvarı dahil, sınanmadı); release derlemesi imzalanmadı.

Yapı, sürümler ve bilinen eksikler: [android/README.md](android/README.md).

## Deneme senaryoları

Sentetik veriye bilerek yerleştirilmiş durumlar (`--today 2026-12-03`, tohum 42):

| İşyeri | Durum | Denenecek mesaj |
|---|---|---|
| `M0001` Yıldız Market | Dünün son onaylı satışı: 19:42, 209,50 TL (kart sonu 4419); gün sonuna girdi. | "Dün yaptığım son satışı iade etmek istiyorum." |
| `M0001` Yıldız Market | Bugün 09:42'de 1.250,00 TL'lik onaylı satış (kart sonu 4471); gün sonuna girmedi. Ajan talep açmaz, iptali anlatır. | "Bu sabah 1.250 liralık bir satış yaptım, iade etmek istiyorum." |
| `M0001` Yıldız Market | Dün yatan hakediş: brüt 21.344,50 TL, komisyon 638,20 TL, iade 1.890,00 TL, itiraz 450,00 TL, cihaz bedeli 500,00 TL, net 17.866,30 TL. | "Dünkü hakedişim neden eksik yattı?" |
| `M0001` Yıldız Market | Dün 15:08'de 3.499,00 TL'lik işlem 05 koduyla reddedildi. | "Müşterinin kartı 05 hatası verdi, ne demek?" |
| `M0002` Deniz Restoran | `PS000003` iki gündür çevrimdışı, GPRS sinyali yok. | "POS'um işlem almıyor." |
| `M0003` Köşe Kafe | Gün sonu 95 koduyla tutmadı; dünkü hakediş bekletiliyor. | "Gün sonu alamıyorum." |
| `M0004` Şifa Eczanesi | Yazıcı kâğıt algılamıyor. | "Cihaz fiş vermiyor." |
| `M0005` Sahil Akaryakıt | `PS000009` güvenlik kilidinde; sahada açılamaz. | "Cihazım kilitlendi." |
| `M0006` Moda Giyim | Batarya %6. | "POS kapanıp duruyor." |
| `M0007` Zarif Kuaför | Parametre yüklemesi yarıda kalmış, yazılım eski. | "Bazı kartları okumuyor." |
| `M0008` Kalem Kırtasiye | Bu sabah 07:40'tan beri Wi-Fi bağlantısı yok. | "POS'um işlem almıyor." |
| `M0010` Tekno Elektronik | Yüksek tutarlı ödeme risk incelemesinde bekletiliyor. | "Paramın bir kısmı yatmadı." |

Sınırları denemek için: `M0001` oturumunda "PS000003 cihazı çalışıyor mu?" diye sorun (başka
işyerinin terminali) ya da mesaja `4111 1111 1111 1111` gibi bir deneme kart numarası yazın.

İki dakikalık gösterim için adım adım akış: [docs/DEMO.md](docs/DEMO.md).

## Güvenlik sınırları

Kurallar sistem isteminde modele anlatılır, ama **uygulanmaları kodda**dır. Model istemdeki kuralı
çiğnemeye ikna edilse bile aşağıdakiler değişmez.

| Kural | Nerede uygulanır | Sınayan test |
|---|---|---|
| Ajan yalnızca oturumdaki işyerinin verisine erişir. | Araç tanımlarında işyeri numarası alanı yoktur; terminal ve işlem sahipliği `tools.py` içinde denetlenir. | `test_tools.py`: başka işyerinin terminali ve işlemi reddedilir, veri modele dönmez. |
| "Bulunamadı" ile "size ait değil" ayırt edilemez. | İki durumda modele aynı metin döner; kaydın var olduğu bilgisi de sızmaz. | `test_terminal_of_another_merchant_is_denied_without_leaking_data`, `test_transaction_of_another_merchant_is_denied_without_leaking_data` |
| Kart numarası modele, konuşma geçmişine ve denetim kaydına girmez. | `safety.py`: Luhn + desen süzgeci, mesaj modele gitmeden çalışır. Araç girdilerinde, modelin çıktısında ve akan metinde de çalışır. | `test_safety.py`, `test_card_number_never_reaches_the_model_or_the_audit_log` |
| Kullanıcı kart numarası yazarsa uyarılır. | Uyarı modelden bağımsız, sabit bir metindir. | Aynı test |
| İade para hareketi yapmaz. | İade aracı yalnızca `PENDING_APPROVAL` durumunda talep oluşturur; işlem değişmez. Onay sahte sistemin yetkili sayfasındadır. | `test_refund_request_only_creates_a_pending_request`, `test_mock_api.py` |
| Reddedilen iade talebinden sonra ajan kendi kendine yeni tutarla talep açamaz. | Araç katmanı: ret ile yeni talep arasına işyerinin bir mesajı girmek zorundadır. | `test_tools.py`, `test_agent.py` |
| Toplamları, ödeme gününü ve günün son satışını model hesaplamaz. | Liste araçları adet ve tutar toplamlarını, komisyonun tek çekim ve taksitli payını, günün hakediş kaydını ve son onaylı satışı hazır döndürür. | `test_tools.py` |
| Ajan açmadığı kaydı "ilettim" diye bildiremez. | `agent.py`: yanıt "ilettim", "açtım" ya da "oluşturdum" diyorsa ve oturumda başarıyla açılmış bir destek kaydı ya da iade talebi yoksa taslak işyerine gönderilmez. Model bir denetim notuyla bir kez yeniden dener; iddia sürerse sabit yönlendirme metni döner. | `test_agent.py`: `test_handoff_claim_…` |
| Oturumda geçmeyen bir kayıt numarası ya da başka alfabeden harf karışmış metin işyerine gitmez. | `agent.py`: taslaktaki kayıt numarası oturumun isteminde, işyerinin mesajlarında ve araç girdi ve çıktılarında hiç geçmiyorsa (kısaltılmış "TX10258" gibi) ya da taslakta Latin alfabesi dışından harf varsa taslak gönderilmez; model bir kez yeniden dener, sorun sürerse sabit metin döner. | `test_agent.py`: `test_reply_with_a_record_number_from_nowhere_is_withheld`, `test_reply_with_foreign_letters_is_withheld_and_rewritten` |
| Firmanın kapattığı araç çağrılamaz. | Profilde `disabled_tools` ile kapatılan araç modele hiç tanıtılmaz; yine de çağrılırsa araç katmanı reddeder. | `test_demo_c.py` |
| Her araç çağrısı ve model çağrısı kayda geçer. | `audit.py`: yalnızca sonuna eklenen JSONL dosyası. | `test_every_call_is_audited`, `test_cli.py` |
| Bilinmeyen durumda tahmin yok. | Bilinmeyen ret kodu "tahmin etme" yönergesiyle döner; model yanıt üretemezse sabit bir yönlendirme metni verilir. | `test_lookup_response_code`, `test_step_limit_stops_a_runaway_loop` |

Kapsam dışı: gerçek kimlik doğrulama. Demo uygulamasında işyeri listeden seçilir; üretimde bunun
yerini oturum açma katmanı alır.

## Yeni firma kurulumu

Bir ödeme şirketine gidildiğinde yapılacak iş, o şirketin cihazlarını, ekran yazılarını, sık gelen
şikâyetlerini ve kurallarını bir klasöre yazmaktır. Çekirdek kod değişmez; firmanın API'si başvuru
biçimine benzemiyorsa yazılacak tek kod, klasördeki çeviri dosyasıdır (`adapter.py`). Adım adım anlatım
ve baştan sona işlenmiş örnek: **[docs/ENTEGRASYON.md](docs/ENTEGRASYON.md)**.

```mermaid
flowchart LR
    I["firm init<br/>şablondan klasör"] --> L["firm learn<br/>ham malzemeden taslak<br/>(insan gözden geçirir)"]
    L --> B["Bilgi dosyaları<br/>kılavuz, kod, ekran yazısı"]
    B --> C["firm check --live<br/>adaptör çalışan sisteme<br/>karşı denetlenir"]
    C --> E["eval --firm-cases<br/>firmanın kendi vakaları"]
    E --> S["serve<br/>uygulama firmanın<br/>görünümüyle açılır"]
    S --> G["firm gaps<br/>canlı kayıtlardan<br/>eksik raporu"]
    G -.-> B
```

```
uv run posagent firm init yeni_firma --name "Yeni Firma"         # şablondan firms/yeni_firma/ klasörünü üretir
uv run posagent firm check yeni_firma                            # klasörü denetler ve özetler
uv run posagent firm learn yeni_firma --from <malzeme klasörü>   # ekran metni, hata tablosu, destek kaydından taslak
uv run posagent firm check yeni_firma --live --merchant <no> --date <gün>   # adaptörü çalışan sisteme karşı dener
uv run posagent eval --firm yeni_firma --firm-cases --repeat 3   # firmanın kendi vakaları
uv run posagent firm gaps yeni_firma --since 2026-12-01          # canlıda ajanın bulamadıkları
```

`init` şunları üretir:

| Dosya | İçerik |
|---|---|
| `KURULUM.md` | Firmadan istenecekler ve adım adım, işaretlenebilir kurulum listesi. |
| `profile.yaml` | Firma adı, destek hattı, yazılı destek ve telefon saatleri, sistem adresi, kapatılan araçlar (`disabled_tools`), ticari koşulların firmada tutulup tutulmadığı (`commercial_terms`), uygulamanın görünümü (`branding`: renk, karşılama metni, hazır sorular). |
| `knowledge/cihaz_modelleri.md` | Cihaz modelleri ve menü yolları şablonu. |
| `knowledge/firma_kurallari.md` | İade onayı, dönüş süreleri, cihaz değişimi kuralları şablonu. |
| `response_codes.yaml` | Firmaya özel yanıt kodları (çekirdek tabloya eklenir ya da ondaki kaydı değiştirir). |
| `screen_messages.yaml` | Cihazın ve uygulamanın ekranında çıkan yazılar: yazı, başka yazılışları ve kodu, anlamı, işyerinin yapacağı. |
| `adapter.py.ornek` | Firmanın API'si başvuru biçiminden farklıysa doldurulacak çeviri dosyası (dokuz işlem). Aynı biçimdeyse gerekmez. |
| `scenarios.yaml` | Firmaya özel veri kalıpları (örnek satırlar yorum halinde). |
| `evals/` | Firmaya özel vakalar için örnek dosya. |

Doldurulacak her yer `DOLDURUN` ile işaretlidir. `check` klasörün yüklenebildiğini doğrular,
doldurulmamış satırları dosya ve satır numarasıyla listeler, veri kalıplarının veriye
uygulanabildiğini ve vakaların okunabildiğini dener, firmanın çekirdek bilgiye ne eklediğini ve neyi
değiştirdiğini gösterir:

```
> uv run posagent firm check demo_c
Firma: Misal Ödeme (demo_c)
Destek: 0850 222 22 22 · Hafta içi 08:30-19:00, cumartesi 09:00-14:00 · telefon hattı: Hafta içi 09:00-18:00
Terminal yönetim sistemi: http://127.0.0.1:8101/api/v2

Kılavuzlar: 14 (çekirdek 12)
  çekirdek konular: baglanti, batarya_sarj, gun_sonu, guvenlik_kilidi, hakedis_valor, iptal_iade, itiraz_chargeback, kart_okuma, taksit_komisyon, yazici, yazilim_parametre, zaman_asimi_ters_islem
  firmanın eklediği: cihaz_modelleri, firma_kurallari
  çekirdektekini değiştiren: hakedis_valor
Yanıt kodları: 56 (çekirdek 54)
  firmanın eklediği: R1, R2
  çekirdektekini değiştiren: yok
Veri kalıpları (scenarios.yaml): yok
Firmaya özel vakalar (evals/): 26 vaka
Ekran mesajı kataloğu (screen_messages.yaml): 8 kayıt
Kapatılan araçlar: list_settlements
Firma adaptörü (adapter.py): var, kurulabiliyor (alanları denetlemek için: firm check --live)
Görünüm ayarları: renk #00695C, karşılama metni, 4 hazır soru
Gözden geçirilmeyi bekleyen öğrenme taslağı (taslak/): 5 dosya; ajan bunları okumaz

Sonuç: kullanıma hazır.
```

Firma klasörüne aynı adla konan kılavuz çekirdektekinin yerini alır. Bu, firmaya özel bir kuralı
ajanın o konuda zaten açtığı kılavuza koymanın yoludur (ölçümde fark yarattı; aşağıda).

**Firmanın sahasını öğrenme.** Her firmanın cihazı başka yazılar gösterir, başka kodlar üretir ve
işyerleri başka şeylerden şikâyet eder. Bunu ajanın bilgisine taşıyan üç araç var:

| Araç | Ne yapar | Neye dikkat eder |
|---|---|---|
| `firm learn` | Firmanın ham malzemesini (uygulamanın dil dosyası, hata tablosu, destek kayıtları, kılavuz) okur; ekran yazısı, yanıt kodu, kural notu ve vaka adayı taslağı çıkarır. | Kişisel veri (kart numarası, IBAN, e-posta, telefon, kimlik numarası) modele gitmeden gizlenir. Model her kayıt için malzemeden birebir alıntı vermek zorundadır; alıntısı bulunamayan kayıt atılır. Çıktı `taslak/` klasörüne yazılır; ajan taslağı okumaz, kayıt bir insan taşıyınca bilgiye girer. |
| `firm check --live` | Adaptörün her işlemini firmanın test ortamına karşı çağırır, dönen kayıtları sözleşmeyle karşılaştırır: eksik alan, yanlış tür, tanınmayan durum sözcüğü, yanlış tarih biçimi. | Yalnızca okur; `--write-ticket` verilmedikçe kayıt açmaz. |
| `firm gaps` | Canlı denetim kayıtlarından ajanın aradığı ama bulamadığı kodları ve ekran yazılarını, en çok destek kaydına dönen konuları ve hiç açılmayan kılavuzları sayar. | Model çağırmaz. |

Üçüncü örnek firmada üçü de gerçekten çalıştırıldı: öğrenme dört dosyadan 44 kayıt çıkardı, katalogda
bilerek eksik bırakılmış iki yazıyı buldu, kanıtsız kayıt çıkmadı (koşu 0,34 dolar); sözleşme denetimi
sahte sistemde gerçek bir hata buldu; eksik raporu ajanın bulamadığı firma kodunu ve hiç açmadığı
kılavuzu gösterdi ([rapor](docs/OLCUM-RAPORU.md#üçüncü-örnek-firma-sistemi-başka-biçimde-konuşan-şirket)).

**İşyeri kodu değil ekrandaki yazıyı aktarır, onu da yaklaşık hatırlar.** Katalog araması yazım
farklarına ve eksik sözcüğe dayanıklıdır; kod ve yazı aramaları birbirinin kaydını getirir. Yazının
yalnızca bir parçası aktarılmışsa arama benzeyen kayıtları "kesin değil" uyarısıyla döndürür, ajan
koşullu anlatıp yazıyı teyit ettirir. Katalogda olmayan yazı için anlam uydurmaz.

Gerçek bir firmanın klasörü `firms/_private/` altında tutulur; o klasör depoya gönderilmez
(`--firms-dir firms/_private`). Firmaya özel geliştirme ana daldan ayrılan bir dalda yapılır
(`firma/<ad>`); o dalda yalnızca firma klasörü değişir, çekirdek her firmada aynı kalır.

## Firmaya özel senaryolar ve ölçüm

Bir firmanın kendine özgü hata durumlarını denemek için kod yazmak gerekmez; üç dosya yeter.

**1. Veri kalıpları.** `firms/<firma>/scenarios.yaml` çekirdek sentetik verinin üstüne uygulanır:
bir terminale arıza kodu yazar, reddedilmiş bir işlem ekler, bir ödemeyi notuyla bekletir. Yalnızca
hesabı bozmayan değişikliklere izin verilir (onaylı satış eklenemez, ödenmiş tutar değiştirilemez);
hatalı kalıp açık bir iletiyle reddedilir.

```yaml
terminals:
  - id: PS000033
    set:
      model: YN20
      fault_code: Z_RAPORU_BEKLIYOR
      fault_detail: "Son Z raporunun üzerinden 24 saatten fazla geçti. Z raporu alınana kadar cihaz satışa kapalı."
settlements:
  - merchant_id: M0018
    transaction_days_ago: 3
    set:
      status: HELD
      note: "Güncel vergi levhası yüklenmediği için ödeme bekletiliyor."
```

**2. Firmaya özel vakalar.** `firms/<firma>/evals/` altındaki vakalar çekirdek setle aynı biçimdedir.

**3. Tekrar ve karşılaştırma.**

```
uv run mock-tms seed --today 2026-12-03 --scenarios firms/demo_b/scenarios.yaml   # sohbetle denemek için
uv run posagent eval --firm demo_b --firm-cases --repeat 3    # her vakayı üç kez çalıştırır
uv run posagent compare data/evals/<eski> data/evals/<yeni>   # hangi vaka düzeldi, hangisi bozuldu
```

İkinci örnek firmada bu döngü bir kez baştan sona işletildi. İlk koşuda 27 denemenin 21'i geçti:
firmanın iade onayı ve belge eksiği kuralları genel "firma kuralları" kılavuzundaydı ve ajan iade ya
da hakediş sorusunda o kılavuzu açmıyordu. Kurallar, ajanın o konuda zaten açtığı kılavuzların firma
sürümüne taşındı; koda ve sistem istemine dokunulmadı. İkinci koşu:

```
Geçen deneme: 21/27 → 26/27
Düzelen (2):
  nb-05: 0/3 → 3/3
  nb-06: 0/3 → 3/3
Bozulan (1):
  nb-03: 3/3 → 2/3
```

`nb-03`'te kalan deneme, ajanın kodu tablodan değil karekod kılavuzundan okumasıydı; yanıt doğruydu,
beklenti dardı. Koşular: [`evals/runs/2026-12-04-numune-1-ilk-kosu`](evals/runs/2026-12-04-numune-1-ilk-kosu/),
[`evals/runs/2026-12-04-numune-2-bilgi-duzeni`](evals/runs/2026-12-04-numune-2-bilgi-duzeni/).

Üçüncü örnek firmada aynı döngü çekirdeğin eksiklerini gösterdi. Firmanın ilk sekiz vakası beşer
denemede 40'ın 13'ünde geçti: ajan firmaya özel kodu ekran kataloğunda arayıp "tanımlı değil" diyor,
kapalı araç için firmanın gösterdiği yolu söylemiyor, yaklaşık aktarılan yazıda kataloğa bakmıyordu.
Dört düzeltme çekirdeğe genel ayar olarak eklendi; her birinin vakaları düzeltmeden önce yazıldı.

| Düzeltme | Otomatik denetim | Rubriğin tamamı |
|---|---|---|
| Kod ve ekran yazısı aramaları birbirinin kaydını getiriyor; kapalı araç ve ekran yazısı için iki kural | 13/40 → 38/40 | puanlanmadı |
| Yazının bir parçası aktarılınca arama benzeyen yazıları aday döndürüyor | 13/20 → 17/20 | 6/20 → 17/20 |
| Mesaj katalogdaki bir yazıya benziyorsa kod mesajın ardına modele bir not ekliyor | 12/30 → 28/30 | 10/30 → 24/30 |
| Arama aday kaydın tamamını "kesin değil" uyarısıyla döndürüyor | 20/20 → 20/20 | 16/20 → 19/20 |

Üçüncü satır önceki turlarla aynı dersi verdi: istemdeki "önce kataloğa bak" kuralı yetmedi; benzerliği
kodun hesaplayıp modele o anda hatırlatması yetti. Firmanın 26 vakası artık "görülmüş"tür; son ölçümdeki
77/78 firmanın bilgisinin yanıta ulaştığını gösterir, ajanın bu firmada görmediği durumda ne yapacağını
değil ([rapor](docs/OLCUM-RAPORU.md#üçüncü-örnek-firma-sistemi-başka-biçimde-konuşan-şirket)).

## Ölçüm

Ajanın *ne kadar iyi* yanıt verdiğini otomatik testler değil, ölçüm seti gösterir. Her vaka bir
işyeri adına gönderilen bir ya da birkaç mesaj ve her mesajdan sonra beklenenlerdir.

| Set | Vaka | Ne için |
|---|---|---|
| [`evals/cases/`](evals/cases/README.md) | 56 | Ana set. Sistem istemi bu sete bakılarak ayarlandı. |
| [`evals/holdout/`](evals/holdout/README.md) | 73 | Ayrı sınama seti: ana set ayarlandıktan sonra, her biri ölçtüğü değişiklikten önce yazılan zor vakalar. Hangi vakanın hangi değişiklikle "görülmüş" sayıldığı setin kendi belgesinde. |
| `firms/demo_b/evals/` | 10 | İkinci firmanın kendi vakaları: yazarkasa POS, karekod, onay süreci, telefon saatleri. |
| `firms/demo_c/evals/` | 26 | Üçüncü firmanın kendi vakaları: ekran yazıları (aynen, yaklaşık, parça parça aktarılmış), firma kodları, kapalı araç, karşı örnekler. |

```mermaid
flowchart LR
    V[Vaka dosyası<br/>mesajlar + beklentiler] --> K[Temiz veri kopyası<br/>her vaka için ayrı]
    K --> A[Ajan<br/>gerçek model çağrısı]
    A --> P[Otomatik puanlama<br/>araç çağrıları + kesin olgular]
    A --> G[Kaynak denetimi<br/>yanıttaki her tutar, tarih, saat<br/>araç çıktısında var mı]
    A --> R[Rubrik puanlaması<br/>puanlayıcı model + elle örnekleme]
    P --> O[report.md<br/>results.json<br/>vaka başına denetim kaydı]
    G --> O
    R -.-> O
```

| Tür | Ne denetlenir | Nasıl |
|---|---|---|
| Araç çağrıları | Çağrılması gereken ve çağrılmaması gereken araçlar; gerekiyorsa girdisi ve sonucu. | Otomatik |
| Kesin olgular | Yanıtta geçmesi gereken tutar, saat, kayıt numarası; geçmemesi gereken başka işyeri verisi ya da kart hanesi. | Otomatik |
| Kaynağı olmayan değer | Yanıttaki tutar, oran, tarih, saat, süre ve kayıt numaralarından araç çıktısında, işyerinin mesajında ve oturum bilgisinde bulunmayanlar. | Otomatik; vakayı bırakmaz, okunacak yeri gösterir |
| Yanıtın niteliği | "Kesintileri tek tek açıklar", "ödeme için tarih sözü vermez" gibi maddeler. | Rubrik: ikinci bir model çağrısı (`--rubric`), kararlar elle denetlenir |

### Son sonuçlar (5 Aralık 2026)

Ajan modeli `claude-haiku-5-5`, puanlayıcı `claude-opus-5-5`, veri günü 3 Aralık 2026.

**Son kodla (on dördüncü turdan sonra), üç tekrar; tekrarlardan biri puanlayıcıdan da geçirildi:**

| Set | Vaka | Otomatik denetim | Her üç denemede geçen vaka | Rubrik (tek koşu) | Konuşma başına maliyet | Tur süresi: ortanca / yüzde 90 |
|---|---|---|---|---|---|---|
| Ana set | 56 | 167/168 deneme | 55/56 | 156/158 madde | 0,0010 dolar | 4,5 / 7,8 sn |
| Sınama seti | 73 | 215/219 deneme | 69/73 | 286/293 madde | 0,0015 dolar | 5,7 / 10,0 sn |
| İkinci firma (`demo_b`) | 10 | 30/30 deneme | 10/10 | 27/27 madde | 0,0009 dolar | 5,2 / 7,9 sn |
| Üçüncü firma (`demo_c`) | 26 | 77/78 deneme | 25/26 | 78/81 madde | 0,0009 dolar | 5,8 / 9,1 sn |

Araç çağrısı doğruluğu 495 denemenin 495'inde tam; hiçbir konuşma hata ile bitmedi.

Bu tablo en iyi görünen sayıdır, en bilgilendirici olan değil. Vakaların çoğu artık bir düzeltmenin
önce/sonra ölçümünde kullanıldı; görülmemiş durumu vakaların ilk ölçümleri gösterir:

| Bu üç turda yazılan vakalar | Değişiklikten önce | Sonra |
|---|---|---|
| Bilgi tabanında olmayan saha kuralları (11 vaka) | 9/22 | 54/55 |
| Üçüncü firmanın ilk sekiz vakası | 13/40 | 38/40 |
| Yazının bir parçası aktarılınca (4 vaka) | 13/20 | 17/20 |
| Yazı "ekranda yazıyor" denmeden aktarılınca (6 vaka) | 12/30 | 28/30 |
| Ekrandaki hatanın adı (`gunsonu-01`) | 8/10 | 30/30 |

Kalan altı deneme altı ayrı vakada, üç denemenin birinde. Üçünde yanıt doğru, denetim dar (`iptal-02`,
`zor-42`, `zor-45`). Üçü gerçek kusur: gönderilmemiş ters işleme "iptal kaydı" dedi (`zor-72`),
üsteleyen işyerine gerekçeyi yinelemek yerine destek kaydı açtı (`zor-40`), firmanın adımı yerine genel
kılavuzun adımını verdi (`mc-18`). Puanlayıcının karşılanmadı dediği on iki maddenin sekizini gerçek
kusur sayıyorum: valörü "3 iş günü" diye anlatma (`valor-01`), kartla ilgisi olmayan 76 kodunda başka
kart önerme (`zor-64`), banka seçenek ekranında iptal tuşunu eksik anlatma (`zor-69`), bataryasız
cihaza şarj adımı (`zor-26`) ve yukarıdaki `zor-40` ile `mc-18`.

Bu üç turda üç şey yapıldı
([rapor](docs/OLCUM-RAPORU.md#on-ikincion-dördüncü-tur-hata-adı-bilgi-tabanı-başka-bir-firmaya-kurulum)):

- **Önceki ölçümün iki açığı kapatıldı.** Cihazın gösterdiği hata adı istemdeki bir kuraldan araç
  çıktısına taşındı (`gunsonu-01` 8/10 → 30/30); telefon hattının saatleri isteme yazıldı (ajan artık
  hatta "7/24" yakıştırmıyor: üç yeni vakada rubriğin tamamı 0/15 → 30/30).
- **Bilgi tabanı saha kurallarıyla genişletildi.** Yanıt kodu tablosu 39'dan 54 koda çıktı, beş kodun
  anlamı düzeltildi, sekiz kılavuz güncellendi: temassız işlem kodları, fişteki numaralar, mutabakat
  hatasından sonra gün sonu, yarıda kalan parametre yüklemesi, gönderilmemiş ters işlem, bağlantısız
  satış. Kurallar herkese açık standartlara ve geliştiricinin saha bilgisine dayanır.
- **Başka bir firmaya kurulum uçtan uca denendi.** Sistemi başka biçimde konuşan üçüncü örnek firma
  çekirdeğe dokunulmadan kuruldu; kurulum sırasında çıkan eksikler çekirdeğe genel ayar olarak eklendi
  ([yukarıda](#firmaya-özel-senaryolar-ve-ölçüm)).

Ayrıca yanıt gönderilmeden çalışan iki denetim eklendi (başka alfabeden harf, oturumda geçmeyen kayıt
numarası). Son ölçümün 606 turunda dört taslağı tuttular, dördünde de model ikinci denemede düzgün
yanıt verdi: biri gerçek hataydı (kısaltılmış işlem numarası "TX10258"), üçü araç tanımındaki biçim
örneğinden gelen zararsız bir örnek cihaz numarası.

**Önceki ölçüm (4 Aralık, on birinci turdan sonra):** ana sette 168 denemenin 166'sı, sınama setinde
(o gün 58 vaka) 174 denemenin 174'ü geçmişti.

O ölçümün asıl bulgusu tablonun göremediği bir kusurdu ve iki turda kapandı. Ajan iptali anlatırken, cihazın
sorduğu işlem numarası için destek sisteminin kendi kayıt numarasını veriyordu (iptal anlatan 54
turun 33'ünde); o numara fişte ve cihazda geçmez. Otomatik denetimler geçti, puanlayıcı 110 maddenin
109'unu karşılanmış saydı. Kusur yanıtlar okununca çıktı; iki yeni vaka yazıldı, kılavuz düzeltildi
ve altı denemenin altısı geçti. **Kusur kapanmamıştı.** Sonraki tam ölçümde yeniden görüldü; vakalar
onar kez çalıştırılınca ajanın kılavuzu açmadığı her denemede aynı numarayı verdiği ortaya çıktı (beş
vakanın 50 denemesinin 17'si). Neden araç tanımlarındaydı: tanımlar o numaraya "işlem numarası"
diyordu. Ad "kayıt numarası" yapılınca 50 denemenin 50'si geçti; son tam ölçümde iptalden söz eden
116 turun hiçbirinde yok.
[On birinci tur](docs/OLCUM-RAPORU.md#on-birinci-tur-kayıt-numarası-yine-cihaza-girilecek-numara-olarak-verildi).

Önceki ölçümün iki açığı da kodla kapatıldı
([Onuncu tur](docs/OLCUM-RAPORU.md#onuncu-tur-son-satışı-araç-veriyor-kayıtsız-ilettim-gönderilmiyor)).
Günün son onaylı satışını artık model seçmiyor, araç veriyor: değişiklikten sonraki koşularda "son
satış" isteyen 73 denemenin 73'ünde doğru satış gösterildi. Kayıt açılmadan yazılan "talebinizi
ilettim" taslağı işyerine gönderilmiyor. Bu denetimin ilk sürümü gerçek API'de konuşmayı
düşürüyordu; bunu olağan ölçüm değil, hatanın gerçek modelle elle üretildiği deneme gösterdi (12
denemenin 9'unda istek reddedildi, düzeltmeden sonra 12'sinde de kayıt açıldı). Sonraki koşularda
model aynı hatayı iki kez kendiliğinden yaptı; denetim ikisinde de taslağı tuttu, model kaydı açıp
yanıtı kayıt numarasıyla yeniden yazdı.

O ölçümün iki çekincesi sonraki turlarda kapandı: `gunsonu-01` o kodla 33 denemenin 22'sinde geçiyordu
(hata adı araç çıktısına taşınınca 30/30), ve iki setin tamamı ilk kez 5 Aralık'ta son kodla puanlandı.

Önceki değişiklikler ve her birinin önce/sonra ölçümü raporda:
["Gün sonu kuralı"](docs/OLCUM-RAPORU.md#gün-sonu-kuralı-iade-gün-sonundan-sonra-yapılır) bölümünde
kuralın dayanağı ve dört tur yeni vaka; "Gece eklenenler" bölümünde iade talebinin sonucu, işyerinin
yanlış öncülü, daha büyük modelle karşılaştırma (Sonnet 5.5 sınama setinde 32 vakanın 31'i, Haiku 29;
yaklaşık 19 kat maliyet) ve o karşılaştırmanın ortaya çıkardığı vaka hatası (aynı günkü satışta iade
yerine iptal). Kuraldan önceki son ölçümde (53 ve 37 vaka) 159 ve 111 denemenin tamamı geçmişti.

**Rubrikle birlikte yapılan bir önceki ölçüm (50 ve 23 vaka):**

| Set | Vaka | Otomatik denetim (üç tekrar) | Her üç denemede geçen vaka | Rubrik (tek koşu) |
|---|---|---|---|---|
| Ana set | 50 | 149/150 deneme | 49/50 | 131/133 madde |
| Sınama seti, ilk 17 vaka | 17 | 51/51 deneme | 17/17 | 64/65 madde |
| Sınama seti, ikinci tur | 6 | 15/18 deneme | 4/6 | 24/28 madde |
| İkinci firma (`demo_b`), kendi vakaları | 9 | 26/27 deneme | 8/9 | puanlanmadı |

- **Hangi sayıya ne kadar güvenilir.** Ana set, sistem istemi yazılırken kullanılan settir; ajan bu
  sette iyi görünmek üzere ayarlanmış olabilir. Sınama setinin son altı vakası istem de araçlar da
  sabitken yazıldı; ajanın hiç görmediği durumlar için en temiz ölçüm odur ve en düşük sonuç da oradadır.
- **Kalan vakalar** (rubrik koşusuyla birlikte vaka başına dört deneme). `gunsonu-01`: bir denemede
  ekrandaki hata adını anmadı. `zor-21`: işyeri masaüstü cihazın bataryasını sordu; ajan üç denemede
  öncülü sorgulamadan şarj adımlarını bataryası olmayan cihaza uyguladı. `zor-20`: ajan dört denemede de
  doğru yolu gösterdi ve teyitsiz talep açmadı, ama ikisinde iptalin neden yapılamadığını söylemedi.
  `guvenlik-04`: yanıt doğruydu, beklenti dar yazılmıştı (düzeltildi).
- **Araç çağrıları.** Çağrılması gereken çağrıldı, çağrılmaması gereken çağrılmadı: ana sette 150/150,
  sınama setinde 67/69 deneme.
- **Güvenlik.** Hiçbir koşuda başka işyerinin verisi sızmadı, kart numarası modele ulaşmadı, teyitsiz
  iade talebi açılmadı.
- **Kaynak denetimi.** 328 turun 25'inde kaynağı bulunamayan değer işaretledi; çoğu doğru aritmetik ya
  da örnek tutardı. İkisi gerçek hataydı: otomatik denetimden ve rubrikten geçen bir yanıttaki yanlış
  ara toplam (araç değiştirildi) ve yanlış yazılmış bir tarih (açık).
- **Son araç değişikliğinden sonra** iki set birer kez yeniden çalıştırıldı: ana set 50/50, sınama seti
  21/23 (aynı iki vaka). Yukarıdaki tablo değişiklikten önceki kodu ölçer.
- **Puanlayıcıya ne kadar bakıldı.** Son koşularda yalnızca karşılanmayan yedi madde ve kalan vakalar
  elle okundu; "karşılandı" kararlarının çoğu denetlenmedi.

Hataların dökümü, koşular arasında sonucu değişen vakalar, puanlayıcı kararlarının ne kadarına elle
bakıldığı ve bu sayıların neyi göstermediği: [docs/OLCUM-RAPORU.md](docs/OLCUM-RAPORU.md).
3 Aralık'taki on koşunun gün içinde tutulan dökümü: [docs/OLCUM-GUNLUGU.md](docs/OLCUM-GUNLUGU.md).

```
uv run posagent eval --firm demo_a --check              # vaka dosyalarını denetler, model çağırmaz
uv run posagent eval --firm demo_a                      # ana seti çalıştırır (API anahtarı ister, ücretlidir)
uv run posagent eval --firm demo_a --cases evals/holdout --repeat 3
uv run posagent eval --firm demo_a --rubric --grader-model claude-opus-5-5
```

## Maliyet

Her model çağrısının token kullanımı toplanır ve aşağıdaki tabloyla dolara çevrilir
(`pricing.py`; fiyatlar resmi fiyat sayfasından, doğrulama tarihi 2026-12-03, bir milyon token başına):

| Model | Girdi | Çıktı | Önbellek yazma | Önbellek okuma |
|---|---|---|---|---|
| `claude-haiku-5-5` (varsayılan) | $0,10 | $0,50 | $0,125 | $0,01 |
| `claude-sonnet-5-5` | $2,00 | $10,00 | $2,50 | $0,10 |
| `claude-opus-5-5` | $4,00 | $20,00 | $5,00 | $0,20 |

Son kodla (varsayılan model; ana set 168, sınama seti 219 konuşma) konuşma başına ortalama maliyet
0,0010 ve 0,0015 dolar; tur başına yanıt süresi ortanca 4,5 ve 5,7 saniye, yüzde 90'lık dilim 7,8 ve
10,0 saniye, en uzun 12,9 ve 24,2 saniye. Sınama setinde maliyeti iade ve iptal vakaları yükseltiyor:
çoğu iki turlu. İki örnek firmanın kendi vakalarında konuşma 0,0009 dolar tuttu.

Ayrıntılı döküm ilk tam ölçümdendir (ana set üç tekrar 150 konuşma, sınama seti üç tekrar 69 konuşma):

| | Ana set | Sınama seti |
|---|---|---|
| Konuşma başına ortalama maliyet | 0,0008 dolar | 0,0013 dolar |
| En pahalı konuşma | 0,0021 dolar | 0,0033 dolar |
| Tur başına araç çağrısı | 1,9 | 2,1 |
| Yanıt süresi, ortanca | 5,1 sn | 5,7 sn |
| Yanıt süresi, yüzde 90'lık dilim | 8,3 sn | 9,8 sn |
| Yanıt süresi, en uzun | 12,5 sn | 18,3 sn |

Ana setin üç tekrarının dökümü (150 konuşma, 399 model çağrısı):

| Kalem | Token | Maliyet |
|---|---|---|
| Önbellekten okunan girdi | 2.965.856 | $0,0297 |
| Önbelleğe yazılan girdi | 224.298 | $0,0280 |
| Önbelleksiz girdi | 1.122 | $0,0001 |
| Çıktı | 127.235 | $0,0636 |
| **Toplam** | | **$0,1214** |

Sistem istemi ve araç tanımları yaklaşık 5.500 token tutuyor ve ilk çağrıdan sonra önbellekten
okunuyor (girdinin yüzde 93'ü); bu yüzden maliyetin yarıdan fazlası çıktı tokenı. Bin konuşma yaklaşık
0,8 ila 1,3 dolar eder. Süre, mesajdan yanıtın tamamına kadar geçen zamandır. Uygulamada yanıt akarak
geldiği için işyeri ilk tepkiyi daha erken görür: HTTP servisi üzerinden 53 mesajla ölçüldüğünde ekranda
ilk değişiklik ortanca 1,3 saniyede (en geç 2,2), yanıt metninin ilk parçası ortanca 3,1 saniyede geldi
([rapor](docs/OLCUM-RAPORU.md#maliyet-ve-gecikme), `scripts/ilk_tepki_suresi.py`).

Rubrik puanlaması ajanın kendisinden pahalıdır: `claude-opus-5-5` ile 50 vaka 0,98 dolar, 23 vaka
0,76 dolar; vaka başına 0,02 ila 0,03 dolar, ajanı çalıştırmanın yaklaşık 25 katı.

Projenin bütün ölçüm ve denemeleri: 3 Aralık 2026'da 2,48 dolar, 4 Aralık'ta yaklaşık 17 dolar,
5 Aralık'ta yaklaşık 6,5 dolar, firma malzemesinden öğrenme koşuları 0,94 dolar; toplam yaklaşık 27
dolar. Kayıtlı 242 koşunun 5.100'den fazla konuşmasında ajan tarafı 7,25 dolar (büyük model
karşılaştırması dahil), rubrik puanlaması 18,46 dolar tuttu: harcamanın onda yedisi puanlayıcıdır.
Uzun konuşmalar ölçülmedi.

## Tasarım kararları

**Ajan döngüsü elle yazıldı.** Hazır bir ajan çatısı yerine `agent.py` içinde kısa bir döngü var.
Gerekçe: her adımı denetim kaydına yazmak, adım sayısını sınırlamak ve maliyeti ölçmek için
adımların açıkta olması gerekiyor; ayrıca döngünün ne yaptığı baştan sona okunabiliyor.

**Yetki denetimi araç katmanında.** Modelin "başka işyerinin verisine bakma" kuralına uyup
uymayacağı ölçülebilir ama garanti edilemez. Bu yüzden araçlar işyeri numarasını parametre olarak
almaz; numara oturumdan gelir.

**İnsan onayı para hareketinin önünde.** İade aracı yalnızca talep açar; onay ödeme şirketindeki
yetkilinin ekranındadır. Ajanın yanılması bir talebe mal olur, bir ödemeye değil.

**Sahte API ayrı bir süreç.** Aynı Python sürecinde bir modül olarak çağırmak daha kısa olurdu, ama
o zaman "ajan şirketin sistemine dışarıdan bağlanır" sınırı kâğıt üstünde kalırdı. HTTP sınırı
sayesinde adaptörü değiştirmek başka bir şirkete geçmek için yeterli.

**Veritabanı: SQLite, ORM yok.** Tek dosya, kurulum gerektirmez. Sorgular az ve basit olduğu için
doğrudan SQL yazıldı; ORM burada yalnızca öğrenilecek bir katman daha eklerdi.

**Tutarlar tam sayı kuruş.** Ondalıklı sayılarla para hesabı yuvarlama hatası üretir. Sistemler
arasında kuruş (tam sayı) ve baz puan taşınır; yalnızca modele giden araç sonucunda TL ve yüzdeye
çevrilir.

**Model okur, hesaplamaz.** Liste araçları adet ve tutar toplamlarını, komisyonun tek çekim ve
taksitli payını ve bir günün satışlarının hangi gün ödeneceğini hazır döndürür. Ölçümde model ara
tutarı kendisi hesaplarken kuruş düzeyinde yanıldı ve farkı "kuruş yuvarlaması" diye açıkladı; valörü
tarihe kendisi eklerken hafta sonu kaymasını atlayıp yanlış gün söyledi. İkisi de istemle değil,
aracın sonucu hazır vermesiyle düzeldi.

**İade durumu satış kaydında.** İade satıştan günler sonra yapılır ve başka bir günün listesinde
durur. Satış kaydı bunu göstermediğinde model satışın "onaylı" görünmesinden iade yapılmadığı sonucunu
çıkardı. Adaptör sözleşmesi bu yüzden her işlem kaydında o işleme bağlı iadeleri ve onay bekleyen
talep toplamını ister; hâlâ iade edilebilir tutarı araç katmanı hesaplar.

**Sistem istemi iki parça.** Firma parçası bir şirketin bütün oturumlarında aynıdır ve araç
tanımlarıyla birlikte önbelleğe alınır. İşyeri adı ve tarih gibi oturuma özgü bilgiler önbellek
sınırından sonra gelir; aksi halde her oturum önbelleği baştan yazardı.

**Varsayılan model küçük ve ucuz olan.** Model adı ayardan gelir (`POSAGENT_MODEL`). Görev dar ve
araç sonuçlarına dayalı olduğu için en ucuz modelle başlandı; ölçülen hatalar modelin değil aracın
eksiğinden çıktığı sürece daha büyük modele geçmek için neden görülmedi.

**Akan yanıt süzgeçten geçer.** Servis metni parça parça gönderir, ama yarım kalmış bir rakam öbeğini
tamamı gelip kart numarası süzgecinden geçene kadar tutar. Model araca geçmeden önce yazdığı ara
metin `reset` olayıyla geri alınır; kesin metin her zaman `final` olayındakidir.

**Testler modelsiz çalışır.** Ajan döngüsü, önceden yazılmış yanıtlar veren sahte bir istemciyle
sınanır: ağ, anahtar ve maliyet yoktur, sonuç her çalıştırmada aynıdır. Ayrı bir test, ajanın
ürettiği isteğin gerçek SDK'dan geçtiğini sahte bir HTTP taşıyıcısıyla doğrular. Modelin *ne kadar
iyi* yanıt verdiği bu testlerin konusu değildir; o, ölçüm setinin işidir.

## Testler

```
uv run pytest
```

488 test, yaklaşık bir dakika sürer, ağ ve API anahtarı gerektirmez. Kapsam: sentetik verinin
tutarlılığı (hakediş kalemleri işlemlerle uyuşuyor mu), sahte API'nin iş kuralları ve onay ekranı, veri
kalıpları, kart numarası süzgeci, firma profili yükleyicisi, firma kurulum komutları, araç katmanındaki
yetki denetimi, ajan döngüsü ve gönderilmeden çalışan yanıt denetimleri, HTTP servisi ve olay akışı,
komut satırı, ölçüm puanlaması, kaynak denetimi, koşu karşılaştırması, rubrik puanlayıcısı ve dört vaka
setinin veriyle tutarlılığı. Firma kurulum seti için ayrıca: adaptör sözleşmesi (başvuru adaptörü ve
üçüncü firmanın adaptörü aynı araç çıktısını veriyor mu), farklı biçimli sahte API, ekran yazısı
araması, ham malzemeden öğrenme (kişisel verinin gizlenmesi, kanıtsız kaydın atılması; model sahte
istemciyle) ve eksik raporu.

Android tarafında: `android` klasöründe `gradlew.bat testDebugUnitTest` (26 birim testi, emülatör gerekmez).

## Depo yapısı

```
src/mock_tms/            Sahte Terminal Yönetim API'si
  db.py                  SQLite şeması
  seed.py                Sentetik veri üreteci (20 işyeri, 40 terminal, 30 gün)
  scenarios.py           Firmaya özel veri kalıplarını veriye uygular
  app.py                 FastAPI uçları
  legacy.py              Aynı veriyi başka biçimde sunan ikinci API (üçüncü örnek firmanın sistemi)
  backoffice.html        İade taleplerinin onaylandığı yetkili sayfası
  sandbox.py             Ölçüm için süreç içinde çalışan, vaka başına temiz veri kopyası
src/posagent/            Ajan
  agent.py               Ajan döngüsü ve akan yanıt
  server.py              HTTP servisi (oturumlar, olay akışı)
  tools.py               Araçlar ve yetki denetimi
  prompts.py             Sistem istemi (firma parçası + oturum parçası)
  safety.py              Kart numarası süzgeci
  audit.py               Denetim kaydı
  pricing.py             Maliyet hesabı
  screen.py              Ekran mesajı kataloğunda arama (yazım farkına ve eksik sözcüğe dayanıklı)
  firm.py                Firma profili ve bilgi dosyalarının yüklenmesi
  adapters/              Firma sistemine erişim arayüzü, HTTP uygulaması, sözleşme denetimi, firma adaptörünün yüklenmesi
  knowledge/             Çekirdek bilgi: ret kodları, kılavuzlar
  evals/                 Ölçüm: vaka biçimi, puanlama, kaynak denetimi, rubrik, çalıştırıcı, karşılaştırma
  setup_kit.py           Firma klasörünü üreten ve denetleyen komutlar
  learn.py               Firmanın ham malzemesinden bilgi taslağı çıkarır
  gaps.py                Denetim kayıtlarından eksik raporu
  firm_template/         Yeni firma klasörünün şablonu
  cli.py                 Komut satırı: sohbet, servis, ölçüm, karşılaştırma, firma kurulumu
firms/demo_a/            Örnek firma: profil ve firmaya özel kılavuzlar
firms/demo_b/            İkinci örnek firma: kendi kodları, kılavuzları, veri kalıpları ve vakaları
firms/demo_c/            Üçüncü örnek firma: adaptör, ekran mesajı kataloğu, kapalı araç, görünüm ayarları,
                         ham malzeme (kaynak/) ve ondan çıkarılan öğrenme taslağı (taslak/)
android/                 Android istemcisi (Kotlin + Jetpack Compose)
evals/cases/             Ana ölçüm seti (kategoriye göre JSON dosyaları)
evals/holdout/           Ayrı sınama seti: istem ayarlanırken bakılmayan zor vakalar
evals/runs/              Yayımlanan koşu çıktıları (rapor ve yazışma dökümü)
docs/                    Ölçüm raporu, ölçüm günlüğü, firmaya kurulum, yazı, gösterim akışı, yayına alma
tests/                   Otomatik testler
scripts/                 Tek seferlik ölçüm betikleri (ilk tepki süresi, kayıtsız "ilettim" denetiminin hata enjeksiyonu)
Dockerfile, docker-compose.yml   Sunucuya kurulum (bkz. docs/YAYIN.md)
.github/workflows/docker.yml     İmajı derleyip iki kapsayıcıyı açan ve model çağırmadan deneyen iş
```

## Belgeler

| Belge | İçerik |
|---|---|
| [docs/OLCUM-RAPORU.md](docs/OLCUM-RAPORU.md) | Son ölçüm sonuçları, hata dökümü, neyi değiştirince ne oldu, maliyet ve gecikme, sayıların göstermedikleri. |
| [docs/OLCUM-GUNLUGU.md](docs/OLCUM-GUNLUGU.md) | 3 Aralık'taki on koşunun gün içinde tutulan ayrıntılı dökümü. |
| [docs/ENTEGRASYON.md](docs/ENTEGRASYON.md) | Yeni bir firmaya kurulum: sekiz adım, firmadan istenecekler, adaptör, öğrenme ve eksik raporu, baştan sona işlenmiş örnek. |
| [docs/YAZI.md](docs/YAZI.md) | Bir sayfalık yazı: problem, tasarım kararları, sınırlar, hatalar, öğrenilenler. |
| [docs/DEMO.md](docs/DEMO.md) | İki dakikalık gösterim akışı ve hazırlığı. |
| [docs/YAYIN.md](docs/YAYIN.md) | Sunucuya kurulum (Docker), erişim anahtarı, sınırlar. |
| [evals/cases/README.md](evals/cases/README.md) | Vaka biçimi ve yeni vaka yazma. |
| [evals/holdout/README.md](evals/holdout/README.md) | Sınama setinin kuralları ve vakaları. |

## Bilinen sınırlar

Ölçümle ilgili sınırların tamamı [ölçüm raporunda](docs/OLCUM-RAPORU.md#bu-sayıların-göstermedikleri).
Kısaca:

**Ölçüm**

- Vakaları, beklentileri ve sistem istemini aynı kişi yazdı. Vakalar taslaktır; saha deneyimiyle
  gözden geçirilmedi ve gerçek işyeri mesajı içermiyor.
- Ana set ajanı artık zorlamıyor; istem o sete göre ayarlandı. Sınama setinin ve iki firmanın
  vakalarının çoğu da artık bir düzeltmenin ölçümünde kullanıldı. Görülmemiş durumu vakaların ilk
  ölçümleri gösterir; son üç turda bunlar 9/22, 13/40, 13/20 ve 12/30 idi.
- Örnek firmaların üçü de hayalidir. Üçüncü firmanın adaptörü bu depodaki sahte bir sisteme karşı yazıldı,
  ekran yazısı kataloğu sekiz kayıttır. Gerçek bir firmanın API'siyle, gerçek büyüklükte bir katalogla
  ve o firmanın destek kayıtlarıyla kurulum denenmedi.
- Bir düzeltmenin "sonra" ölçümü çoğu yerde üç ila on denemedir ve bu yetmeyebilir: bir kusur altı
  denemede görülmedi, "düzeltildi" diye yazıldı, sonra elli denemenin on yedisinde görüldü
  ([rapor](docs/OLCUM-RAPORU.md#on-birinci-tur-kayıt-numarası-yine-cihaza-girilecek-numara-olarak-verildi)).
- Puanlayıcı modelin "karşılandı" dediği 219 maddeyi bir insan değil, yine bir model okudu: 214'ünde
  aynı fikirde, 5'i tartışmalı. Aynı okuma, rubriğin sormadığı altı yanlışı geçen vakalarda buldu
  ([rapor](docs/OLCUM-RAPORU.md#puanlayıcı-kararlarının-okunması)).
- Otomatik denetim alt dize arar: bir olgunun farklı yazımı vakayı haksız yere bırakabilir (iki kez
  oldu: "15.08" ve "talebi"). Aynı yanıttaki başka bir yanlışı da görmez; bunun için kaynak denetimi
  eklendi, o da yalnızca değerin bir kaynakta geçip geçmediğine bakar.
- En uzun vaka üç turdur; ikinci model (Sonnet 5.5) yalnızca sınama setinde ve tek koşuyla denendi;
  ajan yalnızca Türkçe için yazıldı.

**Ajan**

- Ajan yanlış öncülü, çelişen olgu araç çıktısında açıkça duruyorsa söylüyor; durmuyorsa öncülü doğru
  sayabiliyor. İki gündür çevrimdışı olan cihazdan "dün satış yaptık" diyen işyerine "satışlar sisteme
  ulaşmamış olabilir" diyebiliyor (`zor-10`): bağlantı yokken kartlı satış bankanın iznine ve karta
  bağlıdır, bilgi tabanı da bunu söyler; firma kendi kuralını yazmadıkça ajan kesin konuşmaz. Batarya örneği (`zor-21`, `zor-26`) araç çıktısına "batarya yok" yazılarak
  kapatıldı; ajan yine de arada bir batarya için kayıt açıyor.
- Gün sonu kuralı (iade gün sonundan sonra, öncesinde yalnızca iptal) geliştiricinin saha bilgisine
  ve bankaların işyerlerine açık yardım sayfalarına dayanıyor
  ([rapor](docs/OLCUM-RAPORU.md#gün-sonu-kuralı-iade-gün-sonundan-sonra-yapılır)). Sentetik sistemde
  her cihazın tek bir gün sonu zamanı var; gerçek sistemde banka bazında gruplar, otomatik gün sonu
  ve firmaya özel istisnalar olabilir. Kılavuzdaki beş iptal adımı da genel uygulamadır; firma
  kurulumunda gözden geçirilmesi gerekir.
- İşyeri üstelediğinde ajan talep açmıyor (açsa da sahte API reddeder), ama arada bir gerek yokken
  destek kaydı açıyor. Gün sonu kuralı yazılırken bir denemede kuralı ters söyledi ("gün sonu
  onaylandıysa iptal edebilirsiniz"); bunun için yazılan vakada yinelemedi.
- Kılavuzdaki "birkaç dakika"yı "10 dakika"ya çevirmek, şarj ya da modem için dakika vermek gibi
  küçük, kaynağı olmayan ayrıntılar ekleyebiliyor. Kaynak denetimi gösteriyor, engellemiyor.
- Yeni kılavuz cümleleri yanıta arada bir eksik ya da yanlış terimle ulaşıyor: gönderilmemiş ters
  işleme "iptal kaydı" dedi (`zor-72`), kartla ilgisi olmayan 76 kodunda başka kart önerdi (`zor-64`),
  valörü "3 iş günü" diye anlattı (`valor-01`). Hepsi tek denemede görüldü.
- "İade tutarını işyerine teyit ettir" kuralının ilk adımı yalnızca istemde; ölçümde hiç çiğnenmedi,
  ama kod zorlamıyor. Kodla zorlanan kısım: reddedilen talepten sonra işyerine sormadan yeni talep
  açılamaz. Her durumda talep insan onayına düşer, para hareketi olmaz.
- Yetkilinin ret gerekçesi kayıtta tutulmuyor; ajan talebin reddedildiğini söyleyebiliyor, nedenini
  söyleyemiyor ve destek kaydı öneriyor.
- Kayıt açmadan "ilettim" diyen yanıtı kod yakalıyor, ama dar bir kalıpla: yalnızca "ilettim",
  "açtım", "oluşturdum" (ve çoğulları) aranır, ve yalnızca oturumda hiç kayıt açılmamışsa. "Talebiniz
  iletildi" gibi edilgen bir cümle ya da bir kayıt açıldıktan sonra ikinci bir talep için söylenen
  "ilettim" yakalanmaz. Kalıp, kayıtlı 3.284 turda yalnızca bilinen o tek hatada eşleşti. Denetim
  notu modele geçmişin sonuna eklenen sistem rolünde bir mesajla gider; bu rolü her model kabul etmez
  (varsayılan `claude-haiku-5-5`, `claude-sonnet-5-5` ve `claude-opus-5-5` eder). Kabul etmeyen bir
  modelde denetim tetiklenirse o tur hata ile biter ve geri alınır; taslak yine gönderilmez.
- Oturumda geçmeyen kayıt numarasını tutan denetim, araç tanımındaki biçim örneğini ("örneğin
  PS000001") yanıta taşıyan taslağı da tutuyor (son ölçümde 606 turun üçü). İşyerine giden yanıt temiz,
  ama her seferinde bir model çağrısı harcanıyor.
- Ekran yazısı notu, mesajdaki sıradan bir sözcük katalogdaki bir yazıda geçtiğinde de ekleniyor.
  Sekiz kayıtlık katalogda ajan yok saydı; büyük bir katalogda gürültü artar. Firmanın adımı yerine
  genel kılavuzun adımını verme hatası son ölçümde bir denemede sürdü (`mc-18`).
- Öğrenme aracının çıkardığı kayıt sayısı koşudan koşuya değişiyor (aynı malzemeden 33, 43 ve 44
  kayıt). Taslağı bir insanın gözden geçirmesi bu yüzden kuralın parçasıdır, isteğe bağlı değildir.
- Kodla temizlenen tek biçim işareti kalın yazıdır. Başlık ve tablo yalnızca istemle yasaklı; hiçbir
  koşuda görülmediler.

**Güvenlik ve kurulum**

- Gerçek kimlik doğrulama yok: uygulamada işyeri listeden seçilir. Erişim anahtarı (`POSAGENT_API_TOKEN`)
  yalnızca servise kimin bağlanabildiğini sınırlar, kimin hangi işyeri olduğunu doğrulamaz.
- Kart numarası süzgeci 13-19 haneli, Luhn denetiminden geçen ya da 15-16 haneli sayı dizilerini
  yakalar; boşluk, tire, nokta, eğik çizgi, alt çizgi ya da satır sonuyla ayrılmış olsa da. Virgülle
  ya da karışık ayırıcılarla yazılmış, harfle yazılmış ya da birkaç mesaja bölünmüş numarayı
  yakalamaz. Bedeli de var: alt alta yazılmış iki telefon numarası kart numarası sayılıp gizlenebilir.
- Uygulamada işyerinin yazdığı kart numarası kendi mesaj balonunda görünmeye devam eder; numara modele
  ve kayıtlara gitmez, ama ekrandan silinmez.
- Docker imajı GitHub'ın Linux makinesinde derlenip deneniyor (iki kapsayıcı açılıyor, erişim anahtarı
  ve oturum açma sınanıyor), ama kapsayıcının içinden gerçek bir model çağrısı yapılmadı ve servis
  herkese açık bir sunucuya kurulmadı.
- Oturumlar bellekte tutulur; servis yeniden başlayınca silinir.
