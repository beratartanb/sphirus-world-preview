# SPHIRUS — V376: aksiyon kamerasında üç doğrulanmış neden

2026-12-03. **all six phases are OPEN**. Bu bir ilerleme kontrol noktasıdır; rehabilitasyonun veya kamera fazının tamamlandığı anlamına gelmez.

Aktif proje `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`, UE 5.9 CL 60738873. V358 temas araştırmasını küçük parametre denemeleriyle sürdürmek yerine bağımsız aksiyon kamerası işini ilerlettim. Yeni değişiklikler yalnızca mevcut izole `AC_RehabCamera` adayında, varsayılan kapalıdır. Üretim karakteri, kamera, dünya ve satın alınan kaynaklar değiştirilmedi. Tam tırmanış hâlâ PIE test pilotudur; yeni kamera kazanımları bunun el temasını doğru yapmaz.

## 1. Kamera yeni tutunma durumunu tanımıyordu

`AC_RehabCamera.RehabSolveActionOrbit` yalnızca `TravKind == 1` (merdiven) durumunda açı seçiyordu. Yeni `AC_RehabLedge` tutunması `RehabState == 2`, çıkış pilotu `4` kullanıyor; eski kamera etiketi sıfır kalıyordu. V359 gerçek oyun kamerasında açı açılımı hiç çalışmadı.

V360 `RehabReadLedgeContext`, mevcut traversal bileşeninin aktif hareketini ve saklanan kenar sorgusunu okur. Kabul edilmiş kenarı, karakter yükseldikçe kaybolabilen yeni bir ileri sorguyla değiştirmez. `RehabLedgeActionContext` kapalı varsayılandır. Mevcut orbit, çarpışma, SpringArm ve `BP_Sph_CameraManager` kullanılır; başka kamera yöneticisi veya karakter taşıyıcısı eklenmedi.

V361 açık / V362 kapalı, aynı derleme: tutunma ve çıkış sırasında açık aday +35 dereceye açıldı; kapalı aday sıfır kaldı. Çıkışın 82 örneğinde kenar açık adayda 82, kapalıda 76 kez ekran sınırları içindeydi. Hareket öncesi/çıkışa kadar karakter yaw değişimi her iki koşulda sıfır; kapsül konumları arasındaki en büyük fark 0.0175 cm. Bu küçük fark bir iyileştirme hedefi değildir; kamera tarafından hareket yönlendirilmediğinin karşılaştırma kanıtıdır.

## 2. Bileklerin görünmesi, ellerin görünmesi değildi

V361 görüntüsünde yukarı uzanan parmaklar ekranın üstünde kesiliyordu; bilek bazlı test yine de geçiyordu. V364 `RehabHandEnvelope`, aynı kadraj hesabına görünen MetaHuman'ın iki elindeki `middle_03`, `index_03`, `thumb_03` noktalarını ekler. Animasyon veya el IK değişmez. FOV sınırı 90 derece olarak korunur.

V365 açık / V363 kapalı, aynı derleme: tutunmada en üst parmak kemiğinin ekran Y değeri 0.00044'ten 0.05750'ye çıktı. Kapalı testte kemik noktası sınırın hemen içinde olsa da gerçek parmak yüzeyi kesiliyordu. Açık adayın incelenen ardışık karelerinde parmaklar görünür kaldı. Kemik noktaları hâlâ tam deri/saç silueti değildir; sayısal PASS tek başına görsel PASS sayılmaz.

## 3. Dar alanda eğim, kameranın ulaşmadığı yüksekliği hedefliyordu

V368 arka duvar + bakış girdisi testinde kamera duvara girmedi, ancak tutunmanın 65 örneğinin 19'unda beden noktaları kadraj dışına çıktı. İncelenen videoda baş ve ellerin kesilmesi açıktı.

`RehabSolveTight` yükseklik ve eğimi ayrı filtreliyordu. Örneğin kamera yükselişi 60 cm iken hedef 129.5 cm; eğim şimdiden yaklaşık -26.5 derece olmuştu. Kamera aşağıya çok erken bakıyordu. Bu bir retarget hatası veya daha büyük FOV ihtiyacı değildi.

V370 `RehabAimFromActualCamera`, eğimi çarpışma sonrası **mevcut** kamera konumundan ve beden/el noktalarının açısal aralığından hesaplar. Hedef yüksekliğe erişildiğini varsaymaz. Mevcut hız sınırları korunur. Bakış girdisi sırasında otomatik yükseliş o anki konumda durur ve otomatik eğim önceliğini bırakır. Yeni helper ControlRotation, aktör dönüşü veya konumu yazmaz. `RehabCoupledAim` varsayılan kapalıdır.

| Son derleme testi | Tutunmada beden kadrajda | Parmak noktaları kadrajda | Kamera merkez/native probe penetrasyonu | Son hareket durumu |
|---|---:|---:|---:|---|
| V371 düzeltme açık, arka duvar + bakış | 65/65 | 65/65 | 0 | Walking, girdi açık |
| V372 düzeltme kapalı, aynı senaryo | 46/65 | 50/65 | 0 | Walking, girdi açık |
| V373 açık alan + bakış regresyonu | 65/65 | 65/65 | 0 | Walking, girdi açık |

V371'in geçişteki 48 ardışık karesinin ilk 12'si V368'in aynı bölümüyle görsel olarak incelendi: eski baş/el kesilmesi bu bölümde görülmedi. V371 sırasında ilk bakış girdisi otomatik açılımı yaklaşık -12.05 derecede durdurdu; kamera oyuncunun bakışına yanıt vermeye devam etti. Daha geniş dinamik engel/ceiling/omuz tarafı yeniden seçim matrisi henüz tamamlanmadı.

## Kontrol ve önceki kazanımlar

V371/V372/V373'te fiziksel destek koşulunun sağlandığı pilot çıkışından sonra yeni hareket girdisi **bir simülasyon karesinde**, yaklaşık 0.0333 s içinde etkili oldu. Bu destek koşulu mevcut geometrik destek vekilidir; tam biyomekanik denge kabulü değildir.

V371'de 18, V373'te 33 enjekte edilmiş bakış girdisinin tamamı sonraki örnekte kontrol açısını değiştirdi. Örneğin V371 ilk girdisinde kontrol açısı 2.114 derece, gerçek kamera açısı 2.116 derece değişti; otomatik orbit sabit kaldı. Mevcut input ölçeği uygulanır. Bu donanım/fiziksel fare gecikmesi testi değildir. Önceki analizdeki 359.99 derece ham yaw değeri dönüş zorlaması değil açı sarmalamasıdır; kontrol analizi normalize edilmiş açı kullanır.

Normal açık alan açılımı çıkıştan yaklaşık 0.8 s sonra sıfıra döner. V371'de kısmen açılmış açı 0.3 s içinde sıfırlanır. Görüş hedefi veya kamera yöneticisi değişmez, zorunlu sinematik kesme yoktur.

V375 merdiven regresyonu son derlemede yeni üç özellik açıkken 345 örnek kaydetti: hareket 240/240, duraklama 36/36 örnekte beden kadrajda; bırakma bölümünde 29/30. Son durum Walking, Busy=false, girdi açık; kamera merkez/native probe penetrasyonu sıfır. Önceden açık olan tek karelik ayak kırpılması ve el/rung teması bu raporla kapatılmadı. Merdiven çıkışının görsel olarak kusursuz olduğu iddia edilmiyor.

V367'de 60 FPS sınırı istendi fakat gerçek simülasyon yaklaşık **39.40 FPS**, bütün kayıt ortalaması 38.31 FPS oldu. Sabit zaman adımı yoktu. Kontrol iadesi bir kare / 0.0260 s idi. V367, son V370 değişikliğinden öncedir; son derlemenin 60 FPS testi olarak gösterilemez.

## Kanıt ve değişiklik sınırı

Yerel kök: `Saved/CodexRehab_20261201/`.

- Ham testler: `player-pose-isolated-v{359,361,362,363,365,366,367,368,371,372,373}-mantle-camera.json`, `zone-control-v375-ladder-camera.json`.
- Ölçümler: `mantle-camera-results-v*.json`, `camera-controls-results-v369.json`, `camera-controls-results-v374.json`, `ladder-camera-results-v375.json`.
- Aynı numaralı `video-v*.mp4` ve metadata yerelde saklandı; 12 kayıtta encoder dropped frame sıfır. Çoğu yaklaşık 30 FPS, V367 yukarıda ayrı belirtilmiştir. Tam hızda video oynatımının izlendiği veya kullanıcı kabulü alındığı iddia edilmez; seçili native ardışık kareler incelendi.
- İncelenen görüntüler: V359 1p5/3p5-01, V361 1p5-01, V365 1p5/3p5-01, V368 0p9-01, V371 0p9-01, V375 3p2-01. Bunlar geçici teşhis ışığı kullanılan/ kullanılmayan test ayarlarıyla etiketlidir; ortam sanat kabulü değildir.
- Kaynak araçlar: `install_ledge_camera_context_v360.py`, `install_camera_hand_envelope_v364.py`, `install_camera_coupled_aim_v370.py`, hazırlayıcılar ve iki mevcut kayıt aracı. DSL kanıtları aynı sürüm adlarıyla Saved altında.
- Doğrulanmış yedekler: `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/{ledge_camera_v360,camera_hand_envelope_v364,camera_coupled_aim_v370}`.

İzin verilen yazma listesi yalnızca `/Game/Sphirus/Test/CodexRehab_20261201/Traversal/AC_RehabCamera` ve derleme bağımlılığı `BP_RehabCameraPawn` idi. Yeni bayraklar varsayılan kapalı. Her yazma manifest/yedek/derleme/kayıt kapılarından geçti. Testlerde gözlenen log aralıklarında runtime hata yok; son editör temiz, PIE kapalı. `checkpoint-hashes-v376.json` önceki korunan Content dosyalarını ve yeni kanıtları listeler. Üretim `BP_HybridA_Player`, `AC_Sph_Motion`, `BP_Sph_GASPCharacter`, `AC_Sph_Camera`, uproject ve önceki fizik/temas/Enviro adayları korundu. GitHub'a yalnızca bu özgün Markdown gönderilir; üçüncü taraf kaynak, asset veya video yüklenmez, Bridge LATEST değiştirilmez.

## Açık işler ve sonraki uygulama

Tam tırmanış hâlâ görsel FAIL: gerçek avuç/kenar desteği, kayan/dönen el temasları ve sonraki sağ el temasları eksik. Kamera testlerinde sağ el görüş ışınının 18 örnekte engellenmesi devam etti. Kamera bunu gizlemek için ayarlanmadı. V358'in sabit bilek çözümünün sınırı korunuyor; sonraki temas yöntemi gerçek yüzeye bağlı el yönelimi ve temas evrelerini kullanmalı.

Kamera kazançları izole adaydır. Gerçek ev/orman, dinamik engeller, tavan, ragdoll takibi, geniş donanım bakış matrisi ve tam hareket görsel kabulü tamamlanmadan üretime geçirilmez. V375 merdiven bırakma kırpılması açık.

V353 fiziksel yeniden darbe ve V342 Enviro kazanımları korundu. Bunlar doğal küçük sendeleme, el/baş koruması veya bütün çevre etkileşimlerinin tamamlandığı anlamına gelmez. Sonsuz W sürüklenmesinin gerçek tetikleyicisi hâlâ yeniden üretilmiş değildir. Bağımsız kontrol/fizik işine dönülecek; hazır yaralanma klibi ile simüle düşüşün sahibi ve olay sonrası hareket kaynağı ayrı ölçülecek. Küçük anatomik sayısal farklar bu işleri bloke etmeyecek.
