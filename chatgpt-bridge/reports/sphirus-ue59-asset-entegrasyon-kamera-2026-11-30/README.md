# SPHIRUS UE 5.9 — Asset entegrasyonu, hareket ve kamera mimarisi (2026-11-30, gece oturumu)

Durum etiketleri: **TEKNİK-PASS** (ölçüldü/doğrulandı), **ÇALIŞMA ZAMANI-PASS** (PIE'de gözlendi), **GÖRSEL-İNCELENDİ** (görüntüye bakıldı),
**KULLANICI KABULÜ BEKLİYOR**, **YAPILMADI** (nedeni yazılı). Bu raporda hiçbir sonuç kullanıcı tarafından kabul edilmiş değildir.

## 1. Özet — ne yapıldı, ne yapılmadı

| Alan | Sonuç | Etiket |
|---|---|---|
| 6 paketin aktif projeye aktarımı | Ultimate Traversal, Parkour Vol2, Girl Walk&Run tam; Electric Dreams (demo drone/kamera BP'leri ve ana demo haritası hariç); EasyBiomes'un eksik 6 haritası; Smart Terrain'in eksik 34 dosyası; DecalPack'in eksik 5 dosyası | TEKNİK-PASS |
| Aktarım doğrulaması | Asset Registry paket sayısı = diskteki dosya sayısı; kopyadan kaynaklı eksik sabit bağımlılık 0; animasyon/PCG/Megascans/MetaSound/Soundscape örnekleri yükleniyor | TEKNİK-PASS |
| Kaynak silme + disk | 4 kaynak silindi (+73,1 GB); disk 69,58 → 94,53 GB boş | TEKNİK-PASS |
| Kalıcı Asset Intelligence & Capability Registry | `Docs/AssetRegistry/` + CLAUDE.md (iki proje klasörü) + director/project-assets skill'lerine zorunlu bağlantı | TEKNİK-PASS |
| UT + Parkour kabiliyet envanteri | Her kategori için: fiziksel kabiliyet, Sphirus'ta var mı, en gerçekçi varyant, plan (EKLE/KORU/REDDET) | TEKNİK-PASS (doküman) |
| Girl Walk&Run → sürücü iskelet | 17 klip `SphG_*` (UEFN), root motion + ik_foot pişirildi | TEKNİK-PASS |
| Paket hareketleri karaktere (EK5) | zıplama/düşme/iniş/çömelme/kayma = 8 paket MM veritabanı (X_*), CMC kayma durumu; diğer 69 demo özelliği = BP_Sph_TravZone bölgeleri, L_Sph_TraversalLab (z -20000, evin altında) | TEKNİK-PASS (PIE 69/69), KULLANICI KABULÜ BEKLİYOR |
| Işık, girdi bölgeleri, eşli hareketler, eski kod silme, FPS (EK6) | alan ışığı + sis gizleme; 5 girdiyle kontrol edilen asılma/tırmanma bölgesi; 3 eşli hareket; 27 kendi hareket ifadesi silindi; çömelme 131; 25/60/120 FPS aynı sonuç | TEKNİK-PASS, KULLANICI KABULÜ BEKLİYOR |
| EK7: kök neden, anatomi, doğal girdiler, kamera yönetmeni v1 | — | `EK7_2026-12-01_kok_neden_anatomi_traversal_kamera.md` |
| EK8: açık kalanlar (EnviroSense bağlandı, kamera v2, zincir/dönüş düzeltmeleri, fiziksel düşme, FPS / ev / paket testleri) | — | `EK8_2026-12-01_acik_kalanlar_envirosense_kamera_testler.md` |
| EK9: görsel geçiş (el savrulması, bilek dönüşü, klip kök normalizasyonu, nesnelerin temas noktalarına göre yeniden ölçülendirilmesi, MetaHuman el pozu kütüphanesi) | — | `EK9_2026-12-01_gorsel_gecis_hizalama_eller.md` |
| EK10: EK9'da düzelmeyenler (diz koruması, ayağın duvara oturması, basamağa el oturması, el başına parmak, serbest hareketlerde kollar, 72 bölgenin ölçümle taranması, nesne uydurma, regresyon, paket) | — | `EK10_2026-12-01_duzelmeyenler_diz_el_ayak_tarama.md` |
| EK11: temel animasyon altyapısı (retarget kök nedeni izole testle, temas planı, belirti katmanlarının kaldırılması, 72 hareketin baştan sona görsel incelemesi, hareket başına kabul tablosu ve kalıcı açık sorun listesi) | — | `EK11_2026-12-01_temel_retarget_temas_plani_kabul_tablosu.md` |
| Kalça salınımı azaltma | 3 seviye ölçüldü; göğüs ve karşı rotasyon korunuyor, bacaklar orijinal ayak temasına yeniden çözüldü | TEKNİK-PASS, KULLANICI KABULÜ BEKLİYOR |
| Korkulu / gizli yürüyüş durumu | Stil veritabanları + mevcut ABP yeniden eşleme yolu PIE'de çalıştı | ÇALIŞMA ZAMANI-PASS; oynanış durumuna (tetikleyici) bağlı DEĞİL |
| Parkour Vol2 → sürücü iskelet | 64 klip `SphP_*` | TEKNİK-PASS; oyuna bağlı değil |
| Tırmanışın fiziksel yeniden yazımı (Root Motion + Motion Warping) | Mevcut uygulama doğrulandı (Flying + AddActorWorldOffset) | YAPILMADI (bölüm 6) |
| Duvardan duvara (tic-tac), kenar yürüyüşü, denge vb. yeni mekanikler | Envanterde planlandı, kaynak klipler hazır (Parkour) | YAPILMADI |
| Organic Cinematic Camera Director | Black Eye V2 kaynak denetimi + mimari kararı + katman/durum tasarımı | TASARIM; uygulama YAPILMADI |
| 30/60/120 FPS, paketlenmiş oyun, uzun parkur videosu | — | YAPILMADI |

## 2. Aktarılan assetler

| Paket | Kaynak (gerçek konum) | Aktif projede | Yöntem | Kaynak |
|---|---|---|---|---|
| Ultimate Traversal | OneDrive `ActionAdventureMovementS/Content/UltimateTraversals` (5.8 proje) | `/Game/UltimateTraversals` (890 paket) | aynı /Game yoluna dosya kopyası | KORUNDU (5.8 proje silinmez) |
| Parkour Animation Set Vol2 | aynı 5.8 projenin `Content/ParkourAnimationSet_Vol2` (ayrı 5.6 projesi diskte yok) | `/Game/ParkourAnimationSet_Vol2` (210) | dosya kopyası | KORUNDU |
| Girl Walk&Run | OneDrive `GirlWalkRunAnims` | `/Game/IG_GirlWalks` (123) | dosya kopyası | SİLİNDİ (0,36 GB) |
| Electric Dreams | OneDrive `ElectricDreamsEnv` (C++ örnek) | Megascans 1326, SmartAssets 119, Custom 196, Asmbly 210, PCG 159 + diğer kök klasörler (köken listesi `research/provenance_electric_dreams.txt`) | dosya kopyası; ses için Soundscape/AudioModulation/AudioGameplay(Volume) eklentileri açıldı | SİLİNDİ (55,86 GB); Launcher VaultCache'te yeniden kurulabilir |
| Pine Forest PCG Biome | OneDrive `PineForestPCGBiome` | `/Game/EasyBiomes` (667; 6 demo haritası tamamlandı) | 2026-11-05 migrate + bugün eksikler | SİLİNDİ (14,37 GB) |
| Smart Terrain | 5.8 projenin `SmartTerrain` klasörü | `/Game/SmartTerrain` (97, 34 eksik tamamlandı) + `sphirus_UE59/SmartTerrain` (birebir kopya) | dosya kopyası | SİLİNDİ (2,46 GB) |

Aktarılmayan, bilerek: ED `BP_OpalHoverDrone`, `GM_AnimSandbox`, `PC_AnimSandbox`, `Blueprints/Camera/*` (ED'ye özel SP_Camera/HoverDrone C++ eklentileri
gerektiriyor) ve ED ana demo haritası `ElectricDreams_Env` + `Startup` (brief: demo haritaları dünyaya kopyalanmasın). Bilinen kalıntılar: `OpalBPFunctionLibrary`
dışarıda bırakılan `PC_AnimSandbox`'a bağlı; `/Game/Custom/Lighting/*` sekansları ana demo haritasına yumuşak referans veriyor; Parkour'un kendi Control Rig'lerinde
satıcı kaynaklı yanlış yol (kaynak projede de aynı).

## 3. Kalıcı Asset Intelligence & Capability Registry
`Docs/AssetRegistry/` (bu raporun `registry/` klasöründe kopya):
- `README.md` — zorunlu 5 soruluk karar sırası, tek sahip kuralı, lisans/NoAI kuralları, kayıt şeması, güncelleme kuralları.
- `capability-map.md` — görev → değerlendirilecek mevcut assetler → bugünkü tek sahip.
- `registry.json` — 66 kayıt (24 ayrıntılı ürün kaydı + disk taramasından klasör kayıtları): kabiliyet, durum, bağımlılık, bilinen sorun, performans, lisans,
  alternatifler, entegrasyon yöntemi, doğrulama, kullanıcı kabulü, kararlar.
- `packs/traversal-capability-inventory.md`, `research/black_eye_v2_capabilities.md`, `research/inventory_scan_20261130.*`.
- Ürün kimliği: "Storyteller" diskte BULUNAMADI (Content, eklentiler, 3 motor, vault cache tarandı) — Story Framework kastediliyor olabilir, kullanıcı teyidi gerekli.
  "Brushify" diskte BULUNAMADI. Procedural Oak Forest = `/Game/OakForestEnv` (klasör adından çıkarım).

## 4. Girl Walk&Run, kalça salınımı ve stil yürüyüşleri

Klip ölçümleri (sürücü iskelet, aynı metrik; `data/sway_measure_v2.json`):

| Klip | Hız cm/s | Pelvis yanal cm (p-p) | Kalça roll ° | Kalça yaw ° | Göğüs yaw ° | Karşı rotasyon korelasyonu |
|---|---|---|---|---|---|---|
| Üretim yürüyüşü M_Neutral_Walk_Loop_F | 200 | 7,1 | 14,6 | 20,4 | 19,0 | -0,43 |
| Core Motion af Walk Fwd | 186 | 3,9 | 12,7 | 17,9 | 15,8 | -0,72 |
| Girl Walk_Cool | 112 | 5,6 | **26,0** | 20,4 | 24,2 | -0,97 |
| Girl Walk_Strut_1 | 92 | 10,2 | **31,4** | 46,3 | 28,9 | -0,69 |
| Girl Walk_Fear | 53 | **10,4** | 8,6 | 18,0 | 0,5 | +0,43 |
| Girl Walk_Stealth | 23 | **9,0** | 11,4 | 21,8 | 14,8 | -0,99 |

Azaltma yöntemi (`tools/anim_sway.py`): pelvisin yanal/roll/yaw salınımı klip ortalaması etrafında k ile ölçeklenir; `spine_01` ters düzeltilir (göğüs
dünya yönü aynı kalır → kadınsı pelvis–göğüs karşı hareketi korunur); bacaklar iki-kemik IK ile orijinal ayak dönüşümlerine yeniden çözülüp FK olarak pişirilir
(Pose Search FK ayakları okuduğu için gerekli). Sinüs eklenmez, pelvis sabitlenmez.

| Varyant | k (yanal, rot) | Yanal cm | Roll ° | Göğüs yaw ° | Korelasyon | Ayak sapması | Diz kayması |
|---|---|---|---|---|---|---|---|
| Cool_SwA | 0,85 / 0,80 | 4,75 | 20,9 | 24,2 | -0,97 | 0,00 cm | 1,5 cm |
| **Cool_SwB (önerilen)** | 0,75 / 0,60 | 4,19 | 15,8 | 24,2 | -0,97 | 0,44 cm | 3,2 cm |
| Cool_SwC | 0,65 / 0,45 | 3,63 | 11,9 | 24,2 | -0,97 | 0,18 cm | 4,7 cm |
| Fear_SwB | 0,70 / 0,90 | 7,25 | 7,7 | 0,5 | +0,43 | 0,00 cm | 1,7 cm |
| Stealth_SwB | 0,75 / 0,90 | 6,71 | 10,3 | 14,8 | -0,99 | 0,00 cm | 1,3 cm |

Öneri: Cool_SwB üretim yürüyüşünün roll seviyesine iniyor; SwC, kullanıcının "katı" bulduğu Core Motion seviyesine düşüyor (reddedilen yön). Seçim kullanıcı kabulü bekliyor.

Stil durumu (ikinci kontrolcü YOK): yeni `PSD_Sph_Style_FearWalk_F_Loops` / `PSD_Sph_Style_StealthWalk_F_Loops` veritabanları, sürücü ABP'nin zaten kullandığı
`CM_Keys → CM_Vals` yeniden eşlemesinde ileri yürüyüş döngüsü yerine konuyor. PIE (L_Sph_MoveTest, aynı kamera, 7 s ileri girdi):

| Bölüm | Kapsül hızı p50 | Seçilen veritabanı (1,5 s sonrası) |
|---|---|---|
| Normal | 180 | N_Walk_F_Starts 18, N_Walk_F_Loops 16 |
| Korku | 55 | Style_FearWalk 48/49 |
| Gizli | 25 | Style_StealthWalk 47/48 |

Video: `media/fear_stealth_pie_20261130.mp4` (26 s, sırayla normal → korku → gizli). Görsel not: gizli yürüyüşte eller kalça arkasında kumaşa çok yakın; yan
kamerayla bakılmalı. Eksik: durumun oynanıştan sürülmesi (korku/tehlike bağlamı, gizlilik girdisi), yanal/geri yönler (UT 2.2 Sneak 8 yön seti daha uygun kaynak),
başlangıç/duruş klipleri.

## 5. Core Motion yeniden değerlendirmesi
11 Kasım'da reddedilen tam-Core-Motion entegrasyonu tekrar etkinleştirilmedi. Ölçüm: CM af yürüyüşünde pelvis-göğüs karşı rotasyonu iyi (-0,72) fakat pelvis yanal
(3,9 cm) ve sıçrama (5,8 cm) üretimin yarısı — kullanıcının "kalas gibi" algısıyla tutarlı. Karar (registry `core-motion`): yalnızca aile bazında, ölçülerek
daha iyi olduğu yerde (idle, ağırlık aktarımı, bazı başlangıç/duruşlar). Bu oturumda aile bazında yeni CM seçimi yapılmadı.

## 6. Tırmanışın fiziksel durumu (doğrulanan sorun)
Piyon DSL dökümü (tur 24, bugün): MantleClimb (MC_*), HangClimb (HC_*), DropToHang (DH_*), MantleStep (MS_*) blokları `MOVE_Flying` + WorldStatic çarpışma kapalı +
zaman penceresinde doğrusal `K2_AddActorWorldOffset`. Motion Warping referansı 0 (piyonda `MotionWarpingComponent` var, kullanılmıyor). Yani kapsül klipten
bağımsız, görünmez bir kuvvetle taşınıyor — brief'teki tarif doğru.
Önerilen dönüşüm (yapılmadı): root-motion'lı tırmanış montajları (Parkour `SphP_BracedHang_Struggle_Mantle`, `SphP_BarelyMadeIt_*`, UT `Fence_345cm_ClimbOver_Normal`)
+ tutunma/kenar noktasına `AddOrUpdateWarpTarget` + kliplerde Motion Warping notify pencereleri (yalnızca el temasından üst yüzeye ağırlık aktarımına kadar),
ulaşılabilirlik/yorgunluk ile struggle/normal varyant seçimi. Neden yapılmadı: piyon grafiğinde ~4 blok ve montaj/notify üretimi; editör kayıtları bu oturumda
retarget ve stil işine ayrıldı; yarım kalmış bir dönüşüm mevcut tırmanışı bozardı.

## 7. Kamera — Organic Cinematic Camera Director
Black Eye 2.0.7 kaynak denetimi (`registry/research/black_eye_v2_capabilities.md`). Kritik bulgular: `ABlackEyeCameraManager::DoUpdateCamera` `ApplyCameraModifiers`'ı
hiç çağırmıyor (motor kamera sarsıntıları ve UCameraModifier'lar etkisiz kalır); Black Eye kameraları varsayılan olarak kontrol rotasyonunu her karede yazıyor
(kamera → hareket yönü geri beslemesi); orbit bakış girdisi DeltaTime ile ölçeklenmiyor; Follow/LookAt/Collider bileşenleri yalnızca BE kamera aktörlerinde çalışıyor;
soft zone yok.
Karar (`camera/organic-camera-director.md`): son kamera dönüşümünün tek otoritesi `AC_Sph_Camera` kalır; Black Eye kademeli (B1 Save-in-Play, B2 tag blend listeleri,
B3 etkileşim/sinematik çekimler için BE kamera aktörleri, B4 Sequencer) ve her kademe izole test haritasında kanıtlandıktan sonra. 14 katmanlı değerlendirme sırası,
36 durumluk liste ve ölçülebilir kabul kriterleri tasarlandı. Uygulama YAPILMADI.

## 8. Çözülemeyen / açık işler (gerçek nedenleriyle)
1. Stil yürüyüşünün oynanış durumuna bağlanması (piyon grafiği + bağlam kaynağı) — yapılmadı.
2. Tırmanış Root Motion + Motion Warping dönüşümü — yapılmadı (bölüm 6).
3. Yeni traversal mekanikleri (tic-tac, ledge walk, balance, slope slide, window) — kaynak hazır, mekanik yok.
4. UT kliplerinin retarget'ı — yalnızca envanter; seçilen setler retarget edilmedi.
5. Farklı paketler arası duruş uyumlandırması (omuz/köprücük/kol) — ölçüm aracı hazır (`anim_sway.measure`), aileler arası tablo yapılmadı.
6. EnviroSense'in MetaHuman'a bağlanması — CoPilot anim-graph yazımı editörü çökertiyor (önceki tur); yapılmadı.
7. Kamera director uygulaması, 30/60/120 FPS, paketlenmiş test, uzun parkur videosu — yapılmadı.
8. "Storyteller" ve "Brushify" diskte bulunamadı — kullanıcı teyidi gerekli.

## 9. Geri dönüş
- `sphirus.uproject` yedeği: `Saved/UE59Work/intake/sphirus.uproject.pre_intake_20261130`.
- Yeni assetler manifestli kapı ile kaydedildi (`Saved/Codex/SHME_V233_20261027/checkpoint/manifests/{girlwalk_rt,girlsway,styledb,parkour_rt}_*.json`); mevcut olan iki klip için doğrulanmış yedek alındı.
- Silinen kaynakların dosya listeleri: `Saved/UE59Work/intake/deleted_sources_20261130/`. ED: Launcher VaultCache `ElectricDreamsSample_5.8`.
- Hiçbir üretim veritabanı, ABP veya piyon varsayılanı değiştirilmedi (stil testi yalnızca PIE örneğinde, sonunda geri yüklendi).
