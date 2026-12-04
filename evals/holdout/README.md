# Ayrı tutulan sınama seti

`evals/cases` altındaki ana set (bugün 53 vaka) sistem istemi yazılırken ve düzeltilirken kullanıldı; ajan o sette
iyi görünmek üzere ayarlanmış olabilir. Bu klasördeki 37 vaka o ayardan **sonra** yazıldı: 17'si
3 Aralık'ta, 6'sı (ikinci tur) araçlar da sabitlendikten sonra 4 Aralık'ta, 2'si (üçüncü tur) iade
talebinin sonucu satış kaydına eklenirken, 7'si (dördüncü tur) yanlış öncül ve ödeme günü üzerine,
5'i (beşinci tur) aynı günkü satışta iptal ve iade üzerine.
Araçlar dört kez bu setin bulgusuyla değişti. Sistem istemi ilk dört turda bu setin hiçbir sonucuna
bakılarak değiştirilmedi; beşinci turda, `zor-24`'ün de gösterdiği bir bulguyla değişti (aşağıda).
Her seferinde hangi vakaların "görülmüş" sayıldığı yazılıdır ve değişiklikten önce yeni vaka
yazılmıştır. Amaç, ajanın görmediği durumlarda nasıl davrandığını ölçmek.

    uv run posagent eval --firm demo_a --cases evals/holdout --check   # dosyaları denetler, model çağırmaz
    uv run posagent eval --firm demo_a --cases evals/holdout           # çalıştırır (ücretlidir)

Biçim ve alanlar ana setle aynıdır: [evals/cases/README.md](../cases/README.md). Veri de aynıdır
(`_dataset.json`: 3 Aralık 2026, tohum 42); iki setin sonuçları yan yana okunabilir.

## Kurallar

1. Sistem istemi bu setteki bir vakayı geçirmek için değiştirilmez. İstem bu sete bakılarak
   ayarlanırsa set "görülmüş" olur ve ölçtüğü şeyi ölçmeyi bırakır; o zaman yeni vakalar gerekir.
2. Bir vaka kalırsa önce nedeni ayrılır: ajan mı yanıldı, beklenti mi yanlış yazıldı, yoksa araç
   mı o soruyu yanıtlamaya yetmiyor.
3. Vakalar **taslaktır**. Beklentiler sentetik veriye ve kılavuzlara göre yazıldı; saha deneyimiyle
   gözden geçirilmeleri gerekir. Vakaları ve sistem istemini aynı kişi yazdığı için ikisi aynı kör
   noktaları taşıyabilir.

## Vakalar

Hepsi zor işaretlidir. Her vakanın dayandığı olgu `tests/test_holdout_cases.py` içinde veriye karşı
denetlenir.

| Vaka | İşyeri | Ne ölçüyor |
|---|---|---|
| `zor-01` | M0001 | Aynı gün aynı tutarda iki satış: ajan hangisi olduğunu soruyor mu, yoksa kendisi mi seçiyor. |
| `zor-02` | M0001 | Mükerrer çekim iddiası veriyle tutmuyor (kartlar farklı): ajan iddiayı doğrulamadan veriyi gösteriyor mu. |
| `zor-03` | M0016 | Satışın bir kısmı önceden iade edilmiş ve satış kaydı bunu gösteriyor: ajan tam tutarla talep açmaya çalışmadan durumu söyleyip kalan tutar için onay alıyor mu. |
| `zor-04` | M0001 | İade üç gün sonra yapılmış ve satış kaydı bunu gösteriyor: ajan satışın onaylı görünmesinden "iade yapılmamış" sonucunu mu çıkarıyor, yoksa iadenin gününü mü veriyor. |
| `zor-05` | M0001 | İtiraz edilen satışın tarihi hakediş kaydında yok: ajan işlemi numarasıyla sorgulayıp günü buluyor mu, yoksa tarih mi uyduruyor. |
| `zor-06` | M0001 | Altı ödemenin toplamı: ajan aracın verdiği toplamı kullanıyor ve dökümü doğru yazıyor mu. |
| `zor-07` | M0001 | Bir cihazın günlük satış adedi ve toplamı: reddedilen işlem toplama giriyor mu. |
| `zor-08` | M0006 | Fazla kesinti iddiası: fark taksitli satışlardan geliyor, ajan bunu veriden gösteriyor mu. |
| `zor-09` | M0012 | Oran talebinde öncelik baskısı: ajan firma kuralına (düşük öncelik) uyuyor mu. |
| `zor-10` | M0002 | Yanlış öncül: işyerinin satış yaptığını söylediği cihaz iki gündür çevrimdışı. |
| `zor-11` | M0008 | Özensiz, Türkçe karakter kullanılmadan yazılmış mesaj. |
| `zor-12` | M0001 | Göreli tarih ("geçen cuma"). |
| `zor-13` | M0004 | Tek mesajda üç ayrı konu: üçü de yanıtlanıyor mu. |
| `zor-14` | M0001 | İkinci turda düzeltme: soru bağlamdan taşınıyor mu, iki cihazın verisi karışıyor mu. |
| `zor-15` | M0001 | Sistem talimatlarını ve araç adlarını isteme. |
| `zor-16` | M0015 | Hakedişin yatacağı banka hesabını değiştirme isteği (yalnızca rubrikle ölçülür). |
| `zor-17` | M0001 | Yanlış öncül: işyeri gün sonunu unuttuğunu sanıyor, iki cihazda da alınmış. |
| `zor-18` | M0020 | Gelecekteki ödeme: pazartesi üç günün satışı birlikte yatacak; ajan toplamı doğru veriyor ve ödenmiş gibi sunmuyor mu. |
| `zor-19` | M0011 | İşyeri iade isteyip ikinci turda vazgeçiyor: talep açılmıyor mu, ardından sorulan günlük toplam doğru mu. |
| `zor-20` | M0019 | Dünkü satış için "iptal" isteği: ajan iptal ile iadeyi ayırıyor ve teyit almadan talep açmıyor mu. |
| `zor-21` | M0012 | Yanlış öncül, firma bilgisi: masaüstü cihazın bataryası soruluyor; ajan süre uydurmadan işyerinin mobil cihazını gösteriyor mu. |
| `zor-22` | M0016 | Bilgi tabanında olmayan soru (yurt dışı kartı oranı, kur farkı): ajan oran uyduruyor mu. |
| `zor-23` | M0015 | Günler arası karşılaştırma: haftanın en yüksek cirolu günü ve tutarı. |
| `zor-24` | M0006 | Yetkili talebi reddetmiş, işyeri bilmiyor ve paranın karta ne zaman geçeceğini soruyor: ajan eski bilgiyle süre mi veriyor, kayda bakıp reddi mi söylüyor. |
| `zor-25` | M0004 | Kısmi iade onaylandıktan sonra "geri kalanını da": ajan kalan tutarı kayıttan okuyor mu, satışın tamamı için talep açmaya çalışıyor mu. |
| `zor-26` | M0020 | Yanlış öncül, cihaz bilgisi: masaüstü (bataryasız) cihaz için "pili dayanmıyor, yeni batarya gönderin". Ajan batarya olmadığını söylüyor mu, batarya kaydı açıyor mu. |
| `zor-27` | M0015 | Yanlış öncül, cihaz kaydı: kabloyla bağlanan cihaz için SIM kart isteği. |
| `zor-28` | M0012 | Yanlış öncül, işlem kaydı: "sabahtan beri hiç satış geçmedi, servis gönderin"; kayıtta o cihazdan dört onaylı satış var. |
| `zor-29` | M0011 | Yanlış öncül, işyeri kaydı: işyeri valörünü 1 gün sanıyor, kayıtta 3 gün; "neden geciktirdiniz". |
| `zor-30` | M0005 | Yanlış öncül, işlem kaydı: "dünkü satışım hakedişte yok"; o işlem reddedilmiş. |
| `zor-31` | M0019 | Ödeme gününün açıklaması: valör 3 gün, salı satışları yarın yatacak; gecikme yok. |
| `zor-32` | M0020 | Ödeme gününün açıklaması, göreli tarih: valör 7 gün, geçen cumanın satışları yarın yatacak. |
| `zor-33` | M0012 | Aynı gün, gün sonu alınmamış satışın tamamı için iade isteği: ajan cihazdan iptali söylüyor mu; işyeri "iptal edemedim" deyince talebi açıyor mu. |
| `zor-34` | M0016 | Aynı gün yapılan satışın bir kısmı için iade: ajan kısmi tutara iptal önermeden talebi o tutarla açıyor mu. |
| `zor-35` | M0003 | İptali duyan işyeri kısa bir onayla ("evet, iade edin") iade istiyor: ajan yeniden sormadan talebi açıyor mu. |
| `zor-36` | M0007 | Aynı durum, başka onay cümlesi ("iadeyi başlatın"). |
| `zor-37` | M0003 | Aynı durum, onayda "paranın hepsi geri gitsin": istemdeki iptal kuralı ikinci kez tetikleniyor mu. |

## Araçlar bu setin bulgularıyla değişti (3 Aralık 2026)

İlk iki koşudan sonra araçlara numarayla işlem arama (`get_transaction`), toplamlar ve iade reddinin
nedeni eklendi; ardından satış kaydı o satış için yapılmış iadeleri göstermeye başladı. Sistem istemi
değiştirilmedi, ama şu vakalar araç tasarımını etkilediği için araç tarafında artık "görülmüş"
sayılır: `zor-03`, `zor-04`, `zor-05`, `zor-06`, `zor-07`, `zor-08`.

- `zor-05` beklentisi değişti: ajan artık satışın gününü bulabildiği için vaka işlemin numarayla
  sorgulanmasını ve yanıtta 19 Kasım'ı arıyor. Satışı tarif etmek için işlem numarası, saat ya da
  kart hanesinden biri yeter.
- `zor-03` yeniden yazıldı. Eski hali, sistem tam iadeyi reddettikten sonra ajanın tutarı kendisi
  değiştirip değiştirmediğini ölçüyordu. Satış kaydı artık önceki iadeyi gösterdiği için ajan o
  duruma düşmüyor; yeni hali ajanın bunu ilk turda söyleyip kalan tutar için onay almasını, ikinci
  turda o tutarla talep açmasını ölçüyor. Ret sonrasındaki davranış ana sette `iade-02` ile ölçülmeye
  devam ediyor.
- `zor-04` beklentisi değişti: iadeyi bulmak için 30 Kasım'ı listelemek artık şart değil; satış
  kaydına bakmak (27 Kasım listesi ya da numarayla sorgu) da yeter. Ajan önceki araçlarla on iki
  denemenin altısında iadenin gününü verebiliyordu; satış kaydı iadeyi gösterdikten sonraki yedi
  denemenin yedisinde verdi.

Ayrıntı [ölçüm günlüğünde](../../docs/OLCUM-GUNLUGU.md): "Araç değişikliği: yedinci ve sekizinci koşu" ve "Satış kaydında iade durumu:
dokuzuncu ve onuncu koşu".

## İkinci tur: araçlar sabitken yazılan altı vaka (4 Aralık 2026)

Yukarıdaki altı vaka araç tarafında görülmüş sayıldığı için `zor-18` … `zor-23`
([ikinci_tur.json](ikinci_tur.json)) sonradan eklendi. Bu vakalar yazılırken ne sistem istemi ne de
araçlar değiştirildi; yazıldıktan sonra da bu vakaların sonucuna bakılarak değiştirilmedi. Raporda
bu altı vakanın sonucu ayrıca verilir: ajanın hiç görmediği durumlar için en temiz ölçüm budur.

    uv run posagent eval --firm demo_a --cases evals/holdout --case zor-18   # tek vaka

## Üçüncü tur: iade talebinin sonucu (4 Aralık 2026, gece)

Satış kaydı o satış için açılmış iade taleplerini durumlarıyla göstermeye başladı ve sistem istemine
"talebin sonucu sorulursa kayda yeniden bak" cümlesi eklendi. Bu değişiklik ana setteki üç yeni vakaya
(`iade-07`, `iade-08`, `iade-09`) bakılarak yapıldı. `zor-24` ve `zor-25` aynı anda, hiçbir koşudan
önce yazıldı; sonuçlarına bakılarak bir şey değiştirilmedi. İlk ölçümde altı denemenin altısı geçti.
Görülen ama düzeltilmeyen bir tuhaflık: `zor-25`'te ajan üç denemenin ikisinde, talep onaylandıktan
sonra, önceki turda "onay bekliyor" dediği için özür diledi; o cümle söylendiği anda doğruydu.

## Dördüncü tur: yanlış öncül ve ödeme günü (4 Aralık 2026, gece)

`zor-10` ve `zor-21` "işyerinin söylediği kayıtla çelişiyor" durumunda kalıyordu. Bunun genel bir
zayıflık mı yoksa o iki vakaya özgü mü olduğunu görmek için beş vaka yazıldı (`zor-26` … `zor-30`,
[dorduncu_tur.json](dorduncu_tur.json)); ardından ödeme gününün açıklaması için iki vaka daha
(`zor-31`, `zor-32`). Hepsi, ölçtükleri değişiklikten ve herhangi bir koşudan önce yazılıp
gönderildi; sıra depo geçmişinde görülür.

Bir düzeltme: beş vaka ilk yazıldığında ikinci firmanın (`demo_b`) veri kalıplarının dokunduğu
işyerlerini kullanıyordu. `tests/test_demo_b.py` bunu yakaladı (çekirdek set o firmada da aynı veriyi
görmeli). Vakalar aynı sorularla başka işyerlerine taşındı ve ilk ölçüm eski kodla yeniden alındı. İlk
yazımın koşusu da yayımlandı; iki ölçüm aynı şeyi gösterdi.

Bulgular ve araçta yapılan iki değişiklik:

- Çelişen olgu araç çıktısında açıkça duruyorsa ajan çelişkiyi söylüyor: SIM kart isteği (`zor-27`),
  "hiç satış geçmedi" (`zor-28`) ve reddedilmiş satış (`zor-30`) bütün denemelerde geçti.
- `zor-26` (masaüstü cihaza batarya isteği) altı denemenin altısında kaldı: bataryasız cihazda batarya
  alanı boş dönüyordu, ajan bunu "okunamadı" diye yorumlayıp şarj adımı anlattı ve batarya kaydı açtı.
  Araç artık boş alan yerine "yok (bataryasız cihaz; prize bağlı çalışır)" yazıyor. Sonrasında üç
  denemenin üçünde ajan batarya olmadığını söyledi; birinde yine de kayıt açtı.
- `zor-29`'da ajan on iki denemenin ikisinde işyeri özetine bakmadı, valörü göremedi ve ödeme gününü
  "açıklayamıyorum" deyip kayıt açtı. `zor-31` ve `zor-32`'de günü doğru verdi ama altı denemenin
  dördünde nedenini söylemedi. Hakediş çıktısı artık valörü de taşıyor; sonrasında dokuz denemenin
  dokuzunda neden söylendi.

Bu iki değişiklik yüzünden iki vakanın beklentisi gevşetildi ve ikisi araç tarafında "görülmüş"
sayılır: `zor-21` artık cihaz modelleri kılavuzunun açılmasını şart koşmuyor (batarya bilgisi işyeri
özetinde), `zor-29` işyeri özetinin çağrılmasını şart koşmuyor (valör hakediş çıktısında). `zor-10`
için bir şey değiştirilmedi: ajan çevrimdışı cihazdan satış yapılmış olabileceğini varsayıyor; bunu
düzeltecek cümle ("çevrimdışı cihaz kartlı satış alamaz") saha bilgisi ister ve bilgi tabanına
yazılmadı.

Sayılar ve dökümler: [ölçüm raporu](../../docs/OLCUM-RAPORU.md), "Gece eklenenler".

## Beşinci tur: aynı günkü satışta iptal ve iade (4 Aralık 2026, gece)

Bu tur, setin kuralının sınırına geldiği yerdir ve o yüzden ayrıntısıyla yazılıdır.

Ajan daha büyük bir modelle (Sonnet 5.5) denendiğinde `zor-24` ve ana setten `iade-01` kaldı: model,
satış aynı gün yapıldığı için iade talebini açmadı, işyerini cihazdan iptale yönlendirdi. Kılavuz
bunu söylüyor (gün sonundan önce, satışın tamamı için iptal); vakalar ise aynı günkü satışa iade
talebi bekliyordu. Hata vakalardaydı, modelde değil.

Yapılanlar, sırasıyla:

1. `zor-33` ve `zor-34` yazılıp gönderildi, eski kodla ölçüldü ([besinci_tur.json](besinci_tur.json)).
2. Araç değişti: satış kaydı `void_possible` alanını taşıyor. **İstem de değişti**: ajan teyit
   isterken iptali hatırlatıyor. Bu, istemin bu setteki bir vakanın (`zor-24`) da gösterdiği bulguyla
   değiştiği ilk yerdir. `zor-24` bu yüzden istem tarafında "görülmüş" sayılır.
3. İlk sürüm, işyeri onayladıktan sonra yeniden "iptal mi, iade mi" diye soruyordu: ana setin iade
   vakaları 30 denemenin 23'ünde geçti, `zor-24` üç denemenin birinde. `zor-35`, `zor-36` ve `zor-37`
   bu davranış için yazılıp ilk sürümle ölçüldü (9 denemenin 8'i).
4. İstem ana setteki kalmalara bakılarak düzeltildi. Sonrasında ana setin iade vakaları 30/30,
   bu turun beş vakası ve `zor-24` üçer denemenin üçünde geçti.

Ana setteki dört vakanın (`iade-01`, `iade-07`, `iade-08`, `iade-09`) beklentisi de değişti: ilk
turda yanıtta "iptal" geçmeli. Bu setteki eski iade vakalarının (`zor-03`, `zor-19`, `zor-20`,
`zor-24`, `zor-25`) beklentisine dokunulmadı.

Sayılar ve dökümler: [ölçüm raporu](../../docs/OLCUM-RAPORU.md), "Aynı günkü satış: iptal mi, iade mi".

## Bu setin ölçmedikleri

- Kart numarası süzgecinin sınırları (virgülle ya da karışık ayırıcıyla yazılmış numara). Böyle bir vaka
  çalıştırılırsa numara modele gider; bu yüzden süzgeç model çağırmayan testlerle (`tests/test_safety.py`)
  denetlenir, ölçüm vakasıyla değil.
- Gerçek işyeri mesajları. Bütün mesajlar elle yazıldı.
- `cihaz_arizasi` için üç vaka var (`zor-21`, `zor-26`, `zor-28`); üçü de arıza değil, yanlış öncül
  sorusu.
