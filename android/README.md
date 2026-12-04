# POS Destek — Android istemcisi

Destek ajanının HTTP servisine bağlanan sohbet uygulaması. Kotlin + Jetpack Compose (Material 3), tek modül.

## Ne yapar

- **İşyeri seçimi:** sunucudaki işyerlerini listeler; seçilen işyeri için oturum açar. Sunucu adresi ve
  (varsa) erişim anahtarı "Sunucu ayarları"ndan girilir ve cihazda saklanır.
- **Sohbet:** yanıt, sunucudan geldikçe parça parça yazılır; araç çağrıları sırasında ne yapıldığı
  ("İşlemleriniz inceleniyor" gibi) gösterilir.
- **İnsan onayı:** iade talebi açılınca "İnsan onayı bekleniyor" kartı çıkar; yetkili karar verene kadar
  üç saniyede bir durum sorulur, karar gelince kart "Onaylandı" ya da "Reddedildi" olur ve sorgu durur.
- **Destek kaydı:** ajan kayıt açarsa kayıt numarası ve önceliği ayrı bir kartta görünür.
- **Hata:** bağlantı koparsa ya da sunucu hata dönerse mesaj yeniden yazılmadan "Yeniden gönder" ile tekrarlanır.
- **Firmaya göre görünüm:** firma adı, ana renk, karşılama metni ve tek dokunuşla gönderilen hazır sorular
  sunucunun `/api/firm` ucundan okunur (`ui/Brand.kt`). Başka bir firmanın servisine bağlanmak için kod
  değişikliği ya da yeni sürüm gerekmez; firma renk, karşılama ya da hazır soru vermezse uygulamanın
  kendi değerleri görünür. Örnek ekranlar: [docs/ENTEGRASYON.md](../docs/ENTEGRASYON.md#7-uygulama-deneyimi).

## Çalıştırma

Önce depo kökünde iki sunucu açık olmalı (ayrıntı ana README'de):

```powershell
uv run mock-tms serve --port 8100
```

```powershell
uv run posagent serve --firm demo_a --today 2026-12-03 --host 0.0.0.0 --port 8200
```

Sonra bu klasörde (JDK 17 ya da üstü gerekir; Android Studio ile gelen JBR yeterli):

```powershell
.\gradlew.bat testDebugUnitTest assembleDebug
```

```powershell
adb install -r app\build\outputs\apk\debug\app-debug.apk
```

Emülatörde varsayılan adres `http://10.0.2.2:8200` bilgisayardaki sunucuya gider. Gerçek telefonda
"Sunucu ayarları"na bilgisayarın yerel ağ adresi yazılır (ör. `http://192.168.1.20:8200`).

Şifresiz HTTP yalnızca debug derlemede açıktır (`app/src/debug/AndroidManifest.xml`); release derleme
yalnızca HTTPS adreslerine bağlanır.

## Yapı

```
app/src/main/kotlin/com/murattekin/posdestek/
  MainActivity.kt        tek Activity; oturum yoksa işyeri ekranı, varsa sohbet ekranı
  AppViewModel.kt        tek StateFlow<AppState>; ağ çağrıları ve onay sorgusu burada başlar
  data/
    ApiClient.kt         OkHttp ile beş uç nokta; iptal edilebilir çağrılar
    ServerEvent.kt       sunucu olayları ve SSE satır okuyucusu (saf Kotlin)
    Models.kt            işyeri, oturum, onay kaydı
    SettingsStore.kt     sunucu adresi ve erişim anahtarı (SharedPreferences)
  chat/
    ChatState.kt         olay → sohbet durumu (saf Kotlin, yan etkisiz)
    Format.kt            tutar biçimi
  ui/                    Compose ekranları ve tema
```

Bağımlılık enjeksiyonu, veritabanı ve gezinme kitaplığı yok: iki ekran ve bellekte tutulan tek oturum
için gerekmiyor. Sohbetin bütün kuralları `ChatState` içindeki saf işlevlerde durduğu için Android
olmadan sınanır.

## Testler

`.\gradlew.bat testDebugUnitTest` — 26 JVM testi, emülatör gerekmez:

- `ServerEventTest`: SSE okuyucusu; baytlar 1, 2, 3 ve 7'şer geldiğinde aynı olaylar, yarıda kesilen
  olay teslim edilmez, bilinmeyen olay ve bozuk veri atlanır.
- `ChatStateTest`: delta → reset → final sırası, onay kartı ve kararın işlenmesi, destek kaydı kartı,
  hata ve yeniden gönderme, kart numarası uyarısının bir kez gösterilmesi.
- `ApiClientTest`: sahte HTTP sunucusuna karşı erişim anahtarı başlığı, hata açıklamaları, olay sırası,
  final gelmeden biten akış, süresi dolmuş oturum, bekleyen yanıtın iptali.
- `FormatTest`: tutar yazımı.
- `BrandTest`: firmanın rengi; eksik ya da bozuk renkte uygulamanın kendi teması, çok açık rengin beyaz
  zeminde okunana kadar koyulaştırılması, koyu temada rengin açılması, türetilen renklerin saydam olmaması.

## Sürümler

Android Gradle Plugin 9.2.1, Gradle 9.4.1, Kotlin 2.2.10 (AGP'nin yerleşik Kotlin desteği), Compose BOM
2026.03.00, OkHttp 4.12.0, kotlinx.serialization 1.9.0. compileSdk 36, minSdk 26. Tam liste
`gradle/libs.versions.toml` içinde.

## Bilinen eksikler

- Oturum bellekte tutulur; uygulama kapatılınca ya da sunucu yeniden başlayınca sohbet geçmişi gider.
- Kullanıcının yazdığı kart numarası kendi mesaj balonunda olduğu gibi görünür; sunucu numarayı modele
  göndermeden gizler ama gizlenmiş metni istemciye döndürmez.
- Onay sorgusu uygulama arka plandayken de sürer (karar gelene kadar, üç saniyede bir).
- Erişim anahtarı düz SharedPreferences'ta durur; gerçek kullanımda şifreli saklama gerekir.
