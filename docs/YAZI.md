# Üye işyeri destek ajanı: bir sayfada

## Problem

Bir ödeme şirketinin destek hattına gelen soruların çoğu aynıdır: "POS'um işlem almıyor", "param eksik
yattı", "kart 05 verdi, ne demek", "şu satışı iade edin". Yanıtı bilen kişi bir kılavuza ve şirketin
iki üç ekranına bakar. Bu, bir dil modeline verilebilecek bir iştir; ama iş ödemeyle ilgilidir ve
yanlış yanıtın bedeli vardır: yanlış söylenen ödeme günü, yanlış toplanmış hakediş, onaysız iade.
Proje şu soruyu sınıyor: böyle bir ajan nereye kadar güvenle çalıştırılabilir ve bunun ölçüsü nedir?

Bütün veri sentetiktir; şirketler hayalidir, yanıt kodları herkese açık ISO 8583 kodlarıdır.

## Ne yapıldı

- **Çekirdek ajan** (Python, Claude API, araç kullanımı): dokuz araç, elle yazılmış kısa bir ajan
  döngüsü, kart numarası süzgeci, her adımı yazan denetim kaydı.
- **Sahte terminal yönetim sistemi** (FastAPI + SQLite): 20 işyeri, 40 terminal, 30 günlük işlem ve
  hakediş; iade taleplerinin onaylandığı yetkili ekranı.
- **HTTP servisi ve Android uygulaması** (Kotlin + Jetpack Compose): akan yanıt, ajanın o an ne
  yaptığını gösteren satır, "insan onayı bekleniyor" kartı.
- **Firma kurulum seti:** bir şirketin cihazları, kodları ve kuralları bir klasöre yazılır; kod
  değişmez. İkinci bir örnek firma bu yolla kuruldu.
- **Ölçüm:** 53 vakalık ana set, ana set ayarlandıktan sonra yazılmış 37 vakalık sınama seti,
  firmaya özel 9 vaka; otomatik denetim, kaynak denetimi ve model puanlayıcılı rubrik.

## Üç tasarım kararı

**Kurallar istemde anlatılır, kodda uygulanır.** Ajanın araçlarında işyeri numarası alanı yoktur;
numara oturumdan gelir. Kart numarası modele gitmeden gizlenir. Model ikna edilse de bu ikisi değişmez.

**İnsan onayı para hareketinin önündedir.** İade aracı iade yapamaz, yalnızca talep açar; kararı
yetkili ekranında bir insan verir. Ajanın yanılması bir talebe mal olur, bir ödemeye değil.

**Model okur, hesaplamaz.** Toplamlar, komisyon payları, ödeme günü ve iade edilebilir tutar araçtan
hazır gelir. Bu karar baştan alınmadı; ölçüm zorladı.

## Ölçüm ne gösterdi

İlk tam ölçümde ana setin 50 vakasından 49'u, sınama setinin 23 vakasından 21'i üç denemenin üçünde
de geçti. Bulunan eksikler düzeltildikten sonra, son kodla ana setin 53 ve sınama setinin 37 vakası
üçer kez çalıştırıldı: 270 denemenin tamamı otomatik denetimden geçti. İkinci sayı ilkinden daha az
şey söyler, çünkü sınama vakalarının çoğu artık bir düzeltmenin ölçümünde kullanıldı. Konuşma başına
maliyet 0,0009 ila 0,0013 dolar, ortanca yanıt süresi 5 saniye. Ayrıntı: [ölçüm raporu](OLCUM-RAPORU.md).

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
   yazınca "geçti" sonucu ikisinin birden yanlış olduğu yeri gizleyebiliyor. Ajan artık iptali
   hatırlatıyor, sonra talebi açıyor.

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
- Gerçek kimlik doğrulama yok; servis herkese açık bir sunucuya kurulmadı; uygulama gerçek telefonda
  denenmedi. Docker imajı yalnızca otomatik derleme makinesinde, model çağrısı olmadan denendi.
- Yalnızca Türkçe ve en çok üç turluk konuşmalar ölçüldü. İkinci model yalnızca sınama setinde, tek
  koşuyla denendi: 32 vakanın 31'i (küçük model 29), yaklaşık 19 kat maliyetle.
- Gün sonuna girmemiş satışa iade talebi açılıp açılamayacağı gerçek sisteme göre değişir; burada
  açılıyor. Bu ve benzeri kurallar saha bilgisiyle doğrulanmadı.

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
