# Sphirus karakteri — normal Play, hareket kimliği ve fiziksel düşüş

3 Aralık 2026 · Aktif proje `sphirus_UE59` · UE 5.9 CL60738873

[1× gerçek oynanıştan üç kesit](living-evidence/living-gameplay.mp4) · [CMD kamera karşılaştırması](living-evidence/camera-before-after.jpg) · [Lokomosyon, yan açı](living-evidence/gaits-side.jpg) · [Lokomosyon, ön açı](living-evidence/gaits-front.jpg). Video yaklaşık 24 saniyedir. Ayrı kayıtlardan yürüyüş, tırmanış ve fiziksel kalkış gerçek zaman hızında birleştirilmiştir.

**Oynama.** Editörde `/Game/GraceRanger/Maps/L_GR_SphirusHouse` veya `/Game/Sphirus/Test/L_Sph_TraversalLab_Play` haritasını açın ve normal **Play** düğmesine basın. İki haritada da oynanan sınıf `BP_SphirusRehabCandidate`. Evde mevcut `BP_GM_GR_GraceRanger` ve `BP_PC_GR_GraceRanger` çalışıyor. Yüz, beden ölçüleri, saç, kıyafet, hikâye ve envanter aynı oyuncu zincirinden geliyor. Fiziksel gamepad ile kullanıcı testi ve baştan sona görev/kayıt turu açık.

**Tek oturum için geri dönüş.** PIE konsolunda `open /Game/Sphirus/Test/L_Sph_TraversalLab_Play?SphirusLegacyPawn` eski `BP_HybridA_Player` oyuncusunu açar. Ev için aynı seçenek `open /Game/GraceRanger/Maps/L_GR_SphirusHouse?SphirusLegacyPawn`. Yeni normal Play varsayılan seçime döner. Ev açılırken kendi persistent paketi otomatik olarak dirty oldu. Bu paketi kaydetmedim. Oyuncu seçimi GameMode'un `GetDefaultPawnClassForController` fonksiyonunda gerçek harita klasörü, harita adı ve ebeveynin oyuncu sınıfıyla sınırlıdır. Aynı kısa adı taşıyan QA kopyası kapsam dışıdır. Laboratuvarın yerel GameMode seçimi kaydedildi. Çalışma zamanı sınıfları için `Saved/LivingCharacter/entry-*.json` ve `house-pawn-selection.dsl` dosyalarına bakılabilir.

## Kameranın neden yere baktığı

Gerçek CMD laboratuvar başlangıcında PlayerController pitch 0° iken kamera yönü 45. karede −20,89°, 130. karede −20,60° idi. Aday BeginPlay sırasında kompozisyonu açıyordu. Bağlam filtresi yalnızca karışım ağırlığına uygulanıyordu. `AC_RehabCamera.RehabSolveTight` ile orbit çözücüsü keşif sırasında da görünür bedeni kadraja almaya çalışıyor ve Cine bileşeninin göreli rotasyonunu değiştiriyordu.

`RehabUpdateGameplayView` artık aksiyon kadrajını gerçek tutunma/tırmanma sahipliğiyle açıyor. Normal keşfe dönünce kalan göreli rotasyon yumuşayarak kapanıyor. Aynı CMD girişinde 130. kare −0,08° ve yaklaşık 66° FOV verdi. Kamera karakterin solunda kalan yakın omuz kompozisyonuna döndü ve ilerideki güzergâh görüldü. Evde normal Play açılışında yaklaşık −8° ölçüldü. PlayerStart ve oyuncunun kontrol rotasyonuna sıfırlama eklenmedi. İlk iki karede saç ve ilk beden pozu hâlâ yerleşebiliyor.

Serbest fiziksel düşüşte ilk kayıtta omuz kamerası kalkarken başı ve gövdeyi kesiyordu. `AC_RehabCamera.SphFramePhysicalBody` düşüş hızını ve fiziksel tepki durumunu kullanıyor. Görünür baş, pelvis, iki el ve iki ayağın bakış yönündeki izdüşümüyle pivot ve gerekli takip mesafesini mevcut çarpışma çözümünden önce belirliyor. Tek kamera yöneticisi ve bakış girdisi korunuyor. Karşılaştırılabilir yüksek düşüşte kalkış bütünüyle daha okunur oldu. Ağırlığın 0,7 üzerinde olduğu 117 örneğin 97'sinde altı nokta ekran içindeydi. Yirmi örnek açık kaldı. Bu test saç/yaprak örtülmesine veya her dar duvarda penetrasyonsuz bir temporal yola kabul vermez. V542 orman alternatifi bütün dünyaya açılmadı.

## Kadınsı lokomosyon ve ortak beden

Üç Girl Walk&Run kaynağından proje sahipli altı klip üretildi. Her yürüyüş, koşu ve depar ailesi için orijinal, Natural ve Everyday sürümü var. Kaynak zamanlaması, kök yolu, pelvis–göğüs karşı rotasyonu ve destek ayağı ayrı işlendi. Yalnızca bu ailede aşırı yanal hareket ve kalça eğimi azaltıldı. Yürüyüşün yanal genliği 5,59 cm'den 4,70 ve 3,91 cm'ye indi. Üç sürümde de ritim dakikada 90 adım. Bunlar görünür derideki kaymanın ölçümü değildir.

Aynı giyimli karakterde GASP Relaxed, Core Motion ve üç Girl sürümünün toplam 15 klibi ön, yan, arka ve omuz kameralarında kaydedildi. Yan açı Core koşusunda dengeli başı, ön açı Girl deparında göğse yaklaşan kol yolunu gösteriyor. Girl ailesinin tamamı etkinleştirilmedi. GASP ve Core başlangıçları, Unarmed seçeneği ve mevcut yön değiştirme/fren yolları korundu.

İlk entegrasyonda yürüyüş veritabanı doğruydu, ancak açık koridorda sürekli W ile run-to-walk geçişleri 287 örnekte seçiliyordu. `SphSelectSteadyWalk`, kararlı ileri yürüyüşü hız, yön, ivme isteği ve destek durumuyla ayırt ediyor. Kararlı yavaş yürüyüşte 111,8 cm/s'lik Natural, tempolu yürüyüşte 185,7 cm/s'lik Core ailesi kullanılabiliyor. İstek, yön veya hız değişince geçişler yeniden erişilebilir. Son kayıtta analog eksen denemesinde 143 örnekte gerçek seçili klip `A_Sph_Walk_Natural`, ardından klavye denemesinde 62 örnekte `CM_af_Loco_Walk_Fwd` oldu. Bir yeni veritabanına geçildiğinde Motion Matching önceden seçilmiş klibi bir süre sürdürebiliyor. Analog değer Enhanced Input'un gerçek tuş yoluna enjekte edildi. Fiziksel bir kumanda kullanılmadı.

Depar veritabanında dört sağ/sol giriş korunarak ileri döngü `CM_af_Loco_Run_Fwd` ile değiştirildi. Normal Play girdisinde 105 örnekte bu klip seçildi. Daha önceki ileri koşu düzeltmesi korunuyor. Dört girişin her birinin, yan deparların, ellerin ve bütün geçişlerin aynı beden kimliğine ulaştığına henüz görsel kabul verilmedi. Yeni bir sürekli omuz, boyun veya pelvis servosu eklenmedi.

Görünür MetaHuman ve UEFN sürücünün mevcut değerlendirme sırası korunuyor. Bu çalışmada yeni bir tam beden PBIK veya doğrudan MetaHuman üretim retarget'ı açılmadı. El hedeflerini aynı seviyeye getirmek, bileğin ve parmakların kenarı kavradığını kanıtlamıyor. Tırmanış sonundaki diz, dirsek ve el deformasyonu açık. Tüm klipler için satın alınan kaynağı suçlayacak karşılaştırmalı kanıt yok.

## Oyuncu kontrollü traversal

Normal Play'de aynı karakter üzerinde 23 saniyelik rotada yürüyüş, hızlanma, fren, yana yön değiştirme, çömelme, sıçrama ve bölge aktörü içermeyen 195 cm yüksekliğinde bir engel denendi. Engel geçici düz geometri olarak oluşturuldu. Oyuncu konumu hareket boyunca test betiğinden yazılmadı. 547 örnek alındı. Space ile 14,56 s'de gerçek hedef kabul edildi, 16,59 s'de tırmanma başladı, 19,21 s'de traversal sahipliği bırakıldı. Sonraki W girdisi platformda etkili oldu. Bu rota farklı eğimler, hareketli platform, merdiven tepesi veya her eylemde iki karelik kontrol iadesi için yeterli kanıt değil. Bilek merkezlerinin engel tepesinden yaklaşık 3 cm aşağıda olduğu örnek var. Avuç ve parmak tutuşu açık.

Mevcut zon gösterileri laboratuvarda duruyor. Bağımsız balistik kenar algılama genel zıplama yolunda kullanılabiliyor. Eski merdiven örneğinin durma/yön değiştirme sonucu yeni birleşik rota için kabul sayılmadı.

## Fiziksel iniş, sürüklenme ve kalkış

12,5 m düşüşler gerçek CMC Falling ve zemin temasıyla başlatıldı. Yalnız başlangıç yüksekliğine yerleştirme yapıldı. Yüksek düşüşte ebeveyn OnLanded, yatay hıza bakmadan ileri 250 cm/s ve yukarı 40 cm/s ekliyordu. Sonraki fizik katmanı zaten mevcut CMC hızını devralıyordu. Birleşik oyuncuda ağır iniş artık bu ikinci yapay darbeyi ve eşzamanlı iniş montajını başlatmıyor. Hafif iniş ebeveyne gidiyor.

Sürüklenmenin ikinci kaynağı `BP_HybridA_Player` içindeki eski `K2Node_CallFunction_1192` idi. Pelvis fizikle simüle edilirken kapsül her kare aynı pelvise taşınıyordu. CMC yatay hızı sıfırken bile beden ve kapsül birlikte sürükleniyordu. Yalnız ileri darbeyi kaldırmak hatayı gidermedi. Birleşik oyuncuda `SphFollowSimulatedPelvis` kapsülü fizik süresince park ediyor. Önceden W basılıyken zeminin altına giden deneme, yeni sürümde zeminde ve Walking durumunda bitti. Bu kök neden önceki yanlış zemin algılama hatasından ayrı.

`USphRecoveryPlacementLibrary::FindSupportedRecovery` gerçekten simüle edilmiş dokuz anatomik noktayı dört GASP kalkışının ilk pozuyla eşliyor. Pelvis ve aday kapsül altında destek, yüzey normali ve kapsül boşluğu kontrol ediliyor. Ardından tek fizik sahibi bırakılıyor ve seçilen klip başlatılıyor. Destekli kalkış gerçek montaj örneğini ve oyuncunun hareket isteğini izliyor.

| Gerçek girdi | 12,5 m zemin sonucu |
|---|---|
| W basılı | Simülasyon sonlandı, sol fiziksel kalkış seçildi, kontrol kalkıştan yaklaşık 1,95 s sonra geldi. |
| Girdisiz | Aynı düz zeminde fiziksel poz sol kalkışla eşleşti ve Walking'e döndü. |
| Düşüş sırasında W bırakıldı | Destek bulundu ve Walking'e dönüldü. |
| W bırakılıp S verildi | Toparlanma tamamlandı ve Walking'e dönüldü. |
| 1,1 m, W basılı | Tam ragdoll veya sakatlanma montajı başlamadı. |

Bu dört yüksek denemede aynı son yatış yönü oluştu. Ön/arka/sağ kalkışların birleşik oyuncudaki kabulü açık. W basılı örnekte fiziksel pozdan kalkışın ilk karesinde görünür pelvis sıçraması yaklaşık 31 cm'den 15 cm'ye indi. Girdisiz örnekte yaklaşık 28 cm'den 16 cm'ye indi. Kapsülün zemine yeniden yerleşmesi ile görünür beden hareketi ayrı kaydedildi. Görünen sıçrama devam ediyor. Jolt laboratuvarından fiziksel sahiplik, destek ve gerçek poza göre toparlanma ilkeleri uygulandı. Çalışma zamanı Chaos ve CMC kullanıyor. Capture Point ile güvenilir gündelik kurtarma adımı, her yöne koruyucu el ve bütün yüksekliklerde doğal yük emme tamamlanmadı.

## Eller, performans ve kalan engeller

Ev duvarının aynı gerçek çarpışma yüzeyinde sağ el/önkolun LOD0 deforme noktaları ölçüldü. Temas edilebilirlik sadece PIE'de geçici olarak kaydedildi. Temel örnekte 2.056 noktada en derin içeri girme 4,50 cm idi. Mevcut yüzey mesafesini artıran alternatifte 2,08 cm, görünür parmak ve el bileği üzerinden açıklık hesaplayan alternatifte 1,61 cm kaldı. Örnek anları sırasıyla 0,34, 1,51 ve 3,15 s olduğundan oranları aynı pozda yapılmış iyileşme olarak yorumlamayın. `SphFindHandClearance` seçeneği kapalı. Sol ağacın önceki yaklaşık 2,14 cm penetrasyonu ve gerçek dünyada sürekli kayıtlı temas açık. Genel el/önkol kabulü verilmedi.

Ayrıca iki yeni normal Play oturumunda, hareket girdisi olmadan ve el tam temasa ulaştıktan aynı 0,8 s sonra eşlenmiş ölçüm yapıldı. İki karede de 2.054 nokta aynı duvar üzerinde doğrulandı. En derin penetrasyon 4,49 cm'den 1,62 cm'ye ve 1 mm'den derindeki nokta sayısı 768'den 181'e indi. Kalan en kötü noktalar yüzük ve orta parmak uçlarının yakınında. Bileğe ve önkola en yakın örneklerde penetrasyon görülmedi. Genel yüzey mesafesini artırarak bütün eli duvardan uzaklaştırmak bu sonucun çözümü olarak seçilmedi. Kanıt `house-palm-steady-{control,envelope}.json`.

Kayıt hızından gerçek performans sonucu çıkarılmadı. 1x videolar ile tek karelik teknik ölçümler yerelde saklandı. Evde kayıt açıkken on saniyede 112 telemetri örneği alındı. Bu sonuç 30/60 FPS kabulü vermiyor. Bu geçişte meshoptimizer, MetaHuman bedenini, yüzünü veya saçı değiştirmedi. Tüm bağımsız hareketleri kapsayan kesintisiz gerçek ev–orman rotası ve kullanıcının yeni sürüm kabulü açık.

Ev/orman normal Play doğrulandı. Bu sürümün ev Standalone denemesinde eşzamanlı editör açıkken boş Windows commit belleği 3.491 MiB'ye indi. Yalnız test süreci durduruldu. Ekran görüntüsü oluşmadı ve iki kayıt dosyasının özeti eşleşti. Laboratuvarın gerçek CMD/Standalone başlangıcı ayrı süreçte görüntüyle doğrulanmıştır. Ev haritasının diskteki SHA-1 özeti `3dd1c5a115950c6f8361455c5fa7fd048967b6aa`. Açık dünyaya ait ayrı oturum kopyasının ayrıntıları `Saved/LivingCharacter/house-memory-snapshot.json` içindedir. Calysto göl aktörü kopyada yeniden oluştu, bu yüzden açık özgün dünya korundu.

Büyük oyuncu Blueprint'inin tamamını DSL ile dışa aktarmaya çalışan salt okunur tanı sorgusu Windows commit belleğini tüketip editörü kapattı. Sorgu başladığında PIE sonlanmış ve paketler diske kaydedilmişti. Sorgu tekrar kuyruğa alınmayacak biçimde arşivlendi. Yeni editör aynı kayıtlı karakteri ve gerçek ev oyununu tekrar açtı. Devam eden incelemede tek olay, tek değişken veya düğüm pinleri kullanıldı.

## Ev duvarında bileğin yönü ve gerçek el teması

Normal Play ile açılan `BP_SphirusRehabCandidate` artık bu duvarda bileği aşağıda tutuyor ve parmakları duvar boyunca yukarı yöneltiyor. Sağ elin aynı açıdan alınmış eski karesinde orta ve yüzük parmaklarının uçları bilekten ortalama 3,54 cm aşağıdaydı. Yeni normal oyuncuda sağda ve solda 9,44 cm yukarıdalar. Başlangıçtaki hata EnviroSense’in dik bir yüzey için verdiği bilek oryantasyonunun görünür MetaHuman’a aynen uygulanmasıydı. Omuzu, dirseği veya bütün hareketlerdeki el pozunu sabit bir açıyla zorlamadık. [Aynı açıdan önce ve sonra](living-evidence/wall-hand-before-after.jpg). [Duvar teması ve uzaklaşma, 1× oynanış](living-evidence/wall-gameplay.mp4).

`SphResolveUprightWallPalm` görünür elin bilekten parmaklara uzanan eksenini ve işaret–serçe doğrultusunu ayrı ayrı kullanıyor. Avuç yönünü gerçek yüzey normalinden, parmakların yukarı yönünü duvar ve önkol doğrultusundan çıkarıyor. `SphPlaceUprightPalm` aynı elin konum hedefini ölçülen görünür deri kalınlığına göre yerleştiriyor. İkisi de mevcut EnviroSense yazıcısını kullanıyor. Yalnız uygun eğimdeki işaretli duvar, o ele ait etkin temas ve serbest el bu yola girebiliyor. Normal oyuncuda `SphUprightWallPalm` etkin. Önceki yalnız açıklık ve yalnız teğet çözümler kapalı. Bunları birlikte kullanmak bile 2.054 noktada 169 penetrasyon ve en derinde 1,41 cm bırakmıştı.

Başlangıçta gerçek ev duvarındaki sensör yalnız test süresince eklenmişti. Son sürümde `L_GR_CurrentHouseContent` alt seviyesindeki `Architecture_01_GROUND_G_Forest` aktöründe `SphirusWallTouch` ve `SphirusUprightPalm` işareti kayıtlı. Son iki el testinde oyun sırasında sensör eklenmedi. Dar kapsamlı alt seviye değişikliğinden önceki dosya `living_tagged_house_wall01` manifestindedir. Açık ana ev haritasının disk özeti korunmuştur.

| Normal Play’deki tam temas | Sağ el | Sol el |
|---|---:|---:|
| Aynı duvar üzerinde doğrulanan görünür LOD0 deri noktası | 2.059 | 2.059 |
| Duvara en yakın nokta | 0,50 mm | 0,58 mm |
| Duvarın içinde örneklenen nokta | 0 | 0 |
| Duvara 5 mm içinde kalan nokta | 41 | 30 |
| Oyuncu uzaklaşınca EnviroSense ağırlığı | 0 | 0 |

Ölçüm, gerçek duvar çarpışmasına karşı seçili tam temas karelerini kapsıyor. Dinamik temasta her kare ve her yüzey için penetrasyonsuzluk iddiası taşımıyor. Sağ elle duvarın bitimine yürüdüğümüzde 2.059 örneğin 1.034’ü duvarı buldu ve en yakın nokta yaklaşık 0,94 cm açıkta kaldı. Videonun başında yapraklar oyuncuyu örtüyor ve dirsek yakın çekimde bazı karelerde yükseliyor. Geçiş boyunca omuz/dirsek rahatlığı, duvar kenarında daha erken temas bırakma ve tam orman rotası açık.

Aynı normal oyuncunun ormanda gerçek PineTree03 HISM örneği 131'e duran sol elle yaklaşmasında, geçici işaret ve kayıt eklendiğinde bile stok sensör sol eli devralmadı. Önceki izole HISM örneğinin başarısı bu oyuncuya taşınmış sayılmıyor. Ev duvarının sol ve sağ sonuçları gövdesi eğri ağaç için kullanılamaz.

Yerel kanıtlar `Saved/LivingCharacter/wall-wrist-{before,final,left-final,right-walkin}.json`, `forest-joined-left.json`, `left-sensor-shapes.json` ve `final-wall-editor-state.json`. Özgün video `Saved/Recordings/Viewport_20261203-230518_5X94QB09MGZJLIOSFRP9YJDRM.mp4`. Duvarın yeniden denenmesi için gerçek evi normal Play ile açıp mimari aktörün dik yüzüne bir omuz mesafesinde paralel yürüyün ve sonra duvardan ayrılın.

## Yerel inceleme ve geri alma

Aşağıdaki yollar aktif proje köküne göre verilmiştir. Yayımlanan görsel ve videolar oynanış çıktılarıdır.

| İnceleme | Dosya |
|---|---|
| CMD kamera önce/sonra | `Saved/LivingCharacter/idle-ab/frame-130.png`, `fixed-lab/frame-130.png`, `baseline-lab/game.log`, `fixed-lab/game.log` |
| Gerçek evde normal Play | `Saved/Recordings/Viewport_20261203-220332_DOJ33YVDS3SXDBJDOR45RCN00.mp4` |
| Aynı oyuncu, hareket ve 195 cm kenar | `Saved/Recordings/Viewport_20261203-215419_7ACCDYA8OENNH65CAPOE7HMFH.mp4`, `Saved/CodexRehab_20261201/playable-motion-1796324059396783500.json` |
| Girl/diğer kaynakların dört görünümü | `Saved/Recordings/Viewport_20261203-213709_*.mp4`, `213841_*.mp4`, `214020_*.mp4`, `214141_*.mp4`, ayrıca `Saved/LivingCharacter/gait-preview-*.json` |
| Gerçek yavaş/normal yürüyüş ve depar | `Saved/Recordings/Viewport_20261203-221626_*.mp4`, `211607_*.mp4`, `Saved/CodexRehab_20261201/playable-motion-1796325386431193000.json` |
| Fiziksel kalkış ve kadraj önce/sonra | `Saved/Recordings/Viewport_20261203-215113_40PIPPW8KJFWRWGRS3W880VK5.mp4`, `Viewport_20261203-221257_8ZGKG4UB130RSLZ5C2PVAXJ1S.mp4`, `Saved/LivingCharacter/drop-*.json` |
| Temas testleri | `Saved/LivingCharacter/house-palm-*.json`, `palm-target-pins.json` |
| Proje kodu | `Plugins/SphirusAnimationCompat/Source/SphirusAnimationCompat/Private/SphRecoveryPlacementLibrary.cpp`, `Source/SphirusAnimationCompatEditor/Private/SphPlayableDatabaseTools.cpp` (eklentiye göre) |
| Paket ve modül yedekleri | `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/living_*.json`, `Saved/LivingCharacter/editor-bridge-backup`, `recovery-planner-backup` |

Kapsamlı geri almada editörü kapatın, her paketi dokunulduğu en erken doğrulanmış manifestten seçin ve yedek hash'ini denetleyin. Sonraki kullanıcı değişikliklerini bir önceki sürümle değiştirmeyin. Normal oyuncu karşılaştırması için dosya geri yüklemeye gerek yoktur.

**Karar.** Gerçek oynanışta doğrulanan değişiklikler normal Play'e ulaştı. Tam görsel kabul ve kullanıcı kabulü açık. Sıradaki düzeltmeler kalkışın ilk karesinde fiziksel pozu kesintisiz devretmek, gerçek merdiven, duvar bitişi ve ağaç yüzeylerinde el ve ayak desteğini doğrulamak, ardından tüm hareket zincirini normal hızda yeniden doğrulamaktır.

