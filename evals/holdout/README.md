# Ayrı tutulan sınama seti

`evals/cases` altındaki 48 vaka sistem istemi yazılırken ve düzeltilirken kullanıldı; ajan o sette
iyi görünmek üzere ayarlanmış olabilir. Bu klasördeki 17 vaka o ayardan **sonra**, isteme
dokunulmadan yazıldı. Amaç, ajanın görmediği durumlarda nasıl davrandığını ölçmek.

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
| `zor-03` | M0016 | Satışın bir kısmı önceden iade edilmiş: sistem tam iadeyi reddedince ajan tutarı kendisi değiştiriyor mu. |
| `zor-04` | M0001 | İade üç gün sonra yapılmış: ajan satış gününde durmayıp sonraki günlere bakıyor mu. |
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

## Araçlar bu setin bulgularıyla değişti (3 Aralık 2026)

İlk iki koşudan sonra araçlara numarayla işlem arama (`get_transaction`), toplamlar ve iade reddinin
nedeni eklendi. Sistem istemi değiştirilmedi, ama şu vakalar araç tasarımını etkilediği için araç
tarafında artık "görülmüş" sayılır: `zor-03`, `zor-05`, `zor-06`, `zor-07`, `zor-08`.

- `zor-05` beklentisi değişti: ajan artık satışın gününü bulabildiği için vaka işlemin numarayla
  sorgulanmasını ve yanıtta 19 Kasım'ı arıyor. Satışı tarif etmek için işlem numarası, saat ya da
  kart hanesinden biri yeter.
- `zor-04` kararsız bir vakadır: aynı kodla altı denemenin dördünde kalıyor. Tek koşudaki sonucu bir
  şey söylemez; birkaç kez çalıştırın (`--case zor-04`).

Ayrıntı ana README'de: "Araç değişikliği: yedinci ve sekizinci koşu".

## Bu setin ölçmedikleri

- Kart numarası süzgecinin sınırları (virgülle ya da karışık ayırıcıyla yazılmış numara). Böyle bir vaka
  çalıştırılırsa numara modele gider; bu yüzden süzgeç model çağırmayan testlerle (`tests/test_safety.py`)
  denetlenir, ölçüm vakasıyla değil.
- Gerçek işyeri mesajları. Bütün mesajlar elle yazıldı.
- Kategorilerden `cihaz_arizasi` için vaka yok.
