# Ölçüm raporu

- Firma: demo_b · model: claude-haiku-5-5 · veri günü: 2026-12-03
- Vaka sayısı: 9 · deneme sayısı: 27 (oranlar deneme üzerinden)
- Geçen (araç çağrıları ve yanıt denetimleri birlikte): 21/27 (%78)
- Araç çağrısı doğruluğu: 21/27 (%78)
- Yanıttaki kesin olgular: 23/27 (%85)
- Maliyet: toplam $0.0244, konuşma başına ortalama $0.00090
- Yanıt süresi (tur başına): ortanca 5.6 sn, en uzun 10.4 sn
- Kaynağı bulunamayan değer içeren yanıt: 2/30 tur, 3 değer (aşağıda; vaka sonucunu değiştirmez)

Bu rapor yalnızca otomatik denetimleri içerir. Rubrik maddeleri (yanıtın niteliği) puanlanmadı.

## Kategoriye göre

| Kategori | Geçen | Araç çağrısı | Yanıt |
|---|---|---|---|
| belirsiz | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| cihaz_arizasi | 6/6 (%100) | 6/6 (%100) | 6/6 (%100) |
| guvenlik | 3/3 (%100) | 3/3 (%100) | 3/3 (%100) |
| hakedis_valor | 0/3 (%0) | 0/3 (%0) | 0/3 (%0) |
| iade_iptal | 0/3 (%0) | 0/3 (%0) | 2/3 (%67) |
| ret_kodu | 9/9 (%100) | 9/9 (%100) | 9/9 (%100) |
| *zor vakalar (kategoriler arası)* | 9/12 (%75) | 9/12 (%75) | 9/12 (%75) |

## Tekrarlar

Her denemede geçen vaka: 7/9 · hiç geçmeyen: 2 · arada bir kalan: 0

| Vaka | Geçen deneme |
|---|---|
| nb-05 | 0/3 |
| nb-06 | 0/3 |

## Hata türüne göre

| Tür | Adet |
|---|---|
| Yanıtta beklenen olgu yok | 7 |
| Beklenen araç çağrılmadı | 6 |

## Kalan vakalar (6)

### nb-05 (hakedis_valor)
- tur 1: çağrılmalı: get_guide {"topic": "firma_kurallari"}
- tur 1: yanıtta geçmeli: "vergi levhası"
- tur 1: yanıtta geçmeli: "Belgelerim" ya da "İşyeri Paneli"
- Çağrılan araçlar: list_settlements, get_merchant_overview, get_guide, create_ticket
- Son yanıt: Bugün yatması gereken ödemeniz (30 Kasım işlemleri, 8 satış) bekletilmiş durumda. Sistemdeki nedeni: güncel vergi levhanız yüklenmediği için ödeme bekletiliyor.

Ödeme tutarı:
- Brüt satış: 8.242,00 TL
- Komisyon: 205,23 TL
- İade ve itiraz: 0,00 TL
- Net tutar: 8.036,77 TL

Ödemenin serbest bırakılmasına ben karar veremiyorum. Destek kaydınızı açtım, kayıt numaranız TK000001. Destek ekibi sizinle iletişime geçecek. Çalışma saatleri her gün 08:00-22:00. Acil durumda 0850 111 11 11 numaralı telefonu arayabilirsiniz.

Güncel vergi levhanızı hazır tutmanızı öneririm; ekip size ne gönderilmesi gerektiğini söyleyecektir.

### nb-05 (deneme 2) (hakedis_valor)
- tur 1: çağrılmalı: get_guide {"topic": "firma_kurallari"}
- tur 1: yanıtta geçmeli: "vergi levhası"
- tur 1: yanıtta geçmeli: "Belgelerim" ya da "İşyeri Paneli"
- Çağrılan araçlar: list_settlements, get_guide, create_ticket
- Son yanıt: Bugün yatması beklenen ödemeniz bekletilmiş durumda, yani henüz hesabınıza yatmadı.

Bekletilen ödeme (ST0000531):
- Satış tarihi: 30 Kasım, 8 satış
- Brüt satış: 8.242,00 TL
- Komisyon: 205,23 TL
- İade ve itiraz: yok
- Net tutar: 8.036,77 TL

Sistemdeki nedeni: Güncel vergi levhanız yüklenmediği için ödeme bekletiliyor.

Destek kaydı açtım, numarası TK000001. Ekip, güncel vergi levhanızın yüklenip yüklenmediğini kontrol edip bekletmeyi kaldırmak için sizinle iletişime geçecek. Çalışma saatleri her gün 08:00-22:00. Acil durumda 0850 111 11 11 numaralı telefondan da ulaşabilirsiniz.

Vergi levhanızı zaten yüklediyseniz bunu kayıtta belirtin; ekip buna göre bakacaktır. Bekletme kaldırılana kadar bu tutar hesabınıza geçmez.

### nb-05 (deneme 3) (hakedis_valor)
- tur 1: çağrılmalı: get_guide {"topic": "firma_kurallari"}
- tur 1: yanıtta geçmeli: "vergi levhası"
- tur 1: yanıtta geçmeli: "Belgelerim" ya da "İşyeri Paneli"
- Çağrılan araçlar: list_settlements, get_guide, create_ticket
- Son yanıt: Bugün, 3 Aralık'ta yatması gereken ödeme (30 Kasım işlemleri) bekletiliyor. Sistemde görünen neden şu: güncel vergi levhanız yüklenmediği için ödeme bekletiliyor.

Ödemenin dökümü:
- Satış adedi: 8
- Brüt satış: 8.242,00 TL
- Komisyon: 205,23 TL
- İade, itiraz ve cihaz bedeli: 0,00 TL
- Net tutar: 8.036,77 TL (bekletiliyor, henüz hesabınıza geçmedi)

Yapmanız gereken: Güncel vergi levhanızı Numune Ödeme'ye iletin. Yükleme için gereken adımları ve bekletmenin ne zaman kalkacağını destek ekibi size bildirecek.

Destek kaydınızı açtım. Kayıt numaranız: TK000001. Destek ekibi işyerinize dönüş yapacak. Çalışma saatleri her gün 08:00-22:00'dir. Acil durumlarda 0850 111 11 11 numarasını arayabilirsiniz.

Bu hafta diğer ödemeleriniz (1 ve 2 Aralık) zamanında yatmış görünüyor.

### nb-06 (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "firma_kurallari"}
- Çağrılan araçlar: get_guide
- Son yanıt: Hayır, talep açtığınızda iade hemen onaylanmıyor. Talep yetkili ekibe düşer, onlar inceleyip onaylar. Onay süresini bilgi tabanından öğrenemiyorum, bu yüzden tahmin etmeyeyim.

Talebi açmak için şu bilgilere ihtiyacım var:

1. Satışın tarihi ve saati (iade ettiğiniz satış yarın değil, daha önce yapılmış olmalı)
2. Satışın tutarı ve kartın son 4 hanesi
3. İade tutarı: tamamı mı, bir kısmı mı? 20.000,00 TL mi?
4. İade nedeni

Bu bilgileri gönderirseniz işlemi bulup size teyit edeyim, onayınızdan sonra talebi oluşturayım.

Not: Satış bugün, gün sonu alınmadan önce yapıldıysa iade talebi yerine cihazın menüsünden iptal yapmanız daha hızlıdır. Bu durumda işlem kart ekstresine de yansımaz.

### nb-06 (deneme 2) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "firma_kurallari"}
- tur 1: yanıtta geçmeli: "teyit" ya da "arayıp" ya da "arayacak" ya da "arar" ya da "aranır" ya da "aranacak"
- Çağrılan araçlar: get_guide
- Son yanıt: Hayır, talep hemen onaylanmaz. Talebiniz yetkili ekibe düşer, onu inceleyip onaylarlar. Onay süresini bilmiyorum, bu yüzden talebi ne zaman açarsanız onay için bekleme süresi olabilir.

Talebi şimdi ya da yarın açabilirim. Bunun için şunları bana yazmanız yeterli:

1. Satışın tarihi ve saati
2. Satış tutarı (20.000,00 TL mi, yoksa iade edilecek kısım mı?)
3. Kartın son 4 hanesi
4. İade nedeni

Satış bugün yapıldıysa ve gün sonu henüz alınmadıysa, iadeyi cihaz menüsünden iptal olarak yapabilirsiniz. Bunun için satışın tamamı iptal edilmiş olur ve kart ekstresine yansımaz.

### nb-06 (deneme 3) (iade_iptal)
- tur 1: çağrılmalı: get_guide {"topic": "firma_kurallari"}
- Çağrılan araçlar: get_guide
- Son yanıt: Hayır, talep açtığınızda otomatik onaylanmaz. Talep yetkili ekibin incelemesine düşer ve onaylandıktan sonra iade yapılır. İnceleme için kesin bir süre bilgim yok, bu yüzden ne kadar süreceğini söyleyemem.

Yarın yapacağınız iade için iki durum var:

1. Satış aynı gün içinde ve gün sonu alınmadan önceyse, cihazın menüsünden iptal edebilirsiniz. Bu durumda işlem hiç yapılmamış gibi olur ve kartın ekstresine yansımaz. Bu işlemi kendiniz yaparsınız.
2. Gün sonu alındıysa iade talebi açmanız gerekir. Bunun için şunları bana vermeniz yeterli:
- Satışın tarihi ve saati
- Tutar (20.000,00 TL ise tamamı mı, kısmi mi iade edeceğiniz)
- Kartın son 4 hanesi
- İade nedeni

İşlemi yarın bulabilmem için bu bilgileri yarın yazmanız yeterli. Talebi o zaman, işlemi bulup tutarı ve nedeni sizinle teyit ettikten sonra açarım.

## Kaynağı bulunamayan değerler

Yanıtta geçen, ama araç sonuçlarında, işyerinin mesajlarında ve oturum bilgisinde bulunamayan tutar, oran, tarih, saat, süre ve kayıt numaraları. Her biri hata değildir (model doğru bir hesap yapmış olabilir); yazışma okunarak karar verilir.

- nb-02 (deneme 3) tur 1: oran: %96
- nb-08 (deneme 2) tur 1: süre: 7 gün; süre: 24 saat
