# EK8 — Açık kalanlar: EnviroSense, kamera v2, zincir düzeltmeleri, fiziksel düşme, FPS / ev / paket testleri (2026-12-01)

Kullanıcı isteği: "Açık kalanları hallet" (EK7'nin 4. bölümündeki liste).

Sonuçlar teknik ölçümdür (TECH); görsel ve oynanış kabulü kullanıcıdadır. Ölçüm yöntemi EK7 ile aynı (kemik noktaları; mesh penetrasyonu ölçülmedi).

## 1. Madde madde durum

| EK7'de açık kalan | Durum | Kök neden / yöntem | Kanıt |
|---|---|---|---|
| EnviroSense MetaHuman'a bağlanmadı | **YAPILDI** | Paketin algılama denetleyicisi (`BP_DT_Cpmt_HandSensingController`) hiçbir animasyon grafiğine bağımlı değil; paketin el grafikleri yalnızca onun hesapladığı hedefi uyguluyor. Denetleyici karaktere bileşen olarak eklendi (`SphEnviro`); hesapladığı hedef, ağırlık ve el dönüşü, görünen bedende zaten var olan tek el uygulayıcısına (el IK'sı + avuç dönüşü + parmak katmanı) kopyalanıyor. Animasyon grafiğine dokunulmadı. Öncelik: traversal > kenar asılma > EnviroSense > kendi duvar dokunuşumuz > çömelme | Laboratuvarda paketin kendi tırabzanı: sol el 101 kare tırabzanda, görünen el ile hedef arası ort. 0,1-0,2 cm (en çok 7,5); düğmeye uzanma 7,5 cm; görüntü `media/es_tirabzan_*.png` |
| Poz farkı olan birleştirilmiş zincirler | **YAPILDI** (biri kısmen) | (1) PAS2 "DropDownToClimb" klibinde beden 174° dönüyor ama kök dönmüyor: sonraki her klip kapsüle göre 180° ters kalıyordu. Kök dönüşü kalça hattını izleyecek şekilde düzeltildi (poz değişmedi). (2) Bazı geçişlerde B klibinin ilk karesi değil ilerideki bir karesi A'nın sonuna uyuyor: oynatıcıya geçiş başına başlangıç ofseti eklendi. (3) Uymayan birleştirmeler ayrıldı: duvar tepesi artık doğrudan çıkış klibine gidiyor; cam kırma ile camdan atlama ayrı eylemler | Braced hang girişi 64 → 14 cm; struggle mantle 56 → 5 cm; duvar tepesi 53 → 12-17 cm; freehang girişi 38 → 21 cm. Kalan en kötü: serbest asılmada döngü → mantle 37 cm (eller 4 cm, sallanan bacaklar) |
| Braced hang üst çıkışı doğrulanmamıştı | **YAPILDI** | Dönüş düzeltmesinden sonra karakter üstünde durduğu kenara asılıyor, sağa/sola geçiyor, yukarı tuşuyla aynı bloğun üstüne çıkıyor. Asılıyken dikey girdi artık kameraya göre (W = yukarı) | Kayıt g4_braced: asılma → sol → sağ → mantle → (−1, 1, 0) ayakta; görüntü `media/es_braced_hang.png` |
| Direk tırmanışı ayrı doğrulanmamıştı | **YAPILDI** | — | Giriş → yukarı → aşağı → alttan çıkış; el hatası ort. 3-4 cm |
| Tırmanışta el 1 kare geriden geliyordu | **İYİLEŞTİRİLDİ** | El hedefi bir önceki karedeki sürücü el konumuydu; bedenle birlikte giden el hız × süre kadar geride kalıyordu. Hedef artık elin kendi son yer değiştirmesi kadar ileri taşınıyor (duran el için sıfır) | Geometriyle vault'ta el hatası ort. 18,5 → 11,3 cm; merdiven döngüsünde en çok 22-34 → 9 cm |
| Fiziksel düşme kararı | **YAPILDI** | Önceki turda "MOVE_None'da takılıyor" diye kapatmıştım; ölçünce takılma olmadığı görüldü: test, ayağa kalkış (yaklaşık 7 sn) bitmeden sonlanıyordu. Eşik geri açıldı: yaklaşık 3,7 m üstü düşüş = çarpma → yere serilme → ayağa kalkma. Kademeler: < 600 cm/s hafif iniş, 600-950 ağır iniş, > 950 fiziksel düşme | 4,5 m düşüş: 0,92 sn düşme → fizik → 2,8 sn'de yürüme modu → 9 sn'de ayakta; 2,5 m düşüş fizik tetiklemiyor; merdiven tepesinden yürüyüp düşünce de (5,2 m) tetiklendi |
| İnişte görünen el sürücüden 20-50 cm sapıyor | **DEĞİŞTİRİLMEDİ (bilinçli)** | Bu, iniş gövde yumuşatma katmanının (LD) etkisi: GASP iniş kliplerindeki 75°'lik öne kapanmayı sınırlıyor, kollar gövdeyle birlikte dönüyor. Klipten sapma katmanın amacı; önceki turlarda bu kapanma şikâyet konusuydu | `a_seg.py` iniş: omurga 3,5-19°, üst kol 13-27° |
| Kamera: durum profilleri, yeni durumlar, merdiven kadrajı | **YAPILDI (v2)** | Profil artık veri: traversal türüne ve duruma göre mesafe / yükseklik / yan ofset / FOV dizileri kamera sahibinin üstünde (grafik değişmeden ayarlanır). Yeni durumlar: gizlenme, korku (`Mood` kancası), keskin dönüş. Merdiven kadrajı alçaltıldı | Gizlenme: mesafe 168 → 140 cm, yükseklik 72 → 59, FOV 66 → 64. Korku: 150 cm, FOV 68,6. Merdiven: 247 cm, ortalı, yükseklik 98. Dönüş ağırlığı 90° dönüşte 0,6. Kamera kendi başına dönmüyor (kare başı ≤ 0,12°) |
| Black Eye geçiş listeleri | **DEĞERLENDİRİLDİ, benimsenmedi** | Geçiş listesi varlığının Blueprint'ten çağrılabilir bir sorgusu yok; yalnızca Black Eye'ın kendi kamera yığını okuyor (o yönetici benimsenmiş değil). Geçiş tablosu görevini yukarıdaki profil dizileri görüyor | Kaynak başlık dosyası; karar CHANGELOG'da |
| Serbest geometri algılama yeniden test edilmemişti | **YAPILDI** | — | Bölgesiz: koşarken 91 cm çit + Space → vault, 92-125 cm ötede yürür; yürürken 106 cm engel + Space → vault |
| 30/60/120 FPS (yeni oynatıcı) | **YAPILDI** | Sabit zaman adımlı 60 ve 120; gerçek zamanlı ~24 FPS | Aşağıdaki tablo |
| Ev haritası testi | **YAPILDI (duman testi)** | Ev haritasında yürü → çömel → geri yürü → kalk → zıpla → in zinciri | Zincir ayakta bitti; segment hatası yürüyüş 3-8°, çömelme 3-10°; ~20 FPS; günlükte yalnızca bilinen Calysto uyarıları |
| Paketlenmiş oyun testi | Bölüm 3 | | |

## 2. FPS tablosu (sabit adım, gerçek render FPS'inden ayrıdır)

| Senaryo | ~24 FPS (gerçek) | 60 (sabit) | 120 (sabit) |
|---|---|---|---|
| Merdiven zinciri bitiş yüksekliği | 410 cm | 410 cm | 410 cm |
| Zıplama tepe noktası | 41,7 cm | 41,8 cm | 41,8 cm |
| Braced hang üst çıkışı (x, z) | (−2, 0) | (4, 0) | (0, 0) |
| Çit, doğal giriş (Space), bitiş x | 262 cm | 253 cm | 249 cm |
| Izgara merdiven, doğal giriş → tepe | 523 cm, 7,96 sn | ölçülemedi (test hatası) | 523 cm, 7,4 sn |

Çitteki 13 cm'lik fark tetikleme anının (zıplama tuşunun hangi karede basıldığı) farkıdır. 60 FPS'te ızgara merdivenin doğal girişi, test girdisini
parça parça verdiğim için başlamadı (0,2 sn kesintisiz ileri girdi gerekiyor); kesintisiz girdiyle 120 FPS'te gerçek zamanlıyla aynı çizelgeyi verdi.

## 3. Paketleme

| Adım | Sonuç |
|---|---|
| Pişirme (cook), laboratuvar haritası | **PASS**: 0 hata, 24 uyarı (StoryFramework metin uyarıları), 3936 paket |
| Paketleme (Windows, Development) | **PASS**: `Saved/UE59Work/anat/pkg/Windows/sphirus.exe` |
| Çalıştırma 1 | **GEÇERSİZ**: yalnızca haritayı pişirmiştim; oyun modu pakete girmediği için oyun varsayılan modla açıldı, karakter doğmadı, günlük 2,4 milyon "Accessed None" uyarısıyla doldu. Geçiş sayılmadı |
| Çalıştırma 2 (oyun modu + oyun örneği eklendi) | **PASS (açılış / boşta durma)**: oyun sınıfı `BP_GM_GR_GraceRanger_C`, harita 1,56 sn'de yüklendi, karakter doğdu (`media/pkg_run2.png`), 2400 kare, 0 hata, 31 uyarı (hepsi pakette bulunmayan editör araç kayıtları), temiz çıkış. Boşta ortalama kare süresi 10,7 ms (≈ 93 FPS), %99'luk 11,9 ms, en kötü 16,4 ms |

Sınır: paketlenmiş oyunda girdi sürülemedi (editör araçları pakette yok). Bu bir açılış testidir; traversal zincirleri pakette denenmedi.
Ayrıntı: `data/anatomy/cook_sonuc.txt`. Araç: `tools/anatomy/pkg_run.ps1`.

## 4. Kalan açıklar

- Gizlenme / korku kamera durumlarını tetikleyen bir oynanış durumu yok (yalnızca kanca).
- EnviroSense: parmak pozu iki el için ortak katmanla veriliyor (paketin el başına poz makinesi kullanılmıyor); genel "algılanabilir yüzey" bloğu 40 cm'den tetiklenmedi (tırabzan ve düğme çalışıyor). Ev haritasına henüz algılanabilir nesne konmadı.
- Serbest asılmada döngü → mantle geçişinde bacak pozu 37 cm farklı (harmanla geçiliyor).
- İniş gövde yumuşatma katmanı (LD) kullanıcı görsel kararına bağlı.
- Yüksek bir yere tutunma atlayışı ayrı bir yetenek olarak yok; laboratuvar dışındaki haritalarda traversal işaretleri yok (ev haritasında yalnızca geometri algılamalı vault / tırmanma var).
- Ev haritasında uzun parkur ve gözle kamera kalibrasyonu yapılmadı.

## 5. Kalıcı kayıtlar

`registry/motion-intake-standard.md` (8. bölüm: kök dönüş sözleşmesi, geçiş uydurma, el sahipliği sırası, fiziksel kademeler), `registry/CHANGELOG.md`
(8 yeni satır), `registry/capability-map.md`, `registry/registry.json` (EnviroSense: kullanımda), `camera/organic-camera-director.md` (7. bölüm).
Araçlar `tools/anatomy/` (yeni: `m_es01_mcp.py`, `lab_es.py`, `yaw_norm.py`, `audit_yaw.py`, `join_fit.py`, `m_p04_mcp.py`, `m_cam27_mcp.py`, `fps2.txt`,
`run_geo.txt`, `run_drop.txt`, `ed_cycle.sh`). Kayıtlar kapılı çalıştırıcıyla yapıldı; depoya asset dosyası gitmedi.
