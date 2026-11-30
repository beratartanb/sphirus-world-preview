# SPHIRUS UE 5.9 — Tur 24: hareket, beden teması, tırmanış (2026-11-30)

**Bu ne:** 2026-11-30 tarihli "Karakter hareketi, beden teması, tırmanış ve kamera" görev metnine göre yapılan teşhis, uygulama ve ölçümlerin raporu.

**Kapsam:** Önceki rapordan ([Tur 18–23, commit a9d3c45](https://github.com/beratartanb/sphirus-world-preview/tree/main/chatgpt-bridge/reports/sphirus-ue59-tur18-23-hareket-2026-11-30)) bu yana yapılanlar.

**Proje ve karakter:**
- Proje: `sphirus_UE59`, UE 5.9.0-60738873.
- Oyuncu: `BP_HybridA_Player`.
- Sürücü iskelet: UEFN manken, `ABP_Sph_GASP`.
- Görünen beden: MetaHuman `Manny`, `ABP_Sph_Body_GASP`.
- Kamera: `AC_Sph_Camera`.

**Kayıt ve geri alma:**
- Son kayıt: **p24save94**.
- Ara kayıtlar: p24save84 … p24save94, hepsi `job9` / `manifest233` geçitli koşucusuyla, yedek alınarak.
- `SFSaveSlot.sav` sha1 `10201b8b41b7`, değişmedi.

**Durum etiketleri:**
- *Uygulandı* = kaydedildi.
- *Teknik test* = kayıtlı sürümde ölçüldü.
- *Görsel* = videoda bakıldı.
- **Kullanıcı kabulü yok.** USER_ACCEPTED yazılmadı; oyunu oynaman gerekiyor.

**Videolar:** Hepsi script ile oynatıldı, insan oynamadı. `videos/` altındaki kayıtlarda opak normal kıyafet var (`GR_Outfit 6`). Bodysuit'li eski kayıtlar yayınlanmadı.

## Özet

| Konu | Kök neden (ölçülmüş) | Değişiklik | Durum |
|---|---|---|---|
| Yürüme hızı 150 (hedef 128) | `AC_Sph_Motion` her tick `MinAnalogWalkSpeed = min(RcAnalogMin 150, TurnCap)` yazıyor; analog alt sınır yürüme hızının üstündeydi | `RcAnalogMin 120` (`w_walk24.py`) | Uygulandı + teknik test: 128 cm/s |
| Unarmed yürüyüş döngüsü seçilmiyordu | `SphU_walk_fwd_loop` "döngü değil" işaretliydi. Pose Search döngü olmayan klibin son 0.3 s'sini dışlıyor, yörüngesini klip sonunda dolguyla uzatıyor | `loop = True` | Uygulandı + teknik test: düz yürüyüşün tamamı bu klipten. Adım 64–67 cm, dakikada 116–119 adım, kalça kesişmesi %0 |
| Eski yürüyüş ölçümleri | `walk7` testi test havuzunun içinden başlıyordu: yüzme → çıkış → 56 cm düşüş → iniş klibi | Test başlangıcı kuru zemine alındı | Önceki "iniş / koşudan yürüyüşe geçiş klibi" bulgusu test hatasıydı |
| Değişken FPS'te ayak titremesi | Kadınsı ayak IK katmanı (`FM_IK`). Dünya uzayındaki ayak hedefi bir kare geç kalıyordu | `FM_IK 0`. Hız × dt telafisi koşu bandında kaldı | Teknik test: görünen/sürücü ayak ivmesi 2–3× → 1.05–1.15×; 4 cm üstü sıçrama 90 → 3 |
| Duvara el basma bileği | Avuç düğümü, el IK'sından (`bMaintainEffectorRelRot`) önce çalışıyordu; her avuç değişikliği eziliyordu | Düğüm sırası değiştirildi (`c_palmorder24.py`). Gerçek el eksenleri: parmak = yerel X, avuç = yerel Y. Parmak yönü önkol boyunca (`m_r24c`) | Teknik test: bilek 72–99° → 42–52°, avuç duvara −0.83…−0.88 |
| Kalça sallantısı | `FM_Drop/FM_Shift` | Kapalı (Tur 23b) | Pelvis salınımı = klibin kendisi |
| Çömelmede eller kalçaya | Hedef yalnız yatay itiliyordu; IK sönümü kalkış klibinden önce bitiyordu | 3D itme (`CR_R 12`), yavaş IK sönümü `CR_KOut 2` | **Kısmi**: %7.4 → %5.8, derinlik p50 4.3 → 2.3 cm. Kalanı kaynak kliplerin kendisi |
| "Duvarın yarısına kendiliğinden çıkıyor" | Dururken bile iki duvar adımı veriyordu (her biri 340 cm/s yukarı hız); kısa zıplama sonrası çarpma da adım tetikliyordu | Duvar adımı için koşu hızı (`TR_SpPk ≥ WR_VMin 120`) ve gerçek zıplama (`JumpCurrentCount > 0`) şartı | Teknik test: dururken 360 cm duvar reddediliyor; koşarak 300 cm duvarda 1 adım → tutunma → tırmanış |
| Yan duvara parmak ucuyla dokunma | Yan modda parmaklar duvara paralel; hedef duvardan 17 cm uzaktaydı | Parmaklar duvara eğiliyor (`EN_FIn 1`), `EN_TO 7` (`m_r24g`) | Teknik test: parmak ucu boşluğu ~16 → ~5 cm (eklem + 8 cm tahmini). Görsel onay yok |
| 4 m düşüş ve takılmada (ragdoll) ters diz/dirsek | Satıcı PA'sı `PA_UEFN_Mannequin`: diz ve dirsek menteşesi referans poza göre **simetrik ±60°**; 60° geriye bükülebiliyor | Değişiklik yok | **Açık**: proje kopyasında açısı kaydırılmış menteşe çerçevesi gerekiyor. MCP aracı yalnız simetrik sınır yazabiliyor |
| Tutunurken eller | Eller kenar altında duvar yüzüne ~17 cm giriyor | — | **Açık** |

## Kaynaklar ve öğrenme kaydı

1. **Motion Matching (Epic, 5.9 belgesi)**
   - Öğrenilen: `Looping Cost Bias`, `Continuing Pose Cost Bias`, `Exclude from Database Parameters` (döngü olmayan kliplerin uçlarını kırpar).
   - Projede: `PSD_Sph_N_Walk_F_Loops` veritabanında `exclude max −0.3` ayarı.
   - Deney: klibin döngü bayrağı açılınca klip seçildi.
2. **Motion Warping (Epic)**
   - Öğrenilen: warp pencereleri, Skew Warp, warp hedefi.
   - Bu turda tırmanışa uygulanmadı. Mevcut tırmanış `K2_AddActorWorldOffset` taşımasını ve Flying modunu kullanıyor; açık iş olarak not edildi.
3. **EnviroSense (Fab sayfası)**
   - Öğrenilen: post-process AnimBP ve twist kemiği gerektiriyor; manken ve MetaHuman ile test edilmiş.
   - Projede: eklenti değil, içerik paketi (`Content/DankestThings_EnviroSense`).
4. **Black Eye (Fab sayfası)**
   - Öğrenilen: v2.0, UE 5.4+; Camera Manager, Orbit, dinamik FOV, look-ahead.
   - Kurulu sürüm 2.0.7.
5. **Game Animation Sample 5.8 blog yazısı:** sayfa 403 döndü, okunamadı. Ragdoll / Physics Control / kalkış örneği incelenmedi. **NOT_TESTED**.

## Araçlar

**Epic MCP (BlueprintDsl / Blueprint / PhysicsAsset araç setleri):**
- Bütün Blueprint düzenlemeleri bu yolla yapıldı.
- `PhysicsAssetToolset.GetConstraints` ile eklem sınırları okundu.

**Nwiro ve CoPilot:**
- Bu oturumda MCP sunucularına bağlanamadı (ECONNREFUSED); hiçbiri kullanılmadı.
- CoPilot'un yazma çağrılarının daha önce editörü çökerttiği biliniyor.

**Çökmeler:**

| Sınıf | Sonuç |
|---|---|
| 1. EnviroSense etkinken PIE çökmesi | Demo harita ve demo karakterle UE 5.9 PIE'de ~30 s çökme ve hata yok. Bizim MetaHuman ile **entegre edilmedi**, o kombinasyon NOT_TESTED |
| 2. AnimGraph / Blueprint araçla yazma | Bu turda AnimGraph Python ile düzenlendi (palm sırası), çökme olmadı |
| 3. Uzun kayıt ve DSL okuması sonrası bellek | 3 kez yaşandı. Hepsi "Ran out of memory … disk belleği dosyası çok küçük" (~15 MB tahsis). Editör tek seriden sonra ~20 GB özel bellek tutuyor; commit sınırı 57.6 GB. Önlem: her Blueprint okumasından önce editörü yeniden başlatmak |

**Ek tuzak:** yeniden açılıştan sonra animasyon/doku DDC'si yeniden doluyor ve Pose Search indeksi bitene kadar PIE oyun zamanı 0'da kalıyor. `metrics24.py` bu tür kayıtları INVALID olarak işaretliyor.

## Ölçüm araçları

**Yeni: `metrics24.py`**
- gerçek zaman aralıklı ivme (cm/s²), görünen beden ile sürücü iskelet karşılaştırması;
- top kemiğiyle plant boyunca toplam ayak kayması;
- küçük sıçramalar (2 ve 4 cm eşikleri);
- kalça kesişmesi derinliği;
- donmuş PIE kaydı kontrolü.

**Eski araçların sınırları:**
- `body20.py` kaba kutu ve nokta testidir; gerçek yüzey kesişmesi değildir.
- `slide23.py` ayak bileğini kullanıyor ve bileğin normal yuvarlanmasını kayma sayıyor.

## Birleşik parkur

**Kayıt:** `videos/d2024course_game_small.mp4`
- Oyun kamerası, değişken FPS, **73 s**. Görev metni 90–120 s istiyordu; bu eksik.
- Rota: idle → yürüyüş → sola dönüş → jog → sağa dönüş → depar → duruş → geri yürüyüş → dönüş → çömelme → koşarak zıplama → 180° → depar dönüşü → duruş.

**Ölçümler (`data/metrics_r24.txt`):**
- görünen/sürücü ayak ivmesi 1.10–1.16×;
- yürüyüşte plant başına ayak kayması 4.2 cm;
- kalça kesişmesi %3.7 (derinlik p50 1.4 cm);
- ters dirsek %0.4, ters diz 0.

**Ölçülmeyenler:**
- Merdiven, eğim, traversal ve duvar teması bu parkurda yok; ayrı videoları var.
- 30/60/120 FPS hedefleri, gerçek donanım FPS'i, GameThread/anim maliyeti ve paketlenmiş oyun: **NOT_TESTED**.

## Yapılmayanlar ve tam devam noktası

1. **Black Eye ile duruma göre kamera:** bu turda **yapılmadı**. Mevcut AC_Sph_Camera ve Black Eye entegrasyonu Tur 17'deki haliyle duruyor.
2. **EnviroSense'in MetaHuman'a entegrasyonu:** yapılmadı. Yan dokunuş kendi sistemimizle, kalibre edildi.
3. **Ragdoll menteşe çerçevesi:** `PA_UEFN_Mannequin`'in proje kopyasında diz/dirsek menteşesi kaydırılacak ve sürücü mesh'e `physics_asset_override` olarak verilecek.
4. **Tırmanış:**
   - tutunurken ellerin duvara girmesi;
   - tırmanış taşımasının root motion ve Motion Warping'e geçirilmesi;
   - efor modeli.
5. **Çömelme kaynak klipleri:** kalan %5.8 kesişme kliplerin kendisinden.
6. **90–120 s parkur ve performans ölçümü.**
