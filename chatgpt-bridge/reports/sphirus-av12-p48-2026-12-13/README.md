# SPHIRUS AV12 p48 · 13 Aralık 2026

| İstenen | Yapılan | Oyun içinde kanıt | Kalan |
|---|---|---|---|
| Kayıtlı p47 ve postür | Göğüs hacmi korundu. Yürüyüş ve koşudaki baş düşüşü azaltıldı. | c48base, c48side, c48saved, [ölçüm](c48saved.qa.json) | N1, N2 arka basamak, D1, D3, U çizgisi ve normal haritası ayrımı |
| Üç kombin | A pamuklu üst/şort, B keten üst/kot, C saha üstü/kargo. Altı Chaos Cloth paketi ve kumaş shader'ı | A/B/C PIE, yeni paça denemeleri c48StitchV1A/B ve c48CollarC, A ile [ev](AV12_final.mp4) ve [inceleme](AV12_ready.mp4) | Paça, kol ve bel temasları, kalıp ve dikiş bitişleri, açık katman, bot ve LOD |
| Kimodo | Bir kısa adım klibi, üretilen veri, BVH ve FBX, kayıtlı AnimSequence | [Yeniden açılan klip](AV12_kimodo.mp4), c48finalK | Ayak çaprazlıyor. Serbest oyuncu seçimine eklenmedi |
| NeDO | A şortu, karakterin gerçek motor hareketinde çevrimdışı çalıştı | [Ölçüm](cloth_compare.json) ve Blender karşılaştırması. Oyunda Chaos etkin | Aynı animasyonda Chaos yüzeyiyle eşlenmiş ölçüm ve uzanma |
| Jolt | CharacterVirtual çevrimdışı duvar, geçit, basamak, el koruması ve motorlu vekil itme testleri | [Duvar](wall.json) için UE'den alınan hareket. Oyunda CMC ve mevcut ragdoll etkin | UE içinde üçlü fizik karşılaştırması, el koruması, düşüş ve kalkış |
| Giriş, geçiş ve temas | Klavye otomasyonu, dönüş, fren, ters yön, çömelme, sıçrama, taban tahmini | c48turn, c48real, [taban ölçümleri](sole.json) | Depar, tırmanma, toparlanma ve gerçek gamepad |
| Canlılık | İskelet ve gövde aynı PS_BrT saatinde, köprücük morph'u 0 | [Nefes](breathQA.json), c48broff/c48bron | Efor ifadesi, saç ve yumuşak doku |
| Kalıcılık ve performans | Adaya ayrı başlatıcı ve geri dönüş kaydı | Evde PIE ve bağımsız -game, [CSV özeti](tail.summary) | Ayrık saç ve kumaş maliyeti, kapsamlı saha kabulü |

## Oyun kamerası

![p48 A ev önünde, normal hız](AV12_final.gif)

[Oyun videosu](AV12_final.mp4) · [İnceleme kamerası](AV12_ready.mp4) · [Kimodo](AV12_kimodo.mp4) · [NeDO](NeDO.mp4) · [Jolt](Jolt.mp4)

Bu yayın p48 inceleme adayının raporunu ve test kayıtlarını içerir. Unreal paketleri, düzenlenebilir Blender kaynakları, model ağırlıkları ve başlatıcı yerel projede tutulur. Aşağıdaki dosya yolları yerel proje köküne göredir.

## Oynatma ve geri dönüş

Çalışma kökü `Documents/Unreal Projects/sphirus_UE59`. Proje `sphirus.uproject`, motor 5.9.0-60738873+++UE5+Release-5.9. OneDrive UE5.8 kopyası ve GitHub rapor deposu kaynak proje olarak kullanılmadı. Başlangıç kaydı ae7202d76835731c7e6306e3660996856d6654e5 ve yerel p47 koruma listesi eşleşti.

- `Tools\Play-AV12-P48.cmd house A` evde pamuklu takımı açar. Son argüman B veya C olabilir. `lab` ayrı deneme haritasıdır. Varsayılan seçimim A. Kullanıcı seçimi ve üretime terfi bekliyor.
- Ana sınıf `/Game/Sphirus/Playable/AV12/Tailor48/BP_AV12_Candidate48`, B ve C mirasla kıyafet seçer. GameMode sınıfları aynı dizinde BP_GM_AV12_48, 48B ve 48C. Üretim BP_SphirusRehabCandidate ve harita varsayılanları korunuyor. Üretimde mevcut fizik sürücüsü çalışıyor.
- [Yollar ve SHA-1/SHA-256](assets.csv), [önce](pre.txt), [sonra](final.txt), [adayın kayıtlı ayarları](cold48.json). Eski izleme listesinde değişen tek paket ABP_AV12_ShoulderWidth, bf6a3db3 → 0edd0bc4. BP_AV12_Candidate 21933674, ABP_AV12_Body dc5175ad, SKM_AV11d_Body f48fef59, SKM_AV11d_Head 2b3be192, RTG_AV12d_MH_z09_neck 493c7328 ve üretim 56ff554f korundu.
- `Tools\Play-AV12.cmd house` eski kıyafeti açar ancak omuz son işlem katmanını paylaşır. Tam p47 için editör kapalıyken `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/c48_neck.json` ile doğrulanmış önceki ABP_AV12_ShoulderWidth paketini geri yükleyip bf6a3db3 önekini doğrula. c48_hems paça öncesini korur. c48_bind beden grafiği bağlanmadan önceki A'yı, c48_detail ayrıntılı render eklenmeden önceki üç takımı saklar.
- Geliştirme kaynakları `Tools/AV12p48/Source`. Çalışma verisi ve yeniden üretim yolları `Saved/AV12/game/p48`, ham kayıtlar kardeş `rec` ve `shots` klasörlerinde. Kaynak kopyaları bu yerel yolları ve SphirusBuild ortamını kullanır. Toplu temizleme yapma. Tailor48 kökündeki ilk denemeler ve Fit geçici sürümlerdir. Aktif paketler A/B için StitchV1, C için Collar. Malzemeler Wear/Materials içinde.
- AV12 postür tercihi LG6 1, StopMode 3 M2, OnsetMode 1, canlı kollar. NeckColumn 1,7. U7b, U7c ve SeamN ağırlıkları 1. U3–U6 ve Furrow kapalı. ClavRetractDeg 4, ShoulderInset 1,247. Boyun seçeneği NeckCarry 0 → 3. Kolun sürekli geriye alınması artırılmadı.

## Görüntü ve hareket

Kayıtlı p47 ile RetroTop altında önceki iki geniş deri açıklığını yeniden görmedim. İnce yaka izi ve çömelmede gölge kaldı. 0,26–0,28 mm ChestGuard sonrası ek itiştir. Kumaş boşluğu ölçülmedi. p46 paftası ve p30/33/38 medyası bu testlerin yerine kullanılmadı.

c48side ve c48saved 60 Hz aynı girişte 658 örnek. Boyun kökünden başa eğim ortancası yürüyüşte 18,12° → 12,47°, jogda 23,98° → 16,35°. Jog gövde eğimi 18,90° kaldı, kapsül rotasında fark sıfır. Bu değerler sorunlu omuz ve koltukaltı pozlarının düzeldiğini göstermiyor. Kemik kaydına ölçek eklendi. Üst kol correctiveRoot ve son yazan katmanın tam izolasyonu açık.

c48turn kısa giriş, 45/90/180°, dört yanal yön değişimi ve zıplama içeriyor. Kapsül yükselişi 41,75 cm. sole.py p47 LOD0 tabanını kemik dönüşümleri ve ölçekle örnekleyip zemin izleriyle eşler. GPU yüzeyi doğrudan okunmadı. −2 ile +3 cm aralığında ve dikey hız 20 cm/sn altında en az beş kare kalan pencerelerde en büyük sürüklenmenin p95'i yürüyüşte 6,13 cm (12), jogda 4,50 (10), frende 7,71 (6), alçak yürüyüşte 7,53 (5). Yalnız 5 cm yükseklik eşiğinde yürüyüş 56,59 cm. Temas sınıflandırması sonucu güçlü etkiliyor. Sürücüyle eşleşme ayrı ölçü.

Tek nefes saati aday kopyası ABP_AV12_Body48 içinde PS_BrT ve PS_BrE'den okunur. Bağımsız rastgele faz ve BrPh ilerletmesi kaldırıldı. Gövde 20 sn dinlenme, 2 sn yürüyüş, 7 sn koşu ve 15 sn duruş boyunca test edildi. 2641 karede dinlenme karın ağırlığının sin(PS_BrT) ile korelasyonu 0,99999994. Dinlenme/koşu/toparlanma dakikada 15,00 / 21,83 / 22,24 döngü. Karın tepe ağırlığı 0,25 / 0,364 / 0,3993. Köprücük morph'u hep sıfır. Face bileşeni nefes değerlerini sıfır okudu. Göğüs koruması ve üst form iki bileşende de 1. Çevrimdışı morphs_head.npz içinde Belly ile Back boş, Chest ise 788 nokta içeriyor. Ölçülen maksimum 0,0969 Chest ağırlığında bu kaynak için en büyük hareket 0,424 mm. Bağımsız oyunda gövdede Chest 0,1024'e ulaştı, Face üzerinde sıfır kaldı. Baş ve beden birleşiminde nefes uyumu, iskelet salınımı ve giyinik görünürlük açık. İki ayrı koşuda canlı poz aynı değil. Önizleme dünyası TryGetPawnOwner uyarısı kaydetme çağrısına taşındı. Paket diske yazıldı, temiz grafik kontrolünden sonra bağlandı ve -game ile tekrar okundu.

Ev videosu c48real, 60 Hz oyun adımı, her beş adımda doğrudan HighResShot, 112 kare, 960×540, 12 fps, 1×. Çekim süresi gerçek zaman ölçümü değildir. c48ready üç çeyrek inceleme kamerası, 133 kare, 20 fps, 1×. Kimodo testinde c48finalK ilk şort sürümü, 62 kare 20 fps. HDR inceleme kameralarında sabit ton dönüşümü uygulandı. Doğrudan oyun kamerasında örtüşen 160. adımda [ilk ağ](before.png) gölgede koyu kalırken [son ağda](after.png) pamuk rengi, kol ağzı ve sırt katı ayrılıyor. Aynı rota ve ışıkta birden fazla değişiklik birlikte denendi. PIE yüklemesinde Calysto MassiveWorld ve BP_LakeSpline tarafında mevcut uyarılar var. Dünya kaydedilmedi.

![İlk kumaş](before.png)
![Son kumaş](after.png)

B ve C son kumaşları ilk olarak PIE'de A sınıfına test sırasında takıldı. Sonrasında A, B ve C kendi kayıtlı sınıflarıyla ayrı oyun süreçlerinde açıldı. [A](StitchV1A.json), [B](StitchV1B.json) ve [C](CollarC.json) Dataflow raporları ayrı tutuldu. [B koşu](B.jpg) ve [C kısa yaka](C.jpg) denemeleri ön inceleme kamerasıdır.

![B, keten gömlek](B_game.png)

![C, saha gömleği](C_game.png)

## Kumaş ve araçların gerçek kullanım düzeyi

Garment Studio'da Tools/GarmentStudio/gs_measure.py içindeki ölçü tanımı ve gs_drape.py içinde ters kenarlardaki dikiş yönü düzeltildi. Önceki dosyalar p48 altında gs_*before.py. Şortta ikiden fazla yüz paylaşan kenar 35 → 0, p99 gerilme 1,3855 → 1,1813. Güncel ölçü p47 kayıtlı FBX ve c48house 40. karedeki morph değerleriyle üretildi. 30.455 nokta ve en çok 12 etki. Üstte mevcut kalıbın yeniden oturtulmuş hali, altta yeni dikiş ve paça ayarları kullanıldı. Blender 5.3 düzenlenebilir takımlar (yerel `Tools/AV12p48/Source/AV12_outfits_stepB.blend`) son Leg ağırlık ayarlarından önceki görünümü içerir. Son ayarlar legGS.py, legjob.ps1 ve adopt.py içinde. Şablonlar patterns, dikilmiş kaynaklar recut ve stitched altında. GarmentCode kaynakları SphirusBuild/ThirdParty/garment-src içinde. Bu üretimde proje kalıp ve dikiş araçları çalıştırıldı.

Gerçek zamanlı kumaşın tek sahibi Chaos Cloth. Manny'ye bağlı, PHYS_AV11d_Body çarpışma vekilleriyle izotropik PBD. Anizotropik XPBD açılmadı. Eski Henley ve Shorts gizlendi. A2 şortta 3918 noktanın 422'si hareketli. UV tabanlı örme, dimi, keten ve ripstop ayrımı renk ve normalde uygulanıyor. A1 kol ağzına yüzey boyunca en çok 14 mm ek bolluk verildi. Üstlerdeki 100 cm sınırında aniden biten bolluk yerine yumuşak geçiş uygulandı. Statik simülasyon ve render ağları iki ayrı içe aktarmayla MergeClothCollections'a gider. SimFaces ve RenderVertices seçimleri ProxyDeformer v3'e bağlanır. A1 simülasyon 10.320 üçgen, render 12.448. B1 14.552 ve 27.400. Yaka, düğme, kapaklı cep, manşet, dikiş ve bağcıklar Blender'da düzenlenebilir. Ayrıntıların bir bölümü çalışma zamanına taşındı. A (yerel `Tools/AV12p48/Source/details/AV12_detail_A.blend`), B (yerel `Tools/AV12p48/Source/details/AV12_detail_B.blend`), C (yerel `Tools/AV12p48/Source/details/AV12_detail_C.blend`). A sağ paçada taşma, cep kenarlarında parıltı, B bel kıvrımında sıkışma ve C yakasında kararsızlık tespit edildi. C katı kısaltıldı. Koşu karesi 26'da [önceki](C_before.jpg) çıkıntı [yeni denemede](C.jpg) kayboldu. B ve C gömlek cep, manşet ve yakaları referanstaki ayrıntı düzeyine ulaşmadı. C önkolunda yer yer kesişme var. Üç takımda da son LOD geçişleri ve ışık serisi açık.

meshoptimizer 1.3 Release, SphirusBuild/ThirdParty/build/meshopt/Release. lod/main.cpp ile her parça için eski indeksleri kullanan üç çevrimdışı alt küme üretildi, UV sınırları korundu. details içindekiler son paça ve kol ağızlarını içerir. lod dizinindeki önceki sürümler ilk ölçümdür. İskelet, morph ve cloth geçişi doğrulanmadığı için çalışma zamanına alınmadı. Beden LOD0. DAZ ve TERZI kullanılmadı. K6, Chaos Flesh, TensionFX ve MallangPhysics bu adayda doğrulanmadı.

### Kimodo

[Resmî kod](https://github.com/nv-tlabs/kimodo) Apache 2.0, SphirusBuild/ThirdParty/AV12p48/kimodo e1c219c99b4b94ba48be1fb6a1cbc64ecee4c954. [SOMA RP v1.2](https://huggingface.co/nvidia/Kimodo-SOMA-RP-v1.2) 0e3c89024d896064b6851201373f7834784a386b config.yaml ve model.safetensors. NVIDIA Open Model License. SMPL-X kullanılmadı. Meta-Llama-3-8B-Instruct 8afb486c1db24fe5011ec46dfbe5b5dccdb575c2 ayrı Meta Llama 3 koşullarında. McGill-NLP/LLM2Vec-Meta-Llama-3-8B-Instruct-mntp 31474e395ada192e8ed1586db6be79fb3b70c9c0 ve -supervised baa8ebf04a1c2500e61288e7dad65e8ae42601a7. İki adaptörde 224'er sıfır olmayan B matrisi okundu. HF erişimi çalıştı. Ağırlıklar, kimlik bilgileri ve örnek veri dağıtılmadı. Bağımlılık ve model hakları oyun dağıtımı için ayrı inceleme gerektirir.

Yerel üretim Intermediate/PipInstall/Scripts/python.exe 3.11.8, torch 2.5.1+cu124, transformers 5.1.0, MotionCorrection. PYTHONPATH kimodo ve kimodo-python, TEXT_ENCODER_DEVICE=cpu, TEXT_ENCODER_URL=local, HF_HUB_OFFLINE=1, OMP_NUM_THREADS=6. gen.py ve km_args.txt, seed 4813, 50 adım, 3 saniye. İlk işlem 261 sn, RSS 15,09 GiB, en az 6,1 GiB kullanılabilir RAM, sistem GPU örnekleri en çok 2467 MiB. Editör kapalıydı. Unreal Kimodo eklentisi kapalı kaldı.

step48.npz 90×6 temas bilgisi eğriye çevrilmedi. SOMA 30 iç eklemden 77 ve yardımcı köke, santimetre BVH, Blender'da bir kez 0,01 m ölçek. step48.npz.bvh → step48.fbx → A_AV12_Step48B.fbx → tracksC.py ile UE yerel rest dönüşleri ve 16 iz → anim.py ile /Game/Sphirus/Playable/AV12/Tailor48/A_AV12_Step48B. FBX turunda en büyük fark 0,00355 mm, animasyon son anahtarı 89/30 sn ve kök −3,73 / 87,06 / 0 cm. Testte Manny tek klip modunda. Ayaklar ve omuzlar için son oyun retarget seçimi bekliyor.

### NeDO

[Resmî kaynak](https://github.com/zhojyu/nedo) Apache 2.0, SphirusBuild/ThirdParty/AV12p48/nedo 50b39c715a5ccbe2599a58eaea6a425e58de780c. checkpoints/2026-12-05.pt SHA256 2BE06733C735120E89AD008B1A79E216290A3026DB9B83D5CB6389E06B3C498F. Ayrı nedo-env, CPython 3.12.16, torch 2.14.1+cu126, scipy 1.18.1, warp-lang 1.18, numpy 2.5.3, PyYAML 6.0.3, trimesh 5.1.1, triton-windows 3.9.0.post30. Örnek giysi ve hareketler kullanılmadı. Kod lisansından ağırlıkların dağıtım hakkı çıkarılmadı.

n5.py ve sixty.yaml ile c48saved 658 kare, kök yatay ilerlemesi çıkarılmış beden, X/Z/−Y metre, 73 sabitleme, A2 dikilmiş şort. nedo60 altında body, garment ve reference NPZ. Adım 1/600 sn, 30 iterasyon. n5/rollout.npz 227 kare, 20 Hz, 6780 adım, 11,3 sn hareket için 35,657 sn. Beş iterasyonlu dünya uzayı denemesi kararsızdı. [Koşu](cloth_104.png) ve [durulma](cloth_210.png) Blender. [Hareketli karşılaştırma](NeDO.mp4). 14 örnekte en yakın yüz normaliyle 1 mm'den fazla içeride nokta sayısı ve kenar uzaması p99 ölçüldü. 104. karede LBS → NeDO 5 → 0, 1,737 → 1,102. Son karede 34 → 0, 2,292 → 2,699. Son durulma adımında RMS 1,06 mm, ikinci fark p95 36,14 → 58,11 mm. Bu hareketli ölçü tek başına titremeyi ayırmaz. Temas kazanımına karşın son gerilme yüksek. Çevrimdışı referans olarak bırakıldı. Tekrar çalıştırma için nedo-env ile p48 çalışma dizininde infer.py --config sixty.yaml --weights checkpoints/2026-12-05.pt --output yeni_dizin kullanılır. infer.py ve ağırlık yolu nedo kod köküne göre çözülür.

### Jolt

SphirusBuild/ThirdParty/JoltPhysics-5.7.0 ve JoltLab/Plugins/SphirusJolt 0.1-lab. [Üç eski hata](jolt_focused.log) arasından TestComputeDX12 ve TestHairGPU Jolt/Shaders çalışma dizininde geçti. TestEstimateCollisionResponse iki kontrolde 1,06624e−6 ile 1e−6 toleransını aştı. Genel başarı iddiası yok.

cv altında CharacterVirtual, c48n2'nin ilk 474 adımı, 60 Hz, kapsül yarı yüksekliği 86 cm, yarıçap 30 cm. Düzde 14,3024 m, duvarda 3,695 m, 70 cm geçitte 14,3024 m, 4×16 cm basamakta 14,0143 m ilerleme ve 0,6412 m yükseliş. [Duvar kesiti](wall.png) serbest koşu pozunun durdurulan kapsüle taşındığı çevrimdışı testtir. Parmak eklemleri 169 karede duvarı geçti, tepe 18,39 cm. Kapsül tek başına kolu korumadı. UE içi davranış kazanımı gösterilemediği için SphirusJolt ana projede kapalı. CMC ve sürücü fiziğine ikinci bir kök yazarı eklenmedi.

İkinci karşılaştırma aynı CharacterVirtual duvar konumunu korudu. Yaklaşma mesafesinden bir duruşa geçiş, dirsek düzlemi, iki kemikli IK, bilek yardımcıları ve açılan parmaklar hesaplandı. [Önce](wall.png) ve [sonra](brace.png), 420. kare. [Ölçüm](brace.json) 474 karenin duvara yakın 281'inde el ve bilek etkisi %35 üzerindeki yüzey örneklerini izler. Duvar içine giren kare 176 → 0, en derin nokta +18,52 cm → −0,71 cm. Eksi işaret mesafe kaldığını gösterir. Bu durdurulmuş poz karışımı zemine kilitli fren ve dinamik temas çözümü sağlamıyor.

[Motorlu Jolt itme kaydı](Jolt.mp4) ve [ölçüm](response.json). c48n2'nin ilk 80 pozundan alınan segmentlerle 62,1 kg varsayımlı 15 parçalı vekil, 60 Hz, adım başına 4 alt adım, kuaterniyon motor hedefleri, sınırlı harici denge kuvveti. İlk iki denemede itmesiz kontrol devrildi. Son sürümde taban kutuları, bacaklarda referansa göre dönüş ve destek merkezine bağlı kuvvet kullanıldı. 60. adımda 6 ve 25 N·s itmede kontrol koşusuna göre en yüksek yatay göğüs farkı 1,103 ve 4,821 cm. 90 N·s ile motorlar bırakıldı ve 331. adımda 15 parçanın tamamı uyudu. Orta itmede adım yok. Otomatik ayağa kalkış yok. Jolt'un iki tolerans hatası kutuların tek adım sonundaki hız tahminlerini ilgilendiriyor. Bu iki deney EstimateCollisionResponse çağırmıyor. Test toleransı değiştirilmedi.

## Donanım ve bağımsız oyun

i7-13650HX, 33.161.600 KiB fiziksel RAM (başta 22.128.104 KiB boş), RTX 4060 Laptop 8188 MiB (7368 MiB boş), sürücü 616.56. Disk başlangıçta 86,5 GiB boş. Unreal -game, L_GR_SphirusHouse, 1280×720, aynı konum 832 / −220 / 190 ve rota. Isınma sonrası CSV, ilk iki saniye atıldı. Birer koşu, dağılım yüzdelikleri ms. GPU bellek sütunu nvidia-smi ile iki saniye aralıklı tüm sistem tepe örneği.

| Koşu | Kare p50/p95 | Game | Render | GPU | GameThread Animation | MiB |
|---|---|---|---|---|---|---|
| Üretim |22,16 / 24,77|14,35 / 18,06|22,17 / 24,73|21,26 / 22,23|0,93 / 1,25|6687|
| p48 RetroTop |22,31 / 24,72|16,51 / 19,24|22,28 / 24,60|21,40 / 22,28|2,26 / 2,63|6791|
| İlk kumaş |22,25 / 24,92|16,79 / 19,58|21,97 / 24,85|21,52 / 22,37|2,33 / 2,78|6776|
| Son A |22,08 / 25,18|17,95 / 22,72|20,96 / 23,97|20,91 / 22,25|2,46 / 3,16|6784|

[A kayıtlı oyun görünümü](standalone.png), [B](B_game.png) ve [C](C_game.png) aynı ev önü başlangıcında ayrı -game süreçlerindendir. Son A performans örneği 451 kare. Ortanca kare süresinin karşılığı yaklaşık 45,3 fps. Üretime göre p95 kare süresi 0,41 ms, oyun iş parçacığı p95 süresi 4,66 ms daha yüksek. Tek koşudan kesin neden çıkarılamaz.

[A giriş kaydı](transitionsQA.json) ayrı bir ölçümdür. 30 fps üst sınırıyla 286 örnekte gerçek ortanca adım 44,15 ms. Değişken sınırla 384 örnekte p5 / p50 / p95 değerleri 19,81 / 26,32 / 47,48 ms. Yürüyüş ve koşu son hızları sırasıyla 180 / 415 ve 179,8 / 407,3 cm/sn. Her iki koşuda D-A-D-A girişleriyle yanal hız işareti giriş yönünü izledi, sıçrama 41,6 cm, çömelmede kapsül yarı yüksekliği 86 → 60 cm. Girişten ilk ekrandaki tepkiye kadar geçen süre ölçülmedi.

[Sabit 30 Hz B ve C](fixedQA.json) koşularında her biri 337 kayıt ve 33,333335 ms sabit simülasyon adımı. İki kıyafet parçası etkin, ABP_AV12_Body48_C bağlı. Yürüyüş ve koşu son hızları 180 / 400 cm/sn, yanal hızlar +106,6 / −39,1 / +55,9 / −50,2 cm/sn, sıçrama 41,78 cm, kapsül yarı yüksekliği 86 → 60 cm. [B hareketi](B_move.png) sırasında sağ sırtta çapraz sert iz sürüyor. [C hareketi](C_move.png) sırasında belde geniş katlanma görülüyor. BP_LakeSpline.GetStaticMeshes içinde mevcut MostRecentPropertyAddress uyarısı bağımsız oyun yüklemesinde tekrarlandı. Oyun test akışını tamamladı.

## Sonraki kabul kontrolü

A şortun sağ paçasında yüksek diz ve çömelme sırasında deriyle kesişen üçgenleri aynı animasyon zamanında kaydet. Önce simülasyon ağını, sonra render aktarımını ve çarpışma vekilini ayrı karşılaştır. Başlangıç referansı c48ready. Kesim sabitlenmeden son LOD eşlemesini üretime taşıma. Bu adayda kullanıcı tarafından seçilmiş yeni bir hareket veya fizik değişikliği yok.

Ölçüm özetleri · [Üretim](production.summary) · [RetroTop](p48.summary) · [İlk kumaş](wear.summary) · [Son A](tail.summary)

Saç ve kumaşın bağımsız GPU süreleri ayrıştırılmadı. 60 fps hedefi doğrulanmadı. Ekran görüntüsü çekimi CSV penceresinin dışında. Girişler klavye otomasyonu. Varsayılan üretim, harita, SFSaveSlot ve diğer oturumun sahipliği korundu.

