# Yayına alma

Bu belge demo kurulumunu bir sunucuya taşımak içindir: ajan servisi (`posagent serve`) ve sahte
Terminal Yönetim API'si (`mock-tms`) iki kapsayıcı olarak çalışır, mobil uygulama ajan servisine
bağlanır.

> **Ne denendi, ne denenmedi:** Geliştirme makinesinde Docker yok. İmaj ve `docker compose` kurulumu
> GitHub'ın Linux makinesinde deneniyor ([`.github/workflows/docker.yml`](../.github/workflows/docker.yml)):
> imaj derlenir, iki kapsayıcı açılır, ikisinin de sağlık ucu yanıt verir, erişim anahtarı olmadan
> `/api` 401 döner, anahtarla işyeri listesi gelir ve oturum açılır (ajan kapsayıcısı sahte API'ye
> ulaşıyor demektir), onay ekranı açılır, kapsayıcı kök kullanıcıyla çalışmaz ve denetim kaydı
> klasörüne yazabilir. Bu iş model çağırmaz: kapsayıcının içinden gerçek anahtarla bir konuşma
> yapılmadı. Gerçek bir sunucuya kurulum ve alan adı arkasında HTTPS de denenmedi.

## Gerekenler

- Docker ve Docker Compose kurulu bir sunucu (1 çekirdek, 512 MB bellek yeter; model çağrıları
  sunucuda değil API'de çalışır).
- Claude API anahtarı.
- Uzun, rastgele bir erişim anahtarı (aşağıda nasıl üretileceği yazıyor).

## Kurulum

Depoyu sunucuya alın ve depo klasöründe `.env` dosyasını oluşturun:

```
ANTHROPIC_API_KEY=<anahtarınız>
POSAGENT_API_TOKEN=<uzun rastgele değer>
```

Rastgele değer üretmek için:

```
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Sonra:

```
docker compose up --build -d
docker compose ps
curl http://127.0.0.1:8200/health
```

`/health` firma adını ve modeli döndürüyorsa servis ayaktadır. `.env` dosyası imaja girmez
(`.dockerignore`); anahtarlar kapsayıcıya yalnızca ortam değişkeni olarak verilir.

## Mobil uygulamayı bağlama

Uygulamanın giriş ekranındaki ayarlardan sunucu adresini ve erişim anahtarını girin. Uygulamanın
yayın (release) yapısı şifresiz HTTP'ye izin vermez; sunucunun önüne TLS sonlandıran bir ters vekil
(Caddy, nginx ya da barındırma hizmetinin kendi HTTPS katmanı) koyun ve uygulamaya `https://`
adresini verin. Ters vekilde yanıt arabelleğini kapatın; yoksa akan yanıt (SSE) parça parça değil
tek seferde gelir (nginx için `proxy_buffering off`).

## İnsan onayı ekranı

İade taleplerinin onaylandığı sayfa sahte sistemdedir: `http://127.0.0.1:8100/backoffice`. Sayfada
kimlik doğrulama yoktur, bu yüzden bağlantı noktası yalnızca sunucunun kendisine açıktır. Kendi
bilgisayarınızdan açmak için tünel kurun:

```
ssh -L 8100:127.0.0.1:8100 <sunucu>
```

Sonra tarayıcıda `http://127.0.0.1:8100/backoffice`.

## Maliyet ve kötüye kullanım sınırları

Servisi internete açmak, adresi ve erişim anahtarını bilen herkesin sizin API anahtarınızla model
çağırabilmesi demektir. Mevcut korumalar:

- `/api/` altındaki her istek erişim anahtarı ister; compose dosyası anahtar tanımlı değilse açılmaz.
- Oturum başına 40 mesaj, mesaj başına 2.000 karakter, aynı anda en çok 200 oturum (`server.py`).
- Ölçülen maliyet konuşma başına yaklaşık 0,001 dolar (bkz. [ölçüm raporu](OLCUM-RAPORU.md)).

Olmayanlar: adres başına istek sınırı, kullanıcı kimlik doğrulaması, erişim anahtarının süresi.
Erişim anahtarı uygulamaya elle girilir ve cihazda saklanır; sızarsa `.env` içinde değiştirip
`docker compose up -d` ile yeniden başlatın. API hesabınızda harcama sınırı tanımlıysa asıl güvence
odur.

## Sınırlar

- Oturumlar bellekte tutulur: servis tek süreçle çalışır, yeniden başlayınca açık sohbetler kapanır.
- Sahte sistemin verisi her açılışta baştan üretilir; açılan talepler ve kayıtlar kalıcı değildir.
- Veri günü sabittir (`DEMO_TODAY`, varsayılan 2026-12-03); ajan da aynı günü "bugün" sayar. Böylece
  README'deki deneme senaryoları her zaman aynı sonucu verir.
- Denetim kayıtları `audit` adlı birimde tutulur: `docker compose exec agent ls data/audit`.

## İkinci örnek firma

`docker-compose.yml` içinde iki satırı değiştirin: `tms` komutuna
`--scenarios firms/demo_b/scenarios.yaml` ekleyin, `agent` komutunda `--firm demo_b` yazın.
