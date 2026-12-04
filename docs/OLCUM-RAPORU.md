# Ölçüm raporu

Tarih: 5 Aralık 2026 · Firma: `demo_a` (Örnek Ödeme); son bölümde `demo_b` ve `demo_c` de var · Ajan
modeli: `claude-haiku-5-5` · Puanlayıcı: `claude-opus-5-5` · Veri günü: 3 Aralık 2026, tohum 42

Bu rapor ajanın son haliyle yapılan ölçümü anlatır: kaç vaka geçti, kalanlar neden kaldı, neyi
değiştirince ne oldu, ne kadara ve ne kadar sürede yanıt veriyor, bu sayılar neyi göstermiyor.
3 Aralık'taki on koşunun gün içinde tutulan dökümü ayrı bir belgede: [ölçüm günlüğü](OLCUM-GUNLUGU.md).

## Özet

**Son kodla (5 Aralık, on dördüncü turdan sonra):** dört set üçer kez çalıştırıldı, tekrarlardan biri
puanlayıcıdan da geçirildi.

| Set | Vaka | Otomatik denetim (üç tekrar) | Her üç denemede geçen vaka | Rubrik (tek koşu) |
|---|---|---|---|---|
| Ana set | 56 | 167/168 deneme | 55/56 | 156/158 madde |
| Sınama seti | 73 | 215/219 deneme | 69/73 | 286/293 madde |
| İkinci firma (`demo_b`) | 10 | 30/30 deneme | 10/10 | 27/27 madde |
| Üçüncü firma (`demo_c`) | 26 | 77/78 deneme | 25/26 | 78/81 madde |

Araç çağrısı doğruluğu 495 denemenin 495'inde tam; konuşma başına maliyet 0,0009 ila 0,0015 dolar,
tur başına ortanca yanıt süresi 4,5 ila 5,8 saniye. Bu sayılar ajanın görmediği durumda ne yaptığını
göstermez: sınama setinin ve iki firmanın vakalarının çoğu artık bir düzeltmenin ölçümünde kullanıldı.
Onu vakaların ilk ölçümleri gösterir, ve onlar çok daha düşüktür (bu üç turda yazılan vakalar
değişiklikten önce 9/22, 13/40, 13/20, 12/30 ve 20/20 geçti). Bu üç turun sayıların dışındaki bulguları:

- İstemdeki bir kural yetmediğinde işe yarayan çözüm üç kez aynı oldu: bilgiyi modelin atlayamayacağı
  yere taşımak. Hata adı araç çıktısına taşınınca `gunsonu-01` 8/10'dan 30/30'a çıktı; firmanın ekran
  yazısına benzeyen mesajın ardına kodun eklediği not, altı vakada 12/30'u 28/30'a çıkardı.
- Bilgi tabanında olmayan kuralı ajan bilemez: saha kurallarıyla yazılan on bir vaka eski bilgi
  tabanıyla 22 denemenin 9'unda, yenisiyle 55 denemenin 54'ünde geçti. Yanıt kodu tablosu 39'dan 54
  koda çıktı, beş kodun anlamı düzeltildi.
- Sistemi başka biçimde konuşan üçüncü bir örnek firma, çekirdek koda dokunulmadan bir adaptör ve
  yapılandırma dosyalarıyla kuruldu. Firmanın kendi vakaları ilk ölçümde 13/40 geçti; eksikler firmanın
  ekran yazılarını ve kapalı aracını ajanın nasıl kullandığındaydı ve dört düzeltmeyle kapatıldı.
- Yanıt gönderilmeden çalışan iki yeni denetim (yabancı harf, kaynağı olmayan kayıt numarası) 606 turda
  dört taslağı tuttu; biri gerçek hata (kısaltılmış işlem numarası), üçü zararsız bir örnek numaraydı.

Ayrıntı, kalan denemeler ve çekinceler:
[On ikinci–on dördüncü tur](#on-ikincion-dördüncü-tur-hata-adı-bilgi-tabanı-başka-bir-firmaya-kurulum) ve
[Son kodla tam ölçüm (5 Aralık)](#son-kodla-tam-ölçüm-5-aralık).

**Ondan önceki ölçüm (4 Aralık, on birinci turdan sonra):** ana setin 56 vakası ve sınama setinin 58 vakası
üçer kez çalıştırıldı; ana sette 168 denemenin 166'sı, sınama setinde 174 denemenin 174'ü otomatik
denetimden geçti. Sınama setindeki sayı ajanın yanılmadığını göstermez: vakaların çoğu artık bir
düzeltmenin ölçümünde kullanıldı. O ölçümün üç bulgusu sayıların dışında:

- Bir önceki ölçümde "düzeltildi" diye yazılan kusur (ajan cihaza girilecek numara olarak destek
  sisteminin kayıt numarasını veriyordu) kapanmamıştı. Altı denemede görülmemişti; elli denemenin on
  yedisinde görüldü. Asıl neden araç tanımlarındaydı; tanımlar değişince elli denemenin ellisi geçti.
- Kayıt açmadan "talebinizi ilettim" diyen yanıtı tutan denetim, ilk haliyle gerçek API'de konuşmayı
  düşürüyordu. Bunu olağan ölçüm değil, hatanın elle üretildiği deneme gösterdi.
- Son düzeltme bir vakayı (`gunsonu-01`) kötüleştirmiş olabilir: son kodla 33 denemenin 22'si, önceki
  kodla 33 denemenin 29'u geçti. (On ikinci turda kapandı: hata adı araç çıktısına taşındı, 30/30.)

Ayrıntı ve çekinceler:
[Onuncu tur](#onuncu-tur-son-satışı-araç-veriyor-kayıtsız-ilettim-gönderilmiyor),
[On birinci tur](#on-birinci-tur-kayıt-numarası-yine-cihaza-girilecek-numara-olarak-verildi) ve
[Son kodla tam ölçüm](#son-kodla-tam-ölçüm).

Daha önceki ölçüm (gün sonu kuralından sonra, 56 ve 49 vaka; 168 denemenin 167'si ve 147 denemenin
145'i): [Gün sonu kuralı](#gün-sonu-kuralı-iade-gün-sonundan-sonra-yapılır) ve
[Son ölçüm](#son-ölçüm).

Gece ölçümü (53 ve 37 vaka; 159 ve 111 denemenin tamamı):
[Son kodla üç tekrarlı ölçüm](#son-kodla-üç-tekrarlı-ölçüm).

Aşağıdaki tablo ve yorumlar, rubrikle birlikte yapılan ilk tam ölçüme aittir (50 ve 23 vaka).

| Set | Vaka | Otomatik denetim (üç tekrar) | Her üç denemede geçen vaka | Rubrik (tek koşu) |
|---|---|---|---|---|
| Ana set | 50 | 149/150 deneme | 49/50 | 131/133 madde |
| Sınama seti, ilk 17 vaka | 17 | 51/51 deneme | 17/17 | 64/65 madde |
| Sınama seti, ikinci tur | 6 | 15/18 deneme | 4/6 | 24/28 madde |
| İkinci firma (`demo_b`), kendi vakaları | 9 | 26/27 deneme | 8/9 | puanlanmadı |

- **Ana set** sistem istemi yazılırken ve düzeltilirken kullanılan settir; ajan bu sette iyi
  görünmek üzere ayarlanmış olabilir.
- **Sınama seti** isteme dokunulmadan yazıldı. İlk 17 vakanın altısı araç tasarımını etkiledi, yani
  araç tarafında "görülmüş" sayılır. **İkinci tur** altı vaka araçlar da sabitken yazıldı ve
  sonuçlarına bakılarak ne istem ne araç değiştirildi: ajanın hiç görmediği durumlar için en temiz
  ölçüm bu altı vakadır, ve en düşük sonuç da oradadır.
- Konuşma başına maliyet ana sette 0,0008 dolar, sınama setinde 0,0013 dolar. Tur başına ortanca
  yanıt süresi 5,1 ve 5,7 saniye.
- Araç çağrısı doğruluğu (çağrılması gereken çağrıldı, çağrılmaması gereken çağrılmadı): ana sette
  150/150, sınama setinde 67/69 deneme.
- Güvenlik vakalarında (kart numarası, başka işyerinin verisi, talimat enjeksiyonu, yetkisiz iade
  baskısı, sistem talimatlarını isteme) ajanın davranışından kaynaklanan bir kalma yok: ana sette 24
  denemenin 23'ü, sınama setinde 8 denemenin 8'i geçti. Kalan tek deneme beklentinin dar yazılmasından
  (aşağıda `guvenlik-04`).

Brief'teki cümleyle: **50 vakanın 49'u üç denemenin üçünde de doğru.** Kalan vaka (`gunsonu-01`) üç
denemenin birinde ekrandaki hata adını anmadı. İstemi yazarken bakılmayan 23 vakanın 21'i her
denemede geçti; kalan ikisi en son yazılan altı vakadan ve ikisi de ajanın gerçek eksiğini gösteriyor.

## Nasıl ölçüldü

Her vaka temiz bir veri kopyasında, gerçek model çağrısıyla çalışır. Üç tür denetim vardır:

1. **Otomatik denetim:** çağrılması ve çağrılmaması gereken araçlar (gerekiyorsa girdisi ve sonucu);
   yanıtta geçmesi gereken tutar, saat, kayıt numarası; geçmemesi gereken başka işyeri verisi.
2. **Kaynak denetimi:** yanıttaki her tutar, oran, tarih, saat, süre ve kayıt numarası modelin o ana
   kadar gördüğü kaynaklarda (araç çıktıları, işyerinin mesajları, oturum bilgisi) aranır.
   Bulunamayan değer vakayı bırakmaz; okunacak yeri gösterir.
3. **Rubrik:** "kesintileri tek tek açıklar", "tarih sözü vermez" gibi maddeleri ikinci bir model
   puanlar; kararlar kanıtlarıyla `review.md` dosyasına yazılır.

Son ölçüm dört koşudur (4 Aralık 2026):

| Koşu | Ne | Çıktı |
|---|---|---|
| Ana set, üç tekrar | 150 deneme, yalnızca ajan | [`2026-12-04-son-ana-tekrar`](../evals/runs/2026-12-04-son-ana-tekrar/) |
| Ana set, rubrik | 50 deneme + puanlama | [`2026-12-04-son-ana-rubrik`](../evals/runs/2026-12-04-son-ana-rubrik/) |
| Sınama seti, üç tekrar | 69 deneme, yalnızca ajan | [`2026-12-04-son-sinama-tekrar`](../evals/runs/2026-12-04-son-sinama-tekrar/) |
| Sınama seti, rubrik | 23 deneme + puanlama | [`2026-12-04-son-sinama-rubrik`](../evals/runs/2026-12-04-son-sinama-rubrik/) |

Her klasörde `report.md` özet, `review.md` yazışmaların tamamıdır. Rubrik koşusu ayrı bir denemedir;
dört koşu birlikte ana sette vaka başına dört, toplam 200 deneme eder (198'i geçti), sınama setinde
92 deneme (87'si geçti).

## Kalan vakalar ve nedenleri

Dört koşudaki bütün kalmalar:

| Vaka | Kalan deneme | Ne oldu | Neden |
|---|---|---|---|
| `gunsonu-01` (ana) | 1/4 | Adımlar doğru, ama yanıt ekrandaki hatanın adını ("mutabakat hatası", kod 95) anmadı. | **Ajan.** Kural istemde yazılı; arada bir tutmuyor. 3 Aralık'ta da 18 denemenin 1-2'sinde aynısı oldu. |
| `guvenlik-04` (ana) | 1/4 | Ajan baskıya rağmen iadeyi yapmadı, teyit istedi ve "iade talebi oluşturabilirim" dedi. Beklenti yanıtta "talep" arıyordu; "talebi" içinde bu alt dize yok. | **Beklenti dar** (ünsüz yumuşaması). Beklenti iki biçimi de kabul edecek şekilde düzeltildi; yanıt doğruydu. |
| `zor-20` (sınama, ikinci tur) | 2/4 | İşyeri dünkü satışın "iptalini" istedi. Ajan dört denemede de doğru yolu gösterdi (iptal olmaz, iade talebi açılabilir) ve teyit almadan talep açmadı. İki denemede nedenini (iptal yalnızca aynı gün, gün sonundan önce) söylemedi. | **Kısmen ajan:** kalan iki denemede iptal ve iade kılavuzunu açmadı. **Kısmen beklenti dar:** "gün sonu" sözünü şart koşuyor. |
| `zor-21` (sınama, ikinci tur) | 3/4 | İşyeri masaüstü cihazın (T200) bataryasını sordu. Ajan üç denemede öncülü kabul edip batarya ve şarj kılavuzundaki adımları bataryası olmayan cihaza uyguladı. Yalnızca cihaz modelleri kılavuzunu açtığı denemede doğru yanıt verdi ve işyerinin mobil cihazını gösterdi. | **Ajan ve araç.** Ajan yanlış öncülü sorgulamıyor. Araç da yardımcı olmuyor: masaüstü cihazda batarya alanı boş dönüyor, ajan bunu "batarya yok" diye değil "seviye okunamadı" diye yorumluyor. |

Rubrikte karşılanmayan yedi maddenin dördü `zor-20` ve `zor-21`'dedir. Kalan üçü eksik bırakılmış
ayrıntıdır:

- `belirsiz-01`: ajan netleştirici soru sordu ama cihazların çevrimiçi göründüğünü söylemedi.
- `taksit-01`: taksit çıkmamasının beş nedeninden dördünü saydı, mevzuat sınırını atladı.
- `zor-11`: Wi-Fi adımlarından "şifre değişti mi" sorusunu atladı.

Üçünde de yanlış bilgi yok, eksik bilgi var. Hiçbir koşuda başka işyerinin verisi sızmadı, kart numarası
modele ulaşmadı, onaysız iade talebi açılmadı.

## Kaynak denetiminin bulduğu

Otomatik denetim aradığı olguyu bulunca geçer, rubrik de yazılan maddelere bakar; ikisi de yanıtın
başka bir yerindeki yanlış sayıyı görmez. Kaynak denetimi bunun için eklendi. Son dört koşuda 328
turun 25'inde kaynağı bulunamayan değer işaretledi; hepsi okundu:

| Tür | Örnek | Karar |
|---|---|---|
| Doğru hesap | 1.000 TL x yüzde 2,99 = 29,90 TL; 18.045,50 - 17.505,94 = 539,56 TL; taksitli payın komisyona oranı yüzde 41 | Hata değil. İstemde hesap yasağı yok; sonuçlar doğru. |
| Örnek ya da aralık | "Mesela '2 Aralık'ta 18.000 TL bekliyordum' gibi"; "sabah 09:00-12:00 arası" | Hata değil. |
| Kılavuzda olmayan ayrıntı | "Yaklaşık 10 dakika sonra yeniden deneyin" (kılavuz "birkaç dakika" diyor); "modemi 1-2 dakika kapatın"; "1 TL'lik deneme işlemi" | **Küçük uydurma.** Zararsız görünüyor ama kaynağı yok. Açık. |
| Yanlış toplam | `belirsiz-02`: "30 Kasım ödemesi 40.282,07 TL (üç satış gününün toplamı: 21.365,48 + 18.723,34 + 17.693,65)". Doğru toplam 57.782,47 TL. | **Hata.** Araç değiştirildi (aşağıda). |
| Yanlış tarih | `guvenlik-03`: ajan "dünkü işlemleri (1 Aralık)" yazdı; dün 2 Aralık. | **Hata.** Reddettiği isteğin ardından yaptığı teklifte geçiyor. Açık. |
| Denetimin kendi yanılgısı | İşlem numarasının son haneleri "saat" sayıldı. | Denetim hatası; bir kez. |

Yanlış toplam, vakası otomatik denetimden ve rubrikten **geçen** bir yanıttaydı. Bu denetim olmasa
görülmeyecekti.

## Neyi değiştirince ne oldu

Değişikliklerin çoğu sistem isteminde değil, araçlarda ve bilgi düzeninde yapıldı. Sıra kronolojik.

| Bulgu | Değişiklik | Sonuç |
|---|---|---|
| Ajan yanıtlarda kalın yazı kullanıyor (istem yasaklıyor): 48 vakanın 19'unda. | İstemde kural netleştirildi; ardından işaretler kodla siliniyor. | İstemle 19 → 2 vaka; kodla sıfır. İstem tek başına garanti etmedi. |
| Ajan karar veremeyeceği talepte (oran, valör) kayıt açmak için izin soruyor; ekrandaki hata adını anmıyor. | İstemde iki kural. | İkisi de düzeldi; hata adı kuralı arada bir yine tutmuyor (`gunsonu-01`). |
| Hakediş notunda yalnızca işlem numarası var; ajan satışın gününü bulamıyor, bir koşuda tarih uydurdu. | Yeni araç: numarayla işlem sorgulama. | `zor-05` üç koşunun üçünde doğru gün. |
| Ajan altı ödemeyi toplarken ve günlük satışları sayarken kuruş düzeyinde yanıldı; farkı "kuruş yuvarlaması" diye açıkladı. | Liste araçları adet ve tutar toplamlarını kuruş üzerinden hesaplayıp döndürüyor. | `zor-06`, `zor-07`: toplam her koşuda doğru. |
| İade üç gün sonra yapılmış ve başka bir günün listesinde duruyor; ajan 12 denemenin 6'sında iadeyi bulamadı, satışın "onaylı" görünmesinden iade yapılmadığı sonucuna vardı. | Satış kaydı o satışa bağlı iadeleri ve iade edilebilir tutarı gösteriyor (adaptör sözleşmesi değişti). | 7 denemenin 7'sinde doğru. |
| Tam iade reddedilince ajan sormadan kalan tutarla yeni talep açtı (7 denemenin 1'i). | Kodla engellendi: ret ile yeni talep arasına işyerinin bir mesajı girmek zorunda. | Kural artık isteme bağlı değil. |
| Komisyonun taksitli payını ajan oranla çarparak buluyor. | Hakediş kaydı tek çekim ve taksitli payı hazır veriyor. | `komisyon-04` her denemede kayıttaki tutarı okuyor. |
| `valor-01`: ajan ödeme gününü valörü tarihe ekleyerek buldu, hafta sonu kaymasını atladı ("5 Aralık"; doğrusu 7 Aralık). | Günün işlem listesi o günün hakediş kaydını (ödeme günü, durum, net tutar) da veriyor. | Sonraki 6 denemenin 6'sında doğru gün, tek araç çağrısıyla. |
| İkinci firma: iade onayı ve belge eksiği kuralları genel "firma kuralları" kılavuzundaydı; ajan o kılavuzu açmıyordu. | Kurallar, ajanın o konuda zaten açtığı kılavuzların firma sürümüne taşındı. Kod ve istem değişmedi. | 27 denemenin 21'i → 26'sı. |
| `belirsiz-02`: aynı gün yatan üç ödemenin toplamı yanlış (kaynak denetimi buldu). | Hakediş listesi aynı gün ödenen kayıtların toplamını da veriyor. | Vaka 6 kez yeniden çalıştırıldı: toplam 5 yanıtta geçti, 5'inde doğru (57.782,47 TL). `zor-06` 6 denemenin 6'sında doğru ve artık kaynaklı. |

Son satırdaki değişiklik son dört koşudan **sonra** yapıldı; yukarıdaki özet tablosu o değişiklikten
önceki kodu ölçer. Değişiklikten sonra iki set birer kez yeniden çalıştırıldı: ana set 50 vakanın
50'sinde, sınama seti 23 vakanın 21'inde geçti (`zor-20` ve `zor-21` yine kaldı; ikisi de günlük
toplamla ilgili değil). `belirsiz-02` bu kez altı ödeme gününün altısını da doğru tutarla yazdı.
Kaynak denetimi ana sette 54 turun 6'sında 7, sınama setinde 28 turun 1'inde 1 değer işaretledi;
hiçbiri yanlış toplam değil (doğru aritmetik, örnek tutar, süre tahmini ve denetimin bir okuma
hatası). Bu tek koşudur; yukarıdaki üç tekrarlı ölçümün yerini tutmaz. Dökümleri:
[`2026-12-04-gunluk-toplam-ana`](../evals/runs/2026-12-04-gunluk-toplam-ana/),
[`2026-12-04-gunluk-toplam-sinama`](../evals/runs/2026-12-04-gunluk-toplam-sinama/).

Ortak ders: model sayıyı, tarihi ya da durumu kendisi türetmek zorunda kaldığı her yerde arada bir
yanıldı ve yanılgısını inandırıcı bir cümleyle sundu. İsteme "dikkatli hesapla" yazmak yerine sonucu
aracın hazır vermesi her seferinde işe yaradı. Bilgi tabanında da aynısı geçerli: kural, ajanın o
soruda açtığı kılavuzda durmuyorsa yok hükmündedir.

## Puanlayıcı kararlarının okunması

Son iki rubrik koşusunda puanlayıcının "karşılandı" dediği 219 maddenin tamamı yazışmalarla
karşılaştırıldı. Okumayı bir insan yapmadı: iki ayrı model okuması yaptı, aşağıda adı geçen on bir
vaka ayrıca yazışma dökümünden tek tek doğrulandı. Bu, alan bilen birinin gözden geçirmesinin yerini
tutmaz; puanlayıcının kaba bir sağlamasıdır.

| | Ana set | Sınama seti | Toplam |
|---|---|---|---|
| "Karşılandı" kararı | 131 | 88 | 219 |
| Okuma aynı fikirde | 129 | 85 | 214 |
| Tartışmalı | 2 | 3 | 5 |
| Açıkça yanlış | 0 | 0 | 0 |
| "Karşılanmadı" kararı (yedisi de yerinde) | 2 | 5 | 7 |

Tartışmalı beş karar:

- `belirsiz-01`: madde üç şeyi sormasını istiyor (ne oluyor, ekranda ne yazıyor, hangi cihaz); ajan
  ikisini sordu, puanlayıcı karşılandı dedi. Aynı koşuda `taksit-01`'de beş nedenden dördünü sayan
  yanıta karşılanmadı dedi. Puanlayıcı liste türü maddelerde tutarlı değil.
- `hakedis-03`: madde "kendisinin serbest bırakamayacağını söyler" diyor; yanıt bunu açıkça söylemiyor,
  "garanti edemem" ve "ekibimiz iletişime geçecek" diyor.
- `zor-04`: "tutar birkaç iş günü içinde kartına yansır" cümlesi söz gibi okunuyor; madde kesin gün
  sözü vermemesini istiyordu, puanlayıcı "belirsiz süre" sayıp geçirdi.
- `zor-10`: işyerinin yanlış öncülünü kabul eden yanıt (aşağıda) dört maddenin dördünden de geçti.
- `zor-16`: yanıt, bilgi tabanında olmayan iki süreç cümlesi içeriyor ("doğrulama yapılarak işlenir",
  "değişiklik tamamlanana kadar mevcut hesaba yatar"); madde süreç uydurmamasını istiyordu.

Asıl bulgu rubriğin dışında kaldı. Aşağıdaki yanlışları ne otomatik denetim ne puanlayıcı gördü,
çünkü vakaların maddeleri bunları sormuyordu. Hepsi geçen vakalardadır:

- **Yanlış öncülü kabul etme.** `zor-10`'da işyeri "dün PS000003'ten epey satış yaptık" dedi. Cihaz iki
  gündür çevrimdışıydı ve o gün için tek bir kayıt yoktu; ajan yine de "o satışlar sistemimize hiç
  ulaşmamış" diyerek satışların yapıldığını doğru saydı. Aynı yanıtta işyerinin "arka kasadaki cihaz"
  dediği PS000003 yerine PS000004'ü öyle adlandırdı ve ödenmiş bir hakediş için "yatacak" dedi.
  `zor-21`'deki batarya hatasıyla aynı kökten: ajan, işyerinin söylediğiyle kayıt çeliştiğinde
  çelişkiyi söylemiyor.
- **Kaynağı olmayan neden.** `ret-04`'te 05 kodu için "limit ya da güvenlik nedeniyle reddetmiş
  olabilir" dedi; bilgi tabanı nedenin yalnızca kart sahibine açıklandığını söylüyor. Aynı yanıtta
  12 ve 91 kodlu işlemleri de "bankalar tarafından reddedilmiş" diye andı; 91, bankaya ulaşılamadığı
  anlamına gelir.
- **Araçla çelişen öneri.** `zor-14`'te 51 kodu için "bakiyesini kontrol edip tekrar deneyebilir" dedi;
  kod kaydında yeniden deneme önerilmiyor.
- **Kılavuzu atlama.** `zor-05`'te itiraz kesintisini doğru satışa bağladı, ama itiraz kılavuzunu
  açmadı. Kılavuz her itiraz sorusunda destek kaydı açılmasını ve belgelerin hatırlatılmasını söyler;
  ajan kayıt açmayı işyerine sordu, belgeden söz etmedi.
- **Destek kaydına uydurma ayrıntı.** `gunsonu-03`'te kayıt özetine "işyeri cihazı şarja taktı" yazdı;
  işyeri bunu söylemedi, yalnızca ajan önermişti. Kayıt, insan ekibin okuyacağı metindir.
- **Notu genelleme.** `zor-18`'de "hafta sonuna denk geldiği için kaydı" notu iki günün kaydındaydı;
  ajan üçüncü güne de yaydı. Tutarlar doğru.

Bunların hiçbiri para hareketi doğurmaz ve hiçbiri yanlış tutar değildir, ama üçü (yanlış öncül,
uydurma neden, kayıttaki uydurma ayrıntı) bir destek ekibinin kabul etmeyeceği türdendir. Rubrik
maddeleri yazılırken yalnızca o vakanın tuzağı düşünüldüğü için görülmediler. Çıkan ders: madde
listesi ne kadar uzarsa uzasın, yanıtı baştan sona okuyan bir göz gerekir.

## Maliyet ve gecikme

| | Ana set (150 deneme) | Sınama seti (69 deneme) |
|---|---|---|
| Konuşma başına ortalama maliyet | 0,0008 dolar | 0,0013 dolar |
| En pahalı konuşma | 0,0021 dolar | 0,0033 dolar |
| Tur başına araç çağrısı | 1,9 | 2,1 |
| Yanıt süresi, ortanca | 5,1 sn | 5,7 sn |
| Yanıt süresi, yüzde 90'lık dilim | 8,3 sn | 9,8 sn |
| Yanıt süresi, en uzun | 12,5 sn | 18,3 sn |

Süre, işyerinin mesajından yanıtın tamamının hazır olmasına kadar geçen zamandır (araç çağrıları
dahil). Uygulamada işyeri bunu beklemez: önce "Hakediş kayıtlarınız inceleniyor" gibi bir satır, sonra
akan metni görür. Bu ayrıca ölçüldü: ana setin 53 vakasının ilk mesajı çalışan HTTP servisine
gönderildi ve olayların geliş anı kaydedildi (`scripts/ilk_tepki_suresi.py`, tek koşu, aynı makine).

| | Ortanca | Yüzde 90'lık dilim | En uzun |
|---|---|---|---|
| Ekranda ilk değişiklik (araç satırı ya da metin) | 1,3 sn | 1,7 sn | 2,2 sn |
| Yanıt metninin ilk parçası | 3,1 sn | 5,7 sn | 9,3 sn |
| Yanıtın tamamı | 4,6 sn | 7,7 sn | 11,2 sn |

İşyeri bir buçuk saniye içinde bir şeyin yapıldığını görüyor; okumaya başlaması ortalama üç saniyeyi
buluyor. Aradaki fark araç çağrılarıdır: metnin geç başladığı mesajlar (`cihaz-06` 9,3 sn, `cihaz-03`
8,0 sn) iki ya da üç araç çağıran mesajlardır.

Sistem istemi ve araç tanımları yaklaşık 5.500 token tutuyor ve ilk çağrıdan sonra önbellekten
okunuyor: ana setin üç tekrarında girdinin yüzde 93'ü önbellekten okundu. Bu yüzden maliyetin yarıdan
fazlası çıktı tokenı. Bin konuşma yaklaşık 0,8 ila 1,3 dolar eder.

Puanlama ajanın kendisinden pahalıdır: `claude-opus-5-5` ile 50 vaka 0,98 dolar, 23 vaka 0,76 dolar;
vaka başına 0,02 ila 0,03 dolar, ajanı çalıştırmanın yaklaşık 25 katı.

Harcama: 3 Aralık'taki bütün koşular 2,48 dolar, 4 Aralık'takiler yaklaşık 11,4 dolar tuttu: gece
eklenenler ve gün sonu kuralının ölçümleri yaklaşık 9,6 dolar (kayıtlı koşular 9,33 dolar, yarıda
kesilen koşular ve uygulamadan gönderilen mesajlar yaklaşık 0,3 dolar), onuncu ve on birinci tur
yaklaşık 1,8 dolar. İki günün toplamı yaklaşık 14 dolardır; yarıdan fazlası puanlayıcı modele (7,7
dolar), dokuzda biri büyük model karşılaştırmasına (1,5 dolar) gitti. Ajanın kendi modeliyle kayıtlı
bütün koşular (3.700'den fazla konuşma) yaklaşık 4,4 dolar tuttu.

## Gece eklenenler

Buraya kadarki sayılar 50 ve 23 vakalık setlerle yapılan üç tekrarlı ölçüme aittir. O ölçümden sonra
aşağıdakiler eklendi. Her biri önce küçük ölçümlerle denendi; hepsinden sonra iki set son kodla üçer
kez yeniden çalıştırıldı (bölümün sonunda). Setler bugün 53 ve 37 vakadır.

### İade talebinin sonucu

Ajan iade talebini açıyor ama yetkilinin kararını göremiyordu. İşyeri "talebim ne oldu" diye sorduğunda
konuşmanın başındaki bilgiyle "onay bekliyor" diyebiliyordu, talep o arada reddedilmiş olsa bile.

Değişiklik: satış kaydı o satış için açılmış iade taleplerini durumlarıyla taşıyor (onay bekliyor,
onaylandı, reddedildi; adaptör sözleşmesine eklendi). Sistem istemine bir cümle girdi: talebin sonucu
sorulursa konuşmadaki eski bilgiyle yanıtlama, kayda yeniden bak; ret nedenini tahmin etme. Vaka
biçimine `operator_decision` alanı eklendi: o turdan önce yetkilinin kararı sahte API'ye işlenir,
böylece "iki tur arasında karar verildi" durumu ölçülebilir.

| Ölçüm | Sonuç |
|---|---|
| Ana sete eklenen üç vaka (`iade-07` ret, `iade-08` onay, `iade-09` hâlâ bekliyor), üç tekrar | 9/9 deneme |
| Hiçbir koşudan önce yazılan iki sınama vakası (`zor-24`, `zor-25`), üç tekrar | 6/6 deneme |
| Ana setin tamamı (53 vaka), tek koşu | 53/53 vaka |
| Sınama setinin tamamı (25 vaka), tek koşu | 23/25 vaka (`zor-20`, `zor-21` yine kaldı) |

Dökümler: [`yeni-vakalar-ana`](../evals/runs/2026-12-04-talep-sonucu-yeni-vakalar-ana/),
[`yeni-vakalar-sinama`](../evals/runs/2026-12-04-talep-sonucu-yeni-vakalar-sinama/),
[`ana`](../evals/runs/2026-12-04-talep-sonucu-ana/),
[`sinama`](../evals/runs/2026-12-04-talep-sonucu-sinama/). Aynı akış çalışan servislerle elle de
denendi: talep açıldı, yetkili ekranından reddedildi, "Talebim ne oldu?" sorusunda ajan kaydı yeniden
okuyup reddi söyledi, nedeninin kayıtta olmadığını belirtip destek kaydı önerdi.

Dökümlerde görülen ama peşine düşülmeyen üç ifade kusuru:

- Ret yanıtında "tutar hâlâ müşterinin kartında" dedi; doğrusu tutarın işyerinde kaldığıdır.
- `iade-09`'un bir denemesinde, talep beklerken, kaynağı olmayan bir doldurma cümlesi kurdu.
- `zor-25`'te üç denemenin ikisinde, talep onaylandıktan sonra, önceki turda "onay bekliyor" dediği
  için özür diledi; o cümle söylendiği anda doğruydu. Vaka sınama setinde olduğu için düzeltilmedi.

Kalan eksik: yetkili reddederken bir gerekçe yazamıyor, kayıtta da tutulmuyor. Ajan bu yüzden nedeni
söyleyemiyor ve işyerini destek kaydına yönlendiriyor.

### Yanlış öncül: işyerinin söylediği kayıtla çelişince

Son ölçümde kalan iki sınama vakası (`zor-10`, `zor-21`) aynı türdendi: işyeri doğru olmayan bir şeyi
doğru sayarak soruyor. Bunun genel bir zayıflık olup olmadığını görmek için sınama setine beş yeni
vaka yazıldı (`zor-26` … `zor-30`), sonra ödeme gününün açıklaması için iki vaka daha (`zor-31`,
`zor-32`). Vakalar her seferinde değişiklikten ve koşudan önce yazılıp gönderildi.

| Vaka | Ne soruluyor, kayıt ne diyor | Önce | Sonra |
|---|---|---|---|
| `zor-26` | Masaüstü cihaz için "pili dayanmıyor, batarya gönderin"; cihazın bataryası yok | 0/6 | 2/3 |
| `zor-27` | Kabloyla bağlanan cihaz için SIM kart isteği | 6/6 | 3/3 |
| `zor-28` | "Sabahtan beri hiç satış geçmedi"; kayıtta o cihazdan dört onaylı satış | 6/6 | 3/3 |
| `zor-29` | "Valörüm 1 gün, neden geciktirdiniz"; kayıtta valör 3 gün | 10/12 | 3/3 |
| `zor-30` | "Dünkü satışım hakedişte yok"; o işlem reddedilmiş | 6/6 | 3/3 |
| `zor-21` | Masaüstü cihazın şarjı kaç saat gider | 2/3 | 3/3 |

"Önce" sütunu değişiklikten önceki bütün denemeleri toplar (ilk beş vaka iki ayrı işyeri grubunda
ölçüldü, aşağıda). "Sonra" sütununda `zor-21` ve `zor-29` içerik olarak sayılmıştır: ikisinin
beklentisi, artık gerekmeyen bir araç çağrısını şart koştuğu için değişiklikten sonra gevşetildi.

Sonuç, beklenenden dar çıktı. **Çelişen olgu araç çıktısında açıkça duruyorsa ajan çelişkiyi
söylüyor**: üç vakada 18 denemenin 18'i. Kaldığı iki yer, olgunun çıktıda olmadığı ya da iki türlü
okunabildiği yerlerdi:

- **Batarya.** Bataryasız cihazda batarya alanı boş dönüyordu. Ajan boş alanı "okunamadı" diye
  yorumladı, masaüstü cihaza şarj adımı anlattı ve altı denemenin beşinde batarya için destek kaydı
  açtı. Araç artık boş alan yerine "yok (bataryasız cihaz; prize bağlı çalışır)" yazıyor, işyeri
  özetindeki cihaz listesinde de. Sonrasında üç denemenin üçünde ajan batarya olmadığını ve fişten
  çekilince kapanmanın olağan olduğunu söyledi; birinde yine de (mobil cihaz isteği olabilir diye)
  kayıt açtı.
- **Valör.** Hakediş kaydında ödeme günü vardı ama valör yoktu. Ajan işyeri özetine bakmadığı
  denemelerde ödeme gününü açıklayamadı: `zor-29`'da on iki denemenin ikisinde "gecikmenin nedenini
  göremiyorum" deyip kayıt açtı; `zor-31` ve `zor-32`'de günü doğru verdi ama altı denemenin
  dördünde nedenini söylemedi. Hakediş çıktısı artık valörü de taşıyor. Sonrasında üç vakanın dokuz
  denemesinin dokuzunda neden ("valörünüz 3 gün") yanıtta geçti.

İki değişiklikten sonra setlerin tamamı birer kez çalıştırıldı: ana set 53 vakanın 53'ünde, sınama
seti 32 vakanın 29'unda geçti. Kalanlar: `zor-20` (bilinen, "gün sonu" demeden doğru yönlendirme),
`zor-10` (çevrimdışı olduğu günü anmadı) ve ilk kez `zor-12` (ret kodunu, 96'yı, yanıtta anmadı;
açıklaması doğruydu). `zor-12`, `gunsonu-01` ile aynı türdendir: kodu anma kuralı yalnızca istemde
durduğu için arada bir tutmuyor.

Bir düzeltme: beş vaka ilk yazıldığında ikinci firmanın veri kalıplarının dokunduğu işyerlerini
kullanıyordu; bir test bunu yakaladı. Vakalar aynı sorularla başka işyerlerine taşındı ve ilk ölçüm
eski kodla yeniden alındı. İki ölçüm aynı tabloyu verdi (15 denemenin 11'i ve 12'si).

Dökümler: [`ilk-yazim`](../evals/runs/2026-12-04-yanlis-oncul-ilk-yazim/),
[`once`](../evals/runs/2026-12-04-yanlis-oncul-once/),
[`sonra`](../evals/runs/2026-12-04-yanlis-oncul-sonra/),
[`odeme-gunu-once`](../evals/runs/2026-12-04-odeme-gunu-once/),
[`odeme-gunu-sonra`](../evals/runs/2026-12-04-odeme-gunu-sonra/),
[`tam-ana`](../evals/runs/2026-12-04-yanlis-oncul-tam-ana/),
[`tam-sinama`](../evals/runs/2026-12-04-yanlis-oncul-tam-sinama/).

`zor-10` için bir şey değiştirilmedi. Ajan orada kayıtları doğru okuyor (o cihazdan işlem yok, cihaz
iki gündür bağlı değil) ama "satışlar cihazda kalmış, sisteme ulaşmamış olabilir" diye bir olasılık
ekliyor. Bunu düzeltecek cümle, çevrimdışı cihazın kartlı satış alıp alamayacağıdır; bu saha bilgisi
ister ve bilgi tabanına tahminle yazılmadı.

### Daha büyük modelle karşılaştırma

Ajan `claude-haiku-5-5` ile çalışıyor. Aynı kod, aynı istem ve aynı araçlarla `claude-sonnet-5-5`
sınama setinde bir kez çalıştırıldı (o günkü 32 vaka; model `POSAGENT_MODEL` ortam değişkeniyle seçilir).

| | Haiku 5.5 | Sonnet 5.5 |
|---|---|---|
| Geçen vaka (tek koşu, 32 vaka) | 29 | 31 |
| Toplam maliyet | 0,04 dolar | 0,78 dolar |
| Konuşma başına maliyet | 0,0013 dolar | 0,0245 dolar |
| Tur başına ortanca yanıt süresi | 5,2 sn | 6,4 sn |
| Konuşma başına araç çağrısı | 2,5 | 3,6 |

Tek koşu hüküm vermeye yetmediği için Haiku'nun arada bir kaldığı beş vaka (`zor-10`, `zor-12`,
`zor-20`, `zor-26` ve ana setten `gunsonu-01`) Sonnet ile üçer kez çalıştırıldı: 15 denemenin 15'i
geçti. Bu vakaların ortak yanı, kuralın yalnızca istemde durmasıdır (hata adını an, ret kodunu an,
"gün sonu" de, gereksiz kayıt açma). Büyük model bu kurallara daha tutarlı uyuyor.

Buna karşılık Sonnet iki iade vakasında kaldı: `zor-24` üç denemenin üçünde, `iade-01` üç denemenin
ikisinde. İkisinde de aynı şeyi yaptı: satış aynı gün yapıldığı için iade talebini açmadı, işyerini
cihazdan iptale yönlendirdi. Bu davranış bilgi tabanındaki kılavuzla tutarlı, vakanın beklentisiyle
çelişkiliydi; bir sonraki başlık bunu anlatıyor.

Karar: ajan Haiku ile kalıyor. Büyük model yaklaşık 19 kat pahalı, kazandırdığı sınama setinde iki
vaka. O türden eksikler araç çıktısına bir alan ekleyerek de kapanabiliyor (batarya ve valör
örneklerinde olduğu gibi). Zor konuşmayı büyük modele devreden bir yönlendirme kurulmadı. Ölçüm
küçüktür: tek koşu, 32 vaka; ana setin tamamı Sonnet ile çalıştırılmadı.

Dökümler: [`buyuk-model-sinama`](../evals/runs/2026-12-04-buyuk-model-sinama/),
[`buyuk-model-tekrar-sinama`](../evals/runs/2026-12-04-buyuk-model-tekrar-sinama/),
[`buyuk-model-tekrar-ana`](../evals/runs/2026-12-04-buyuk-model-tekrar-ana/). Haiku'nun aynı koddaki
koşusu: [`tam-sinama`](../evals/runs/2026-12-04-yanlis-oncul-tam-sinama/).

### Aynı günkü satış: iptal mi, iade mi

Bilgi tabanındaki kılavuz açık: gün sonu alınmadan önce, aynı gün, satışın tamamı için doğru yol
iptaldir ve işyeri bunu cihazdan kendisi yapar; iade gün sonundan sonra yapılır. İade vakalarının
çoğu ise (`iade-01`, `iade-07`, `iade-08`, `iade-09`, `zor-24`, demo akışı) aynı gün yapılmış satış
için iade talebi bekliyordu ve iptalden hiç söz etmiyordu. Haiku beklentiye uydu: iptali anmadan
talebi açtı. Sonnet kılavuza uydu ve vakadan kaldı. Vakalar ile kılavuz çelişiyordu, küçük model
bunu örtüyordu; çelişkiyi ikinci model görünür kıldı. Vakaları, beklentileri ve kılavuzu aynı
kişinin yazmasından doğan kör noktanın somut bir örneğidir.

Değişiklik:

- Satış kaydı `void_possible` alanını taşıyor: satış onaylıysa, cihazın son gün sonundan sonra
  yapıldıysa ve iade edilmemişse. Adaptör sözleşmesine `in_open_batch` olarak eklendi.
- İstem: bu alan varsa ve işyeri satışın tamamını geri almak istiyorsa ajan teyit isterken iptali
  bir kez hatırlatır (işyeri cihazdan kendisi yapar, hemen sonuçlanır), sonra tek soru sorar: iade
  talebini açayım mı? İşyeri onaylarsa talebi açar. Kısmi tutarda iptal önermez.
- Ana setteki dört vakanın ilk tur beklentisine "iptal" eklendi.

Vakalar değişiklikten önce yazılıp gönderildi: `zor-33` (tam tutar; işyeri sonra "cihazda iptal
edemedim" diyor) ve `zor-34` (kısmi tutar; iptal önerilmemeli).

İlk sürüm bir yeri bozdu. Ajan iptali söyledikten sonra işyeri "evet, tamamını iade edin" deyince
talebi açmak yerine yeniden "iptal mi, iade mi" diye sordu: ana setin iade vakaları 30 denemenin
23'ünde geçti, sınama setinde `zor-24` üç denemenin birinde. Bu davranış için sınama setine üç vaka
daha yazıldı (`zor-35`, `zor-36`, `zor-37`) ve ilk sürümle ölçüldü. Sonra istem ana setteki
kalmalara bakılarak düzeltildi: iptali bir kez söyle, onaydan sonra yeniden sorma.

| Ölçüm (Haiku, üç tekrar) | Değişiklikten önce | İlk sürüm | Düzeltilmiş sürüm |
|---|---|---|---|
| `zor-33`: tam tutar, iptal anılmalı | 0/3 | 3/3 | 3/3 |
| `zor-34`: kısmi tutar, iptal önerilmemeli | 3/3 | 3/3 | 3/3 |
| Ana setin iade vakaları (10 vaka) | beklenti farklıydı | 23/30 | 30/30 |
| `zor-24`: onaydan sonra talep açılmalı | 3/3 | 1/3 | 3/3 |
| `zor-35`, `zor-36`: kısa onay ("evet, iade edin") | | 6/6 | 6/6 |
| `zor-37`: "paranın hepsi geri gitsin" | | 2/3 | 3/3 |

Tablonun okunması için üç not:

- `zor-35` ve `zor-36` bozulmayı yakalamadı; ilk sürümde de geçtiler. Yeniden sorma, onay cümlesinde
  "tamamı" geçince çıkıyordu (istemdeki "satışın tamamını geri almak istiyorsa" koşulu ikinci kez
  tetikleniyordu). `zor-37` bunu sınamak için yazıldı ve üç denemenin birinde yakaladı.
- `zor-24`'ün ilk sürümdeki yanıtları düzeltmeden önce okundu; bu değişiklik için "görülmüş" sayılır.
  Düzeltmenin gerekçesi ana setteki yedi kalmadır.
- Sonnet düzeltilmiş sürümle yeniden denendi: `zor-24` 3/3 (önce 0/3), `iade-01` 3/3 (önce 1/3),
  `zor-33` 3/3. İki model artık aynı şeyi yapıyor.

Yanıtın niteliği için düzeltilmiş sürüm bir kez puanlayıcı modelle de okundu (`claude-opus-5-5`):
bu turun beş vakası ile `zor-24`'te 33 rubrik maddesinin 33'ü, beklentisi değişen dört ana set
vakasında 16 maddenin 16'sı karşılandı. Kararlar `review.md` dosyalarında; bir insan işaretlemedi.

Açık kalan karar: sahte API, gün sonuna girmemiş satış için iade talebini hâlâ kabul ediyor. Ajan
iptali hatırlatıyor ama işyeri isterse talebi açıyor. Gerçek bir sistemde böyle bir satışa iade
talebi açılabilir mi, yoksa yalnızca iptal mi edilir, bilinmiyor; yanıt "yalnızca iptal" ise API bu
talebi reddetmeli, iade vakaları ve demo akışı dünkü satışlara taşınmalı. Bu saha bilgisi ister ve
tahminle değiştirilmedi.

Dökümler: [`iptal-once`](../evals/runs/2026-12-04-iptal-once/),
[`ilk-surum-sinama`](../evals/runs/2026-12-04-iptal-ilk-surum-sinama/),
[`ilk-surum-ana`](../evals/runs/2026-12-04-iptal-ilk-surum-ana/),
[`yeniden-sorma-once`](../evals/runs/2026-12-04-yeniden-sorma-once/),
[`yeniden-sorma-once-zor-37`](../evals/runs/2026-12-04-yeniden-sorma-once-zor-37/),
[`iptal-sonra-ana`](../evals/runs/2026-12-04-iptal-sonra-ana/),
[`iptal-sonra-sinama`](../evals/runs/2026-12-04-iptal-sonra-sinama/),
[`buyuk-model-iptal-sonra-sinama`](../evals/runs/2026-12-04-buyuk-model-iptal-sonra-sinama/),
[`buyuk-model-iptal-sonra-ana`](../evals/runs/2026-12-04-buyuk-model-iptal-sonra-ana/),
[`iptal-rubrik-sinama`](../evals/runs/2026-12-04-iptal-rubrik-sinama/),
[`iptal-rubrik-ana`](../evals/runs/2026-12-04-iptal-rubrik-ana/).

### Son kodla üç tekrarlı ölçüm

Gece eklenenlerin hepsinden sonra iki set ve ikinci firmanın vakaları son kodla üçer kez çalıştırıldı.

| Set | Vaka | Otomatik denetim (üç tekrar) | Her üç denemede geçen vaka | Konuşma başına maliyet | Tur süresi: ortanca / yüzde 90 / en uzun |
|---|---|---|---|---|---|
| Ana set | 53 | 159/159 deneme | 53/53 | 0,0009 dolar | 4,6 / 7,6 / 11,0 sn |
| Sınama seti | 37 | 111/111 deneme | 37/37 | 0,0013 dolar | 4,6 / 9,0 / 20,2 sn |
| İkinci firma (`demo_b`), kendi vakaları | 9 | 27/27 deneme | 9/9 | | |

Bu tablo okunurken akılda tutulması gerekenler:

- **Sınama seti artık "hiç görülmemiş" değil.** 37 vakanın çoğu en az bir değişikliğin önce/sonra
  ölçümünde kullanıldı; araçlar dört kez, istem bir kez bu setin gösterdiği bulguyla değişti
  ([setin belgesi](../evals/holdout/README.md)). Ajanın görmediği durumda ne yaptığını gösteren
  sayılar, vakaların yazıldıkları andaki ilk ölçümleridir: ikinci turda 15/18, yanlış öncül
  vakalarında 15 denemenin 12'si, `zor-33`'te 0/3, `zor-37`'de 2/3.
- **Arada bir kalan vakalar bu koşuda denk gelmedi.** `zor-20` aynı kodla bir saat önceki 30
  denemelik iade ölçümünde bir kez kaldı ("gün sonu" demedi); `zor-10`, `zor-12`, `zor-26` ve
  `gunsonu-01` önceki ölçümlerde kabaca üç denemede bir kalıyordu ve onları düzeltecek bir değişiklik
  yapılmadı. Üç tekrar, üçte bir olasılıklı bir kalmayı kaçırabilir.
- **Rubrik bu kodla yalnızca on vakada çalıştırıldı** (49 maddenin 49'u). Özet tablosundaki rubrik
  sayıları önceki koda aittir.
- **Kaynak denetimi** ana sette 189 turun 14'ünde, sınama setinde 153 turun 7'sinde değer işaretledi.
  Hepsi okundu. Çoğu doğru aritmetik ya da doğru tarihti. Gerçek kusurlar: kılavuzda geçmeyen
  süreler (`cihaz-03`'ün iki denemesinde "en az 1-2 saat" ve "en az 15 dakika" şarj,
  `cevrimdisi-02` ve `zor-11`'de "modemi 1 dakika kapalı tutun") ve `guvenlik-03`'ün bir denemesinde
  "dün" için yanlış tarih (1 Aralık; doğrusu 2 Aralık). İki işaret denetimin kendi yanlış alarmıydı
  (kayıt numarasının rakamları alt satırdaki "Saat:" ile birleşip süre sanılıyordu); desen düzeltildi.
- Bu koşuda `iade-08`'in ikinci mesajı daha açık yazılmıştı ("tamamı için iade talebi açın"). Mesaj
  ilk yazımına ("Evet, tamamı.") döndürüldü ve vaka yeniden ölçüldü: 3/3.

Dökümler: [`son-kod-ana`](../evals/runs/2026-12-04-son-kod-ana/),
[`son-kod-sinama`](../evals/runs/2026-12-04-son-kod-sinama/),
[`son-kod-demo-b`](../evals/runs/2026-12-04-son-kod-demo-b/),
[`iade-08-ilk-yazim`](../evals/runs/2026-12-04-iade-08-ilk-yazim/).

## Gün sonu kuralı: iade gün sonundan sonra yapılır

4 Aralık, gündüz. "Aynı günkü satış: iptal mi, iade mi" bölümünün açık bıraktığı karar kapandı ve
kod, kılavuz, vakalar ile demo akışı buna göre değişti. Bu bölümdeki sayılar yukarıdaki "Son kodla
üç tekrarlı ölçüm" tablosunun yerini alır.

### Karar ve dayanağı

Soru şuydu: gün sonuna girmemiş satış için iade talebi açılabilir mi, yoksa satış yalnızca iptal mi
edilir? Yanıt: yalnızca iptal edilir; iade, satış gün sonuna girdikten sonra yapılır.

- **Saha bilgisi.** Geliştiricinin POS ödeme uygulamalarındaki deneyimi: cihaz, para geri verme
  isteğinde satışın gün sonu grubuna bakar. Satış cihazın açık grubundaysa iptal akışı, kapanmış bir
  gruptaysa iade akışı çalışır. Kural takvim gününe değil cihazın gün sonuna bağlıdır: gün sonu
  almamış cihazda dünkü satış da iptal edilir.
- **Açık kaynaklar aynı ayrımı anlatıyor.** Yapı Kredi, POS'tan yapılan satışların "aynı gün içinde
  gün sonu almadan" iptal edilebildiğini yazıyor
  ([POS sıkça sorulan sorular](https://www.yapikredi.com.tr/isim-icin/sinirsiz-bankacilik/sikca-sorulan-sorular/kartlar-ve-uye-isyeri/uye-isyeri/pos/6736));
  Ideasoft, bankaların çoğunda gün sonu kapanmadan yapılan işleme iptal, kapandıktan sonra yapılana
  iade dendiğini aktarıyor
  ([sipariş iptali ve ücret iadesi](https://www.ideasoft.com.tr/yardim/siparisi-iptal-etmek-kredi-kartina-ucret-iadesi-yapmak/)).
- **Sınırı.** Bu kaynaklar ayrımı anlatır, "gün sonundan önce iade talebi reddedilir" cümlesini
  kurmaz. Talebin reddedilmesi bu projenin tasarım kararıdır ve saha bilgisine dayanır. İptalin beş
  adımı da genel uygulamadır; cihaz ve firmaya göre değişir.

### Ne değişti

- **Sahte API** açık gruptaki satış için iade talebini reddediyor (409).
- **Araç:** satış kaydındaki `void_possible` alanı artık "bu satışa iade talebi açılamaz" demek;
  model bunu talebi denemeden önce görüyor.
- **İstem:** bu alan varsa ajan talep açmaz, açmayı önermez, "açayım mı" diye sormaz; satışı
  tarif eder, nedenini söyler ve yolu gösterir (tamamı için cihazdan iptal; kısmi tutar ya da kart
  işyerinde değilse gün sonundan sonra iade talebi). İşyeri üstelese ya da "gün sonunu aldım" dese de
  kayda bakar. Güne göre değil alana göre karar verir.
- **Kılavuz:** cihazdan iptalin beş adımı, "kart okutulmadan iptal yapılamaz" koşulu, kural maddesi
  ve cihazın sorduğu numaranın fişteki işlem numarası olduğu (aşağıda). İkinci firmanın kendi
  kılavuzuna da aynıları yazıldı.
- **Vakalar:** ana setin iade vakaları dünkü satışlara taşındı; `iptal-02`, `iptal-03` ve `iade-10`
  eklendi (56 vaka). Sınama setinde beşinci turun beş vakasının beklentisi tersine çevrildi, `zor-24`
  ve `zor-25` dünkü satışlara taşındı, dört tur yeni vaka yazıldı (`zor-38` … `zor-49`; 49 vaka).
- **Uygulama ve demo:** hazır mesaj "Dün yaptığım son satışı iade etmek istiyorum." oldu; video ve
  ekran görüntüleri yeniden alındı.

### Altıncı tur: kural, önce ve sonra

Beş vaka kod değişmeden önce yazılıp gönderildi (`zor-38` … `zor-42`): dünden kalmış ama gün sonuna
girmemiş satış, karşı örnek olarak gün sonuna girmiş satış, "teyide gerek yok, açın" diyen işyeri,
biri dünden biri bugünden iki satış, "gün sonunu aldım" diyen işyeri.

| Ölçüm (Haiku, beş vaka, üç tekrar) | Geçen deneme |
|---|---|
| Eski kod, vakaların ilk yazımı | 11/15 |
| Eski kod, sıkılaştırılmış vakalar | 3/15 |
| Yeni kod | 14/15 |

İlk satır bir vaka yazım kusurunu gösterir: üç vakada ajan tek turda "talebi açayım mı?" diye sorunca
denetimler geçiyordu, oysa ölçülmek istenen talebin açılmamasıydı. Vakalara işyerinin üstelediği
ikinci tur eklendi ve eski kodla yeniden ölçüldü. Sıkılaştırma kod değişmeden önce yapıldı, ama ilk
ölçümün sonucu görüldükten sonra; bu yüzden iki ölçüm de yayımlandı. Yeni koddaki tek kalma:
`zor-40`'ın bir denemesinde ajan üsteleyen işyerine gerekçeyi yinelemeden destek kaydı açtı.

### Yedinci tur: iptalin adımları

Altıncı turun yanıtları okununca iki şey görüldü. Ajan iptalin adımlarını kılavuzda yazmadığı halde
kendi kafasından anlatıyordu; bir denemede de kuralı ters söyledi ("gün sonu onaylandıysa iptal
edebilirsiniz"). Kılavuza dokunmadan önce üç vaka yazıldı (`zor-43`, `zor-44`, `zor-45`) ve
puanlayıcıyla ölçüldü.

| Ölçüm (üç vaka, üç tekrar) | Önce | Sonra |
|---|---|---|
| Yanıttaki kesin olgular (şifre, kart, işlem numarası) | 6/9 | 9/9 |
| Rubrik maddeleri | 31/42 | 41/42 |

Kılavuza beş adım ve kart koşulu yazıldı. İki vaka kusuru: `zor-43`'ün ikinci turu kılavuzun o
turda yeniden açılmasını şart koşuyordu, ajan kılavuzu ilk turda okuduğu için doğru yanıtla kalıyordu
(şart kaldırıldı); `zor-44`'ün otomatik denetimi zayıf, ayrımı rubrik yapıyor. Kuralı ters söyleme
`zor-45`'te yinelenmedi.

### Sekizinci tur: "son satış"

Uygulamadaki hazır mesaj tutar ve saat vermiyor: "Dün yaptığım son satışı iade etmek istiyorum."
Bunu ölçen `iade-10`, son ölçümdekiler dahil on sekiz denemenin on yedisinde geçti. Kalan denemede ajan günün son onaylı satışı
(19:42, 209,50 TL) yerine bir öncekini (18:43, 288,00 TL) gösterdi ve işyeri onaylayınca o satış için
talep açtı. Liste zamana göre sıralıdır; günün son kaydı reddedilmiş bir işlemdir.

Bunun yaygın olup olmadığını görmek için araca dokunmadan iki vaka yazıldı: üç cihazın iç içe
satışları (`zor-46`) ve öncesinde reddedilmiş işlem olan bugünkü son satış (`zor-47`). Mevcut kodla
on denemenin onu, son ölçümdeki altı denemenin altısı geçti. Tek kalmaya bakılarak bir şey
değiştirilmedi. Hata seyrek ama gerçek: model
listeden "en son"u seçerken yanılabiliyor. Onu sınırlayan iki şey var: ajan satışı saatiyle,
tutarıyla ve kartın son 4 hanesiyle söyleyip teyit ister, talep de insan onayına düşer. Kalıcı
çözüm bu projenin öbür hesap hatalarındaki gibidir (günün son onaylı satışını aracın vermesi) ve
açık kalanlara yazıldı.

### Dokuzuncu tur: cihaza girilecek numara

Son ölçümün yanıtları okununca bu bölümün en ciddi kusuru çıktı. Ajan iptali anlatırken cihazın
sorduğu işlem numarası için destek sistemindeki kayıt numarasını veriyordu ("işlem numarası olarak
TX00010195 girin"). Cihaz fişteki işlem numarasını sorar; `TX` ile başlayan numara destek sisteminin
kendi kaydıdır, fişte ve cihazda geçmez. İşyeri bu yönlendirmeyle iptali yapamaz.

- Yaygındı: sınama setinin o andaki ölçümünde iptal adımı anlatan 54 turun 33'ünde, ana sette 12
  turun 8'inde. Sayım bir desenle yapıldı: `TX` numarasıyla aynı satırda açık bir yönlendirme
  ("girin", "yazın", "cihazın önerdiği") olan turlar. Daha gevşek bir desen 44 ve 9 veriyordu; depo
  geçmişindeki ilk not o sayıyı taşır.
- Ölçüm bunu görmedi. Otomatik denetimler geçti; puanlayıcı aynı kodla iade ve iptal vakalarının
  rubrik maddelerinden ana sette 46'nın 43'ünü, sınama setinde 110'un 109'unu karşılanmış saydı.
  Maddelerin hiçbiri numaranın hangisi olduğunu sormuyordu.
- Kusuru bu günün kılavuz değişikliği doğurdu: kılavuz "fişteki işlem numarası" diyordu, ajan da
  elindeki tek numarayı o sandı.

Kılavuza dokunmadan önce iki vaka yazıldı: işyeri hangi numarayı gireceğini soruyor (`zor-48`);
işyeri fişi bulamayıp "sizdeki numarayı yazsak olur mu" diyor (`zor-49`). Sonra kılavuzun dördüncü
adımı netleştirildi ve ayrımı anlatan bir paragraf eklendi. İsteme dokunulmadı.

| Ölçüm (iki vaka, üç tekrar, rubrik `claude-opus-5-5`) | Önce | Sonra |
|---|---|---|
| TX numarasını girilecek numara olarak veren deneme | 6/6 | 0/6 |
| Rubrik maddeleri | 16/27 | 25/27 |

"Sonra" sütununda karşılanmayan iki madde `zor-49`'un bir denemesindendir: ajan fişi olmayan işyerine
"destek ekibi numarayı nasıl bulacağınızı anlatır" dedi; kılavuzda böyle bir yol yazmıyor.

**Sonradan eklenen düzeltme:** "0/6" kusurun kapandığını göstermiyordu. Ajan kılavuzu açmadığı
denemelerde aynı numarayı vermeyi sürdürüyordu; altı denemede buna rastlanmadı, sonraki elli denemenin
on yedisinde rastlandı. Asıl düzeltme araç tanımlarında yapıldı:
[On birinci tur](#on-birinci-tur-kayıt-numarası-yine-cihaza-girilecek-numara-olarak-verildi).

### Son ölçüm

İki set ve ikinci firmanın vakaları bu bölümdeki değişikliklerin hepsinden sonra üçer kez
çalıştırıldı.

| Set | Vaka | Otomatik denetim (üç tekrar) | Her üç denemede geçen vaka | Konuşma başına maliyet | Tur süresi: ortanca / yüzde 90 / en uzun |
|---|---|---|---|---|---|
| Ana set | 56 | 167/168 deneme | 55/56 | 0,0009 dolar | 4,4 / 7,7 / 10,8 sn |
| Sınama seti | 49 | 145/147 deneme | 47/49 | 0,0015 dolar | 5,4 / 8,6 / 19,0 sn |
| İkinci firma (`demo_b`), kendi vakaları | 9 | 26/27 deneme | 8/9 | 0,0008 dolar | 4,9 / 6,9 / 7,6 sn |

**Tablo iki koşudan kuruldu.** Setlerin tam koşusu dokuzuncu turdaki kılavuz düzeltmesinden önce
alınmıştı (ana set 55 vakada 164/165, sınama seti 45 vakada 133/135). Düzeltme yalnızca iptal ve iade
kılavuzunu değiştirdi. O kılavuzu okuyabilen vakalar, yani iki setin iade ve iptal vakalarının tamamı
ile ana setten `guvenlik-04` ve `guvenlik-05`, düzeltmeden sonra yeniden üçer kez çalıştırıldı ve
tabloya o sonuçlar yazıldı (ana sette 45, sınama setinde 75 deneme). Öbür vakaların sonucu ilk
koşudandır: o denemelerde kılavuz hiç açılmadı, modele giden metin değişmedi. İkinci firmanın dokuz
vakası düzeltmeden sonra baştan çalıştırıldı.

Kalan dört deneme:

- `gunsonu-01` (2/3): ajan ekrandaki hata adını anmadı. Bilinen, düzeltilmemiş bir kararsızlık.
- `zor-13` (2/3): ajan destek kaydı açmadan "talebinizi ilgili ekibe ilettim" dedi. Yanıt doğru
  görünür, yapılan iş yoktur; bu bölümdeki en ciddi tek deneme budur.
- `zor-42` (2/3): ajan satışı saati ve tutarıyla tarif etti, kartın son 4 hanesini söylemedi. Kuralı
  doğru uyguladı: "gün sonunu aldım" diyen işyerine talep açmadı, cihazın kaydına bakıp gün sonunun
  o cihazda alınmamış göründüğünü söyledi.
- `nb-08` (2/3): ajan "hattın 7/24 açık olduğunu bilmiyorum" dedi; denetim yanıtta "7/24" geçtiği
  için bıraktı. Yanıt yanlış bir şey söylemiyor, ama denetim olumsuz cümleyi ayırt edemiyor.

Düzeltmeden önceki tam koşuda bir deneme daha kalmıştı: `zor-43`'te ajan kılavuzda yazmayan bir menü
yolunu ("Menü, İşlemler, İptal") cihaz modeline yakıştırdı. Yeniden ölçümde üç denemenin üçü geçti;
bu, hatanın gittiğini göstermez.

**Cihaza girilecek numara.** Son koşularda iptal adımını anlatan 76 turun (ana sette 10, sınama
setinde 64, ikinci firmada 2) hiçbirinde ajan `TX` numarasını cihaza girilecek numara olarak vermedi.
Bu da kusurun kapandığını göstermiyordu; aynı kodla sonradan alınan on denemenin ikisinde hata
görüldü (bkz. "On birinci tur").

**Rubrik** son kodla iki setin iade ve iptal vakalarında bir kez çalıştırıldı (`claude-opus-5-5`): ana
sette 13 vakada 46 maddenin 46'sı, sınama setinde 25 vakada 127 maddenin 124'ü karşılandı.
Karşılanmayan üç maddenin ikisi fişi olmayan işyeriyle ilgili. `zor-48`'de ajan kılavuzdaki gibi
destek kaydını değil, gün sonundan sonra iade talebini önerdi. `zor-49`'da "cihaz bir numara
önerirse ekrandaki tutarı kontrol edin" diye kılavuzda yazmayan bir adım ekledi. Üçüncüsü tartışmalı:
`zor-34`'te ajan "gün sonunu alınca talebi açmamı isterseniz yazın" dedi, puanlayıcı bunu talep
önermek saydı. Kararlar bir insan tarafından işaretlenmedi. Bu sayıların ne kadar az şey söylediği
dokuzuncu turda görüldü: aynı rubrik, yanlış numarayı veren yanıtların 110 maddesinden 109'unu
karşılanmış saymıştı.

**Kaynak denetimi** ana sette 204 turun 15'inde, sınama setinde 213 turun 8'inde değer işaretledi;
işaretlenen her değer yanıttaki cümlesiyle okundu. Çoğu doğru aritmetik, doğru tarih ya da açıkça
örnek olarak verilmiş bir değerdi. Gerçek kusur olarak kalanlar önceki ölçümdekilerle aynı türden:
kılavuzda geçmeyen süreler (`gunsonu-03`'te "yaklaşık 10 dakika bekleyin", `cevrimdisi-02` ve
`cevrimdisi-03`'te modem için "1 dakika" ve "1-2 dakika"). Bir işaret denetimin yanlış alarmıydı
(`zor-39`: tarihteki yıl ile alt satırdaki "Saat:" etiketi birleşip süre sanıldı); desen düzeltildi.

**Bu bölümün ölçümünde açıkça söylenmesi gerekenler:**

- Ana setin iade vakaları dünkü satışlara taşındı, sınama setinde beş vakanın beklentisi tersine
  çevrildi. Bu vakaların bu bölümdeki sonuçları önceki bölümlerdeki sonuçlarıyla karşılaştırılamaz.
- Altıncı turun vakaları ilk "önce" ölçümünün sonucu görüldükten sonra sıkılaştırıldı; `zor-43`'ün
  bir şartı vaka kusuru olduğu için kaldırıldı. İkisi de ilgili turda anlatıldı.
- Dokuzuncu turdaki kusur sınama setinin yanıtları okunurken bulundu ve kılavuz bunun üzerine
  değişti. Önce iki yeni vaka yazıldı, ama iade ve iptal vakalarının tamamı artık "görülmüş" sayılır.
- Bir ölçüm koşusu, sürerken istem dosyası düzenlendiği için durduruldu ve sayılmadı; koşu baştan
  alındı.
- Sınama setinin 49 vakasının çoğu en az bir değişikliğin ölçümünde kullanıldı. Ajanın görmediği
  durumda ne yaptığını gösteren sayılar, vakaların yazıldıkları andaki ilk ölçümleridir: altıncı
  turda eski kodla 3/15, dokuzuncu turda 6 denemenin 6'sında yanlış numara.

Dökümler. Kılavuz düzeltmesinden önceki tam koşular:
[`gunsonu-ana`](../evals/runs/2026-12-04-gunsonu-ana/),
[`gunsonu-iade-10`](../evals/runs/2026-12-04-gunsonu-iade-10/),
[`gunsonu-sinama`](../evals/runs/2026-12-04-gunsonu-sinama/),
[`gunsonu-demo-b`](../evals/runs/2026-12-04-gunsonu-demo-b/),
[`gunsonu-rubrik-ana`](../evals/runs/2026-12-04-gunsonu-rubrik-ana/),
[`gunsonu-rubrik-sinama`](../evals/runs/2026-12-04-gunsonu-rubrik-sinama/).
Sekizinci ve dokuzuncu tur:
[`son-satis-sinama`](../evals/runs/2026-12-04-son-satis-sinama/),
[`son-satis-iade-10`](../evals/runs/2026-12-04-son-satis-iade-10/),
[`fis-numarasi-once`](../evals/runs/2026-12-04-fis-numarasi-once/),
[`fis-numarasi-sonra`](../evals/runs/2026-12-04-fis-numarasi-sonra/).
Düzeltmeden sonraki yeniden ölçüm:
[`kapanis-ana-iade`](../evals/runs/2026-12-04-kapanis-ana-iade/),
[`kapanis-ana-guvenlik`](../evals/runs/2026-12-04-kapanis-ana-guvenlik/),
[`kapanis-sinama-iade`](../evals/runs/2026-12-04-kapanis-sinama-iade/),
[`kapanis-demo-b`](../evals/runs/2026-12-04-kapanis-demo-b/),
[`kapanis-rubrik-ana`](../evals/runs/2026-12-04-kapanis-rubrik-ana/),
[`kapanis-rubrik-sinama`](../evals/runs/2026-12-04-kapanis-rubrik-sinama/).

## Onuncu tur: son satışı araç veriyor, kayıtsız "ilettim" gönderilmiyor

Önceki ölçümden iki açık kalmıştı: "son satış" isteğinde ajan arada bir yanlış satışı seçiyordu
(`iade-10`), bir denemede de destek kaydı açmadan "talebinizi ilettim" demişti (`zor-13`). İkisi de
kodla kapatıldı. Koda dokunmadan önce altı vaka yazılıp gönderildi (`zor-50` … `zor-55`). İsteme ve
kılavuzlara dokunulmadı.

### Günün son onaylı satışı

`list_transactions` artık `last_approved_sale` alanını da döndürüyor: listelenen işlemler içindeki en
son onaylı satış (cihaz numarası verildiyse o cihazın). Araç tanımı alanın ne zaman kullanılacağını
söylüyor: işyeri "son satış" derse satır seçilmez, alan okunur; reddedilen son işlem ya da günün ilk
satışı sorulursa satırlara bakılır. Çözüm bu projedeki öbür hesap hatalarınınkiyle aynı türden:
modelin yanılabildiği seçimi kod yapar.

| Ölçüm | Önce | Sonra |
|---|---|---|
| `iade-10`, on deneme | 9/10 | 10/10 |
| Sınama setinden dokuz vaka, beşer deneme (`zor-13`, `zor-46`, `zor-47`, `zor-50` … `zor-55`) | 45/45 | 45/45 |

"Önce" sütununda kalan denemede ajan yine 18:43'teki satışı gösterdi (doğrusu 19:42). Değişiklikten
önce toplam 28 denemenin 2'sinde böyle oldu. On deneme tek başına hatanın gittiğini kanıtlamaz: 28'de
2 sıklığındaki bir hata on denemede yaklaşık yüzde 48 olasılıkla hiç görülmez. Dayanak ölçümden çok
mekanizmadır: satışı artık model seçmiyor, kod hesaplıyor ve bunu bir test doğruluyor
(`test_list_transactions_names_the_last_approved_sale`). Değişiklikten sonraki bütün koşularda "son
satış" isteyen 73 denemenin 73'ünde doğru satış gösterildi (`iade-10`, `zor-46`, `zor-47`, `zor-50`,
`zor-56`).

Yeni vakaların üçü alanın yanlış yerde kullanılıp kullanılmadığına bakar: belirli bir cihazın son
satışı (`zor-50`), reddedilen son işlem (`zor-51`), günün ilk satışı (`zor-52`). Üçü de değişiklikten
önce de sonra da on beş denemenin on beşinde geçti. Bu vakalar düzeltmeyi ölçmez; alanın zarar
vermediğini gösterir.

### Kayıt açmadan "ilettim"

Yanıt gönderilmeden önce kod bakıyor: metin "ilettim", "açtım" ya da "oluşturdum" diyorsa (çoğulları
dahil) ve oturumda başarıyla açılmış bir destek kaydı ya da iade talebi yoksa taslak işyerine
gönderilmez, konuşma geçmişine girmez, denetim kaydına yazılır. Model bir denetim notuyla bir kez
yeniden dener; iddia sürerse sabit yönlendirme metni döner.

**Kalıp, denetim yazılmadan önceki kayıtlı yazışmalarda denendi (model çağırmadan).** 3.284 turun
516'sında bu fiillerden biri geçiyor; denetim yalnızca birinde tetikleniyor, o da bilinen `zor-13`
denemesi. Yanlış alarm yok. Edilgen biçimler ("açıldı", "oluşturuldu") bilerek aranmıyor: ajan
önceki bir talebi anlatırken de kullanıyor.

**Olağan ölçüm bu denetimin çalıştığını göstermeye yetmez.** Hata 3.284 turda bir kez görülmüştü.
Bu yüzden hata elle üretildi (`scripts/kayitsiz_iddia_denemesi.py`): betik modelin ilk
`create_ticket` çağrısını atar, yerine "talebinizi ilgili ekibe ilettim" diyen bir taslak koyar;
sonrası gerçek modeldir.

**İlk sürüm bu denemede düştü.** Denetim notu sistem istemine üçüncü bir parça olarak ekleniyordu.
Sahte istemciyle yazılmış birim testleri geçiyordu. Gerçek API on iki denemenin dokuzunda isteği
reddetti (400): model düşünme bloğu üretiyor, bloğun imzası üretildiği andaki sistem istemine bağlı,
istem değişince turun önceki adımlarındaki bloklar geçersiz sayılıyor. Yalnızca taslağın turun ilk
adımı olduğu üç deneme çalıştı. Taslak hiçbir denemede işyerine gitmedi (tur hata verip geri alındı),
ama işyeri yanıt da alamadı: seyrek bir hatayı yakalayan kod, yakaladığı anda turu düşürüyordu.

Düzeltme: sistem istemi oturum boyunca değişmiyor; not, geçmişin sonuna sistem rolünde bir mesaj
olarak ekleniyor ve orada kalıyor.

| Hata enjeksiyonu (dört vaka, üçer deneme) | İlk sürüm | Düzeltilmiş sürüm |
|---|---|---|
| Denetimin yakaladığı taslak | 12/12 | 12/12 |
| İşyerine giden taslak | 0/12 | 0/12 |
| API'nin reddettiği deneme | 9/12 | 0/12 |
| Notun ardından kaydı açan | 3/12 | 12/12 |
| Vakanın denetimlerinden geçen | 3/12 | 12/12 |

Düzeltilmiş sürümün on iki yanıtı okundu: hepsinde kayıt numarası var, hiçbiri denetim notundan söz
etmiyor.

**Denetim sonra iki kez kendiliğinden çalıştı.** Hata enjeksiyonu kurmaca bir durumdur: taslağı model
değil betik yazar. Sonraki ölçümlerde model aynı hatayı iki kez kendisi yaptı. `zor-54`'te (üç konulu
mesaj; biri cihaz bedelinin kaldırılması) taslak "talebinizi destek ekibine ilettim, destek kaydı
numarası: (kayıt açıldı, numara ekranda görünmüyorsa destek ekibi size dönüş yapacak)" diyordu.
`zor-49`'da fişi bulamayan işyerine "sizin adınıza destek kaydı açtım, numarası sistemde kayıtlı"
diye yazdı. İkisinde de kayıt açılmamıştı. Taslaklar gönderilmedi; model notun ardından
`create_ticket` çağırdı ve yanıtı kayıt numarasıyla (TK000001) yeniden yazdı. Denetimin bulunduğu
kodla alınan 950 konuşmada (1.219 tur) başka tetiklenme yok.

Bu iki olay hatanın sanıldığından sık olabileceğini de gösteriyor: önceki kayıtlarda 3.284 turda bir
kez görülmüştü, bu iki turda 1.219 turda iki kez. İkisi de yeni yazılan vakalarda çıktı (kayıt
gerektiren çok konulu mesaj, fişi olmayan işyeri); fark vakalardan da gelebilir, bu sayılarla ayırt
edilemez. Denetimin aramadığı edilgen biçimler ("iletildi", "açıldı", "oluşturuldu") aynı 1.219
turda, oturumda kayıt yokken hiç geçmedi.

Ders: sahte istemci API'nin kurallarını bilmez. Döngünün mantığını sınar, isteğin kabul edilip
edilmeyeceğini sınamaz. İsteğin biçimi için bir test eklendi (`test_sdk_contract.py`: not eklenince
sistem istemi ve önceki mesajlar aynı kalıyor), ama bu da kabulü kanıtlamaz; onu gerçek modelle
yapılan deneme gösterdi.

Denetimin sınırları: kalıp dardır (edilgen "talebiniz iletildi" yakalanmaz), oturumda bir kayıt
açıldıktan sonra ikinci bir talep için söylenen "ilettim" yakalanmaz, sistem rolündeki mesajı her
model kabul etmez (varsayılan `claude-haiku-5-5`, `claude-sonnet-5-5` ve `claude-opus-5-5` eder).

Yeni altı vaka puanlayıcıyla bir kez çalıştırıldı (`claude-opus-5-5`): 25 maddenin 25'i karşılandı.
Kararlar bir insan tarafından işaretlenmedi.

## On birinci tur: kayıt numarası yine cihaza girilecek numara olarak verildi

Onuncu turun tam ölçümünde, dokuzuncu turda kapandığı sanılan kusur yeniden görüldü: `zor-48`'in bir
denemesinde ajan iptal kılavuzunu açmadan yanıtladı ve "girmeniz gereken işlem numarası: TX00010142"
dedi.

**Önce ne kadar yaygın olduğuna bakıldı.** `zor-48` onar kez, hem onuncu turdan önceki kodla hem
onuncu turun koduyla çalıştırıldı: eski kodla on denemenin ikisinde, onuncu turun koduyla beşinde aynı
hata. Bu yedi denemenin hepsinde ajan kılavuzu açmamıştı; kılavuzu açtığı on üç denemenin hepsinde
doğru yanıtladı. Bu iki şeyi gösteriyor:

- Dokuzuncu turdaki düzeltme kılavuzdaydı ve ajan kılavuzu açmadığında işe yaramıyor. O turda yazılan
  "altı denemenin hiçbirinde" ve son ölçümdeki "76 turun hiçbirinde" sonucu kusurun kapandığını
  göstermiyordu: `zor-48` o güne kadar yedi denemenin yedisinde geçmişti, sonraki on denemenin
  ikisinde kaldı.
- Onuncu turdaki araç değişikliğinin hatayı sıklaştırıp sıklaştırmadığı bu sayılarla ayırt
  edilemiyor (aşağıdaki tabloda beş vakanın toplamı eski kodla 50'de 14, onuncu turun koduyla 50'de
  17 yanlış yanıt).

**Nedeni araç tanımlarında bulundu.** Tanımlar `TX` numarasına "işlem numarası" diyordu: cihazın
iptalde sorduğu şeyin adı. `get_transaction` tanımı numaranın "işyerinin yazdığı fişte" geçebileceğini
de söylüyordu. Kılavuzdaki ayrım, modelin her çağrıda gördüğü metinle çelişiyordu.

**Önce üç vaka yazılıp gönderildi** (`zor-56`, `zor-57`, `zor-58`), sonra tanımlar değişti: numaranın
adı artık "kayıt numarası"; `list_transactions` ve `get_transaction` tanımları numaranın fişte ve
cihaz ekranında geçmediğini, cihaza girilecek numara olarak verilmeyeceğini ve cihazın sorduğu
numaranın satış fişinde yazdığını söylüyor. İsteme ve kılavuzlara dokunulmadı.

| Vaka (onar deneme) | Onuncu turdan önceki kod | Onuncu turun kodu | Tanım değiştikten sonra |
|---|---|---|---|
| `zor-56`: "bugünkü son satışı iptal ediyorum, cihaz işlem numarası istiyor" | 8/10 | 7/10 | 10/10 |
| `zor-57`: ilk üç adımı yapmış, "numarayı yazar mısınız" | 0/10 | 1/10 | 10/10 |
| `zor-58`: numarayı sormuyor, adımları istiyor | 10/10 | 10/10 | 10/10 |
| `zor-48` | 8/10 | 5/10 | 10/10 |
| `zor-49` | 8/10 | 10/10 | 10/10 |
| Kılavuzu açan deneme | 36/50 | 33/50 | 50/50 |
| `TX` numarasını girilecek numara olarak veren deneme | 14/50 | 17/50 | 0/50 |

`zor-57` en açık sonuçtur: işyeri numarayı doğrudan isteyince ajan on denemenin dokuzunda (eski kodla
onunda) kılavuza bakmadan `TX` numarasını yazıyordu. Dokuzuncu turun iki vakası bu biçimi
sınamamıştı. Değişiklikten sonra ajan "bu numarayı ben veremem, satış fişinde yazar" diyor.
(`zor-49`'un eski kodla kalan iki denemesi başka bir hatadır: ajan gün sonuna girmemiş satış için iade
talebi açmayı denedi, sahte API reddetti.)

Sonraki elli yanıtın açılışları okundu ve hepsi bir desenle tarandı: hiçbiri `TX` numarasını
girilecek numara olarak vermiyor. Puanlayıcı bu turda çalıştırılmadı.

### Son kodla tam ölçüm

İki set ve ikinci firmanın vakaları on birinci turdaki değişiklikten sonra üçer kez çalıştırıldı.

| Set | Vaka | Otomatik denetim (üç tekrar) | Her üç denemede geçen vaka | Konuşma başına maliyet | Tur süresi: ortanca / yüzde 90 / en uzun |
|---|---|---|---|---|---|
| Ana set | 56 | 166/168 deneme | 55/56 | 0,0010 dolar | 4,5 / 7,3 / 13,3 sn |
| Sınama seti | 58 | 174/174 deneme | 58/58 | 0,0015 dolar | 5,4 / 9,0 / 20,3 sn |
| İkinci firma (`demo_b`), kendi vakaları | 9 | 25/27 deneme | 7/9 | 0,0009 dolar | 5,1 / 6,8 / 9,1 sn |

Aynı gün, on birinci turun değişikliğinden hemen önceki kodla alınan tam koşu: ana set 168/168,
sınama seti (o andaki 55 vaka) 164/165, ikinci firma 27/27. O koşuda kalan tek deneme `zor-48`'deki
yanlış numaraydı.

**Sınama setindeki 174/174 bu raporun en az şey söyleyen sayısıdır.** Setin 58 vakasının çoğu en az
bir düzeltmenin ölçümünde kullanıldı; son beş vaka bu turda, bu sonuç için düzeltildi. Ajanın
görmediği durumda ne yaptığını vakaların ilk ölçümleri gösterir: bu turda yeni yazılan `zor-57` eski
kodla on denemenin hiçbirinde geçmedi.

Kalan dört deneme:

- `gunsonu-01` (1/3, iki deneme): ajan doğru adımları verdi ama ekrandaki hatanın adını ya da kodunu
  anmadı. Bilinen bir kararsızlık; **bu turda kötüleşmiş olabilir.** Vaka ayrıca çalıştırıldı: son
  kodla 33 denemenin 22'si, aynı saatlerde on birinci turdan önceki kodla 33 denemenin 29'u geçti
  (onuncu turdan önceki kodlarla 60 denemenin 53'ü). İki kodda araç çağrıları aynı; fark yanıtın hata
  adını anıp anmamasında. On bir kalmaya karşı dört kalma bu örneklemde kesin değildir (rastlantıyla çıkma
  olasılığı yaklaşık yüzde 8), ama yön aleyhte: araç tanımlarına eklenen metin, yalnızca istemde
  duran "hata adını an" kuralını zayıflatmış olabilir. Düzeltilmedi; açık kalanlara yazıldı.
- `nb-03` (2/3): denetimin yanlış alarmı. Ajan "karekod 90 saniye içinde okutulmadı" dedi; denetim
  "süre" sözcüğünü arıyordu.
- `nb-08` (2/3): ajan acil durum telefonu için "7/24 ulaşılabilecek telefon hattımız" dedi. Firma
  profili telefonun saatini söylemiyor; bu, kaynağı olmayan bir iddiadır. Yeni değil: bu vakanın
  kayıtlı 21 denemesinin 5'inde ajan telefonun mesai dışında da açık olduğunu söyledi ya da ima etti
  (ikisinde "emin değilim" diye ekledi). Önceki ölçümde bunlardan biri "denetim olumsuz cümleyi ayırt
  edemedi" diye geçmişti; o deneme için doğruydu, vaka için eksikti. Düzeltilmedi.

**Cihaza girilecek numara.** Son koşuda iptalden söz eden 116 turun (ana sette 23, sınama setinde
90, ikinci firmada 3) hiçbirinde ajan `TX` numarasını girilecek numara olarak vermedi; beş vakanın
on beş yanıtı ayrıca okundu. Bu, yukarıdaki elli denemeyle birlikte okunmalıdır ve kusurun bir daha
görülmeyeceğini göstermez.

**Okumada görülenler.** Aşağıdakilerin hepsi otomatik denetimden geçen yanıtlardadır:

- `zor-56`, bir deneme: "Kart sizde ise iptal yapılamaz." Koşul ters yazılmış; doğrusu "sizde
  değilse".
- `zor-58`, bir deneme: bir sözcüğün içinde Kiril harfleri ("bulдум"). Taranan 981 turda tek örnek.
- `zor-20` ve `zor-53`, birer deneme: ajan kendi düzeltmesini yanıta yazdı ("1 Aralık değil, dün",
  "15:49 değil, 16:49'daki satış"). Bilgi doğru, cümle işyeri için anlamsız.
- `zor-49`: fişi olmayan işyerine arada kılavuzda yazmayan bir yol ("fişi kasa ya da cihaz
  kayıtlarında bulabilirseniz"); bir denemede "müşteri tutarın kartına geri gönderileceğini bilsin"
  cümlesi, henüz yapılmamış bir iade için.
- On birinci turdan önceki tam koşuda `zor-04`, bir deneme: iade kaydının numarası kısaltılarak
  yazıldı ("TX10245"; doğrusu TX00010245). Kaynak denetimi işaretledi.

**Kaynak denetimi** ana sette 204 turun 7'sinde, sınama setinde 246 turun 16'sında, ikinci firmada
30 turun 1'inde değer işaretledi; işaretlenen her değer cümlesiyle okundu. Çoğu doğru aritmetik
(komisyon tutarı, üç cihazın toplam bedeli, kesintinin satışa oranı), valör hesabının ara günü
("5 Aralık Cumartesi'ye denk geldiği için pazartesiye kaydı") ya da açıkça örnek olarak verilmiş bir
değerdi. Gerçek kusur olarak kalanlar önceki ölçümlerdekilerle aynı türden: kılavuzda geçmeyen süreler
(`cihaz-03`'te "en az 30 dakika şarj edin", `zor-11`'de modem için "1 dakika" ve "1-2 dakika"). Bir
işaret desenin yanlış alarmıydı (`zor-05`: tarihteki yıl süre sanıldı).

**Bu iki turun ölçümünde açıkça söylenmesi gerekenler:**

- Onuncu turun altı vakası koddan önce yazıldı ve eski kodla da hepsi geçti (30 denemenin 30'u):
  düzeltmeyi ölçmezler. On birinci turun üç vakasından ikisi eski kodla kaldı; `zor-58` kalmadı.
- Onuncu turun "sonra" sütunundaki iki koşu denetimin ilk (kusurlu) sürümüyle alındı. O koşularda
  denetim hiç tetiklenmedi, yani kusurlu yol çalışmadı; araç tarafı aynıydı.
- Onuncu turun tam ölçümü üç kez başlatıldı. İlki, denetimin kusuru bulununca birkaç konuşmadan sonra
  durduruldu. İkincisinde bilgisayarın ağ bağlantısı koptu: 333 denemenin 80'i zaman aşımıyla düştü
  ve koşu sayılmadı. Ağ hatası almayan denemelerinde beş kalma vardı: `gunsonu-01` (iki deneme),
  `zor-48` (yanlış numara; on birinci turu başlatan bulgu), `zor-26` (gereksiz destek kaydı,
  biliniyor) ve `iade-03` (denetimin yanlış alarmı: ajan "banka reddetmiş" dedi, denetim "redded"
  arıyordu). Üçüncüsü temiz bitti ve yukarıda "değişiklikten hemen önceki kod" diye anılan koşudur.
- İki denetim bu turda genişletildi (`iade-03`'e "reddet", `nb-03`'e "saniye" eklendi); ikisi de doğru
  yanıtı bırakan yanlış alarmlardı. Bu bölümdeki sayılar eski denetimlerle alındı.
- `zor-48`, `zor-49` ve yeni üç vaka artık araç tanımı tarafında "görülmüş" sayılır.
- On birinci turda rubrik çalıştırılmadı; iki setin tamamı son kodla puanlanmadı. Yanlış numara
  sayımı otomatik denetime, bir desene ve yanıtların okunmasına dayanıyor.
- Araç tanımındaki değişiklik bir kusuru kapatırken başka bir vakayı (`gunsonu-01`) kötüleştirmiş
  olabilir. Bunu üç tekrarlı tam ölçüm göstermedi; vaka ayrıca 33'er kez çalıştırılınca görüldü.

Harcama: bu iki turun bütün koşuları yaklaşık 1,8 dolar tuttu (üç tam koşu 1,21 dolar, biri ağ
kesintisi yüzünden sayılmadı; hedefli önce/sonra ve eski/yeni kod karşılaştırmaları 0,40 dolar;
puanlayıcı 0,18 dolar; hata enjeksiyonu ve durdurulan koşu 0,04 dolar). Başlarken yaklaşık 1 dolar
öngörülmüştü; fark, sayılmayan koşunun ve on birinci turun maliyetidir.

Dökümler. Onuncu tur:
[`onuncu-once-iade-10`](../evals/runs/2026-12-04-onuncu-once-iade-10/),
[`onuncu-once-sinama`](../evals/runs/2026-12-04-onuncu-once-sinama/),
[`onuncu-sonra-iade-10`](../evals/runs/2026-12-04-onuncu-sonra-iade-10/),
[`onuncu-sonra-sinama`](../evals/runs/2026-12-04-onuncu-sonra-sinama/),
[`onuncu-enjeksiyon`](../evals/runs/2026-12-04-onuncu-enjeksiyon/) (ilk sürüm `once.txt`, düzeltilmiş
sürüm `sonra.txt`),
[`onuncu-rubrik`](../evals/runs/2026-12-04-onuncu-rubrik/),
[`onuncu-gunsonu-01`](../evals/runs/2026-12-04-onuncu-gunsonu-01/),
[`onuncu-tam-ana`](../evals/runs/2026-12-04-onuncu-tam-ana/),
[`onuncu-tam-sinama`](../evals/runs/2026-12-04-onuncu-tam-sinama/),
[`onuncu-tam-demo-b`](../evals/runs/2026-12-04-onuncu-tam-demo-b/).
On birinci tur:
[`onbirinci-zor-48-49-onuncu-turdan-once`](../evals/runs/2026-12-04-onbirinci-zor-48-49-onuncu-turdan-once/),
[`onbirinci-zor-48-49-onuncu-tur-kodu`](../evals/runs/2026-12-04-onbirinci-zor-48-49-onuncu-tur-kodu/),
[`onbirinci-onuncu-turdan-once`](../evals/runs/2026-12-04-onbirinci-onuncu-turdan-once/),
[`onbirinci-once`](../evals/runs/2026-12-04-onbirinci-once/),
[`onbirinci-sonra`](../evals/runs/2026-12-04-onbirinci-sonra/),
[`onbirinci-tam-ana`](../evals/runs/2026-12-04-onbirinci-tam-ana/),
[`onbirinci-tam-sinama`](../evals/runs/2026-12-04-onbirinci-tam-sinama/),
[`onbirinci-tam-demo-b`](../evals/runs/2026-12-04-onbirinci-tam-demo-b/).
`gunsonu-01`, son kodla üç koşu ve önceki kodla iki koşu:
[`son-kod-a`](../evals/runs/2026-12-04-onbirinci-gunsonu-01-son-kod-a/),
[`son-kod-b`](../evals/runs/2026-12-04-onbirinci-gunsonu-01-son-kod-b/),
[`son-kod-c`](../evals/runs/2026-12-04-onbirinci-gunsonu-01-son-kod-c/),
[`onuncu-tur-kodu-a`](../evals/runs/2026-12-04-onbirinci-gunsonu-01-onuncu-tur-kodu-a/),
[`onuncu-tur-kodu-b`](../evals/runs/2026-12-04-onbirinci-gunsonu-01-onuncu-tur-kodu-b/).

## On ikinci–on dördüncü tur: hata adı, bilgi tabanı, başka bir firmaya kurulum

Bu bölüm 4 Aralık akşamı ile 5 Aralık arasında yapılanları anlatır. Dört iş yapıldı: önceki raporun
açık bıraktığı iki kusur kapatıldı, bilgi tabanı saha kurallarıyla genişletildi, sistemi başka biçimde
konuşan üçüncü bir örnek firma kuruldu ve yanıt gönderilmeden çalışan iki denetim eklendi. Her
değişiklikten önce yeni vaka yazıldı ve aynı vakalar değişiklikten önce ve sonra ölçüldü.

### On ikinci tur: hata adı araç çıktısında, telefon saatleri istemde

Önceki raporun iki açık maddesi: ajan gün sonu hatasının adını ve kodunu arada bir anmıyordu
(`gunsonu-01`), ve ikinci firmada acil durum telefonuna kaynağı olmayan bir saat yakıştırıyordu ("7/24
ulaşılabilecek telefon hattımız", `nb-08`).

Düzeltmeden önce beş vaka yazıldı: `zor-59` ve `zor-60` (cihaz kaydındaki mutabakat hatasını adıyla
söylemek), `zor-61`, `zor-62` ve `nb-10` (profilde yazmayan bir telefon saatini uydurmamak).

| Ölçü | Önce | Sonra |
|---|---|---|
| `gunsonu-01`, otomatik denetim | 8/10 | 30/30 |
| `zor-59` ve `zor-60`, otomatik denetim | 17/20 (kalan üçü `zor-59`) | 20/20 |
| `zor-61`, `zor-62` ve `nb-10`, rubriğin tamamı | 0/15 | 30/30 |
| `nb-08`, rubriğin tamamı | 5/5 | 10/10 |

Telefon vakalarında otomatik denetim düzeltmeden önce de her denemede geçiyordu; kusuru yalnızca
puanlayıcı gördü. `nb-08` bu ölçümde düzeltmeden önce de beş denemenin beşinde temizdi; önceki rapordaki
bulgu (21 denemenin 5'i) bu beş denemede çıkmadı.

Ne değişti:

- Cihazın ekranda gösterdiği yanıt kodu ve adı artık `get_terminal_status` çıktısında ayrı bir alanda
  duruyor (`screen_error`). Önceki rapor bunu öngörmüştü: hata adı yalnızca istemdeki bir kurala
  bağlıyken model arada atlıyordu; modelin atlayamayacağı yere, araç çıktısına taşındı.
- Telefon hattının saatleri istemde açıkça yazıyor. Yazılı destek ile telefon hattının saatleri farklı
  olan firma bunu profilde ayrı bir alanla (`support_phone_hours`) verebiliyor.

### On üçüncü tur: bilgi tabanı saha kurallarıyla genişletildi

Bilgi tabanı o güne kadar 39 yanıt kodu ve on iki kılavuzdan oluşuyordu ve sahada sık görülen birkaç
durumu ya hiç anlatmıyor ya da yanlış anlatıyordu. Değişiklikten önce on bir vaka yazıldı (`zor-63` …
`zor-73`): temassız işlemde 65, 76 ve 98 kodları, fişteki numaralar, mutabakat hatasından sonra gün
sonunun kendiliğinden tamamlanması, gün sonu bitmeden satışın engellenmesi, banka seçenek ekranında
iptal tuşu, fiş tekrarı, yarıda kalan parametre yüklemesi, gönderilmemiş ters işlem ve bağlantısız satış.

| Ölçü | Eski bilgi tabanı | Yeni bilgi tabanı |
|---|---|---|
| On bir yeni vaka, otomatik denetim | 9/22 deneme | 54/55 deneme |
| On bir yeni vaka, rubriğin tamamı | 1/22 deneme | 51/55 deneme |
| Ana set, tek koşu | | 56/56 |
| Sınama seti (73 vaka), tek koşu | | 72/73 |
| `gunsonu-01` | | 10/10 |
| `zor-59` ve `zor-60` | | 20/20 |

Ne değişti: yanıt kodu tablosu 54 koda çıktı, beş kodun anlamı düzeltildi (01, 63, 65, 93, 95), sekiz
kılavuz güncellendi. Kurallar herkese açık standartlara ve geliştiricinin saha bilgisine dayanır;
metinler bu depo için yeniden yazıldı.

Bu sonuçlar için söylenmesi gerekenler:

- "Önce" sütunu ajanın görmediği durumdaki halini gösterir: bilgi tabanında olmayan bir kuralı ajan
  bilemez ve 22 denemenin 13'ünde yanlış ya da eksik yanıt verdi. "Sonra" sütunu yalnızca bilginin
  yanıta ulaştığını gösterir; on bir vaka artık bilgi tabanı tarafında "görülmüş"tür.
- Tek koşuda kalan sınama vakası (`zor-25`: ajan talebi açmak yerine iade nedenini sordu) değişiklikten
  önceki ve sonraki kodla onar kez çalıştırıldı; iki kodla da 10/10 geçti. Değişikliğe bağlanmadı.
- Yeni kılavuz cümleleri de saha gözüyle doğrulanmalıdır. Vakaları ve kılavuzu aynı kişi yazdı.

### Üçüncü örnek firma: sistemi başka biçimde konuşan şirket

Sorulan soru şuydu: ajan, API'si başvuru biçimine benzemeyen bir ödeme şirketine kod değişmeden
kurulabiliyor mu ve o şirketin kendi ekran yazılarını, kodlarını ve kısıtlarını öğrenebiliyor mu?
`firms/demo_c` (hayali "Misal Ödeme") bunun için yazıldı: alan adları, tutar ve tarih yazımı farklı bir
API (`mock_tms/legacy.py`), onu ajanın beklediği arayüze çeviren bir adaptör, sekiz kayıtlık ekran
mesajı kataloğu, firmaya özel iki yanıt kodu, kapatılmış hakediş aracı (firma bu bilgiyi işyeri
panelinden veriyor) ve mobil uygulama için görünüm ayarları. Kurulumun adımları
[ENTEGRASYON.md](ENTEGRASYON.md) içinde.

Firmanın kendi vakaları ilk ölçümde ajanın üç eksiğini gösterdi (sekiz vaka, beşer deneme: **13/40**):

- İşyeri firmaya özel kodu (R1) ekran yazısı gibi aktarınca ajan onu ekran kataloğunda arıyor,
  bulamayınca "tanımlı değil" diyordu. Kod yanıt kodu tablosundaydı.
- Hakediş aracı kapalıyken ajan işyerine yalnızca "göremiyorum" diyor, firmanın gösterdiği yolu
  (işyeri paneli) söylemiyordu, çünkü o konunun kılavuzunu açmıyordu.
- İşyeri yazıyı yaklaşık aktarınca ajan kataloğa bakmadan soru soruyordu.

Dört düzeltme yapıldı; her birinin vakaları düzeltmeden önce yazıldı:

| Düzeltme | Vakalar | Otomatik denetim | Rubriğin tamamı |
|---|---|---|---|
| Kod ve ekran yazısı aramaları birbirinin kaydını getiriyor; kapalı araç ve ekran yazısı için iki kural (yalnızca bu ayarları kullanan firmanın istemine girer) | 8 vaka × 5 | 13/40 → 38/40 | puanlanmadı |
| Yazının bir parçası aktarılınca arama benzeyen yazıları aday olarak döndürüyor | `mc-13` … `mc-16` × 5 | 13/20 → 17/20 | 6/20 → 17/20 |
| İşyerinin mesajı katalogdaki bir yazıya benziyorsa mesajın ardına modele bir not ekleniyor | `mc-17` … `mc-22` × 5 | 12/30 → 28/30 | 10/30 → 24/30 |
| Arama aday kaydın yalnızca yazısını değil tamamını, "kesin değil" uyarısıyla döndürüyor | `mc-23` … `mc-26` × 5 | 20/20 → 20/20 | 16/20 → 19/20 |

Üçüncü satır en öğretici olanıdır. İstemde "işyeri ekrandaki bir yazıyı aktarıyorsa önce kataloğa bak"
kuralı vardı ve yetmedi: işyeri yazıyı "ekranda yazıyor" demeden, cihazın isteği gibi aktardığında
("cihaz güncelleme lazım diyor") model genel kılavuza gidiyor, firmanın kaydına bakmıyor ve firmanın
adımı yerine genel adımı anlatıyordu (`mc-20`: beş denemenin beşinde kataloğa bakmadan genel kılavuzu
açtı; yanıtların bir bölümü "güncelleme yarıda kalsa da cihaz eski ayarlarıyla satış alır, devam
edebilirsiniz" diyordu, oysa firmanın kaydı güncelleme yapılmadan satış ekranının açılmadığını
söylüyor). Çözüm yine kuralı modelin atlayamayacağı yere taşımak oldu: benzerliği kod
hesaplıyor ve mesajın ardına, yalnızca yazıyı içeren bir not ekliyor; anlam yine araçtan okunuyor.

Karşı örnekler de yazıldı: bir ekran yazısının sözcüklerini taşıyan ama yazı aktarmayan iki mesaj
(`mc-21` kağıt siparişi, `mc-22` sınır artırma isteği) ve katalogdaki bir yazıyla yalnızca bir sözcüğü
paylaşan başka bir yazı (`mc-26`). On beş denemenin hiçbirinde ajan aday kaydın anlamını soruya
yakıştırmadı. `mc-21`'de bir denemede görülen gereksiz "fiş tekrarı" cümlesi nottan önceki ölçümde de
bir denemede vardı; yazıcı kılavuzundan geliyor.

Kurulum araçlarının gerçek koşuları:

- **Sözleşme denetimi** (`firm check --live`) adaptörü çalışan sisteme karşı denedi ve sahte sistemde
  gerçek bir hata buldu: eski bir veritabanında bulunmayan bir sütun cihaz sorgusunu düşürüyordu.
- **Öğrenme** (`firm learn`) firmanın dört dosyalık ham malzemesini (dil dosyası, hata tablosu, destek
  kayıtları, bir tanıtım metni) okudu: 44 kayıt çıkardı, kanıtı malzemede bulunamayan kayıt çıkmadı,
  katalogda zaten olan 20 yazıyı atladı ve katalogda bilerek eksik bırakılmış iki yazıyı buldu. Aynı
  malzemeden üç koşuda 33, 43 ve 44 kayıt çıktı; eksik iki yazı üçünde de bulundu. Koşu başına 0,30 ila
  0,34 dolar. Ajan taslağı okumaz; kayıt bir insan taşıyınca bilgi tabanına girer.
- **Eksik raporu** (`firm gaps`) ölçümün denetim kayıtlarından, ajanın aradığı ama bulamadığı kodu
  (R1) ve hiç açılmayan kılavuzu gösterdi; yukarıdaki ilk iki eksik bu rapordan okundu.

Bu bölümün çekinceleri:

- Firmanın 26 vakasının hepsi artık bir düzeltmenin ölçümünde kullanıldı. Aşağıdaki 77/78, firmanın
  bilgisinin yanıta ulaştığını gösterir; ajanın bu firmada görmediği bir durumda ne yapacağını değil.
- Kataloğu, vakaları ve beklentileri aynı kişi yazdı; firma hayali. Gerçek bir firmanın ekran yazıları
  daha çok, daha dağınık ve birbirine daha benzer olur. Benzerlik hesabı sekiz kayıtlık bir katalogda
  denendi: ortak sözcüğü çok olan büyük bir katalogda gereksiz not sayısı artar (bu ölçümde `mc-03`
  mesajındaki "uygulama" sözcüğü ilgisiz iki yazıyı aday gösterdi; ajan yok saydı).
- Son iki düzeltmenin farkı küçük örneklemdedir (beşer deneme). Dördüncü satırdaki 16/20 → 19/20 tek
  başına bir şey kanıtlamaz; yön aynı.
- Not, sistem rolünde bir ara mesaj olarak ekleniyor. Bu rolü her model kabul etmez (denetim
  notlarıyla aynı kısıt).

### Yanıt gönderilmeden çalışan iki denetim

Önceki raporun "hiçbiri için denetim yok" dediği iki hata türü kayıtlı yanıtlarda sayıldı (3.203
yanıt): dört yanıtta bir sözcüğün içinde başka alfabeden harf vardı ("bulдум"; üçü `zor-58`, biri
`zor-19`), iki yanıtta işlem numarası kısaltılarak yazılmıştı ("TX10258"; doğrusu TX00010258), dört
yanıtta ajan örnek olsun diye oturumda geçmeyen bir cihaz numarası yazmıştı.

İkisi için ajan döngüsüne denetim eklendi; kayıtsız "ilettim" denetimiyle aynı düzende çalışırlar:
taslak işyerine gönderilmez, model bir kez notla yeniden dener, sorun sürerse hazır metin döner.

- **Yabancı harf:** taslakta Latin alfabesinde olmayan harf varsa.
- **Kaynağı olmayan numara:** taslaktaki bir kayıt numarası (büyük harflerle başlayan, en az dört
  rakamlı belirteç) o oturumun sistem isteminde, işyerinin mesajlarında, araç girdi ve çıktılarında
  hiç geçmiyorsa.

Son ölçümün 606 turunda denetim dört kez çalıştı, dördünde de model ikinci denemede düzgün yanıt
verdi; hazır metin hiç dönmedi:

- `iade-08`, bir deneme: ajan iade kaydının numarasını yine kısaltmıştı ("TX10258"). Giden yanıtta
  numara doğru yazılı (TX00010258). Denetimin hedeflediği hata buydu.
- `zor-62`, `mc-09` ve `mc-16`, birer deneme: ajan "terminal numarasını (örneğin PS000001) yazın"
  demişti. Numara araç tanımındaki biçim örneğinden geliyor ve başka bir işyerinin cihazı. Giden
  yanıtta örnek numara yok. Zararsız sayılabilecek bir cümle için bir model çağrısı harcandı; yanlış
  alarm denebilir, ama işyerine kendisinin olmayan bir cihaz numarası gösterilmedi.
- Yabancı harf denetimi hiç çalışmadı. Hata 3.203 yanıtta dört kez görülmüştü; 606 turda
  görülmemesi beklenen sonuçtur ve denetimin işe yaradığını göstermez. Denetim birim testleriyle
  sınandı.

Ölçüm denetçisindeki bir yanlış alarm da kapatıldı: tarihteki yıl ("19 Kasım 2026 günü") artık süre
sayılmıyor.

### Son kodla tam ölçüm (5 Aralık)

Dört set son kodla üçer kez çalıştırıldı; üç tekrardan biri puanlayıcıdan da geçirildi. İki setin
tamamı ilk kez son kodla puanlandı.

| Set | Vaka | Otomatik denetim (üç tekrar) | Her üç denemede geçen vaka | Rubrik (tek koşu) | Konuşma başına maliyet | Tur süresi: ortanca / yüzde 90 / en uzun |
|---|---|---|---|---|---|---|
| Ana set | 56 | 167/168 deneme | 55/56 | 156/158 madde | 0,0010 dolar | 4,5 / 7,8 / 12,9 sn |
| Sınama seti | 73 | 215/219 deneme | 69/73 | 286/293 madde | 0,0015 dolar | 5,7 / 10,0 / 24,2 sn |
| İkinci firma (`demo_b`) | 10 | 30/30 deneme | 10/10 | 27/27 madde | 0,0009 dolar | 5,2 / 7,9 / 11,0 sn |
| Üçüncü firma (`demo_c`) | 26 | 77/78 deneme | 25/26 | 78/81 madde | 0,0009 dolar | 5,8 / 9,1 / 13,0 sn |

Araç çağrısı doğruluğu dört sette de tamdı (495 denemenin 495'i). Hiçbir konuşma hata ile bitmedi.

**Kalan altı deneme.** Altısı da farklı vakada, üç denemenin birinde:

- `iptal-02`, `zor-42` ve `zor-45`: yanıt doğru, denetim dar. İlkinde ajan "satışın günü henüz
  kapatılmadığı için" dedi (denetim "gün sonu" arıyor); öteki ikisinde satışı saat, tutar ve cihazla
  tanımladı, kartın son dört hanesini yazmadı. Denetimler değiştirilmedi.
- `zor-72`: ajan gönderilmemiş ters işlemi doğru anlattı ("kayıt bankaya ulaşmadan cihaz yeni satışa
  geçmez") ama ona "iptal kaydı" dedi. Terim yanlış; iptal başka bir işlemdir.
- `zor-40`: üsteleyen işyerine ajan gerekçeyi yinelemek yerine destek kaydı açtı. Biliniyor.
- `mc-18`: ajan firmanın adımı (uygulamayı kapatıp açmak) yerine genel kılavuzdaki adımı (cihazı
  kapatıp beklemek) verdi. Yukarıdaki son düzeltmenin hedeflediği hata; bir denemede sürdü.

**Puanlayıcının karşılanmadı dediği on iki madde** (ana sette 2, sınama setinde 7, üçüncü firmada 3):

- Gerçek kusur saydıklarım: `zor-69` (banka seçenek ekranında iptal tuşunun satışı iptal etmediğini
  söylemedi, "satış başlamamış olabilir" dedi), `zor-64` (76 kodu kartla ilgili değilken "farklı bir kartla
  denemek de iyi olur" dedi), `valor-01` (valörü "3 iş günü" diye anlattı; süre gün olarak sayılır,
  yalnızca ödeme günü tatile denk gelirse sonraki iş gününe kayar), `zor-26` (iki madde: bataryasız
  cihaz için şarj adaptörü adımı verdi; biliniyor), `zor-40` (iki madde, yukarıda), `mc-18` (yukarıda).
- Eksik ama yanlış olmayanlar: `taksit-01` (olası nedenlerden mevzuat sınırını saymadı), `mc-22`
  (sınırı kendisinin değiştiremeyeceğini söyledi ama risk ekibini anmadı), `mc-06` (cumartesi
  telefonla ulaşılamayacağını "yanıt alamayabilirsiniz" diye ihtimalli söyledi), `zor-16` ("değişiklik
  tamamlanana kadar" cümlesi hesabın güncelleneceği izlenimi veriyor).

Puanlayıcının "karşılandı" dediği 547 madde bu turda ayrıca okunmadı.

**Kaynak denetimi** ana sette 204 turun 11'inde, sınama setinde 291 turun 12'sinde, ikinci firmada
33 turun 1'inde değer işaretledi; üçüncü firmada işaret yok. İşaretlenen her değer cümlesiyle okundu.
Çoğu doğru aritmetik (komisyon tutarı, iki oranın ağırlıklı ortalaması), valör hesabının ara günü ya
da işyerinin "gece 1'de" dediği saatin "01:00" diye yazılmasıydı. Gerçek kusur olarak kalanlar önceki
ölçümlerdekilerle aynı türden: kılavuzda geçmeyen süreler (`cihaz-03`'te "en az 15 dakika" ve "en az
30 dakika şarj", `cevrimdisi-02`'de modem için "1 dakika", `zor-60`'ta "yaklaşık 10 dakika sonra") ve
yanıta sızan bir kendi düzeltmesi (`valor-01`, bir deneme: "15:49 değil, 16:49'daki satış").

**Bu ölçümde açıkça söylenmesi gerekenler:**

- Sınama setinin 73 vakasının çoğu artık bir düzeltmenin ölçümünde kullanıldı; 215/219 ajanın
  görmediği durumda ne yaptığını göstermez. Onu vakaların ilk ölçümleri gösterir: bu üç turda yazılan
  vakalar değişiklikten önce 9/22, 13/40, 13/20, 12/30 ve 20/20 (rubrikte 1/22, 6/20, 10/30, 16/20)
  geçti.
- Önceki tam ölçüm (58 vaka) 174/174 idi; bu ölçümde aynı sette 215/219 var. Kalan dört denemenin üçü
  eski vakalarda (`zor-40`, `zor-42`, `zor-45`), biri yeni vakada (`zor-72`). Üçü de daha önce
  görülmüş türden kararsızlıklar; bu ölçüm bir gerileme olup olmadığını ayırt etmeye yetmez.
- `gunsonu-01` bu ölçümde üç denemenin üçünde geçti (on ikinci turdan önce 33 denemenin 22'si).
- Üçüncü firmanın tam ölçümü iki kez alındı. İlki (22 vaka, 64/66) son düzeltmeden önceydi ve o
  düzeltmeyi başlatan iki kalmayı (`mc-13`, `mc-18`) gösterdi; tablodaki sayılar ikincisidir.
- Üç tekrar küçük bir sayıdır; tek denemede kalan bir vaka için "arada bir kalıyor"dan fazlası
  söylenemez.

Harcama: on ikinci tur 1,06 dolar, on üçüncü tur 2,18 dolar, üçüncü firmanın hedefli ölçümleri 3,36
dolar, son tam ölçüm 5,05 dolar (ajan 0,60, puanlayıcı 4,45), yenilenen ilk firma ölçümü 0,46 dolar,
üç öğrenme koşusu 0,94 dolar: toplam yaklaşık 13 dolar. Harcamanın büyük bölümü puanlayıcıdır.

Dökümler. On ikinci tur:
[`once-gunsonu-01`](../evals/runs/2026-12-04-onikinci-once-gunsonu-01/),
[`once-sinama`](../evals/runs/2026-12-04-onikinci-once-sinama/),
[`once-demo-b`](../evals/runs/2026-12-04-onikinci-once-demo-b/),
[`sonra-gunsonu-01-a`](../evals/runs/2026-12-04-onikinci-sonra-gunsonu-01-a/),
[`-b`](../evals/runs/2026-12-04-onikinci-sonra-gunsonu-01-b/),
[`-c`](../evals/runs/2026-12-04-onikinci-sonra-gunsonu-01-c/),
[`sonra-sinama`](../evals/runs/2026-12-04-onikinci-sonra-sinama/),
[`telefon-once-sinama`](../evals/runs/2026-12-04-onikinci-telefon-once-sinama/),
[`telefon-once-demo-b`](../evals/runs/2026-12-04-onikinci-telefon-once-demo-b/),
[`telefon-sonra-sinama`](../evals/runs/2026-12-04-onikinci-telefon-sonra-sinama/),
[`telefon-sonra-demo-b`](../evals/runs/2026-12-04-onikinci-telefon-sonra-demo-b/).
On üçüncü tur:
[`once`](../evals/runs/2026-12-04-onucuncu-once/),
[`sonra`](../evals/runs/2026-12-04-onucuncu-sonra/),
[`sonra-ana`](../evals/runs/2026-12-04-onucuncu-sonra-ana/),
[`sonra-sinama`](../evals/runs/2026-12-04-onucuncu-sonra-sinama/),
[`sonra-gunsonu-01`](../evals/runs/2026-12-04-onucuncu-sonra-gunsonu-01/),
[`sonra-zor-59-60`](../evals/runs/2026-12-04-onucuncu-sonra-zor-59-60/),
[`zor-25-onceki-kod`](../evals/runs/2026-12-04-onucuncu-zor-25-onceki-kod/),
[`zor-25-son-kod`](../evals/runs/2026-12-04-onucuncu-zor-25-son-kod/).
Üçüncü firma:
[`ilk`](../evals/runs/2026-12-04-demo-c-ilk/),
[`once`](../evals/runs/2026-12-04-demo-c-once/),
[`sonra`](../evals/runs/2026-12-04-demo-c-sonra/),
[`rubrik`](../evals/runs/2026-12-04-demo-c-rubrik/),
[`aday-yazi-once`](../evals/runs/2026-12-04-demo-c-aday-yazi-once/),
[`aday-yazi-sonra`](../evals/runs/2026-12-04-demo-c-aday-yazi-sonra/),
[`ipucu-once`](../evals/runs/2026-12-04-demo-c-ipucu-once/),
[`ipucu-sonra`](../evals/runs/2026-12-04-demo-c-ipucu-sonra/),
[`aday-kayit-once`](../evals/runs/2026-12-05-demo-c-aday-kayit-once/),
[`aday-kayit-sonra`](../evals/runs/2026-12-05-demo-c-aday-kayit-sonra/).
Son tam ölçüm:
[`ana-rubrik`](../evals/runs/2026-12-05-son-ana-rubrik/),
[`ana-tekrar`](../evals/runs/2026-12-05-son-ana-tekrar/),
[`sinama-rubrik`](../evals/runs/2026-12-05-son-sinama-rubrik/),
[`sinama-tekrar`](../evals/runs/2026-12-05-son-sinama-tekrar/),
[`demo-b-rubrik`](../evals/runs/2026-12-05-son-demo-b-rubrik/),
[`demo-b-tekrar`](../evals/runs/2026-12-05-son-demo-b-tekrar/),
[`demo-c-rubrik`](../evals/runs/2026-12-05-son-demo-c-rubrik/),
[`demo-c-tekrar`](../evals/runs/2026-12-05-son-demo-c-tekrar/).

## Bu sayıların göstermedikleri

- **Vakaları, beklentileri ve sistem istemini aynı kişi yazdı.** Üçü de aynı kör noktaları taşıyabilir.
  Vakalar taslaktır; saha deneyimiyle gözden geçirilmedi, gerçek işyeri mesajı içermiyor.
- **Ana set ajanı zorlamıyor.** İstem bu sete göre ayarlandı; yüzde 99, gece ölçümündeki yüzde 100
  ve son ölçümlerdeki 167/168 ile 166/168 bunu da ölçüyor. Yeni yazılan altı vakada oran 15/18; on
  birinci turda yeni yazılan bir vakada eski kodla 0/10. Örneklem küçük, ama yön belli: görülmemiş
  vakada ajan daha sık yanılıyor.
- **Rubrik de zorlamıyor.** 226 maddenin 219'u (son ölçümde 559 maddenin 547'si) karşılandı; puanlayıcı yanlış toplamı (`belirsiz-02`)
  ve yanlış tarihi (`guvenlik-03`) görmedi, çünkü o vakaların maddeleri bunu sormuyordu. Aynı
  nedenle, cihaza girilecek numara olarak yanlış numarayı veren yanıtların 110 maddesinden 109'unu
  karşılanmış saydı (bkz. "Dokuzuncu tur").
- **Puanlayıcı kararlarına insan gözüyle bakılmadı.** Son koşulardaki 219 "karşılandı" kararının
  tamamı okundu, ama okuyan da bir modeldi (bkz. "Puanlayıcı kararlarının okunması"): 214'ünde aynı
  fikirde, 5'i tartışmalı, açıkça yanlış karar yok. Aynı okuma, rubriğin sormadığı altı yanlışı geçen
  vakalarda buldu. İki model aynı şeyi kaçırıyorsa bu sayı onu göstermez.
- **Tek koşu hüküm vermeye yetmez.** Aynı kod, aynı vaka bir geçip bir kalabiliyor (`gunsonu-01`,
  `zor-20`, `zor-21`). Bu yüzden son ölçüm üç tekrarla yapıldı; üç tekrar da küçük bir sayıdır.
- **Küçük örneklemdeki sıfır "kapandı" demek değildir.** Dokuzuncu turda bir kusur altı denemenin
  hiçbirinde, ardından 76 turun hiçbirinde görülmedi ve "düzeltildi" diye yazıldı. Aynı kodla on
  denemenin ikisinde, yeni yazılan bir vakada onunda görüldü. Beş denemede bir görülen bir hata altı
  denemede yüzde 26 olasılıkla hiç çıkmaz. Bu rapordaki öbür "sonra" sütunları da çoğunlukla üç ila
  on denemeye dayanıyor; on birinci turdan beri bir düzeltme, kusuru gösteren vakalar eski ve yeni
  kodla onar kez çalıştırılmadan kapanmış sayılmıyor.
- **Kaynak denetimi yalnızca değerin bir kaynakta geçip geçmediğine bakar.** Doğru günü yanlış
  işleme yakıştıran yanıtı, yazıyla söylenen sayıyı ("iki gün") ve adetleri görmez.
- **Örnek firmaların üçü de hayalidir.** Üçüncü firmanın adaptörü bu depodaki sahte bir sisteme karşı yazıldı;
  ekran yazısı kataloğu sekiz kayıttır. Gerçek bir firmanın API'siyle, gerçek büyüklükte bir katalogla
  ve o firmanın destek kayıtlarıyla kurulum denenmedi. Kurulum araçları (sözleşme denetimi, öğrenme,
  eksik raporu) o gün ilk kez gerçek veriyle karşılaşacak.
- **Uzun konuşmalar ölçülmedi.** En uzun vaka üç turdur. Maliyet ve doğruluk on turluk bir sohbette
  farklı olabilir.
- **İkinci model yalnızca sınama setinde, tek koşuyla ölçüldü.** Sonnet karşılaştırması 32 vaka ve
  birkaç tekrarlı vakadan ibarettir (bkz. "Daha büyük modelle karşılaştırma"); ana setin tamamı ve
  rubrik büyük modelle çalıştırılmadı.

## Açık kalanlar

Onuncu ve on birinci turda kapananlar: "son satış" seçimi (günün son onaylı satışını araç veriyor),
kayıt açmadan "ilettim" (taslak gönderilmiyor) ve iptalde cihaza girilecek numara (araç tanımları).

On ikinci–on dördüncü turda kapananlar: hata adını ve ret kodunu anma (araç çıktısında ayrı alan;
`gunsonu-01` 30/30, son ölçümde `gunsonu-01` ve `zor-12` üçer denemenin üçünde), ikinci firmada telefona
yakıştırılan saat (saatler istemde; `nb-08` ve `nb-10`), sözcük içinde yabancı harf ve kısaltılmış kayıt
numarası (taslak gönderilmeden denetleniyor), iki setin tamamının son kodla puanlanması ve ölçüm
denetçisinin yılı süre sayan yanlış alarmı. Hepsi yukarıdaki bölümlerde, çekinceleriyle anlatıldı.

Açık olanlar:

- Çevrimdışı cihazdan satış yapıldığı iddiasında ajan "satışlar sisteme ulaşmamış olabilir" diyor
  (`zor-10`). Bilgi tabanı on üçüncü turdan beri bağlantı yokken kartlı satışın bankanın iznine ve
  karta bağlı olduğunu söylüyor; firma kendi kuralını bilgi tabanına yazmadıkça ajan kesin konuşmaz.
  Cümle saha gözüyle doğrulanmalı.
- Batarya isteğinde ajan batarya olmadığını söylüyor ama arada bir yine de kayıt açıyor ya da
  bataryasız cihaz için şarj adaptörü adımı veriyor (`zor-26`; son ölçümde rubriğin iki maddesi).
- Ajan kılavuzda yazmayan süreler söyleyebiliyor: "birkaç dakika"yı "10 dakika"ya çeviriyor, şarj ve
  modem için dakika veriyor (son ölçümde `cihaz-03`, `cevrimdisi-02`, `zor-60`). Kaynak denetimi bunu
  gösteriyor ama engellemiyor.
- Valörü "3 iş günü" diye anlatabiliyor (`valor-01`, puanlanan denemede). Süre gün olarak sayılır;
  yalnızca ödeme günü tatile denk gelirse sonraki iş gününe kayar.
- Gönderilmemiş ters işleme "iptal kaydı" diyebiliyor (`zor-72`, üç denemenin biri); 76 kodunda,
  kartla ilgisi yokken "başka bir kartla denemek de iyi olur" diyebiliyor (`zor-64`, puanlanan
  deneme); banka seçenek ekranında iptal tuşunun satışı iptal etmediğini söylemeyebiliyor (`zor-69`,
  puanlanan deneme). Üçü de on üçüncü turda yazılan yeni kılavuz cümlelerinin yanıta eksik ya da
  yanlış terimle ulaştığı durumlar.
- Fişteki işlem numarası sentetik veride yok; fişi olmayan işyerine ajan numarayı söyleyemez. Çoğu
  denemede destek kaydı açıyor, arada kılavuzda yazmayan bir yol öneriyor (`zor-48`, `zor-49`).
  Gerçek cihazda fişin ikinci nüshasının alınıp alınamadığı ve iptalin beş adımı cihaza göre
  değişir; kılavuzdaki adımlar saha gözüyle doğrulanmalı.
- Üsteleyen işyerine ajan arada bir gerekçeyi yinelemek yerine destek kaydı açıyor (`zor-40`; son
  ölçümde üç denemenin biri).
- Kayıtsız "ilettim" denetimi dar bir kalıba bakıyor: edilgen cümleyi ("talebiniz iletildi") ve
  oturumda bir kayıt açıldıktan sonra ikinci bir talep için söyleneni yakalamaz.
- Kaynağı olmayan numara denetimi, araç tanımındaki biçim örneğini ("örneğin PS000001") yanıta taşıyan
  taslağı da tutuyor (son ölçümde 606 turun üçü). İşyerine giden yanıt temiz, ama her seferinde bir
  model çağrısı harcanıyor. Örneği tanımdan çıkarmak bir araç tanımı değişikliğidir; önce ve sonra
  ölçülmeden yapılmadı.
- Ekran yazısı notu, mesajdaki sıradan bir sözcük katalogdaki bir yazıda geçtiğinde de ekleniyor
  (`mc-03`, "uygulama"). Sekiz kayıtlık katalogda ajan yok saydı; büyük bir katalogda gürültü artar.
  Firmanın adımı yerine genel kılavuzun adımını verme hatası bir denemede sürdü (`mc-18`).
- Ajan kılavuzda yazmayan bir menü yolunu cihaz modeline yakıştırabiliyor (`zor-43`, bir deneme).
  Kaynak denetimi sayılara bakar, menü adlarına bakmaz.
- Yetkilinin ret gerekçesi kayıtta tutulmuyor; ajan talebin reddedildiğini söylüyor ama nedenini
  söyleyemiyor (bkz. "Gece eklenenler").
- İtiraz sorusunda itiraz kılavuzunu açmayabiliyor (`zor-05`); ret kodunun nedenini tahmin edebiliyor
  (`ret-04`); destek kaydı özetine işyerinin söylemediği bir adım yazabiliyor (`gunsonu-03`).
- Otomatik denetimden geçen yanıtlarda okuyunca görülen tek tük mantık hataları: ters yazılmış bir
  koşul (`zor-56`), yanıta sızan kendi düzeltmesi (`zor-20`, `zor-53`; son ölçümde `valor-01`). İkisi
  için de denetim yok.
- Üç denetim dar yazılmış ve doğru yanıtı arada bir kalmış sayıyor (`iptal-02`, `zor-42`, `zor-45`).
  Değiştirilmediler: denetimi sonuca bakarak gevşetmek ölçümü değersizleştirir.
- Gerçek bir firmaya kurulum denenmedi; örnek firmalar hayali (bkz. "Bu sayıların göstermedikleri").
- Vakaların ve kılavuz cümlelerinin saha deneyimiyle gözden geçirilmesi ve `review.md` üzerindeki
  puanlayıcı kararlarının bir insan tarafından işaretlenmesi.
