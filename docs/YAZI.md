# Üye işyeri destek ajanı: bir sayfada

## Problem

Bir ödeme şirketinin destek hattına gelen soruların çoğu aynıdır: "POS'um işlem almıyor", "param eksik
yattı", "kart 05 verdi, ne demek", "şu satışı iade edin". Yanıtı bilen kişi bir kılavuza ve şirketin
iki üç ekranına bakar. Bu, bir dil modeline verilebilecek bir iştir; ama iş ödemeyle ilgilidir ve
yanlış yanıtın bedeli vardır: yanlış söylenen ödeme günü, yanlış toplanmış hakediş, onaysız iade.
Proje şu soruyu sınıyor: böyle bir ajan nereye kadar güvenle çalıştırılabilir ve bunun ölçüsü nedir?

Bütün veri sentetiktir; şirketler hayalidir, yanıt kodları herkese açık ISO 8583 kodlarıdır.

## Ne yapıldı

- **Çekirdek ajan** (Python, Claude API, araç kullanımı): on araç, elle yazılmış kısa bir ajan
  döngüsü, kart numarası süzgeci, gönderilmeden çalışan yanıt denetimleri, her adımı yazan denetim kaydı.
- **Sahte terminal yönetim sistemi** (FastAPI + SQLite): 20 işyeri, 40 terminal, 30 günlük işlem ve
  hakediş; iade taleplerinin onaylandığı yetkili ekranı.
- **HTTP servisi ve Android uygulaması** (Kotlin + Jetpack Compose): akan yanıt, ajanın o an ne
  yaptığını gösteren satır, "insan onayı bekleniyor" kartı.
- **Firma kurulum seti:** bir şirketin cihazları, kodları, ekran yazıları ve kuralları bir klasöre
  yazılır; çekirdek kod değişmez. Firmanın API'si farklı biçimdeyse klasöre bir çeviri dosyası konur
  ve çalışan sisteme karşı denetlenir. Firmanın ham malzemesinden (uygulamanın dil dosyası, hata
  tablosu, destek kayıtları) bilgi taslağı çıkaran ve canlıda ajanın bulamadıklarını raporlayan iki
  araç var. Üç örnek firma bu yolla kuruldu; üçüncüsü sistemi başka biçimde konuşuyor.
- **Ölçüm:** 56 vakalık ana set, ana set ayarlandıktan sonra yazılmış 73 vakalık sınama seti, iki
  firmanın kendi 10 ve 26 vakası; otomatik denetim, kaynak denetimi ve model puanlayıcılı rubrik.

## Üç tasarım kararı

**Kurallar istemde anlatılır, kodda uygulanır.** Ajanın araçlarında işyeri numarası alanı yoktur;
numara oturumdan gelir. Kart numarası modele gitmeden gizlenir. Model ikna edilse de bu ikisi değişmez.

**İnsan onayı para hareketinin önündedir.** İade aracı iade yapamaz, yalnızca talep açar; kararı
yetkili ekranında bir insan verir. Ajanın yanılması bir talebe mal olur, bir ödemeye değil.

**Model okur, hesaplamaz.** Toplamlar, komisyon payları, ödeme günü ve iade edilebilir tutar araçtan
hazır gelir. Bu karar baştan alınmadı; ölçüm zorladı.

## Ölçüm ne gösterdi

İlk tam ölçümde ana setin 50 vakasından 49'u, sınama setinin 23 vakasından 21'i üç denemenin üçünde
de geçti. On dört tur düzeltmeden sonra, son kodla dört set (ana set 56, sınama seti 73, iki firmanın
10 ve 26 vakası) üçer kez çalıştırıldı: 495 denemenin 489'u otomatik denetimden geçti, puanlayıcı 559
rubrik maddesinin 547'sini karşılanmış saydı. İkinci sayı ilkinden daha az şey söyler, çünkü vakaların
çoğu artık bir düzeltmenin ölçümünde kullanıldı; her turda yeni yazılan vakaların ilk ölçümü çok daha
düşüktü (son üç turda 9/22, 13/40, 13/20, 12/30). Konuşma başına maliyet 0,0009 ila 0,0015 dolar,
ortanca yanıt süresi 4,5 ila 5,8 saniye. Ayrıntı: [ölçüm raporu](OLCUM-RAPORU.md).

En öğretici hatalar:

1. **Ajan altı ödemeyi topladı, kuruşu tutturamadı ve farkı "kuruş yuvarlaması" diye açıkladı.**
   Yanlış sayıdan kötüsü, yanlış sayının inandırıcı bir gerekçeyle gelmesiydi. Çözüm isteme "dikkatli
   topla" yazmak değil, toplamı aracın vermesi oldu.
2. **Satış "onaylı" görünüyordu, ajan "iade yapılmamış" dedi.** İade üç gün sonra yapılmış ve başka bir
   günün listesinde duruyordu. Model eksik veriden makul ama yanlış bir sonuç çıkardı. Çözüm, satış
   kaydının kendi iadelerini göstermesiydi; bu, şirket sistemine bağlanan adaptörün sözleşmesini
   değiştirdi.
3. **Geçen vakanın içindeki yanlış toplam.** Bir yanıt otomatik denetimden ve rubrikten geçti; içinde
   üç ödemenin yanlış toplamı vardı. Bunu yalnızca yanıttaki her sayıyı araç çıktısında arayan kaynak
   denetimi gösterdi. Ölçüm, sorduğunu ölçer; sormadığını görmez.
4. **Küçük model yanlış yazılmış vakaya uydu, büyük model uymadı.** İade vakaları aynı gün yapılan
   satış için iade talebi bekliyordu; kılavuz ise o durumda "işyeri cihazdan iptal eder" diyordu.
   Küçük model beklentiyi karşıladı, çelişki görünmedi. Aynı ajan daha büyük bir modelle denenince
   model kılavuza uydu ve vakadan kaldı. Hata vakadaydı: vakayı, kılavuzu ve istemi aynı kişi
   yazınca "geçti" sonucu ikisinin birden yanlış olduğu yeri gizleyebiliyor. Kuralı sonunda saha
   bilgisi kesinleştirdi: iade gün sonundan sonra yapılır. Ajan gün sonuna girmemiş satış için talep
   açmıyor, cihazdan iptalin adımlarını kılavuzdan veriyor; sahte sistem de böyle bir talebi
   reddediyor.
5. **Bir düzeltme yeni bir hata doğurdu ve ölçüm görmedi.** Kılavuza iptalin adımları yazılınca ajan,
   cihazın sorduğu işlem numarası için destek sisteminin kendi kayıt numarasını vermeye başladı:
   iptal adımı anlatan 54 turun 33'ünde. O numara fişte ve cihazda geçmez; işyeri iptali yapamazdı.
   Otomatik denetimler geçti, puanlayıcı 110 maddenin 109'unu karşılanmış saydı, çünkü hiçbir madde
   numaranın hangisi olduğunu sormuyordu. Kusur yanıtlar okununca görüldü. Önce iki yeni vaka yazıldı,
   sonra kılavuza bir paragraf eklendi: altı denemenin altısındaki hata sıfıra indi.
   **O sıfır, altı denemenin sıfırıydı ve kusur kapanmamıştı.** Sonraki tam ölçümde aynı hata yeniden
   görüldü. Vakalar onar kez çalıştırılınca tablo değişti: ajan iptal kılavuzunu açmadığı her
   denemede yine o numarayı veriyordu, beş vakanın elli denemesinin on yedisinde. Düzeltme, ajanın
   açmayabildiği bir belgeye yazılmıştı. Neden araç tanımlarındaydı: tanımlar o numaraya "işlem
   numarası" diyordu, yani cihazın sorduğu şeyin adını veriyordu. Ad "kayıt numarası" yapılıp fişte
   geçmediği tanıma yazılınca elli denemenin ellisi geçti. İki ders: küçük örneklemdeki sıfır
   "kapandı" demek değildir; kural da modelin her çağrıda gördüğü yerde durmalıdır. Bedeli de oldu:
   aynı değişiklikten sonra, ekrandaki hatanın adını anmayı ölçen başka bir vaka 33 denemenin 29'u
   yerine 22'sinde geçti. Modele giden her metin değişikliği ilgisiz görünen davranışı da oynatabilir.
6. **Seyrek bir hatayı yakalayan kod, yakaladığı anda konuşmayı düşürüyordu.** Ajan bir denemede
   destek kaydı açmadan "talebinizi ilettim" demişti. Bunun için bir denetim yazıldı: yanıt "ilettim"
   diyorsa ve oturumda açılmış kayıt yoksa taslak gönderilmez, model bir notla yeniden dener. Hata
   3.284 turda bir kez görüldüğü için olağan ölçüm bu kodu hiç çalıştırmıyordu; sahte istemciyle
   yazılmış testler geçiyordu. Hata gerçek modelle elle üretilince (modelin kayıt açma çağrısı atılıp
   yerine o cümle kondu) on iki denemenin dokuzunda API isteği reddetti: not sistem istemine
   ekleniyordu, modelin önceki adımlardaki düşünme bloklarının imzası ise o isteme bağlıydı. Not
   geçmişin sonuna ayrı bir mesaj olarak taşınınca on iki denemenin on ikisi çalıştı. Seyrek çalışan
   bir güvenlik kodunu, çalışacağı durumu elle üretmeden yayına almak, onu hiç sınamamaktır.
   Sonraki ölçümlerde model aynı hatayı iki kez kendiliğinden yaptı; denetim ikisinde de taslağı
   tuttu, model kaydı açıp yanıtı kayıt numarasıyla yeniden yazdı.
7. **İstemdeki kural üç kez yetmedi; üçünde de çözüm bilgiyi modelin atlayamayacağı yere taşımaktı.**
   Ekrandaki hatanın adını anma kuralı istemdeydi ve ajan arada atlıyordu; ad araç çıktısında ayrı
   bir alana konunca on denemenin sekizi yerine otuzun otuzu geçti (beşinci maddedeki bedel böyle
   kapandı). Üçüncü firmada "işyeri ekrandaki bir yazıyı aktarıyorsa önce firmanın kataloğuna bak"
   kuralı da yetmedi: işyeri yazıyı "ekranda yazıyor" demeden, cihazın isteği gibi aktardığında
   ("cihaz güncelleme lazım diyor") ajan genel kılavuza gidip firmanın adımı yerine genel adımı
   anlatıyordu. Benzerliği kod hesaplayıp mesajın ardına modele bir not ekleyince altı vakada otuz
   denemenin on ikisi yerine yirmi sekizi geçti.
8. **Ajan bilgi tabanında olmayan kuralı bilemez, ama bilmediğini de söylemez.** Sahada sık görülen on
   bir durum için (temassız işlemde 65 kodu, fişteki numaralar, yarıda kalan parametre yüklemesi gibi)
   vaka yazıldı; eski bilgi tabanıyla 22 denemenin 9'u geçti, rubriğin tamamını yalnızca biri
   karşıladı. Kalanlarda ajan genel bilgisinden makul görünen ama yanlış ya da eksik yanıt verdi.
   Bilgi tabanı genişletilince 55 denemenin 54'ü geçti. Bir firmaya kurulumun asıl işi bu yüzden kod
   değil, o firmanın sahasını bilgi tabanına taşımaktır.

Bir bulgu da bilgi tarafından geldi: ikinci firmanın kuralları doğru yazılmıştı ama ajanın o soruda
açmadığı bir kılavuzdaydı. Kurallar ilgili kılavuza taşınınca 27 denemenin 21'i yerine 26'sı geçti;
koda ve isteme dokunulmadı.

## Sınırlar

- Vakaları, beklentileri ve sistem istemini aynı kişi yazdı; saha deneyimiyle gözden geçirilmedi.
- Ana set ajanı artık zorlamıyor; görülmemiş vakada ajan daha sık yanılıyor. İşyerinin söylediği
  kayıtla çeliştiğinde ajan, çelişen olgu araç çıktısında açıkça duruyorsa bunu söylüyor; durmuyorsa
  öncülü doğru sayabiliyor (bataryası olmayan cihaza şarj adımı vermesi, araç çıktısına "batarya
  yok" yazılınca düzeldi).
- Puanlayıcı modelin "karşılandı" dediği 219 maddeyi bir insan değil, yine bir model okudu; 5'i
  tartışmalı çıktı. Aynı okuma, geçen vakalarda rubriğin sormadığı altı yanlış buldu: en önemlisi,
  ajan işyerinin söylediğiyle kayıt çeliştiğinde çelişkiyi söylemiyor.
- Üç örnek firma da hayalidir; üçüncüsünün adaptörü bu depodaki sahte bir sisteme karşı yazıldı.
  Gerçek bir firmanın API'siyle, gerçek büyüklükte bir ekran yazısı kataloğuyla kurulum denenmedi.
- Gerçek kimlik doğrulama yok; servis herkese açık bir sunucuya kurulmadı; uygulama gerçek telefonda
  denenmedi. Docker imajı yalnızca otomatik derleme makinesinde, model çağrısı olmadan denendi.
- Yalnızca Türkçe ve en çok üç turluk konuşmalar ölçüldü. İkinci model yalnızca sınama setinde, tek
  koşuyla denendi: 32 vakanın 31'i (küçük model 29), yaklaşık 19 kat maliyetle.
- İptal ve iade kuralı geliştiricinin saha bilgisine ve herkese açık kaynaklara dayanıyor. İptalin
  adımları genel uygulamadır; cihaza ve firmaya göre değişir. Vakalar bir destek ekibiyle gözden
  geçirilmedi.

## Gerçek bir şirkette farklı ne olurdu

Vakalar destek hattının gerçek kayıtlarından çıkarılır ve destek ekibiyle birlikte puanlanırdı. Ajan
önce yalnızca okuma araçlarıyla, bir temsilcinin yanında öneri veren yardımcı olarak açılırdı; iade
talebi gibi yazan araçlar ölçüm sonuçlarına göre sonradan eklenirdi. Kimlik doğrulama, şirketin kendi
oturum sistemi olurdu. Denetim kaydı şirketin kayıt altyapısına akar, kişisel veri saklama süreleri
hukukla belirlenirdi. Model seçimi ve verinin nerede işlendiği de mevzuata göre yeniden ele alınırdı.

## Öğrenilenler

- Modelin yanıldığı yer çoğunlukla aracın eksik bıraktığı yerdir. Önce aracı düzeltmek, sonra isteme
  bakmak daha kalıcı sonuç verdi.
- İstemle konan kural çoğu zaman tutar, her zaman tutmaz. Tutması şart olan kural koda taşınmalı.
- Ölçüm setine bakarak ayarlanan ajan o sette iyi görünür. Görülmemiş vaka yazmadan sayıya güvenilmez.
- Tek koşu yanıltır; aynı vaka aynı kodla bir geçip bir kalabilir.
- Seyrek çalışan denetim kodu, çalışacağı durum elle üretilmeden sınanmış sayılmaz.
- Başka bir firmaya geçişte değişen şey kod değil bilgidir; kurulum araçlarının işi o bilgiyi
  bulmak, kanıtıyla taslağa dökmek ve bir insanın önüne koymaktır.
