# SPHIRUS · A101 / F101 / T103 / H103

![Özgün portre ile aynı kameradaki iki Blender başı](Portrait103.png)
![Küçük orijinal ve oyun içinde kontrollü açık göz karşılaştırması](straight103.png)
![UE 5.9 ev sahnesi](whole.png)

**Deneme karakteri · REVIEW_REQUIRED**. Beden, yüz ve saç ayrı ayrı incelemede. Üretim karakteri ve ortak hareket, kıyafet, fizik paketleri değişmedi. Estetik onay verilmedi.

| Bölge | Gözlem ve neden | Kaynağa müdahale | Karşılaştırma | Oyun ve LOD | Kalan |
|---|---|---|---|---|---|
| Baş | Kapak ve yanak düzlemleri, ağız altı gölgesi | F101’de altı ayrı şekil katmanı, T103’te kapak ve dudak renkleri | [Ön](Sculpt103_front.png) · [Sol](Sculpt103_left.png) · [Sağ](Sculpt103_right.png) · [Profil](Sculpt103_profile.png) | [Açık göz](expression00.png) · [Kapama](UE103_expression01.png) · [Çene](UE103_expression06.png) | Zayıf iris yansıması ve alt dudak altındaki koyuluk sürüyor. Ağız, çene ve burun eşleşmesi F100’ü her ölçütte geçmedi |
| Boyun ve omuz | Ayrık normaller çizgiyi artırıyor. Yüksek açıda şekil de etkili | Pozda hesaplanan yüzey değişimini bağlama uzayına dönüştürdüm. Öne ve yana kaldırmada iki ayrı düzeltme kullandım | [140° ve 120°](Lift102.png) · [Normal teşhisi](Shoulder101.png) · [Boyun](Stress102.png) | F101 ile A101, aynı iskelet ve ağırlıklar | Teşhis görselinde ortak normal kullanımı ayrıca gösterildi. Arka omuz izi ve çene altı çapraz kat hâlâ seçilebiliyor |
| Gövde ve pelvis | Sırt izi normalsiz görünümde de var | Köprücük, kürek kemiği, kaburga, göğüs altı, karın, pelvis ve uyluk geçişi | [Sırt](Skin101_back.png) · [Boyun tabanı](Skin101_collar.png) · [Üç çeyrek](Form101_Q.png) | MI_A101_Body ve tek A50_Form | Kıyafet altındaki kıvrım ve derin bükülme oyun görüntüsünde bütünüyle okunamıyor |
| Kol ve bacak | Yumuşak doku ile eklem yüzeylerinin geçişi | Önkol ve dirsek, avuç kökü, el eklemleri, diz ve baldır, topuk ve ayak kemerinde yerel katmanlar | [Avuç](Limb101_palm.png) · [Dirsek](Limb101_elbow.png) · [Diz](Limb101_knee.png) · [Ayak](Limb101_foot.png) | [El cildi](Skin101_hand.png) · [Diz cildi](Skin101_knee.png) Blender kontrolleri | Bazı farklar küçük. Her parmakta dinamik temas ölçülmedi |
| Saç ve kaş | H101’de şakakta iki sert kırılma, arkada paralel tutamlarda yoğun parlama | F101’e yeniden izdüşürülen kaş ve saç kökleri, H102 ön tutam ayrımı, H103 arka tel yönü ve malzeme | [Kaynak yan](Hair103.png) · [Üç açı](Crown103.png) · [Şakak](Forelock103.png) | [Arka](UE103_rear.png) · [Tepe](top.png) · [Üç çeyrek](UE103_quarter.png) | Güneşte tepe şeridi, sarı yansıma ve hareketli temas açık. |

## Beden ve duruş

![Ön beden, iki aynı poz ve ayrı kalibrasyon](Form101_front.png)

[Arka](Form101_back.png) · [Sol](Form101_L.png) · [Sağ](Form101_R.png) · [Oyun poz örneği](low.png)

İlk iki sütun aynı pozu kullanır. Son sütun statik diz, ayak ve kol kalibrasyonunu gösterir. Mavi alanlar inceleme maskesi. Topuk ve ön taban arasındaki iki yükseklik farkı bu statik örnekte yaklaşık 11,4 ve 9 mm’den 0,04 ve 0,23 mm’ye indi. Oyuncu animasyonu değiştirilmedi. Gövde için renk, normal ve paketli yüzey haritası bölgesel işlendi.

## Benzerlik ve aktarım

![Aynı baş, kil, normalsiz cilt ve son Blender malzemesi](Clay103.png)

01’in sağ üst portresi esas alındı. Küçük cephe destekleyici. Profil çıkarımsal. Kamera yaklaşık, iki kaynak renderında aynı çözüm ve kadraj var. Blender’da gri gözler şekil incelemesine ait. Üstteki oyun karşılaştırması ayrı cephe kamerasında. GNM v3 ve kurulu MetaHumanMaker 0.347.0 ile özgün kırpım yeniden çözüldü. Önceki çözümle örtüşen ham GNM başı F100’ün yerine geçirilmedi. F101’de göz çevresi, yanak, burun ucu ve kanadı, dudak yayı, alt yüz ve çene altı düzenlendi.

MediaPipe ve Maker ölçümünde göz merkezleri arasındaki mesafeye göre normalize hata F100/T92 → F101/T103 için gözde 0,0244 → 0,0220, kaşta 0,0537 → 0,0509, burunda 0,0202 → 0,0215, ağızda 0,0277 → 0,0306, çenede 0,0838 → 0,0904. Renk değişince algılanan noktalar da kayabiliyor. Bunlar benzerlik yüzdesi vermez.

## Oyun kayıtları

UE 5.9 CL61469031, L_GR_SphirusHouse, 1152 × 720, bağımsız -game. A70Read kontrollü test kamerası ve klavye girdisi. Mimik bölümünde ARKit test girdileri kullanıldı. Kare zamanları korunmuş sessiz, değişken kare hızlı videolar. Tekrar veya yapay ara kare eklenmedi.

| Gerçek kayıt | Kare | Ortalama kare/sn | En uzun aralık |
|---|---:|---:|---:|
| [Yürüme, koşu ve duruş](walk.mp4) | 228 | 43,55 | 46,9 ms |
| [Baş ve bakış dönüşü](turn.mp4) | 155 | 30,15 | 145,4 ms |
| [Mesafe değişimi](lod.mp4) | 243 | 35,55 | 223,2 ms |
| [Kontrollü ağız ve yüz](face.mp4) | 171 | 31,32 | 36,2 ms |

[Koşu örneği, kare 129](run.png) · [Fren, kare 152](brake.png) · [Yürüme başlangıcı](walk0.png)

Dört klibin 797 karesi ve süreleri çıktıdan tekrar doğrulandı. Koşunun bir bölümünde duvar ve odunluk görüşü kapatıyor. Son yürüme kaydında sahneye 17 saniye ek ısınma süresi tanındı ve hareket sırasında tek kare yakalama kapatıldı. Bu ayarlar bir oyun performansı düzeltmesi olarak değerlendirilmemeli. Kırmızı ışın izleme geometri bütçesi uyarısı kayıtta görünüyor.

Otomatik mesafe taramasında baş ve beden 0–1, saçın iki grubu 0–3, kaş 0, kirpik 0 ve 2 görüldü. Baş ve bedenin 2–3 seviyeleri elle seçilen testte okundu. U4_Clav ve A51_High_L kısa yürüme örneğinde sıfır kaldı. Bu örnek yüksek açıları doğrulamaz. Alt seviyelerdeki U4_Clav eksikliği açık. Çömelme girdisi derin kalça bükülmesinin tam kanıtını vermedi. Kontrollü mimikler doğal konuşma, her bakışta kapak uyumu ve tüm hareketlerde saç teması için yeterli değil.

Yeni süreç kapandığında kontrol edilen 270 paketin özeti değişmedi. Blender dosyası tekrar açılıp önizleme alt bölümü kapalıyken özgün köşeler karşılaştırıldı. En yüksek fark bedende 0,00033 mm, başta 0,00110 mm. Bu değerler kayıt aktarımına ait.

## Kaydedilmiş aday

Yerel proje altında `Saved/AgentHandoff/Anatomy/AV12_A70/Play-A101-F101-H103-T103.cmd` ile açılır. Düzenlenebilir kaynaklar aynı alanda `A101_F101_layers.blend`, `F81/Maker101.blend`, `Hair/Brow101.blend`, `Hair/H103_guides.blend` ve `Hair/H103_export.blend`. Ayrıntılı hash ve dosya listeleri üç devir JSON’unda. Lisanslı kaynaklar depoya yüklenmedi.

`/Game/Sphirus/Anatomy/AV12_A70/` altında BP_GM_F101_Test_H103, BP_F101_Test_H103, SKM_F101_Head, SKM_A101_Body, MI_T103_Head, MI_A101_Body, GR_H103_Main/Loose, GB_H103_Main/Loose ve GB_F101_Brow/Lash. A70Read ile dört baş seviyesine cilt yüzeyi aktarıldı. SKM_AV11d_Head_DNA, göz ve diş geometrileri korundu. Saçın ana grubu başı izliyor. Yalnız Loose grubunda AngularSprings var. Baş, UV, bağlama pozu veya LOD değişirse dört bağ tekrar kontrol edilmeli.

Oyun testi BpGeneratorUltimate devre dışı olarak çalıştı. Varsayılan proje açılışı için kabul verilmedi. FromSlide ve ToSlide içinde Break Simulation Tick Params düğümündeki Moving Comps pini ile BP_LakeSpline.GetStaticMeshes uyarısı ayrıca incelenmeli. Kıyafet ve temas kontrollerinde bu adaya son fit kilidi konmamalı.
