# SPHIRUS · R195 karakter incelemesi

**15 Aralık 2026 · Unreal Engine 5.9 · F195 / A195 / ML_R195 / H182–H184**

**REVIEW_REQUIRED** · `production_replaced=false` · `user_accepted=false`

R195 kaydedildi ve ayrı Unreal oturumunda yeniden açıldı. Yüz ve kaş biçimi, koltukaltı ağırlıkları ve omuz hedefleri değişti. Normal proje açılışı, zemin teması, bazı yüksek açılar ve yeni hareketlerin otomatik seçimi açık kaldı. [Önceki R189 ve J193 raporu](../sphirus-av12-post-h184-r189-j193-2026-12-15/README.md)

![F195 · F161 ve özgün portre](F195_source.png)

*Özgün portre, F161 ve F195. Blender başları aynı tahmini kamerada, T146 cilt ve H181 kaynak saçla.*

## Videolar

| Kayıt | İçerik |
|---|---|
| [Unreal · GASP](R195_Game.mp4?raw=true) | 17,54 sn · 565 kare · Yürüyüş, koşu, fren ve uzaklaşma |
| [Unreal · Mimik](R195_Expressions.mp4?raw=true) | 17,53 sn · 702 kare · Kontrollü ARKit ifadeleri |
| [Unreal · Kimodo A](R195_Kimodo.mp4?raw=true) | 9,28 sn · 298 kare · İlk yürüyüş ve dönüş |
| [Unreal · Kimodo B](R195_Alt.mp4?raw=true) | 9,29 sn · 300 kare · Alternatif yürüyüş ve dönüş |
| [Kimodo · SOMA](Kimodo195.mp4?raw=true) | Çevrimdışı iskelet incelemesi |

Oyuncu kaydında otomatik hareket seçimi etkin. İki Kimodo kaydı kontrollü oynatmadır. Normal açılış hatası nedeniyle Unreal testleri ayrı `-game` süreçlerinde çalıştırıldı.

[▶ Videoyu aç](R195_Game.mp4?raw=true) · Unreal · L_Sph_MoveTest · gerçek GASP hareketi, betikli tuş girdileri ve inceleme kamerası. 1152 × 720, 565 farklı kare, 17,54 sn. Ortalama 32,16 kayıt örneği/sn ve en uzun aralık 40,2 ms. Görüntü zamanları korunuyor. Bu değerler motor FPS ölçümü değildir.

## Kabul durumu

| Alan | Durum | Kanıt ve kalan iş |
|---|---|---|
| Kayıt ve tekrar açılış | Doğrulandı | İkinci editör okuması, SKM, malzeme, 30 yerel ağırlık değişimi, Epic ML ve bağlar. Ardından ayrı oyun süreçleri. |
| Yüz ve ifadeler | Kısmi | Kimlik F161 üzerinden korundu. F195 daha yakın, göz altı ve kaş ucu, ağız içi temas ve doğal ifade grafiği açık. |
| Anatomi ve cilt | Kısmi | A195 gövde, omuz ve sınır kıyasları. Ayak kemeri, diz ve aşil ayrıntısı, boyun gölgesi, kostüm arkası ve hareket altında son cilt açık. |
| ML ve LOD | Kısmi | R195 tek Epic bileşeniyle çalışıyor. Ek omurga deneyi çevrimdışı. Yüksek açı ve düşük LOD ortak grafiği açık. |
| Saç ve kaş | Kısmi | Dört yeni bağ, yeni kaş ve uzaklaşma kaydı. Gölgede topuz ve yaka teması açık. |
| Kimodo ve GASP | Kısmi | Üretim, aktarım, kontrollü oynatma ve mevcut seçici kaydı var. Yeni klipler otomatik havuzda yok. |
| Fizik ve zemin | Kısmi | J192 yeniden değerlendirmesi ve iki düz zemin deneyi. Kalıcı IK, eğim ve basamak açık. |
| Olağan proje açılışı | Engelli | BpGeneratorUltimate dış bağımlılığı normal yüklemeyi durduruyor. |
| Paketli oyun | Denenmedi | Üretim dünyasında birleşik doğrulama yapılmadı. |

## Yüz, saç ve cilt

Kayıtlı GNM kamera tahminini kullandım. F194 denemesinde ifade sertleşince F161’e dönüp şakak, göz çevresi, yanak, burun tabanı, ağız düzlemi ve çene desteğini ayrı katmanlarla değiştirdim. Önceki MetaHuman DNA’sı korundu. Kaş telleri GR_F195_Brow olarak yenilendi.

![FaceAngles195](FaceAngles195.png)

*Blender · saç kapalı F195 ve T146. Profiller tasarım kontrolü. Özgün portre tam yan görünüş sağlamıyor.*

![Clay195](Clay195.png)

*Blender · kil malzemede F161 ve F195. Gözler inceleme malzemesi.*

![UE195Face](UE195Face.png)

*Unreal · kayıtlı oyuncu, ayrı oyun açılışları. Canlı duruş ve bakış birebir aynı olmayabilir.*

| 646 px görünüş | Ağız genişliği | Kapak | Kaş | Burun | Dudak | Çene | Yanak |
|---|---|---|---|---|---|---|---|
| Özgün | 113.1 | — | — | — | — | — | — |
| F161 | 118.8 | 3.5 | 8.2 | 5.9 | 6.6 | 8.9 | 4.2 |
| F195 | 114.2 | 3.4 | 6.4 | 5.3 | 6.3 | 6.2 | 4.0 |

Ağız genişliği iki köşe arasıdır. Son altı sütun aynı kameradaki MediaPipe noktalarının ortalama uzaklığını piksel olarak gösterir. Ölçümler perspektif ve nokta seçiminden etkilenir. Göz altında ve yanakta portredeki yumuşak geçişin bir bölümü eksik. Kaş dış ucu hâlâ ince, çil dağılımı düzenli görünüyor. Cilt haritalarını değiştirmedim.

[▶ Videoyu aç](R195_Expressions.mp4?raw=true) · Kontrollü ARKit eğrileri · 702 farklı kare, 17,53 sn, en uzun aralık 29,7 ms. Yüzde nötr duruş, kapama, bakışlar, kaş, hafif gülümseme ve kısa çene hareketi. Sondaki kamera dönüşü doğal baş hareketinin yerine geçmez.

![UE195Expression](UE195Expression.png)

*Kontrollü ifade örnekleri. Güçlü yan ışıkta alın ve burunda ayrıntı kaybı var.*

![R195 Sac](R195_Sac.png)

*Unreal · H182 Main / Loose ve MI_H184_Auburn. H181 eğrileri korundu. Saç kökü, ense ve topuz incelemesi.*

Baş malzemesi MI_T146_Head, beden MI_A185_Body. R195’in uzaklaşma kaydında gövde ve baş 0–1 düzeylerini, ana saç 0–2,744 ve serbest saç 0–2,922 aralığını gördü. Bunlar bildirilen LOD değerleri. Main bağlı, Loose simülasyonlu. Kök ve uç katsayıları 1. Sahne gölgesinde topuz telleri yer yer tek kütle okunuyor. Kulak, yanak ve kıyafet yakasının tüm etkileşimleri doğrulanmadı.

## Beden ve yüzey

![InGame195](InGame195.png)

*Unreal · A195 ve mevcut inceleme kıyafeti. Solda ters ışık, sağda doğrudan ışık. Kamera ve ışık farklı olduğu için bu çift değişim ölçmüyor.*

![Body195](Body195.png)

*Blender · A195, önden arkaya altı yön. Renk ayrımı inceleme maskesine ait. Statik beden, oyuncunun canlı boşta duruşundan ayrıdır.*

![Anat195](Anat195.png)

*Blender · el, diz, baldır, ayak, omuz ve sırt. Diz kapağı, el sırtı ve ayak bileği yumuşak okunuyor. Örtülen alanlar ve avuç içi için bu görüntü yeterli değil.*

Bel ve pelvisin genişliğini yeniden değiştirmedim. Özgün paftada giysinin altındaki sınır görünmediğinden daha ince bir bel veya dar bir kalça için güvenilir ölçü yok. Duruşta hafif diz bükülmesi ve arkada tişört yığılması var. Omurga hattı üstte maskenin, oyunda kumaşın altında. Sırt biçimi, diz ve ayak kemerinin son oyun kalitesi açık.

![AbdFinal](AbdFinal.png)

*Blender · karın, nötr ve beş farklı poz. Her satır önden, 38° ve yandan. Renk sınırındaki dişler yüz seçimi. Gömülü göbek çukuru dönüşte sertleşiyor. Yan siluette ayrı bir yumru sürekli görünmedi. Derin çömelme rekonstrüksiyonunda pelvis ayağın altına indiği için o pozu dışarıda tuttum.*

## Omuz, boyun ve Epic ML Deformer

![UEShoulder](UEShoulder.png)

*Unreal · her satır soldan sağa ML kapalı, açık, GC_R195 hedefi. AS_R195 kareleri 28, 32, 126 ve 452. Aynı satırda kamera ve ışık sabit. M_R187_Probe tanı malzemesi. Hedef sütununda beden gizli, cache görünür.*

Kayıtlı Manny üzerinde SphAnatomyML ile tek Epic Neural Morph Global çalışıyor. 636 örnek, iki taraftan köprücük, üst kol, önkol, uyluk ve baldırın yerel dönüşleri, 60 sayı. 44 katsayı ve bir ortalama alan. R186 ağını sabit tuttum. R189 yan bel ortalamasını bir kez koruyup A195 için yüzey alanlarını yeniden uydurdum. Sıfırdan ağ eğitimi yapmadım.

Önceki temel şeklin ikinci kez uygulanmasını hedef hesabından çıkardım. Yakın köşelerde ayrışan ağırlıkları 30 noktada eşledim. Yerel kontrolde nötrdeki 16 ters yön işareti sıfıra indi. Test edilen bölge dışında işaretler kaldı. Omuz hedefinde 140° basamağını ve 160° çökmesini dar bir çizgiyle bastırmadan yumuşattım. Üst kol birleşiminde hâlâ küçük bir köşe görünüyor.

| Poz | Hedefe önce / mm | Sonra / mm | En büyük son fark / mm |
|---|---|---|---|
| Nötr | 0.031 | 0.030 | 0.504 |
| Yana 140° | 0.322 | 0.172 | 0.966 |
| Yana 160° | 0.303 | 0.247 | 0.995 |
| Öne 120° | 0.322 | 0.290 | 1.082 |
| Çift kol | 0.651 | 0.576 | 1.914 |

Tablo yerel hesapla hedefe uzaklığı gösteriyor. İnsan anatomisine benzerlik ölçmüyor. Dış görünüşte fark küçük, özellikle 126’da tarama ışığa bağlı olarak daha baskın. Karşılaştırma AS_R195 ile doğrudan poz veriyor. Normal GASP hareketindeki post-process ve yüksek açı düzeltmeleri ayrı sınanmalı.

![R195 omuz](R195_omuz.png)

*Blender · 140° ve 160° ilk ve düzeltilmiş hedef.*

![ML g38972 188](ML_g38972_188.png)

*Blender · R189 oturumu 38972, örnek 188. ML kapalı ve iki uygulamanın sağ arka koltukaltı.*

Sağ arka koltukaltında en sıkışan yerel yönlü alan oranı R188 4,722 sn için 0,292 → 0,700 ve R189 4,724 sn için 0,289 → 0,699. Bu eşleştirilmiş yüzey hesaplarıdır. Yüksek değerin tek başına doğal görünümü kanıtladığı düşünülmemeli.

![UE195Shadow](UE195Shadow.png)

*UE gölge deneyi · normal, bedenin gölge dökümü kapalı, LOD1.*

![Method195](Method195.png)

*UE · standart, temas ve iç gölge denemeleri. Arkadaki tarama kaldı.*

Beden gölgesini kaldırınca tarama kayboluyor. Temas gölgesi ve inset değişikliği tek başına yetmedi. Ortak gölge ayarlarını ve son oyuncunun gölgesini korudum. Son cilt, gölge örneklemesi ve poz normalinin ayrı payı hâlâ açık.

![Neck195](Neck195.png)

*Blender · boyunda mevcut sonuç, konum deneyi ve ortak normal teşhisi. Son iki görünüm oyuna taşınmadı.*

92 eşte iki kol kalkınca en büyük sınır açıklığı yaklaşık 0,585 mm ve normal ayrımı 48,7°. İlk deneme nötrü 2,79 mm bozdu. Nötrü koruyan ikinci denemede açıklık yaklaşık 0,002 mm’ye indi fakat normal farkı yaklaşık 48° kaldı. İki parçayı körlemesine kaynaklamadım. Bu sonuç yüz ve bedenin oyun içi teğet eşlemesini açık bırakıyor.

102 deneme pozunun 74 tanesinde girişin en yakın eğitim örneğinden uzaklığı 0,001 üzerinde. Bunların 10 tanesinde ortalama hata arttı. Bazı örneklerde aynı hareket ailesi kullanıldı. Bu listeyi bağımsız hareket kabulü olarak kullanmadım.

![C48 414](C48_414.png)

*C48/414 · sağ üst kol, Blender. Yerel tepe farkı yaklaşık 3,33 mm. Özellikle köşe 29422 yeniden incelenmeli.*

![J192Thigh](J192Thigh.png)

*J192 · 35996 kaydı, 27,612 sn. Sağ uylukta ML açık ve kapalı en büyük fark yaklaşık 0,028 mm. Hedef kaliteyi belirleyecek güçlü bir görsel fark yok.*

Aynı on girdiye farklı sırt hareketi verildiğinde hedefler yaklaşık 3 mm ayrılabildi. Beş omurga dönüşünü kullanan çevrimdışı ek modelde aynı aileden %25 ve %75 ara açılarını sakladım. Yana 160° en yüksek sapma yaklaşık 2,27 mm’den 0,33 mm’ye indi. Boyun ve omurga girdili bağımsız aile testi ve Unreal eğitimi açık. Oyunda bu ek modeli ikinci sürücü olarak bağlamadım.

Kayıtlı yürüyüşte A51_High_L ve AV12_U4_Clav sıfır kaldı. Manuel yüksek açı karşılaştırmasında normal grafik devrede olmadığı için bu iki düzeltmenin alt LOD kabulü yapılamıyor.

<details>
<summary>Ortalama hatanın arttığı 10 örnek</summary>

| Kayıt | R189 / mm | R195 / mm | En kötü nokta / mm |
|---|---|---|---|
| test_both_0_45 | 0.04001 | 0.04010 | 0.361 |
| c48_40 | 0.00697 | 0.00699 | 0.186 |
| c48_120 | 0.03316 | 0.03318 | 1.181 |
| c48_207 | 0.02413 | 0.02415 | 0.403 |
| c48_414 | 0.09366 | 0.09376 | 3.329 |
| c48_570 | 0.09492 | 0.09547 | 1.372 |
| c48_581 | 0.07608 | 0.07615 | 1.030 |
| c48_628 | 0.11822 | 0.11826 | 1.689 |
| twistReach01 | 0.00227 | 0.00227 | 0.507 |
| twistReach02 | 0.00671 | 0.00671 | 0.457 |

</details>

## Oyuncu, fren ve zemin

![R195 Steps](R195_Steps.png)

*Unreal · 34784 koşusu. Kare etiketlerinde giriş saati var. İlk örnek girdiden 164,5 ms sonra. Ön ve arka açı aynı kesintisiz kayıtta.*

| Komut | İlk hareket¹ | Bırakma hızı | Fren mesafesi² | Videoda fren |
|---|---|---|---|---|
| İleri + koşu | 86 ms | 415 cm/sn | 218.8 cm | 4.09–5.25 sn |
| İleri | 32 ms | 180 cm/sn | 44.2 cm | 9.84–10.28 sn |
| Sol | 37 ms | 180 cm/sn | 59.7 cm | 11.71–12.28 sn |

¹ Betik eşiğinden sonraki ilk 5 cm/sn üstü örnek. Girdi ve görüntü gecikmesini tek başına ölçmez. ² Tuş bırakıldıktan sonraki ilk örnekten hızın 5 cm/sn altına indiği ana kadar kökün yatay net hareketi. 4,44–4,81 sn girdisi videoda 4,28–4,66 sn. Arka tişört ve el–şort yaklaşımı video 8,39–9,43 sn. İnceleme kıyafetiyle nihai temas kabulü açık.

Girdi saatinde 4,44–4,81 sn aralığında pelvis eksenindeki en küçük işaretli bilek aralığı R189’da +5,94 cm, R195’te +5,16 cm. Aynı R195 kaydında video saatinden 4,44–4,81 alındığında pencere kayıyor ve bu değer +4,92 cm oluyor. İki bilek pelvis ekseninde sıra değiştirmedi. Sıfıra yaklaşan genişlik yine de sıkışık bir adım veriyor. Hareket seçici kaydı ikinci koşudan (67940). 4,452–4,794 sn’de M_Neutral_Transition_Run_to_Walk_Rfoot, A_AV12_Walk_to_Run_Rfoot_On1 ile birlikte görünür. Yeni klibin blend-in değeri 0,3097’den 1’e çıkıyor. Bunlar normalize katman ağırlıkları değildir.

![BrakeCross](BrakeCross.png)

*R195 gerçek Unreal videosu · 146, 148, 152. kareler. Zamanlar video saatinde. Orta karede bacaklar önden aynı çizgiye yaklaşıyor.*

148. kare, girdi 4,792 sn ve hız 228,71 cm/sn. Sürücüde sağ ve sol tarak arasındaki önden yatay fark +8,64 cm. Aynı anda Manny’de −2,76 cm. Görünen taraklar arasında 40,87 cm düşey, 112,67 cm üç boyutlu fark var. Pelvis ekseninde tarak sırası +3,57 cm. Önden izdüşümün daralması CharacterMesh0 ile Manny kemikleri arasında beliriyor. Hangi retarget veya poz düğümünde oluştuğunu belirlemek için aradaki aşamalar ayrıca örneklenmeli. Yüzey ML’si kemik konumlarını yazmıyor.

![brake195](brake195.svg)

*Ölçüm grafiği · açık mavi bilek, yeşil ayak tarağı, turuncu önden görünen tarak farkı. Özgün kemik ölçümleri altta.*

![ContactFeet](ContactFeet.png)

*UE · ilk denemede bileşen ofseti sonraki değerlendirmede geri alındı.*

![PostFeet](PostFeet.png)

*UE · geç aşama −11 mm denemesi. Topuk yaklaşıyor, ön ayak yüksek kalıyor. Kaydedilen oyuncuda ofset yok.*

A195 LOD0 kemiklerinden hesaplanan bekleme topuk açıklığı solda 14,16, sağda 12,04 mm. En derin yerel giriş 1,56 sn’de yaklaşık 12,39 mm. 4,54 sn’de iki ayağın yaklaşık 121 mm yükselmesi koşunun uçuş anına denk geliyor. Denetim, görünür mesh için yeniden hesaplanan konumları kullanır. Doğrudan temas sensörü ölçümü yok.

Ön taban bölgesi ±6 mm içinde en az üç ölçüm kaldığında iki kısa pencere bulundu. İlk adımda sağ tarak eklemi 2,40 cm, sol 1,88 cm kadar yatay yer değiştirdi. Ayağın yuvarlanması da bu ölçüye girer. Kalıcı taban kilidi gösterilemedi. Eğim, basamak, ters komut ve koşudan çömelme testleri açık. CMC ve Chaos korundu. J192 üst kol deneyinde fayda gösterilemediği için Jolt kapalı. R195 için yeni yan darbe ve toparlanma yapılmadı.

## Kimodo ve Unreal aktarımı

P48 klibi ve R189 freni farklı kayıtlardır. P48 SOMA, FBX ve 16 izli UE verisinde 0,30–0,75 sn arasında işaretli bilek sırası ters dönmedi. Önceki görsel sorunu son IK aşamasına kesin olarak bağlayamıyorum. P48’i otomatik seçime eklemedim.

Yerel Kimodo-SOMA-RP-v1.2, Llama 3 8B Instruct ve iki LLM2Vec adaptörü, MotionCorrection. İlk yükleme 93,31 sn. İlk step_4813 üretimi 108,22 sn. Sonraki ayrı seride yükleme 68,39 sn ve birden fazla kısa üretim yaklaşık 5 sn. Önbellek ve makine yükü eşlenmedi. 54 aday. İlk 12 örnek üç hareket ve dörder seed. Her biri 30 Hz, 90 kare. Altı temas sütunu sırasıyla sol Foot, ToeBase, ToeEnd ve sağ karşılıkları. Kimodo temasları değerlendirmeye girdi. Bunları ikinci bir ayak kilidine dönüştürmedim.

[▶ Videoyu aç](Kimodo195.mp4?raw=true) · Çevrimdışı iskelet değerlendirmesi · dört kaynak hareket. Unreal kaydı değildir.

![Kin06](Kin06.png)

*Kaynak · 6. karede fren 4813 bilek aralığı −3,28 cm. Bu adayı eledim.*

![KimodoBody](KimodoBody.png)

*Blender · A195 üzerinde aynı hareket ailelerinin aktarım kontrolü. Tutunmada eller hedefe ulaşmadı.*

Fren 6154 kaynakta daha geniş destek verse de aktarımda 37. karede yönlü alan katsayısı −0,76 oldu. 7293 ve 5148 frenlerinde de negatif işaret var. Çömelme 4956 ve iniş 4956 ağır yerel bozulma verdi. Kaynak ve iskelete aktarım birlikte yeniden ele alınmalı. El ve ayak temaslarını doğrulamadan bu aileleri seçime vermedim.

![B195Compare](B195Compare.png)

*Blender · ek yürüyüş ve dönüş adayları. Çok geniş kol salınımını aktarım aşamasında sınadım.*

[▶ Videoyu aç](R195_Kimodo.mp4?raw=true) · UE deneme A · step_4813, walk_4956, turn_4813. 298 farklı kare, 9,28 sn. En uzun aralık 41,7 ms.

[▶ Videoyu aç](R195_Alt.mp4?raw=true) · UE deneme B · step_4813, walk_8662, turn_4961. 300 farklı kare, 9,29 sn. En uzun aralık 38,0 ms. 1152 × 720. Her iki kayıtta ilk örnek hareket başlangıcından yaklaşık 0,17 sn sonra.

![AltUE](AltUE.png)

*Unreal · A ve B. Saatler test girişi. Aynı kamera düzeni ve geçen süre, farklı adım evreleri.*

B’de baş daha dik, kolun dışa kaçışı daha az. Dönüşün sonunda ayak ucunun yüksekte kalması ve ağırlık aktarımı belirsiz. B’yi kontrollü karşılaştırma için sakladım. Üçer saniyelik kesimlerde doğrudan poz atandığından sınırlar gerçek geçiş değildir. Kök ilerlemesi klipten geliyor. Bu akış CMC kontrollü serbest yürüyüşü doğrulamıyor. İki denemede Manny üzerinde AnimSingleNodeInstance, ABP_A164_Anatomy ve ML_R195 görüldü. Kalıcı oyuncu GASP seçimini koruyor.

## Yeniden açılış ve geri dönüş

Proje `sphirus_UE59`. Aşağıdaki komut proje kökünden, editör ve oyun boşken ayrı test oyuncusunu açar. Yerel kurulumdaki UE 5.9, SphAnatomyML ve SphLab195 bağımlılıklarını kullanır.

```powershell
& "./Saved/AgentHandoff/Anatomy/AV12_A70/ML160/Review186/R194/Play-R195.ps1"
```

R194 klasörü ilk deneme sırasında oluşturuldu. İçindeki son kayıt R195. Harita L_Sph_MoveTest. Oyuncu ve mod `/Game/Sphirus/Anatomy/AV12_A70/BP_F195_Test_R195` ve `BP_GM_F195_Test_R195`. Geri dönmek için oyunu kapatmak yeterli. R189, ortak iskelet, üretim oyuncusu ve varsayılan GameMode korunuyor.

Kaynaklar aynı klasörde `Source_A195_R195_F195.blend`, `Match_F195_H181.blend` ve `brow195.abc`. Kaynak yeniden okumasında baş için en büyük fark 0,000036 cm altında. Yeni dört bağ GB_F195_H182_Main, GB_F195_H182_Loose, GB_F195_Lash ve GB_F195_Brow. Beden için ML160 altında AS_R195, GC_R195, ML_R195. Değişen nötr baş, scalp, UV, LOD, kemik referansı veya tel sırası bağ ve temas kontrollerini yeniden gerektirir.

Normal başlatmada 61469031 motoru ile BpGeneratorUltimate içindeki 60738873 modüllerinin eşleşmemesi ve UECPCore / UECPSteamRuntime yükleme sorunu var. Mevcut dağıtımda eksik modülleri yeniden derlemeye yeterli kaynak yok. Deneme komutu eklentiyi yalnız bu süreçte kapatıyor. FromSlide ve ToSlide için Moving Comps pin hataları sürüyor. BP_LakeSpline.GetStaticMeshes bu kayıtta görülmedi. Olağan yükleme geçmeden çözüldüğü söylenemez.

Teknik ve estetik kabul açık. Yerel projenin devir kayıtları ve resume195.md dosyası denemeleri ayırır. Görsel kanıtlar ve ölçüm verileri bu raporda. Özgün tam boy referans dosyası, oyun varlıkları, model ağırlıkları ve çalıştırma betikleri yerel projede tutuluyor.

<details>
<summary>Unreal tam boy kareler · ışık, saç ve omuz</summary>

![UE front](UE_front.png)

*UE · front*

![UE ambient](UE_ambient.png)

*UE · ambient*

![UE three](UE_three.png)

*UE · three*

![UE reverse](UE_reverse.png)

*UE · reverse*

![UE rear](UE_rear.png)

*UE · rear*

![UE nape](UE_nape.png)

*UE · nape*

![UE bun](UE_bun.png)

*UE · bun*

![UE top](UE_top.png)

*UE · top*

![UE player](UE_player.png)

*UE · player*

![UE side](UE_side.png)

*UE · side*

![UE probe28 0](UE_probe28_0.png)

*UE · 28 · ML kapalı*

![UE probe28 1](UE_probe28_1.png)

*UE · 28 · ML açık*

![UE probe28 2](UE_probe28_2.png)

*UE · 28 · hedef*

![UE probe32 0](UE_probe32_0.png)

*UE · 32 · ML kapalı*

![UE probe32 1](UE_probe32_1.png)

*UE · 32 · ML açık*

![UE probe32 2](UE_probe32_2.png)

*UE · 32 · hedef*

![UE probe126 0](UE_probe126_0.png)

*UE · 126 · ML kapalı*

![UE probe126 1](UE_probe126_1.png)

*UE · 126 · ML açık*

![UE probe126 2](UE_probe126_2.png)

*UE · 126 · hedef*

![UE probe452 0](UE_probe452_0.png)

*UE · 452 · ML kapalı*

![UE probe452 1](UE_probe452_1.png)

*UE · 452 · ML açık*

![UE probe452 2](UE_probe452_2.png)

*UE · 452 · hedef*

</details>

<details>
<summary>Hesaplar, kareler ve deneme kayıtları</summary>

[motion195.json](motion195.json)

[ground195.json](ground195.json)

[neck195.json](neck195.json)

[seamCandidate.json](seamCandidate.json)

[seamNeutral.json](seamNeutral.json)

[pair195.json](pair195.json)

[region195.json](region195.json)

[spine195.json](spine195.json)

[audit.json](audit.json)

[scores.json](scores.json)

[P48_R189_R195.json](P48_R189_R195.json)

[selection195.csv](selection195.csv)

[feet195.csv](feet195.csv)

[candidates195.json](candidates195.json)

[transfers195.json](transfers195.json)

[transfersB195.json](transfersB195.json)

[source195.json](source195.json)

[video195_R195.json](video195_R195.json)

[video195_Study.json](video195_Study.json)

[video195_Alt.json](video195_Alt.json)

[video195_Transfer.json](video195_Transfer.json)

[timing195.json](timing195.json)

[timeline195.csv](timeline195.csv)

[brake195.json](brake195.json)

[brake195.csv](brake195.csv)

[reopened_asset_slots195.json](reopened_asset_slots195.json)

[checks.json](checks.json)

</details>
