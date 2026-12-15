# SPHIRUS · H184 sonrası karakter incelemesi

**15 Aralık 2026 · UE 5.9 CL61469031 · A185–R189 ve J190–J193**

Son kayıtlı inceleme oyuncusu **F161 / A164 / H184 + MI_A185_Body + ML_R189**. J192 aynı oyuncuyla yapılan fizik karşılaştırmasıdır. J193 ayak ve gölge denemelerini içerir. Üretim oyuncusu ve varsayılan GameMode korunuyor. **REVIEW_REQUIRED** · `production_replaced=false` · `user_accepted=false`.

Belin arkasındaki siyah doku taşması ayrı kıyafet kopyasında giderildi. Öne kaldırılan kolda omuz geçişi yumuşadı. Sırt orta hattı ve yan bel desteği yeniden işlendi, kalça genişliği korundu. Yana kaldırmada kısa bir basamak, yavaşlamada sağ koltukaltında sıkışma ve ayak altında boşluk sürüyor. Jolt bu testte daha zayıf tepki verdiği için ana oyuncuda kapalı kaldı.

![Unreal 5.9 · R189 · kıyafetli test oyuncusunun duruşu ve hareketi, önden ve arkadan](images/r189-motion.png)

## Kesintisiz Unreal kayıtları

| Test ve video | Süre | Kare | Kayıt örneği/sn | En uzun aralık |
|---|---:|---:|---:|---:|
| [R188 · duruş, koşu, frenleme, yön ve mesafe](video/r188.mp4?raw=true) | 17,53 sn | 701 | 39,93 | 55,18 ms |
| [R189 · bel değişikliği sonrası kıyafetli hareket](video/r189.mp4?raw=true) | 17,52 sn | 701 | 39,96 | 47,08 ms |
| [J192 · Chaos, Jolt, sıfır girdi ve ileri hareket](video/j192.mp4?raw=true) | 29,87 sn | 1.194 | 39,94 | 40,22 ms |

1152 × 720, normal hız, değişken kare aralığı. MP4 kopyalarındaki 2.596 sunum zamanı özgün MOV dosyalarıyla 1/90.000 saniye tabanında tek tek eşleşti. Kaynak izlerinde birebir tekrar yok. Ara kare eklenmedi. Aralıklar zaman zaman 33,3 ms’yi aştığından çok kısa temasların tamamı görülemeyebilir. Bu sayılardan motor FPS’si veya tek başına saç maliyeti çıkarılamaz. [Kayıt zamanları ve SHA-256 özetleri](video.json).

## H184 çıkış noktası ve sürüm ilişkisi

| Aşama | Değişiklik ve sınırı |
|---|---|
| H184 | `SKM_F161_Head` + `MI_T146_Head`, `SKM_A164_Body` + `MI_A101_Body`, `AS_A164`, `GC_A164` ve `ML_A164`. Test oyuncusu `BP_F161_Test_H184`. |
| A185 | A104 / D1 bel hatasının kök nedeni ayrıldı. Kıyafete özel ve A164 ile kullanılan iki materyal kopyası hazırlandı. |
| R186–R187 | Mevcut Epic ML Deformer yolu ve veri eşlemesi incelendi. Omuz hedefleri ve çıkış şekilleri sınandı. Tam yeniden eğitim denemesinden ayrı olarak A164 kodlayıcısını koruyan yol sürdürüldü. |
| R188 | Omuz çıktıları ve bölgesel beden biçimi güncellendi. Kaynak, hareket ve Unreal hedef karşılaştırmaları yapıldı. |
| R189 | Yalnız yan bel geçişi yeniden dengelendi. Hareket katsayıları korundu. |
| J190–J193 | Ayrı fizik deneyi, geri sekme, ayak desteği, ML zamanlaması ve kaburga gölgesi incelendi. Kalıcı Jolt geçişi yapılmadı. |

## A185 · Beldeki siyah alan

![Unreal · A104 D1 · LOD0 · yürüyüşte yan bel ve beklemede arka bel, önce ve sonra](images/a185-waist.png)

D1’de beden maskesi beyazken ve iç giyim katmanı gizliyken koyu alan hâlâ görünüyordu. `T_Sph8_Body_BC` üzerindeki opak renk P45 üzerinden `T_A101_BC` haritasına geçmişti. Aynı geometride yalnız temel renk haritası değiştirildi. `T_A185_BC` için açıkta kalan yan ve arka yüzey komşu ten rengiyle tamamlandı. Ön karın, alt örtü, alfa, UV, normal ve SRMF korundu.

Yeniden açılan `BP_A185_D1` kopyasında Manny ve kıyafetin dokuz ataması `MI_A185_Body_W70` kullandı. Bekleme, yürüme, çömelme ve yüksek diz gözden geçirildi. Yüksek dizdeki çapraz gölge temel renk görünümünde yoktu. Kordon çevresindeki kıyafet açıklığı ayrı kaldı. R188 ve R189’da A164 kendi maskesini taşıyan `MI_A185_Body` ile çalıştı.

## R186–R188 · Omuz ve ML Deformer

`CharacterMesh0` hareket sürücüsü. Görünür `Manny` bileşeni A164 bedenini taşıyor. `ABP_A51_Anatomy` sonrasında `ABP_A164_Anatomy` ve SphArc, ardından tek Epic ML Deformer bileşeninde Neural Morph Global çalışıyor. `SphAnatomyML` bu bileşeni kullanıyor. `A164Read` tanı ve okuma için kullanıldı, R188 oyun sürecinde gerekmedi.

636 kare, 30 Hz, 342 eklem, 30.455 kaynak noktası, santimetre, Z yukarı. İki yandaki köprücük, üst kol, önkol, uyluk ve baldırdan 10 yerel dönüş × 6 bileşen giriyor. **45 kanal, 44 öğrenilmiş katsayı ve bir sabit ortalama alanıdır.** Omurga ile boyun doğrudan girdi değil. Omuzun 16 çıkış şekli yeni hedeflere uyarlandı. Temel eğriler hedefe ikinci kez eklenmedi.

![Unreal · R188 LOD0 · soldan sağa ML kapalı, ML açık, GC_R188 hedefi](images/r188-shoulder.png)

Satırlar yukarıdan aşağıya yana 140°, öne 140°, yana 120° ve kol aşağıda. Aynı oyuncu bileşeni, `AS_R188`, LOD0 ve `M_R187_Probe` kullanıldı. Post-process ve ek morph katmanları bu tanıda kapalı. Kapalı–açık farkında hem ortalama hem hareket bileşeni bulunuyor. Bunlar eğitim pozları. Baş tanı için gizlendi. Hedefin normalleri ve arka planı bir miktar farklı. İki örnekteki yükleme uyarısından sonra hedef görüntüsü beklenerek alındı.

Öne 140°’de tepe ve yanındaki çukur yumuşadı. Yana 140°’de kısa gölgeli basamak kalıyor. Bağımsız görsel inceleme de aynı farkı buldu.

| Dönüş ve uzanma · 27 farklı örnekte etkin bölgenin tasarlanan hedefe ortalama uzaklığı | mm |
|---|---:|
| ML kapalı | 1,112 |
| R187 | 0,416 |
| R188 | 0,129 |

Aynı girdiyi tekrar eden 28 örnek dışlandı. Geliştirmede incelenen bu grup kör doğrulama sağlamaz. Ayrı C48/414 örneğinde sağ üst kolda yerel hata 3,32 mm’ye ulaştı. Değerler seçilen hedefe uzaklığı ölçer. Gerçek insan anatomisine bir benzerlik yüzdesi vermez.

İki kol kaldırma, gövde, dirsek ve önkol dönüşüyle oluşturulan 121 örnekte 120 ayrı girdi vardı. Hiçbiri eğitim girdisiyle birebir eşleşmedi. Bu bir kaynak testi. Gövdeye göre yaklaşık 160° yükselişte köprücük 15,7°, yardımcılar 7,3–7,9° yerel dönüyordu. Omuzun arkasında kalan çökme ve en düşük imzalı izdüşüm oranının 0,612’den 0,507’ye düşmesi nedeniyle yüksek açı kabulü açık.

Boyun sınırında 92 eş konum arasındaki fark 0,041 mm’yi geçmedi, normaller yaklaşık 31° ayrıldı. Köşeler ve UV’ler korunarak Blender’da yalnız normaller paylaşıldığında ince çizgi kayboldu. Geniş gölge kaldı. Kalıcı Unreal yüzey düzeltmesi henüz doğrulanmadı.

## Sırt, karın ve uzuvlar

![Blender · solda A164, sağda R188 · duruş, tek kol uzanma, dönüş](images/r188-back.png)

Orta hattın iki yanına yumuşak destek eklendi. Geçiş altta bele doğru sönüyor, üstte kürek kemiği altından yana açılıyor. Aynı 45 katsayıyla ölçülen en büyük yerel yer değiştirme seçilen anlarda 1,65–1,72 mm. Bu değer omurga kanalının derinliğini göstermez. Özgün kıyafet sırttaki bu bölümü örtüyor. Modeldeki geçiş bir tasarım kararı.

![Blender · R187 ve R188 · diz, baldır, aşil, parmak kökleri ve kol](images/r188-limbs.png)

Diz kapağı çevresi, baldır, aşil ve parmak köklerine sınırlı biçim desteği uygulandı. Kol boyu ve iskelet korunuyor. [Karın kontrolünde](images/r188-core.png) nötr, uzanma, eğilme, dönüş ve yavaşlama için ön, üç çeyrek ve yan açılar incelendi. Seçilen ön merkezde bu beş örneğin ML farkı sayısal yuvarlama düzeyinde kaldı. Alt karın dolgunluğu korundu. Koyu turkuaz alanlar Blender inceleme maskesi. Kıyafet, son cilt, taban teması ve derin çömelmede aynı ayrıntıların kabulü açık.

### Önden ve arkadan hareket

![Unreal R188 · kıyafetli bekleme, hızlanma, dönüş, mesafe değişimi](images/r188-move.png)

İlk 12,8 saniyeden 511 poz çözüldü. Önden ayaklar dışa dönük, eller gövdeye yakın. Bekleme, özgün referansın rahat duruşuna göre daha tetikte görünüyor. Arkada omuz ve pelvis karşı hareket ediyor. Omuz çizgisi seçilen bekleme anında 0,91°, koşuda 4,02 saniyede 12,25° eğimli. Bu tek ölçüyle animasyon değişikliği yapılmadı. Hareket incelemesinde 3,6–4,8 sn arasında omuz yükselişi ve öne uzanma, 8,5–9,6 sn arasında bilek ve parmak kapanışı öne çıkıyor.

![Blender · solda A164, sağda R188 · sağ arka koltukaltı, frenlemenin üç anı](images/r188-brake.png)

Yaklaşık 4,72 saniyede bir üçgende imzalı izdüşüm oranı ML öncesi 0,342 iken ML ile 0,292 oldu. Bu yerel sıkışma artışı, ortalama omuz sonucunun arkasında bırakılmamalı. İncelenen karede ek yön ters dönmesi bulunmadı.

## R189 · Bel ve kalça dengesi

Kalça boyutunu korudum. Yan belin hızla daralması ve dışa açılan şort paçaları kalçayı daha büyük gösteriyordu. Önceki denemede sağ kaburgaya taşan etki sınırlandı. Nötr modelde 2,5 mm aralıklı yatay kesitlerden alınan önden genişlikler aşağıda. Referansta bel kıyafet altında. Bu değerler çevre ölçüsü veya kişiye önerilen oranlar olarak kullanılamaz.

| Bölge | R188 | R189 |
|---|---:|---:|
| Yan bel | 23,34 cm | 24,47 cm |
| Kalça ve üst uyluk | 38,18 cm | 38,18 cm |
| Omuz | 43,57 cm | 43,57 cm |

R188 ağı ve 44 hareket bileşeni korundu. R189 yan bel düzeltmesi ortalama alanda tek kez uygulanıyor. Önceki hareketten 511 ve ek 223 pozda etkilenen yüzey kontrol edildi. R189’da yürüyüş ve koşuda yeni bir bel kırılması görülmedi. Tişört sırtındaki yatay kat ve şortun köşeli bitişi kaldı. Kıyafete uyum için bedene ters bir kat işlenmedi.

## J190–J193 · Fizik tepkisi ve ayak desteği

![Unreal · R189 · solda Chaos, sağda Jolt, üstte ön, altta arkadan omuz detayı](images/j192-impulse.png)

R189’un olağan bileşen taramasında Jolt yoktu. Mevcut JoltLab eklentisi yalnız deneyde dışarıdan yüklendi. Chaos tarafında `SphPhysAnim` ve `IMP_Fire`, Jolt tarafında biri yüksüz iki `FSphJoltWorld` örneği kullanıldı. `CharacterMesh0` üzerinde `PA_UEFN_Mannequin` ve `ABP_Sph_GASP` çalıştı. Kapsül ve kök CMC’de kaldı. Jolt yalnız `spine_02` ve üst dalında yüksüz eşine göre dönüş farkı uyguladı. Deneyde eşzamanlı kemik yazımı gözlenmedi.

Sol üst kol kütle merkezine içeri doğru 160 cm/sn hız değişimi verildi. 1,80 kg için 2,88 N·s. Karışım ağırlığı 0,55, geçiş 0,35 sn. Jolt tarafında 120 Hz, 23 gövde ve 22 eklem kullanıldı. Çevre yalnız gerçek zemin yüksekliğinde 6 × 6 m düz vekille temsil edildi. Çarpan cisim, temas algılama, denge adımı ve darbe sırasında manevra sınanmadı.

| J192 kaydında olay | Zaman | Dirsek içeri | Ters sekme | Gövde | Boyun |
|---|---:|---:|---:|---:|---:|
| Önden Chaos | 0,85 sn | 6,89 mm | 0,01 mm | 0,93 mm | 2,79 mm |
| Önden Jolt | 5,37 sn | 0,92 mm | 0,16 mm | 0,32 mm | 0,73 mm |
| Arkadan Chaos | 9,90 sn | 6,75 mm | 0,00 mm | 0,60 mm | 2,36 mm |
| Arkadan Jolt | 14,43 sn | 1,54 mm | 0,29 mm | 0,33 mm | 0,87 mm |

18,95 ve 23,50 sn’de sıfır girdili tekrarlar, 27,2 sn’de ileri komutu var. Tabloda darbesiz hareket çıkarıldıktan sonraki sürücü ölçüleri bulunuyor. Başlangıçta 12 sürücü eklemi eşleşti. Sonradan işlenen görünür bedende ön çiftte en çok 0,44 mm, arka çiftte 2,00 mm fark vardı. Darbesiz tekrarla başlangıç farkları 5,2 mm’ye yaklaşıyor. Bu nedenle küçük görünür titreşimlere kesin bir fizik nedeni atanmadı.

Yüksüz vekil sapması çarpışma filtreleri ve yerçekimi telafisiyle 19,12 cm’den yaklaşık 4,71 cm’ye indi. J192’de konum ve hız takibi ayrılınca yaklaşık 1,7 mm ters sekme 0,3 mm altına indi. Ancak içeri yönlü tepki ve gövde aktarımı zayıf kaldı. 450 ms sonrasında sürücüde kalıcı fark ölçülmedi. İleri komutuyla hız 179,66 cm/sn’ye ulaştı. **Bu senaryoda Jolt’a geçiş için fayda gösterilemedi.**

![Blender · UE pozlarından yeniden hesaplanan sırt · üstte Chaos, altta Jolt · öncesi, tepki, dönüş](images/j192-back.png)

1.222 örnekte görünür poz en iyi aynı karenin ML katsayılarıyla eşleşti. 44 katsayıda RMS farkı 1,21 × 10⁻⁷. İtişlerde tekil girdi aralıkları aşılmadı. Yüksüz tekrara göre ML’nin en büyük ek yüzey katkısı yaklaşık 0,017 mm. Bu sonuçla yeniden eğitim yapılmadı. Yürüyüşte 27,62 sn civarında sağ uylukta 6D dönüş bileşeni eğitim sınırını 0,2235 aştı. İlgili birleşik pozda hedef yüzey karşılaştırması gerekiyor.

### Ayak ve kaburga tanısı

![Unreal · J191 · ayak ve zemin arasında kalan boşluk](images/j191-feet.png)

Taban tahmini solda 11,6 mm, sağda 12,7 mm yukarıda. İki fizik yolunda da benzer. J193’te sürücü 11,6 mm aşağı alındığında sol ayak eklemi 9,36 cm’den 9,40 cm’ye geldi. Yalnız görünür gövdeye verilen ofset sonraki değerlendirmede sıfırlandı. Kalıcı ofset bırakılmadı. [Hareket başlangıcı](images/j192-stride.png) ile birlikte son ayak IK ve görünür poz yazımı üzerinde incelenmeli. Son yazıcı kesinleşmedi.

![Unreal · AS_R189 kare 126 · sol kol 120° · gölge ve ML kontrolü](images/j192-ribs.png)

Üst sıra ML kapalı, açık ve `GC_R189` hedefi. Alt sıra beden gölgesi kapalı, tangent yeniden hesabı kapalı ve başlangıç tekrarı. LOD0, sade materyal, post-process kapalı. Tarama gölge kapanınca kayboldu ve geri açılınca tekrar görüldü. Yerel 1.235 üçgende yön değişimi bulunmadı. J193’te temas ve çift taraflı gölge, inset, ekran ışını ve VSM normal bias denemeleri çizgiyi çözmedi. Tangent deneyi tek başına kesin sonuç vermedi. Ortak ışık veya materyal ayarları değiştirilmedi.

## Yüz, cilt, saç ve LOD

![UE · J191 · F161 ve H184 · ortam ışığı, dolgu ışığı, tepe, şakak ve ense](images/j191-hair.png)

Özgün portre yerel kimlik referansı olarak incelendi. Kamera, ifade ve ışık farkı nedeniyle F161’in geometrisi bu turda değiştirilmedi. Üst sırada aynı baş, solda ortam ışığı ve sağda tanı dolgusu var. Yüz ve saç birlikte açılıyor. Tepe yansıması geniş, ense gölgede toplu ve topuz referansa göre daha tek parça. Bu açılardan kaş, göz kapağı, ağız, bakış ve doğal ifade kabulü verilemez.

H181 eğrileri, `GR_H182_Main/Loose`, `GB_F161_H182_Main/Loose` ve iki grupta `MI_H184_Auburn` korundu. Başlangıç çapları 0,076 / 0,062 mm, kök ve uç katsayıları 1. Main bağlı, Loose simülasyonlu. R188 izinde baş ve beden LOD0–1, ana ve serbest saç gruplarında bildirilen değer aralıkları 0–2,744 ve 0–2,923 idi. Alt seviyelerde düzeltme ve hareketli temas kontrolü sürüyor. Normal harekette `U4_Clav` ve `A51_High_L` sıfır kaldı. Bunlar için yüksek açı ve etkin LOD ölçümü gerekiyor.

## Yerel yeniden açma ve devir

- **Kaynaklar** Proje içindeki `Saved/AgentHandoff/Anatomy/AV12_A70/ML160` altında `Final164` H184 başlangıcını, `Waist185` renk düzeltmesini, `Review186` R186–R189 kayıtlarını tutuyor. `Source_A164_R188_F161.blend` 115, `Source_A164_R189_F161.blend` 116 şekil anahtarıyla yeniden açıldı. `189 lateral waist` düzenlenebilir. İskelet ve topoloji korundu. `MI_AV10c_Body` için yalnız test oturumunun bellek kopyası geri yüklendi. Disk özeti değişmedi.
- **Test oyuncusu** UE 5.9’da ayrı test oturumunda `/Game/Sphirus/Test/L_Sph_MoveTest` ile `/Game/Sphirus/Anatomy/AV12_A70/BP_GM_F161_Test_R189` kullanılır. `BP_F161_Test_R189` üzerindeki görünür Manny, `SKM_A164_Body`, `MI_A185_Body` ve `ML_R189` ile eşleşmeli. Eşlik eden animasyon ve hedef `AS_R189` ve `GC_R189`. Haritanın varsayılan ayarı değiştirilmedi.
- **Yerel inceleme** `Review186/index.html`, `Review186/index189.html` ve `Review186/J190/index.html` ile kayıtların ayrıntıları açılır. Jolt tekrar koşulları `J190/replay.txt` ve `J190/jolt_handoff.json` içinde. Bu açık rapor kaynak modelleri, kullanıcı referanslarını, proje paketlerini veya eklenti ikililerini dağıtmaz.
- **Normal açılış** Testler `BpGeneratorUltimate` devre dışı, yalıtılmış `-game` akışında yapıldı. Eklenti CL60738873, motor CL61469031. `UECPCore` ve `UECPSteamRuntime` yükleme sorunu, FromSlide / ToSlide içindeki Moving Comps pinleri ve ev haritasında `BP_LakeSpline.GetStaticMeshes` kaydı açık. Normal proje, üretim GameMode’u ve paketlenmiş oyun doğrulanmadı.

## Kalan kabul kontrolleri

| Sorumluluk | Sonraki kontrol |
|---|---|
| Beden ve ML | Sağ arka omuz, frenlemede koltukaltı, 120° kaburga gölgesi ve boyun sınırını son ciltle doğrula. Yüksek diz, derin çömelme, tutunma ve iniş ailelerini ayrı hedeflerle sına. |
| Yüz ve cilt | Eşlenmiş nötr portre, iki üç çeyrek, kapak–küre teması, kısa ifade dizisi ve baş–boyun geçişini normal oyun ışığında kontrol et. |
| Saç | Tepe yansıması ve ense ayrışmasını ışık ve tel yönünden ayır. Main ve Loose bağlarını, yaka temasını ve uzak LOD’u hareketle göster. |
| Hareket ve kıyafet | Claude’un hareket ve kıyafet adayında son ayak yerleşimi, taban yükü, sırt katı, kordon ve şort açıklığını R189 ile birlikte denetle. |
| Entegrasyon | Uyumlu eklenti derlemesi ve ortak geçiş grafikleri düzeldikten sonra varsayılan açılışta aynı oyuncu, hareket ve temaslar tekrar doğrulanmalı. |

Her ana alanın birleşik kabulü açık. Bu kayıt karakterin üretime alındığını veya estetik olarak onaylandığını ifade etmiyor.
