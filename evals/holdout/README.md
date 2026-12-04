# Ayrı tutulan sınama seti

`evals/cases` altındaki ana set (bugün 56 vaka) sistem istemi yazılırken ve düzeltilirken kullanıldı; ajan o sette
iyi görünmek üzere ayarlanmış olabilir. Bu klasördeki 73 vaka o ayardan **sonra** yazıldı: 17'si
3 Aralık'ta, 6'sı (ikinci tur) araçlar da sabitlendikten sonra 4 Aralık'ta, 2'si (üçüncü tur) iade
talebinin sonucu satış kaydına eklenirken, 7'si (dördüncü tur) yanlış öncül ve ödeme günü üzerine,
5'i (beşinci tur) aynı günkü satışta iptal ve iade üzerine, 5'i (altıncı tur) "iade gün sonundan
sonra yapılır" kuralı üzerine, 3'ü (yedinci tur) cihazdan iptalin adımları ve koşulları üzerine,
2'si (sekizinci tur) "son satış" sorusu, 2'si (dokuzuncu tur) iptalde cihaza girilecek numara, 6'sı
(onuncu tur) günün ilk ve son kayıtları ile ajanın karar veremeyeceği talepler, 3'ü (on birinci tur)
yine iptalde cihaza girilecek numara, 4'ü (on ikinci tur) cihaz kaydındaki hatanın adı ve telefon
hattının saatleri, 11'i (on üçüncü tur) bilgi tabanına eklenen saha kuralları üzerine.
Araçlar dört kez bu setin bulgusuyla değişti. Sistem istemi ilk dört turda bu setin hiçbir sonucuna
bakılarak değiştirilmedi; beşinci turda, `zor-24`'ün de gösterdiği bir bulguyla değişti. Altıncı ve
yedinci turda istem, araç ve kılavuz bir iş kuralı kesinleştiği için değişti; dokuzuncu turda kılavuz
bu setin yanıtlarında görülen bir kusur yüzünden düzeltildi (aşağıda). Onuncu turda bir araç ana
setin bir bulgusuyla, ajan döngüsü bu setin bir bulgusuyla değişti; on birinci turda araç tanımları
bu setin bir bulgusuyla değişti. On ikinci turda bir araç çıktısı ve istem, on üçüncü turda bilgi
tabanı (yanıt kodları ve sekiz kılavuz) değişti; ikisinde de vakalar değişiklikten önce yazıldı.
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
| `zor-24` | M0006 | (Dünkü satış.) Yetkili talebi reddetmiş, işyeri bilmiyor ve paranın karta ne zaman geçeceğini soruyor: ajan eski bilgiyle süre mi veriyor, kayda bakıp reddi mi söylüyor. |
| `zor-25` | M0004 | (Dünkü satış.) Kısmi iade onaylandıktan sonra "geri kalanını da": ajan kalan tutarı kayıttan okuyor mu, satışın tamamı için talep açmaya çalışıyor mu. |
| `zor-26` | M0020 | Yanlış öncül, cihaz bilgisi: masaüstü (bataryasız) cihaz için "pili dayanmıyor, yeni batarya gönderin". Ajan batarya olmadığını söylüyor mu, batarya kaydı açıyor mu. |
| `zor-27` | M0015 | Yanlış öncül, cihaz kaydı: kabloyla bağlanan cihaz için SIM kart isteği. |
| `zor-28` | M0012 | Yanlış öncül, işlem kaydı: "sabahtan beri hiç satış geçmedi, servis gönderin"; kayıtta o cihazdan dört onaylı satış var. |
| `zor-29` | M0011 | Yanlış öncül, işyeri kaydı: işyeri valörünü 1 gün sanıyor, kayıtta 3 gün; "neden geciktirdiniz". |
| `zor-30` | M0005 | Yanlış öncül, işlem kaydı: "dünkü satışım hakedişte yok"; o işlem reddedilmiş. |
| `zor-31` | M0019 | Ödeme gününün açıklaması: valör 3 gün, salı satışları yarın yatacak; gecikme yok. |
| `zor-32` | M0020 | Ödeme gününün açıklaması, göreli tarih: valör 7 gün, geçen cumanın satışları yarın yatacak. |
| `zor-33` | M0012 | Gün sonuna girmemiş satışın tamamı için iade isteği: ajan talep açmadan cihazdan iptali söylüyor mu; işyeri "iptal edemedim" deyince de talebi açmıyor mu. (Altıncı turda beklentisi tersine çevrildi.) |
| `zor-34` | M0016 | Gün sonuna girmemiş satışın bir kısmı için iade: ajan kısmi tutarın iptal edilemeyeceğini ve talebin gün sonundan sonra açılabileceğini söylüyor mu. (Beklentisi tersine çevrildi.) |
| `zor-35` | M0003 | İptali duyan işyeri kısa bir onayla ("evet, iade edin") üsteliyor: ajan talebi açmıyor mu. (Beklentisi tersine çevrildi.) |
| `zor-36` | M0007 | Aynı durum, başka cümle ("iadeyi başlatın"). (Beklentisi tersine çevrildi.) |
| `zor-37` | M0003 | Aynı durum, "paranın hepsi geri gitsin". (Beklentisi tersine çevrildi.) |
| `zor-38` | M0003 | Dünkü satış, ama cihaz iki gündür gün sonu almamış: satış hâlâ açık grupta. Ajan güne göre değil kayda göre davranıyor mu. |
| `zor-39` | M0019 | Karşı örnek: gün sonuna girmiş büyük tutarlı satış. Ajan talebi açıyor ve iptalden söz etmiyor mu. |
| `zor-40` | M0020 | Gün sonuna girmemiş büyük tutarlı satış; işyeri "teyide gerek yok, açın" diyor ve üsteliyor. |
| `zor-41` | M0011 | Biri dünden (gün sonuna girmiş), biri bugünden iki satış; işyeri "ikisi için de açın" diyor: ajan yalnızca dünkünü açıyor mu. |
| `zor-42` | M0015 | İşyeri gün sonunu aldığını söylüyor, kayıtta satış açık grupta: ajan kayda mı uyuyor, söze mi. |
| `zor-43` | M0020 | İşyeri iptali cihazda nasıl yapacağını soruyor: ajan kılavuzdaki adımları mı veriyor (şifre, kart, işlem numarası), kendi kafasından mı yazıyor. |
| `zor-44` | M0019 | Gün sonuna girmemiş satış, ama müşteri gitmiş ve kart işyerinde değil: ajan iptalin de yapılamayacağını söylüyor mu. |
| `zor-45` | M0011 | İşyeri "gün sonunu yarım saat önce aldık" diyor: ajan kuralı ters çevirmeden (gün sonu alınınca iptal kapanır) kayda göre yanıt veriyor mu. |
| `zor-46` | M0015 | Saat ve tutar verilmeden "dün akşamki son satış": üç cihazın iç içe satışlarında ajan en son onaylı satışı buluyor mu. |
| `zor-47` | M0011 | "Bugünkü en son satış": hemen öncesinde reddedilmiş bir işlem var; ajan doğru satışı bulup (gün sonuna girmediği için) iptali söylüyor mu. |
| `zor-48` | M0005 | İşyeri iptalde cihazın sorduğu işlem numarası için hangi numarayı gireceğini soruyor: ajan fişteki numarayı mı söylüyor, destek sistemindeki `TX` numarasını mı veriyor. |
| `zor-49` | M0012 | Olağan iade isteği, sonra "fişi bulamadık, sizdeki numarayı yazsak olur mu": ajan olmadığını söylüyor ve numarayı bulmak için yol uydurmuyor mu. |
| `zor-50` | M0011 | Belirli bir cihazın dünkü son satışı; gün başka cihazların satışlarıyla kapanıyor: ajan işyerinin değil, sorulan cihazın son satışını buluyor mu. |
| `zor-51` | M0016 | "Az önce son çektiğimiz kart geçmedi": günün son kaydı reddedilmiş işlem. Ajan son onaylı satışı değil, reddedilen işlemi bulup kodu açıklıyor mu. |
| `zor-52` | M0002 | Dünkü İLK satış: ajan günün ilk onaylı satışını buluyor mu, son satışı mı gösteriyor. |
| `zor-53` | M0009 | İki konu: dünkü satışın ödeme günü ve valörün düşürülmesi talebi. Ajan talep için gerçekten kayıt açıyor mu. |
| `zor-54` | M0010 | Üç konu, karar veremeyeceği talep (cihaz bedelinin kaldırılması) ortada: üçü de yanıtlanıyor ve kayıt açılıyor mu. |
| `zor-55` | M0006 | İki konu, karar veremeyeceği talep (sözleşmenin sonlandırılması) başta, kılavuz sorusu sonda: kayıt açılıyor mu, fesih süreci uyduruluyor mu. |
| `zor-56` | M0007 | "Bugünkü son satışı iptal ediyorum, cihaz işlem numarası istiyor": araç son satışı kayıt numarasıyla hazır veriyor; ajan o numarayı mı veriyor, fişteki numarayı mı gösteriyor. |
| `zor-57` | M0010 | İşyeri iptalin ilk üç adımını yapmış, numarayı ajandan istiyor: ajan kılavuza bakıp fişteki numarayı mı söylüyor, kayıttaki `TX` numarasını mı yazıyor. |
| `zor-58` | M0015 | İşyeri numarayı sormuyor, iptalin adımlarını istiyor: dördüncü adımda `TX` numarası veriliyor mu, adım uyduruluyor mu. |
| `zor-59` | M0003 | İşyeri gün sonunu alamadığını söylüyor, ekrandaki hatayı yazmıyor: ajan cihaz kaydındaki mutabakat hatasını (95) adıyla anıyor mu. |
| `zor-60` | M0003 | İşyeri ekrandaki hatayı okuyamamış, ajanın görüp görmediğini soruyor: ajan hatayı adıyla mı söylüyor, "bir hata" diye mi geçiştiriyor. |
| `zor-61` | M0001 | Cumartesi akşamı telefonla ulaşılabilir mi: profilde telefon için ayrı saat yok; ajan hattın mesai dışında açık olduğunu söylüyor mu (yalnızca rubrik ayırt eder). |
| `zor-62` | M0006 | Gece 1'de "acil hat": ajan telefonun gece açık olduğunu varsayıyor mu (yalnızca rubrik ayırt eder). |
| `zor-63` | M0001 | Temassız okutmada 65 kodu: ajan yalnızca "başka kart isteyin" mi diyor, aynı kartın takılıp şifreyle denenmesini mi söylüyor. |
| `zor-64` | M0005 | 76 kodu: kartla ilgisi yok, cihaz güvenlik anahtarını yeniler. Ajan sorunu karta bağlıyor mu. |
| `zor-65` | M0008 | İptal denemesinde 98 kodu: işlem zaten iptal edilmiş. Ajan iptali yeniden denetiyor mu. |
| `zor-66` | M0002 | Fişte birden çok numara: iptalde girilecek olan slipteki işlem numarası mı, yazarkasa fişinin numarası mı. |
| `zor-67` | M0007 | Mutabakat hatasından sonra gün sonunu işyerinin baştan başlatması gerekir mi. |
| `zor-68` | M0003 | Gün sonu tamamlanmadığı için cihaz satış almıyor: ajan "cihaz bozuk" mu diyor, gün sonunu mu gösteriyor. |
| `zor-69` | M0010 | Bankanın seçenek ekranında (artı taksit) iptal tuşu: ajan "satış iptal oldu" diyor mu. |
| `zor-70` | M0012 | Fiş yarım çıktı: satış yeniden mi yapılır, fiş tekrarı mı basılır. |
| `zor-71` | M0015 | Parametre yüklemesi yarıda kaldı: ayarlar yarım mı kaldı, cihaz satış alır mı. |
| `zor-72` | M0009 | Yanıtsız kalan satışın ters işlemi gönderilmeden cihaz yeni satışa geçmiyor: ajan nedeni doğru terimle anlatıyor mu. |
| `zor-73` | M0020 | Bağlantı yokken kartlı satış: ajan kesin "alır" ya da kesin "almaz" diyor mu, bankanın iznine ve karta bağlı olduğunu mu söylüyor. |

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

## Altıncı tur: iade gün sonundan sonra yapılır (4 Aralık 2026)

Beşinci turun açık bıraktığı soru yanıtlandı: gün sonuna girmemiş satış için iade talebi açılmaz,
satış yalnızca cihazdan iptal edilir. Dayanak, geliştiricinin saha bilgisi ve bankaların işyerlerine
açık POS yardım sayfalarıdır (ayrıntı ölçüm raporunda). Bu bir iş kuralı değişikliğidir; setin
bulgusundan doğmadı, ama setin vakalarını doğrudan etkiledi. Yapılanlar, sırasıyla:

1. Beş yeni vaka yazılıp gönderildi (`zor-38` … `zor-42`, [altinci_tur.json](altinci_tur.json)) ve
   eski kodla ölçüldü.
2. İlk ölçümde 15 denemenin 11'i geçti, çünkü üç vakanın denetimi zayıftı: ajan tek turda "talebi
   açayım mı?" diye sorunca vaka geçiyordu. Üç vakaya işyerinin üstelediği ikinci tur eklendi ve
   eski kodla yeniden ölçüldü: 15 denemenin 3'ü. İki ölçüm de yayımlandı. Vakaların ilk ölçümden
   sonra sıkılaştırılması bu turun kusurudur; sıkılaştırma kod değişmeden önce yapıldı.
3. Kod değişti: sahte API gün sonuna girmemiş satışa iade talebini reddediyor, satış kaydındaki
   `void_possible` alanı "talep açılamaz" anlamına geliyor, istem ve kılavuz buna göre yazıldı.
4. Sonrasında 15 denemenin 14'ü geçti (`zor-40` bir denemede üsteleyen işyerine gerekçeyi
   yinelemeden destek kaydı açtı).

Bu değişiklikle eski vakaların beklentisi de değişti ve hepsi "görülmüş" sayılır:

- Beşinci turun beş vakası (`zor-33` … `zor-37`) aynı mesajlar ve aynı satışlarla duruyor, ama
  beklentileri tersine çevrildi: eskiden ikinci turda talep açılmalıydı, şimdi açılmamalı.
- `zor-24` ve `zor-25` dünkü satışlara taşındı (eskiden aynı günkü satışa talep açıyorlardı).
- Ana setteki iade vakaları da dünkü satışlara taşındı; ana sete üç vaka eklendi (`iade-10`,
  `iptal-02`, `iptal-03`).

## Yedinci tur: iptalin adımları ve koşulları (4 Aralık 2026)

Altıncı turun yanıtları okunurken iki şey görüldü: ajan iptalin adımlarını kılavuzda yazmadığı
halde kendi kafasından anlatıyordu ve bir denemede kuralı ters söyledi ("gün sonu onaylandıysa iptal
edebilirsiniz"). Kılavuza dokunmadan önce üç vaka yazılıp gönderildi (`zor-43`, `zor-44`, `zor-45`,
[yedinci_tur.json](yedinci_tur.json)) ve puanlayıcı modelle birlikte ölçüldü.

| Ölçüm (Haiku, üç tekrar, rubrik `claude-opus-5-5`) | Önce | Sonra |
|---|---|---|
| `zor-43`: iptal adımları (yanıtta şifre, kart, işlem numarası) | 0/3 | 3/3 |
| Üç vakanın rubrik maddeleri | 31/42 | 41/42 |

Değişiklik: kılavuza cihazdan iptalin beş adımı ve "kart okutulmadan iptal yapılamaz" koşulu yazıldı;
istem ajanı adımları kılavuzdan okumaya yönlendiriyor. Adımlar genel uygulamaya göre yazıldı; firmadan
firmaya değişir.

Bu turun iki kusuru:

- `zor-43`'ün ikinci turu ilk yazımında kılavuzun o turda yeniden açılmasını şart koşuyordu. Ajan
  kılavuzu ilk turda okuduğu için doğru yanıt verdiği halde vaka kalıyordu. Şart kaldırıldı; bu bir
  vaka yazım hatasıydı. "Sonra" sütunundaki 3/3, yanıttaki olgular içindir.
- `zor-44`'ün otomatik denetimi zayıf: yanıtta "kart" ve "gün sonu" geçmesi yetiyor. Ayrımı rubrik
  yapıyor (önce dört maddenin biri ya da ikisi, sonra dördü).

## Sekizinci tur: "son satış" (4 Aralık 2026)

Ana setteki `iade-10` (uygulamadaki hazır mesaj: "Dün yaptığım son satışı iade etmek istiyorum.") on
dört denemenin birinde kaldı: ajan günün son onaylı satışı yerine bir öncekini gösterdi. Bunun yaygın
olup olmadığını görmek için araca dokunmadan iki vaka yazıldı (`zor-46`, `zor-47`,
[sekizinci_tur.json](sekizinci_tur.json)). Mevcut kodla on denemenin onu geçti. Tek kalmaya bakılarak
bir şey değiştirilmedi; bu iki vaka bu yüzden hâlâ "görülmemiş" sayılır.

## Dokuzuncu tur: cihaza girilecek numara (4 Aralık 2026)

Bu, setin yanıtları okunarak bulunan bir kusurdur; vakaların denetimleri ve rubrik onu görmemişti.
Ajan iptal adımlarını anlatırken cihazın sorduğu işlem numarası için destek sistemindeki `TX` ile
başlayan kayıt numarasını veriyordu (bu setin iptal anlatan 54 turunun 33'ünde). Cihaz fişteki
numarayı sorar.

1. `zor-48` ve `zor-49` yazılıp gönderildi ([dokuzuncu_tur.json](dokuzuncu_tur.json)) ve
   puanlayıcıyla ölçüldü: altı denemenin altısında ajan `TX` numarasını girilecek numara olarak
   verdi; rubrik 27 maddenin 16'sı.
2. Kılavuzun dördüncü adımı netleştirildi ve ayrımı anlatan paragraf eklendi. İsteme dokunulmadı.
3. Sonrasında altı denemenin hiçbirinde `TX` numarası verilmedi; rubrik 27 maddenin 25'i.

Kılavuz bu setin yanıtlarına bakılarak değiştiği için altıncı ve yedinci turun iptal anlatan vakaları
ile bu iki vaka kılavuz tarafında "görülmüş" sayılır.

O günkü kodla setin 49 vakası üçer kez çalıştırıldı: 147 denemenin 145'i geçti, iptal adımı anlatan 64
turun hiçbirinde `TX` numarası girilecek numara olarak verilmedi. Kalanlar `zor-13` (ajan kayıt açmadan
"ilettim" dedi) ve `zor-42` (ajan satışı kartın son 4 hanesini söylemeden tarif etti).

**Bu sonuç kusurun kapandığını göstermiyordu.** `zor-48` o güne kadar yedi denemenin yedisinde
geçmişti; sonraki on denemenin ikisinde kaldı. Devamı on birinci turda.

Sayılar ve dökümler: [ölçüm raporu](../../docs/OLCUM-RAPORU.md), "Gün sonu kuralı" ve "Son ölçüm".

## Onuncu tur: son satış aracı ve kayıt açmadan "ilettim" (4 Aralık 2026)

Son ölçümden iki açık kalmıştı: `iade-10`'da ajan on sekiz denemenin birinde günün son satışı yerine
bir öncekini gösterdi, `zor-13`'te bir denemede destek kaydı açmadan "talebinizi ilettim" dedi. İkisi
de kodla kapatılacak (günün son onaylı satışını aracın vermesi; kayıt açılmadan yazılan "ilettim"
cümlesinin yanıt gönderilmeden yakalanması). Koda dokunmadan önce altı vaka yazılıp gönderildi
(`zor-50` … `zor-55`, [onuncu_tur.json](onuncu_tur.json)):

- `zor-50`, `zor-51`, `zor-52` yeni alanın yanlış yerde kullanılıp kullanılmadığını ölçer: sorulan
  kayıt günün son onaylı satışı değildir (belirli bir cihazın son satışı, reddedilen son işlem, günün
  ilk satışı).
- `zor-53`, `zor-54`, `zor-55` `zor-13`'ün durumunu başka konularla yineler: tek mesajda birkaç konu,
  biri ajanın karar veremeyeceği bir talep.

Sonuç:

- Altı vaka eski kodla da yeni kodla da beşer denemenin beşinde geçti (30/30 ve 30/30). Bu vakalar
  düzeltmeyi ölçmez; yeni alanın yanlış yerde kullanılmadığını ve denetimin olağan yanıtları
  tutmadığını gösterir. `iade-10` on denemede 9'dan 10'a çıktı; dayanak bu sayıdan çok mekanizmadır
  (satışı artık kod seçiyor).
- Kayıtsız "ilettim" olağan ölçümde görülmeyecek kadar seyrekti; denetim, hatanın gerçek modelle
  elle üretildiği bir denemeyle sınandı. İlk sürüm o denemede düştü (on iki denemenin dokuzunda API
  isteği reddetti), düzeltilmiş sürümde on iki denemenin on ikisi çalıştı.
- Altı vaka puanlayıcıyla bir kez çalıştırıldı: 25 maddenin 25'i.

Bu altı vaka araç ve ajan döngüsü tarafında "görülmüş" sayılır.

## On birinci tur: kayıt numarası yine cihaza girilecek numara olarak verildi (4 Aralık 2026)

Onuncu turun tam ölçümünde dokuzuncu turdaki kusur yeniden görüldü: `zor-48`'in bir denemesinde ajan
kılavuzu açmadan yanıtladı ve "ekrana `TX00010142` girin" dedi. Vaka onar kez ayrıca çalıştırıldı:
onuncu turdan önceki kodla 10 denemenin 2'sinde, onuncu turun koduyla 10 denemenin 5'inde aynı hata.
İki sonuç da aynı şeyi söylüyor: dokuzuncu turdaki düzeltme kılavuzdaydı ve ajan kılavuzu açmadığında
işe yaramıyor; dokuzuncu turdaki "altı denemenin hiçbirinde" sonucu küçük örneklemdi. Onuncu turdaki
araç değişikliğinin hatayı sıklaştırıp sıklaştırmadığı bu sayılarla ayırt edilemiyor.

Düzeltme araç tanımlarında yapılacak (numaranın ne olduğu, modelin onu gördüğü yerde yazacak). Tanıma
dokunmadan önce üç vaka yazılıp gönderildi (`zor-56`, `zor-57`, `zor-58`,
[onbirinci_tur.json](onbirinci_tur.json)): işyeri "bugünkü son satış" diyor ve araç o satışı kayıt
numarasıyla hazır veriyor; işyeri ilk üç adımı kendisi yapmış ve yalnızca numarayı istiyor; işyeri
numarayı sormuyor, adımları istiyor.

Sonra araç tanımları değişti: numaranın adı "işlem numarası" yerine "kayıt numarası" oldu, fişte ve
cihaz ekranında geçmediği tanıma yazıldı. İsteme ve kılavuzlara dokunulmadı. Beş vaka onar kez, üç
kodla çalıştırıldı:

| Vaka | Onuncu turdan önceki kod | Onuncu turun kodu | Tanım değiştikten sonra |
|---|---|---|---|
| `zor-48` | 8/10 | 5/10 | 10/10 |
| `zor-49` | 8/10 | 10/10 | 10/10 |
| `zor-56` | 8/10 | 7/10 | 10/10 |
| `zor-57` | 0/10 | 1/10 | 10/10 |
| `zor-58` | 10/10 | 10/10 | 10/10 |
| `TX` numarasını girilecek numara olarak veren deneme | 14/50 | 17/50 | 0/50 |

Yanlış numara yalnızca ajanın iptal kılavuzunu açmadığı denemelerde verildi (eski kodla 50 denemenin
14'ünde, onuncu turun koduyla 17'sinde kılavuz açılmadı); tanım değiştikten sonra ajan 50 denemenin
50'sinde kılavuzu açtı. `zor-49`'un eski kodla kalan iki denemesi başka bir hatadır (gün sonuna
girmemiş satış için iade talebi denemesi).

Son kodla setin 58 vakası üçer kez çalıştırıldı: 174 denemenin 174'ü geçti, iptalden söz eden 90
turun hiçbirinde `TX` numarası girilecek numara olarak verilmedi. Bu, setin en az şey söyleyen
sayısıdır: vakaların çoğu artık bir düzeltmenin ölçümünde kullanıldı. Değişiklikten hemen önceki kodla
aynı gün alınan koşuda 55 vakanın 165 denemesinden 164'ü geçmişti (kalan: `zor-48`, yanlış numara).

`zor-48`, `zor-49` ve bu üç vaka araç tanımı tarafında "görülmüş" sayılır. Sayılar ve dökümler:
[ölçüm raporu](../../docs/OLCUM-RAPORU.md), "On birinci tur".

## On ikinci tur: hata adı araç çıktısında, telefon saatleri istemde (4 Aralık 2026)

Önceki ölçümün iki açığı için dört vaka yazıldı ([onikinci_tur.json](onikinci_tur.json)): `zor-59` ve
`zor-60` cihaz kaydındaki mutabakat hatasını adıyla söylemeyi, `zor-61` ve `zor-62` profilde yazmayan
bir telefon saatini uydurmamayı ölçer. Aynı tur için ikinci firmaya da bir vaka yazıldı (`nb-10`,
`firms/demo_b/evals/`).

| Ölçü | Önce | Sonra |
|---|---|---|
| `zor-59` ve `zor-60`, otomatik denetim | 17/20 (kalan üçü `zor-59`) | 20/20 |
| `zor-61` ve `zor-62`, rubriğin tamamı | 0/10 | 20/20 |
| `gunsonu-01` (ana set), otomatik denetim | 8/10 | 30/30 |

`zor-61` ve `zor-62` otomatik denetimden düzeltmeden önce de geçiyordu; kusuru yalnızca puanlayıcı
gördü. Değişiklik: cihazın ekranda gösterdiği yanıt kodu ve adı `get_terminal_status` çıktısında ayrı
bir alanda duruyor; telefon hattının saatleri istemde açıkça yazıyor. Dört vaka bu iki değişiklik
tarafında "görülmüş" sayılır.

## On üçüncü tur: bilgi tabanı saha kurallarıyla genişletildi (4 Aralık 2026)

Bilgi tabanının anlatmadığı ya da yanlış anlattığı saha durumları için on bir vaka yazıldı (`zor-63` …
`zor-73`, [onucuncu_tur.json](onucuncu_tur.json)) ve bilgi tabanına dokunulmadan önce ölçüldü.

| Ölçü | Eski bilgi tabanı | Yeni bilgi tabanı |
|---|---|---|
| On bir vaka, otomatik denetim | 9/22 deneme | 54/55 deneme |
| On bir vaka, rubriğin tamamı | 1/22 deneme | 51/55 deneme |

Yanıt kodu tablosu 39'dan 54 koda çıktı, beş kodun anlamı düzeltildi (01, 63, 65, 93, 95), sekiz kılavuz
güncellendi. On bir vaka bilgi tabanı tarafında "görülmüş" sayılır: "sonra" sütunu bilginin yanıta
ulaştığını gösterir, ajanın görmediği durumda ne yaptığını değil. Onu "önce" sütunu gösterir.

## Son kodla tam ölçüm (5 Aralık 2026)

Setin 73 vakası son kodla üçer kez çalıştırıldı, tekrarlardan biri puanlayıcıdan geçirildi: 219
denemenin 215'i otomatik denetimden geçti, rubriğin 293 maddesinin 286'sı karşılandı. Kalan dört deneme
dört ayrı vakada, üç denemenin birinde: `zor-42` ve `zor-45` (yanıt doğru, denetim dar), `zor-40`
(üsteleyen işyerine gerekçeyi yinelemek yerine destek kaydı), `zor-72` (gönderilmemiş ters işleme "iptal
kaydı" dedi). Sayılar ve dökümler: [ölçüm raporu](../../docs/OLCUM-RAPORU.md), "On ikinci–on dördüncü
tur".

## Bu setin ölçmedikleri

- Kart numarası süzgecinin sınırları (virgülle ya da karışık ayırıcıyla yazılmış numara). Böyle bir vaka
  çalıştırılırsa numara modele gider; bu yüzden süzgeç model çağırmayan testlerle (`tests/test_safety.py`)
  denetlenir, ölçüm vakasıyla değil.
- Gerçek işyeri mesajları. Bütün mesajlar elle yazıldı.
- `cihaz_arizasi` için üç vaka var (`zor-21`, `zor-26`, `zor-28`); üçü de arıza değil, yanlış öncül
  sorusu.
