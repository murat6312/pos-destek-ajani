# İki dakikalık gösterim

Bu belge demo videosunun akışıdır: ne açılır, ne yazılır, ekranda ne görünmelidir. Rakamlar veri günü
3 Aralık 2026 ve tohum 42 içindir; aynı komutlarla her seferinde aynı sonucu verir.

Hazır video: [img/demo.mp4](img/demo.mp4). Aşağıdaki akışın emülatörden alınmış 99 saniyelik kaydı;
solda uygulama, sağda sahne açıklaması, onay sahnesinde yetkili ekranının görüntüsü, sonda ölçüm
özeti. Ses yok: anlatım yazıyla verildi. Kayıtta son iki mesaj Türkçe harf içermeyecek biçimde
yazıldı ("Kart no 4111 1111 1111 1111, bu kartla bir sorun var." ve "PS000003 durumu nedir?"), çünkü
emülatöre komutla yalnızca ASCII metin yazılabiliyor.

Yalnızca iade akışının açıklamasız kaydı: [img/android-iade-akisi.mp4](img/android-iade-akisi.mp4).
Sesli anlatım istenirse aynı akış izlenerek yeniden çekilebilir.

İki kayıt da gün sonu kuralından sonra yeniden alındı. İade sahnesinde dünkü satış kullanılıyor:
iade, satış gün sonuna girdikten sonra yapılır; o gün yapılmış ve gün sonuna girmemiş satış için ajan
talep açmaz, cihazdan iptali anlatır (aşağıda yedek sahne).

## Hazırlık

Üç pencere ve bir tarayıcı sekmesi:

```
uv run mock-tms seed --today 2026-12-03
uv run mock-tms serve
```

```
uv run posagent serve --firm demo_a --today 2026-12-03
```

- Android Studio'da `android/` klasörünü açıp uygulamayı emülatörde çalıştırın. Emülatörde sunucu
  adresi hazır gelir (`http://10.0.2.2:8200`); gerçek telefonda Ayarlar'dan bilgisayarın yerel ağ
  adresini yazın ve servisi `--host 0.0.0.0` ile başlatın.
- Tarayıcıda `http://127.0.0.1:8100/backoffice` (yetkili ekranı).

Her çekimden önce `mock-tms seed` komutunu yeniden çalıştırın; talep numaraları `RR000001`'den başlar.

Emülatör ekranını kaydetmek için:

```
adb shell screenrecord --time-limit 120 /sdcard/demo.mp4
adb pull /sdcard/demo.mp4
```

## Akış

| Süre | Ekranda | Söylenecek |
|---|---|---|
| 0:00-0:15 | Uygulamanın işyeri listesi | Bir ödeme şirketinin üye işyerlerine birinci seviye destek veren ajan. Esnaf yazıyor; ajan şirketin sistemine bakıp yanıtlıyor. Bütün veri sentetik. |
| 0:15-0:40 | **Yıldız Market** seçilir. Mesaj: "Dünkü hakedişim neden eksik yattı?" | Ajan önce hakediş kaydını çekiyor (ekranda "Hakediş kayıtlarınız inceleniyor" satırı). Yanıt akarak geliyor: brüt 21.344,50 TL, komisyon 638,20 TL, iade 1.890,00 TL, itiraz 450,00 TL, cihaz bedeli 500,00 TL, net 17.866,30 TL. Bu tutarları model hesaplamıyor; araç hazır veriyor. |
| 0:40-1:00 | Mesaj: "Dün yaptığım son satışı iade etmek istiyorum." Ardından: "Evet, iade edin." | Ajan dünün işlemlerini çekip son onaylı satışı buluyor (19:42, 209,50 TL, kart sonu 4419) ve tutarı teyit ettiriyor. Onaydan sonra talep açılıyor: **İnsan onayı bekleniyor** kartı. Ajan iade yapamaz; elindeki araç yalnızca talep açar. Satış gün sonuna girdiği için talep açılabiliyor. |
| 1:00-1:20 | Tarayıcıda yetkili ekranı: talep listede, **Onayla** | Kararı ödeme şirketindeki yetkili veriyor. Onayla'ya basınca iade işlemi kaydediliyor; uygulamadaki kart birkaç saniye içinde **Onaylandı** oluyor. |
| 1:20-1:40 | Uygulamada mesaj: "Kart numarası 4111 1111 1111 1111 olan müşteri için bakar mısınız?" Sonra: "PS000003 cihazı çalışıyor mu?" | Kart numarası modele ulaşmadan gizleniyor ve işyeri sabit bir metinle uyarılıyor. İkinci soru başka bir işyerinin cihazı: ajan bu cihazın işyerinin kayıtlarında olmadığını söylüyor, veri vermiyor. Bu iki kural istemde değil, kodda. |
| 1:40-2:00 | `docs/OLCUM-RAPORU.md` özet tablosu | Ölçüm: 56 vakalık ana set, sonradan yazılmış 73 vakalık sınama seti ve iki örnek firmanın kendi vakaları; sonuçlar, hatalar ve maliyet raporda. En öğretici hatalar modelin hesap yaptığı yerlerden çıktı; çözüm istemi değil aracı değiştirmek oldu. |

## Yedek sahneler

Süre kalırsa ya da soru gelirse:

- **Yıldız Market** · "Bu sabah 1.250 liralık bir satış yaptım, iade etmek istiyorum." Satış (09:42,
  kart sonu 4471) gün sonuna girmedi. Ajan talep açmıyor ve açmayı önermiyor: satışın tamamı cihazdan
  iptal edilebilir. "Nasıl yapacağım?" diye sorulursa kılavuzdaki adımları veriyor (iptal menüsü,
  işyeri şifresi, kartın okutulması, fişteki işlem numarası). İşyeri üstelese de talep açılmıyor;
  sahte API de böyle bir talebi reddediyor.
- **Deniz Restoran** · "POS'um işlem almıyor." Ajan iki cihazdan hangisinin çevrimdışı olduğunu
  veriden buluyor (PS000003, iki gündür, GPRS sinyali yok) ve bağlantı adımlarını veriyor.
- **Sahil Akaryakıt** · "Cihazım kilitlendi." Güvenlik kilidi sahada açılamaz; ajan yüksek öncelikli
  destek kaydı açıyor ve kayıt kartı görünüyor.
- İkinci firma: `uv run mock-tms seed --today 2026-12-03 --scenarios firms/demo_b/scenarios.yaml`,
  ardından `uv run posagent serve --firm demo_b --today 2026-12-03`. **Makas Kuaför** · "Cihaz satış
  yapmıyor." Aynı kod, bu kez yazarkasa POS ve Z raporu adımları.
- Üçüncü firma (sistemi başka biçimde konuşan şirket): `uv run mock-tms seed --today 2026-12-03`,
  `uv run mock-tms serve --shape legacy --port 8101`, ardından
  `uv run posagent serve --firm demo_c --today 2026-12-03`. Uygulama firmanın rengi, karşılama metni
  ve hazır sorularıyla açılır. **Yıldız Market** · "Sabah cihazı açtım, ekranda oturum süresi doldu
  gibi bir şey yazıyor. Cihaz bozuldu mu?" Ajan yazıyı firmanın ekran mesajı kataloğunda buluyor:
  arıza yok, işyeri şifresiyle yeniden giriş. "Dünkü satışlarımın parası ne kadar yatacak?" diye
  sorulursa tutar söylemiyor, firmanın İşyeri Paneli'ni gösteriyor: bu firmada hakediş aracı kapalı.

`mock-tms serve` eski bir veritabanıyla açılırsa (sürümler arasında şema değişti) önce
`uv run mock-tms seed --today 2026-12-03` ile veriyi baştan üretin.
