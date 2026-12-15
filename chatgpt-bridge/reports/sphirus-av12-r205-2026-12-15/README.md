# SPHIRUS · Grace Ranger · R205

**15 Aralık 2026 · Unreal Engine 5.9 · REVIEW_REQUIRED**

R201 sonrası ayrı oyun adayı **F204 / T205 / A202 / ML_R205 / H205** kaydedildi ve yeniden açıldı. Üretim karakteri korunuyor. Görsel kabul ve üretime geçiş kararı açık.

[Önceki R201 raporu](../sphirus-av12-r201-2026-12-15/README.md) · [Dosya ve sürüm kaydı](R205_Handoff.json) · [Ölçümler](runtime.json) · [SHA-256](SHA256SUMS.txt)

![Özgün portre, F196 ve R205’in Blender kaynağı](finalFaces.jpg)

Özgün portre, F196 ve R205’in Blender kaynağı. Büyük görüntüyü açmak için paftaya dokunun. Özgün fotoğrafın gerçek kamera bilgisi bilinmiyor.

## Video kanıtları

| Kaynak | Kayıt | İzleme notu |
|---|---|---|
| Unreal | [Oyun kamerası](R205Native.mp4) | 17,52 sn · 614 kare · en uzun aralık 40 ms |
| Unreal | [Tam boy ve LOD](R205Play.mp4) | 20,46 sn · 681 kare · 331–332 arasında 3,32 sn boşluk |
| Unreal | [Mimik ve bakış](R205Study.mp4) | 17,53 sn · 702 kare · kontrollü ARKit |
| Blender | [Kol kaldırma ve indirme](arm205.mp4) | 36 sn · üç düzlem, tek ve çift kol |
| Blender | [Tam beden pozları](full205.mp4) | 541 poz · kısa kaynak klipleri, kesimler var |
| Blender | [Dönüş ve erişim](twist205.mp4) | 4 sn · karşı dönüş ve uzanma |

Videolar özgün MP4 dosyalarıdır. GitHub oynatıcı göstermezse dosya sayfasında **Download raw file** ile açabilirsiniz. Kayıt örneklemesi ve motor performansı ayrı ölçüldü.

| Alan | Durum | Kanıt ve kalan fark |
| --- | --- | --- |
| Yüz kimliği | Kısmi | Göz ve burun çevresinde küçük kazanım. Portredeki daha ağır kapaklar, bakış ve çene ilişkisi henüz karşılanmıyor. |
| Birleşik aday | Doğrulandı | Kaydedilen test oyuncusu yeniden açıldı. Baş, beden, iki saç grubu, kaş, kirpik ve tek ML bileşeni birlikte okundu. |
| Anatomik hedef | Kısmi | Dört kritik pozda fark azaldı. Güneş altında sağ kürek çevresindeki çizgi ve düşük koldaki geçiş açık. |
| Cilt, saç ve ifade | Kısmi | Harita, groom, bağlar ve kontrollü yüz hareketi çalıştı. Çeşitli ışıklar, doğal ifadeler ve hızlı temaslar eksik. |
| Oyun hareketi | Kısmi | Kesintisiz omuz kaydı var. Tam boy kayıtta zaman boşluğu ve gerçek yüklü temas eksik. |
| Olağan açılış | Engelli | BpGeneratorUltimate içinde UECPSteamRuntime yüklenmiyor. |
| Paketli oyun | Denenmedi | Yalıtılmış -game testinden üretim çıkarımı yapılmadı. |

## 01 Yüzün ana biçimi

Özgün büyük portreyi birincil hedef aldım. Küçük cephe yalnız oran kontrolünde kullanıldı. Yardımcı profilleri tarama olarak kabul etmedim. Lens ve baş yönü önceki eşleştirmeden geliyor. 19 dayanakla kadraj ve ölçek yeniden ayarlandı. Dört model de aynı Blender kamerasında incelendi.

![Kil denetimi](faceClay.jpg)

Kil denetimi. F202’de alt yüz uzuyor. F203 daha dengeli, ancak gözler ve ağız hâlâ F196’ya yakın. Referans kimliği saçsız bakışta yeterince güçlü okunmuyor.

A / F202 için yerel MetaHumanMaker, Google GNM v3 ve MediaPipe ile özgün tek portreden baş üretildi. 12.466 köşeli çözüm yeniden açıldı. 68 yüz dayanağı ve düzgünlük kısıtlı RBF ile mevcut MetaHuman yüzüne taşındı. B / F203 ayrı F195 kopyasında alın, şakak, göz çukuru, elmacık ve çene kütleleri birlikte işlendi. F204’te B’nin geniş geçişleriyle A’nın yerel bilgisi birleştirildi. Gözler, dişler ve eski DNA ilişkisi korundu. Baş kopyası SKM_A70_Head üzerinden dört LOD’a aktarıldı.

<details><summary>Saçsız cilt, iki yaklaşım, bindirme ve yönlü ışık</summary>

![Blender · sabit görünüş, saç kapalı](facePlain.jpg)

Blender · sabit görünüş, saç kapalı.

![Blender · karşılaştırma saçlı](face.jpg)

Blender · karşılaştırma saçlı.

![Yardımcı bindirme](overlay.jpg)

Yardımcı bindirme. Turuncu özgün noktalar, mavi model.

![F204 · yan ışık denetimi](sidelights.jpg)

F204 · yan ışık denetimi. Ağız altı gölgesi ve göz çevresini kontrol etmek için.

</details>

| Ortalama 2B sapma, px | Göz | Ağız | Burun | Çene ucu | Çene hattı | Kaş |
| --- | --- | --- | --- | --- | --- | --- |
| F196 | 3.71 | 4.98 | 4.66 | 4.64 | 5.10 | 5.83 |
| F202 | 4.15 | 6.70 | 5.98 | 12.35 | 12.45 | 6.45 |
| F203 | 3.99 | 5.25 | 4.09 | 5.36 | 4.59 | 5.72 |
| F204 | 3.64 | 4.79 | 3.56 | 4.91 | 4.72 | 5.76 |

Ölçüm eş kamera üzerindeki seçili noktaları kapsar. F204’te çene ucu F196’dan 0,27 px daha uzak. Bu değerler kimlik oranı vermez. Özellikle iç kaştaki eşit yoğunluk ve alt dudak gölgesi doğal ifadeyi sınırlıyor.

![R205 · Blender](finalAngles.jpg)

R205 · Blender. Profil, iki çapraz, cephe ve dikey açılar. Profil derinliği tasarımsal bir tahmin.

![Unreal · R196 ve R205](eye205.jpg)

Unreal · R196 ve R205. Nötr duruşun canlı fazı farklı olabilir. Oyun ışığında hâlâ daha açık bir bakış ve saçta toplu koyuluk görülüyor.

<details><summary>F206 ile F207 kaynak denemeleri ve özgün karakter</summary>

![F206’da çene köşesi fazla sertleşti](face207.jpg)

F206’da çene köşesi fazla sertleşti. F207’de yanak ve çene katmanlarının etkisi bölgeye göre azaltıldı. Teller şakaktan daha ince iniyor. Kaynak denemesi.

![Üst sıra oyun adayının kaynağı](direction207.jpg)

Üst sıra oyun adayının kaynağı. Alt sıra F207.

![İki yan ve dikey açılar](profile207.jpg)

İki yan ve dikey açılar. F207 oyun oyuncusuna aktarılmadı.

![R201 paketinden önceki yüz seçimi](Package/kontrol/yuz/decision.jpg)

R201 paketinden önceki yüz seçimi. Tarihsel kontrol.

</details>

**[Mimik ve bakış · MP4](R205Study.mp4)** — UE · kontrollü göz kırpma, sağ-sol ve dikey bakış, hafif gülümseme, çene açma ve ardışık ağız eğrileri. Son bölümde kamera dönüyor.

![UE · gerçek kare kesitleri](contact.jpg)

UE · gerçek kare kesitleri. 350’de kapama, 322–329’da diş görünümü. Tam dil-diş teması, konuşma, baş takibi ve eforla uyum açık.

[match.json](match.json) · [faceError.json](faceError.json) · [source205.json](source205.json)

## 02 Başüstü hareketi ve omuz kuşağı

Önceki hedefte deltoid ve üst kol arasındaki daralma ile kürek geçişi eksik kaldı. A196 ağırlık düzenini başlangıçta korudum. Her tarafta omuz başı, kürek çıkıntısı, koltukaltı kıvrımları, öne uzanma, köprücük ve üst kol geçişi için altı alan oluşturdum. Etki yön ve yükselme ile değişiyor.

![UE · soldan sağa ML kapalı, R196, R205 ve sabit yeni hedef](key4.jpg)

UE · soldan sağa ML kapalı, R196, R205 ve sabit yeni hedef. Satırlar aşağıdaki ilk dört poz. Doğrudan poz denetimi sırasında malzeme ve katmanlar sabit tutuldu. Oyun içi normal animasyon ayrı kaydedildi.

| Poz | Kapalı mm | R196 mm | R205 mm | R205 tepe köşesi | R205 %95 mm |
| --- | --- | --- | --- | --- | --- |
| test_both_0.5_150 | 14.079 | 9.071 | 2.347 | 15156 | 0.692 |
| test_both_1_120 | 11.385 | 8.108 | 2.109 | 30411 | 0.553 |
| test_both_0_150 | 15.148 | 9.063 | 2.446 | 15156 | 0.742 |
| test_both_0.5_120 | 12.170 | 7.986 | 1.828 | 30411 | 0.652 |
| p28 | 15.140 | 9.277 | 2.330 | 3191 | 0.452 |
| p32 | 14.975 | 8.407 | 1.417 | 22798 | 0.321 |
| p126 | 11.378 | 8.032 | 1.619 | 26642 | 0.364 |
| p452 | 14.385 | 8.668 | 1.917 | 22793 | 0.726 |

Değerler yeni sabit hedefe göre kaynak ağındaki bölgesel tepe uzaklıklarıdır. UE görüntüsünden veya eski hedefin puanından türetilmedi. R201’in eski hedef tablosu ayrıca arşivde. 165° çift kol denemelerinde R205 tepe değerleri düzlem sırasıyla 1,55, 1,49 ve 1,93 mm.

<details><summary>Eski hedef, tek kollar, normal ve gölge ayrımı</summary>

![Başlangıç · 120°](initial120.jpg)

Başlangıç · 120°

![Başlangıç · 150°](initial150.jpg)

Başlangıç · 150°

![Kaynak hedef denemesi](newTarget.jpg)

Kaynak hedef denemesi.

![UE · p28, p32, p126 ve p452](one4.jpg)

UE · p28, p32, p126 ve p452.

![Normal farkındaki yön düzeltmesinin kontrolü](renderFix.jpg)

Normal farkındaki yön düzeltmesinin kontrolü.

![Aynı poz, güneşe göre başka yön](postShadow.jpg)

Aynı poz, güneşe göre başka yön. Çizginin görünüşü yönle değişti. Teğet ve gölge denemeleri geçici, kalıcı çözüm kanıtlanmadı.

</details>

Yanal çift kol 150° izolasyonunda sol köprücük 16,34° ve kürek kontrolü 8,27° değişti. Pelvis ve göğüs omurgası sabitti. Yerel dönüşler tek eksenli açı gibi toplanamaz. Sağ kürek üzerindeki tırtık özellikle üçüncü satırda belirgin. Yalnız ağırlık veya yalnız gölge kaynaklı olduğu doğrulanmadı.

**[Kol kaldırma ve indirme · MP4](arm205.mp4)** — Blender · 1.080 kare / 30 kare-sn. Her 12 saniyede düzlem değişir. Her blokta sırasıyla sol, sağ ve çift kol, 4 saniyede 0–165° ve geri. Tek kolda diğer taraf kaynak dinlenme açısında kalır.

[target202.json](target202.json) · [rings205.json](rings205.json) · [R205/pair.json](R205/pair.json) · [R205/legacy.json](R205/legacy.json) · [Package/olcumler/R201_68_poz.csv](Package/olcumler/R201_68_poz.csv) · [Package/olcumler/R201_38972_188.csv](Package/olcumler/R201_38972_188.csv)

## 03 Tüm beden ve hareket

![Kaynakta duruş ve hareket kesitleri](stance.jpg)

Kaynakta duruş ve hareket kesitleri. Opak inceleme yüzeyi. Bel veya kalça çevresi keyfî daraltılmadı.

**[Tam beden pozları · MP4](full205.mp4)** — Blender · 541 kaynak pozu, 30 kare-sn. İki ayak, fren, adım, iniş, çömelme ve aktarılan hang_4956. Klipler arasında kesim var. Son bölümde gerçek destek yükü yok.

**[Dönüş ve erişim · MP4](twist205.mp4)** — Blender · karşı dönüş ve erişim. Geliştirme kontrolü.

1.741 kaynak karesinde aynı poza göre yeni ters üçgen sayısı sıfır. Baş–boyun sınırındaki en yüksek konum farkı 0,0032 mm. Bu kontrol renk, normal ve doku dikişini kapsamaz. Diz yardımcıları tek kez hesaba katıldı. Derin çömelmedeki yerel katlanma riskini örneklerle sınırladım.

![R205 kaynak, 121](transfer.jpg)

R205 kaynak, 121.725 köşeli yeni hedef ve 30.455 köşeye geri aktarım. Sırtın orta çizgisi ve kürek çevresi hafifçe değişti. Kaynak çalışması 206.

Blender ve SciPy ile alt bölümlü yüzeye bölgesel biçim alanları uygulandı. Komşuluk yumuşatmasından sonra seyrek en küçük kareler ile oyun ağına geri yansıtıldı. İlk aktarımda üç pozda ters yönlü yüzeyler oluştu. Hassas bölgelerde etki azaltılınca 11 örnekte ters dönüş kalmadı. En büyük aktarım farkı 0,74 mm altında. Bu çalışma canlı ML_R205’e dahil değil. Kas kuvveti veya FEM simülasyonu yapılmadı.

<details><summary>Gövde, karın, kalça, dirsek, avuç, diz, ayak ve bilek</summary>

![Ön, sırt, fren, derin bükülme, uzanma](torso.jpg)

Ön, sırt, fren, derin bükülme, uzanma. Göbek çevresi fren sırasında daha sert okunuyor.

![Derin kalça bükülmesi ve alt sırt](fold.jpg)

Derin kalça bükülmesi ve alt sırt. Karın–uyluk teması son kıyafetle tekrar sınanmalı.

![Avuç ve diz değişimi zayıf](handKnee.jpg)

Avuç ve diz değişimi zayıf. Parmaklar bu açıda kısmen örtülü.

![El sırtı, dirsek, baldır, aşil ve kemer](limbs.jpg)

El sırtı, dirsek, baldır, aşil ve kemer. Dirsek ve bilek orta hacimleri hâlâ yumuşak.

![Kaynak duruşunun ek açıları](stance2.jpg)

Kaynak duruşunun ek açıları.

</details>

[transfer.json](transfer.json) · [transfer_fail.json](transfer_fail.json) · [sweep205.json](sweep205.json)

## 04 ML Deformer · model ve sınama

Manny üzerinde bir Epic Neural Morph bileşeni çalışıyor. ABP_A51_Anatomy ve ABP_A164_Anatomy sonrası pozla 15 kemiğin 90 bileşeni kullanılıyor. Beş omurga girdisi korundu. R196’nın öğrenilmiş 52 çıktısına iki taraf için 12 alan eklendi. 744 pozda ELU özellikleri ile düzenlileştirilmiş en küçük kareler eğitimi yapıldı. 64 çıkış ve ortalama şekil toplam 65 ağırlık. Epic NNE ağı yerel araçla yazılıp ML_R205 olarak yüklendi. Yeniden açılışta ağırlık, ağ çıktıları ve kaydedilen bağlantılar kontrol edildi.

Eğitimde 636 kaynak poz ve tek eksenli omurga değişimi içeren 108 ek poz var. Önceden incelenmiş 68 satır ve 38972/188 geliştirme verisi. p28, p32, p126 ve p452 eğitim girdisi olarak da kullanıldı. Aynı hareketin komşu karelerinden bağımsız sınama sonucu çıkarmadım.

![Blender · R205 seçimi sonrasında oluşturulan bileşik çapraz erişim](worstnovel.jpg)

Blender · R205 seçimi sonrasında oluşturulan bileşik çapraz erişim. Boyun, gövde ve önkol dönüşleri birlikte. 120 karede her dördüncü örnekten en kötü kare 76. R205 tepe farkı 1,789 mm. Fiziksel yük yok.

![Blender · 38972/188](worstlegacy.jpg)

Blender · 38972/188. Sağ üst kolda 29422 çevresinde yaklaşık 4,96 mm fark. İlk iki komşuluk halkası da etkileniyor.

Önemli kayıt farkı var. GC_R205 içinde ilk 636 örnek ile ek 108 örneğin sabit beden biçimini içerme yöntemi farklı. 0. pozda ön katmanlar hesaba katılmadan hedef karşılaştırılırsa 17,84 mm hatalı sapma görülüyor. R205’te yeni omuz kanalları doğrudan biçim katsayılarıyla eğitildi. Eski önbellek yeniden eğitim için olduğu gibi kullanılmamalı. Study208/cache.f32 dosyasında tüm 744 örnekten önceden uygulanan biçim katmanını ayırdım. Aynı katmanı bir kez geri uygulayınca 0. pozdaki fark 0,073 mm. p28’de hâlâ 2,41 mm kalıyor. Bu düzeltme oyundaki GC_R205 paketine yazılmadı.

![Blender · aynı yüzeyde hedefe uzaklık](errormap.jpg)

Blender · aynı yüzeyde hedefe uzaklık. Lacivert 0, mavi 1, sarı 2, turuncu 3, kırmızı 5 mm ve üstü. Sırasıyla 38972/188, çift kol 120° ve yeni birleşik pozun 48. karesi. R205 ile iki çevrimdışı aday.

| Deneme | 38972/188 | c48_414 | 120° / 0,5 | Karar |
| --- | --- | --- | --- | --- |
| R205 | 4,958 mm | 3,318 mm | 1,828 mm | Yeniden açılan oyun adayı. |
| 207 | 5,344 mm | 5,180 mm | — | Komşu bölgede bozulma ve ters yüzey. Elendi. |
| 208 | 3,951 mm | 2,522 mm | 2,072 mm | Ön biçim düzeltildi. Yüksek açı kaybı var. |
| 209 | 4,349 mm | 2,505 mm | 1,828 mm | Düşük açılara ağırlık verildi. Normal ışıkta belirgin kazanç görülmedi. |

Son iki deneme ayrı 80 çıkışlı sinir ağıdır. Yeni asimetrik kol ve gövde dizisinde 30 örneğin tepe farkı R205, 208 ve 209 sırasıyla 3,015 / 2,925 / 3,016 mm. Üçünde de yeni ters üçgen yok. Bunlar sentetik bileşimler. Oyun modeli için kullanılan 65 ağırlıklı denetleyici 81 ağırlığa uygun değil. Net görsel iyileşme ve yeni yük verisi olmadan değiştirilmedi.

<details><summary>Aynı pozlarda yönlü ışık ve ölçümler</summary>

![Blender · tek kol, iki kol ve çapraz uzanma](control209back.jpg)

Blender · tek kol, iki kol ve çapraz uzanma. Aradaki fark küçük.

![Blender · yakın açılar](control209close.jpg)

Blender · yakın açılar. Son satırda önkol görüşü engelliyor. Yüzey hatası için üstteki renkli ölçümü kullanın.

</details>

[R205/check.json](R205/check.json) · [R205/split.json](R205/split.json) · [R205/novel.json](R205/novel.json) · [Study207/result.json](Study207/result.json) · [Study208/cachecheck.json](Study208/cachecheck.json) · [Study208/result.json](Study208/result.json) · [Study209/result.json](Study209/result.json) · [challenge.json](challenge.json)

## 05 Cilt ve bakır topuz

![Blender · sabit yüzle T146 ve ara T204, sağda yönlü ışık denemesi](maps202.jpg)

Blender · sabit yüzle T146 ve ara T204, sağda yönlü ışık denemesi. R205’te yüz rengi T205’e geçti.

MI_T205_Head üzerinde T205_BaseColor, T204_Normal ve bölgesel ince normal değişimleri kullanıldı. Göz altı, yanak ve dudakta ayrıntı kazancı azaltıldı. Burun ve alın daha belirgin bırakıldı. Yüzde mikro normal 1,024, yansıma 0,979, saçılma mesafesi 0,633 ve pürüzlülük çarpanı 1,039. Yüzün pürüzlülüğü için bağımsız yeni bir bölgesel harita doğrulanmadı.

MI_A202_Body için T_A202_BC 4096, T_A202_N ve T_A202_SRMF 8192. Beldeki daha önceki düzeltme korunarak el, diz ve diğer bölge maskeleriyle renk ve yüzey tepkisi ayarlandı. Mikro normal 1,045, yansıma 0,973 ve saçılma mesafesi 0,633. Kıyafetin örttüğü bel, baş–boyun sınırı ve hareketli yansıma tüm ışıklarda kapanmış sayılmıyor.

![Blender · H205 topuz, ense ve tepe](finalHair.jpg)

Blender · H205 topuz, ense ve tepe.

![Unreal · R196 üstte, R205 altta](hairUE0.jpg)

Unreal · R196 üstte, R205 altta. Tepe, arka ve ense. Canlı idle fazı değişebilir.

![Unreal · gölgede topuz hâlâ yer yer birleşiyor](hairUE1.jpg)

Unreal · gölgede topuz hâlâ yer yer birleşiyor. Şakak ve ayrımda tutam tekrarı görülebiliyor.

H181/H182 kontrolü korundu. H205’te 400 ön tutam ve 392 ense eğrisiyle birlikte tepe ve topuz akışı değişti. Alembic dönüş kontrolünde 104.623 ana, 2.103 serbest ve 938 kaş eğrisinin sırası ve konumları doğrulandı. Ana ve serbest tellerin çapı 0,076 ve 0,062 mm. Ana grup bağlı, serbest grup simülasyonlu. MI_H202_Auburn üzerinde Roughness 0,8 ve Scatter 0,355. Baş kopyasında iki saç bağı, kaş ve kirpik ayrı açıldı. Kulağın arkası, yüz ve yaka teması hızlı dönüşlerin tamamında doğrulanmadı.

[body_maps.json](body_maps.json) · [material_delta.json](material_delta.json) · [material_205.json](material_205.json) · [abc205_roundtrip.json](abc205_roundtrip.json) · [reopened_asset_slots205.json](reopened_asset_slots205.json)

## 06 Unreal · oyuncu ve süreklilik

**[Oyun kamerası · MP4](R205Native.mp4)** — Yalıtılmış -game · orijinal oyuncu omuz kamerası. Yön ve hız değişimi. Ayaklar kadraj dışında. 1152 × 720, 614 kare. 17,52 sn.

![R205 · kamera ve hız değişimi](R205Nativeshow.jpg)

R205 · kamera ve hız değişimi. İkinci omuz yönü ve ev ile orman ışığı sınanmadı.

**[Tam boy ve LOD · MP4](R205Play.mp4)** — Denetim kamerası · tam boy ve uzaklaşma. 331 ile 332 arasında 3,319 sn süre boşluğu korunmuştur. Geçişin kesintisiz olduğuna kanıt olamaz.

![Gerçek oyuncu · bekleme, koşu ve arka görünüş](R205Playshow.jpg)

Gerçek oyuncu · bekleme, koşu ve arka görünüş. Hareket seçimi ve giysi mevcut entegrasyondan geldi.

![Mesafeyle otomatik geçiş · baş ve bedende 0–1](R205PlayLOD.jpg)

Mesafeyle otomatik geçiş · baş ve bedende 0–1. Ana ve serbest saçın izlenen en büyük LOD değerleri 2,736 ve 2,921. Kesirli gösterge her uzak seviyenin kabulünü vermez. U4_Clav bu yürüyüşte sıfır kaldı.

| Kayıt | Kare | Süre, sn | Örnek/sn | En uzun aralık, ms | Tekrar |
| --- | --- | --- | --- | --- | --- |
| R205Native | 614 | 17.515 | 35.0 | 40.04 | 0 |
| R205Play | 681 | 20.46 | 33.24 | 3318.87 | 0 |
| R205Study | 702 | 17.53 | 39.99 | 31.52 | 0 |

Orijinal zaman damgalarıyla MP4 üretildi. Ek kare, hız değişikliği veya boşluk kesme yok. Video örneklemesi ile motor süresi ayrı ölçüldü. Tam boy kaydın boşluğuna tek başına GPU, animasyon veya kaydedici neden oldu denemiyor.

| Örnek penceresi | R196 GPU medyanı | R205 GPU medyanı | R205 GPU %95 |
| --- | --- | --- | --- |
| Yakın yüz | 14.754 ms | 14.596 ms | 16.158 ms |
| Hareket | 9.635 ms | 9.585 ms | 9.955 ms |
| Uzak | 8.389 ms | 8.549 ms | 8.957 ms |

Aynı test haritasında ve çözünürlükte kayıt pencereleri karşılaştırıldı. Kareler bire bir eşzamanlı değil. Beden, yüz, saç ve model birlikte değişti. Maliyet tek bir sisteme yüklenemez. Paketli oyun, ev ve orman için ölçüm yok.

[runtime.json](runtime.json) · [video_R205Native.json](video_R205Native.json) · [video_R205Study.json](video_R205Study.json) · [video_R205Play.json](video_R205Play.json) · [run_evidence.txt](run_evidence.txt)

## 07 Yeniden açılış ve devir

UE 5.9 · L_Sph_MoveTest / BP_GM_F204_Test_R205 / BP_F204_Test_R205. Oyun varlıklarının tamamı yerel projede. Bu rapor tek başına çalıştırılabilir oyun içermez. Üretim GameMode ve ortak iskelet değiştirilmedi. R195 ile R196 geri dönüş için korundu.

Dizinler kısaltıldı. Yerel UE projesinin kökünde, editör sırası boşken PowerShell başlatıcısını çalıştırın. Komut dosyası kilitleri ve bekleyen işleri kontrol eder. Yalnız bu süreçte BpGeneratorUltimate atlanır, SphAnatomyML ve SphLab202 yüklenir. A164Read editör incelemesinde kullanıldı. Manuel betik sözdizimi kontrolünden geçti. Kayıtlar aynı adayın denetim parametreleri eklenmiş açılışından alındı.

```text
& ".\Saved\AgentHandoff\Anatomy\AV12_A70\ML160\Review186\R202\Play-R205.ps1"
```

<details><summary>Başlatıcı parametreleri · yerel kökler kısaltıldı</summary>

```text
"sphirus_UE59/sphirus.uproject" /Game/Sphirus/Test/L_Sph_MoveTest?game=/Game/Sphirus/Anatomy/AV12_A70/BP_GM_F204_Test_R205.BP_GM_F204_Test_R205_C -game -windowed -ResX=1152 -ResY=720 -ini:Engine:[/Script/PythonScriptPlugin.PythonScriptPluginSettings]:bRunPipInstallOnStartup=False -NoSplash -ExecCmds="t.MaxFPS 40" -NoLiveCoding -log=R205Manual.log -PLUGIN=SphirusBuild/ML160Host/Plugins/SphAnatomyML/SphAnatomyML.uplugin -PLUGIN=SphirusBuild/Sph202Host/Plugins/SphLab202/SphLab202.uplugin -EnablePlugins=SphAnatomyML,SphLab202 -DisablePlugins=BpGeneratorUltimate
```

</details>

Olağan açılışta alınan hata `Plugin 'BpGeneratorUltimate' failed to load because module 'UECPSteamRuntime' could not be found.` Ayrıca kayıt sırasında ZenLocal bir kez `Insufficient Storage (507)` verdi. Başka proje ve önbellekler silinmedi. Yeni bir tam denemeden önce bu diskte çalışma alanı sağlanmalı.

Claude için · FromSlide ve ToSlide geçişlerinde Break Simulation Tick Params üzerindeki Moving Comps bağlantısı ile FChaosClothAssetStaticMeshImportNode_v2 yükleme hatası kontrol edilmeli. 38972/188’de sağ upperarm_fwd_r, upperarm_twistCor_01_r ve clavicle_r çevresinde kalıntı var. Bu bulgu hareket sisteminin hatalı olduğunu kanıtlamıyor. Yük taşıyan tutunma ve çift omuz için ortak kayıt gerekiyor. Kimodo, GASP, IK, Jolt ve kıyafet dosyaları değiştirilmedi.

```text
R202
sphirus_UE59\Saved\AgentHandoff\Anatomy\AV12_A70\ML160\Review186\R202
```

| Kaynak | İçerik |
| --- | --- |
| Source_A202_R205_F204.blend | Oyun bedeninin ortalama şekli, 64 alan ve baş. Yeniden açıldı. |
| Match_F204_T205_H205.blend | Saçlı, dokulu görünüş ve eşlenmiş kamera. |
| Maker202.blend | A yaklaşımındaki ayrı GNM başı. |
| Body206_surface_study.blend | Yüksek çözünürlük, aktarılan yüzey ve temel biçim. Yalnız kaynak. |
| Study_F207_T205_H207.blend | Yüz ve saç alternatifi. Yalnız kaynak. |
| R205/ | train.f32, cache.f32, morphs.f32, R202_NM.nmn, 4 LOD ve çift denetim girişleri. Dosya adında kalan R202, ML_R205 paket yolunu değiştirmez. |
| Study208/ ve Study209/ | Tek biçim kuralına dönüştürülen cache ve ayrı ağ deneyleri. |

[R205_Handoff.json](R205_Handoff.json) · [Manual.txt](Manual.txt) · [R205Native_exact.json](R205Native_exact.json) · [R205Play_exact.json](R205Play_exact.json) · [R205Study_exact.json](R205Study_exact.json) · [shared_check.json](shared_check.json)

Yerel araçlar ve yöntem belgeleri · [MetaHumanMaker](https://github.com/TREE-Ind/MetahumanMaker) · [Google GNM](https://github.com/google/GNM) · [Resmî v3 ağırlıkları](https://huggingface.co/google/gnm-v3) · [SciPy RBF](https://docs.scipy.org/doc/scipy/reference/generated/scipy.interpolate.RBFInterpolator.html) · [Epic ML Deformer](https://dev.epicgames.com/documentation/en-us/unreal-engine/ml-deformer-framework-in-unreal-engine). Kurulu ortam korundu. Üçüncü taraf modelleri, MetaHuman şablonları ve lisanslı dokular GitHub raporuna eklenmedi.

Bu yayında yalnız rapor ve inceleme kanıtları bulunuyor. Kaynak proje, lisanslı varlıklar ve özgün referansın ayrı kopyası yerelde korundu. Karşılaştırma paftaları özgün portreyi içeriyor.
