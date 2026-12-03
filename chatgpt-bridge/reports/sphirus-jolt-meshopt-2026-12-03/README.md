# SPHIRUS — Jolt Physics ve meshoptimizer entegrasyonu (2026-12-03)

Bütün Unreal işleri ayrı bir deneme projesinde (`C:/Users/berat/SphirusBuild/JoltLab`, UE 5.9) yapıldı. Oyun editörüne ve `sphirus_UE59` içeriğine dokunulmadı. Ana editör kilidi Codex'teydi.

## Durum (her teknoloji için ayrı)

| | Kuruldu | Derlendi | Test edildi | Ana projede aktif |
|---|---|---|---|---|
| **Jolt Physics 5.7.0** (sabit commit, MIT lisansı yanında) | EVET (`ThirdParty/JoltPhysics-5.7.0`) | EVET: tek başına Jolt ve UE eklentisi `SphirusJolt` (2 modül) | EVET: UnitTests 646/649, aşağıdaki laboratuvar | **HAYIR**. Ölçülebilir biçimde daha iyi çıkmadı; araştırma aracı olarak kaldı, yöntemleri aktarılacak |
| **meshoptimizer 1.3 + gltfpack** | EVET | EVET (DLL, gltfpack, testler) | EVET: fabrika, 3 asset, UE içe aktarma ve oyun içi maliyet ölçümü | **Araçlar EVET** (`Tools/AssetFactory`). **Oyun içeriği HAYIR**: test assetleri yalnızca deneme projesinde |
| **İki yeni ortak skill** (Claude + Codex) | EVET | — | Keşif kontrolü: Claude ve Codex 88/88, eksik 0 | EVET (`.agents/skills/`) |

Geri alma ve kapatma:
- Eklenti `EnabledByDefault: false` olarak kurulu.
- Çalışırken `sph.Jolt.Enable 0` ile kapanır.
- Chaos tarafındaki her yöntemin kendi CVar'ı var.
- Registry, CHANGELOG, capability-map ve lessons dosyalarının yedekleri `*.pre_20261203_jolt_meshopt` olarak duruyor.
- Fabrika orijinal dosyaların üzerine hiç yazmaz.

## 1. Jolt: Yaşayan İnsan laboratuvarı

Ayrık laboratuvar seviyesi. Senaryolar: yürüme, koşma, durma, 45/90/180 dönüş, merdiven, eğim, duvar, dar geçit, hareketli engel, küçük itme, adım atarak toparlanma, düşme ve kalkma, hızlı girdi. Kalabalık testi: x1, x8 ve x24 karakter.

Karşılaştırılan üç arka uç:
- **AnimOnly**: yalnızca animasyon;
- **Jolt**: Jolt ragdoll'u ve yumuşak keyframe sürüşü;
- **Chaos**: aynı yöntemlerin Chaos üzerinde çalışan hali.

Hepsi 60 FPS sabit adımla çalıştı.

| | AnimOnly | Jolt | Chaos |
|---|---|---|---|
| Yürüme izleme ort. / maks. (cm) | — | 3.3 / 10 | 2.8 / 8.8 |
| Koşu izleme ort. (cm) | — | 6.8 | 6.7 |
| Toparlanma adımında poz sıçraması maks. (cm) | 5.6 | **3.5** (önce 13.4) | **5.8** (önce 15.0) |
| Düşme: ragdoll / kalkma / yürümeye dönüş (s) | — | 1.23 / 2.55 / 7.50 | 1.23 / 2.63 / 7.58 |
| Kalabalık kare süresi x1 / x8 / x24 (ms) | 2.62 / 2.70 / 4.48 | 2.62 / 3.03 / 5.13 | 2.83 / 4.18 / 8.16 |

- Tek karakterde Jolt ile Chaos eşit çıktı. Jolt yalnızca kalabalıkta ucuz: fizik yükü 4.5–5.7 kat daha az. Oyunda böyle bir kalabalık yok, bu yüzden ana projeye **alınmadı**.
- **Aktarılacak kazanç:** toparlanma adımında `LaunchCharacter` yerine `CharacterMovement AddImpulse` kullanmak. Poz sıçraması iki motorda da 3–4 kat azaldı. Bu, Codex'in V552 bulgusunu bağımsız olarak doğruluyor.
- **Aktarılacak diğer yöntemler:**
  - bölge gücü ve toparlanma süresi;
  - capture-point ile itme kararı (yerel tepki, adım ya da düşme);
  - simüle edilen meshi kapsülden ayırma;
  - kalkma klibini yerde yatış pozuna göre seçme.
- **Bulunan ve düzeltilen hatalar:**
  - Simüle mesh kapsüle bağlıydı, karakter dünyadan kaçıyordu.
  - Zemin taraması ıskalayınca −1000 dönüyordu.
  - Gövdeler hedeflerden önce kurulmadığı için kalabalık dünyanın orijininde doğuyordu. Chaos x24'teki 366 ms'nin gerçek sebebi buydu, öz-çarpışma değil. Run14 bunu gösteriyor: torun filtresinin maliyete etkisi yok.

Görseller:
- `media/r13_fall.png`: düşme ve kalkma dizisi, Jolt ve Chaos;
- `media/r13_after.png`: kalkmadan sonraki yürüme.

Düşmeler motorlar arasında farklı görünüyor: Jolt öne çöküyor, Chaos yana açılıyor. Kalkma saniyede 4 karelik dizide kesintisiz görünüyor. **Tam hızlı video izlenmedi.**

**Yapılmadı (NOT_TESTED):**
- düşerken elle korunma;
- duvara uzanma ve dokunma;
- tırmanma;
- UE içinde CharacterVirtual karşılaştırması (yalnızca tek başına Jolt testi var: 573 adım/s);
- Black Eye kamera bağlantısı;
- gerçek oyuncu girdisiyle gecikme ölçümü;
- video kaydı.

## 2. meshoptimizer: asset fabrikası

Akış: Blender'da üretim → doğrulama → meshopt LOD'ları ve önbellek/overdraw/fetch sıralaması → aynı ışıkta önce/sonra renderı → FBX/GLB → glTF kapısı → UE içe aktarma (Nanite, LOD, çarpışma) → oyun içinde aynı ışıkta çekim ve 400 kopyalık GPU maliyeti.

| Asset | LOD üçgenleri | Hata (cm) | UE GPU ms (400 kopya) |
|---|---|---|---|
| kaya (doğal, Nanite) | 83 544 (kaynak) | — | 2.16 |
| pencere (ev) | 1876 / 1130 / 874 / 734 | 0 / 0.54 / 1.64 / 4.06 | 2.02 → 1.80, otomatik 1.84 |
| maske (organik) | 126 368 / 63 184 / 27 800 / 10 109 | 0 / 0.01 / 0.03 / 0.1 | **28.1 → 3.7, otomatik 8.0** |

- **Maske:** LOD zinciri maliyeti 3.5 kat düşürüyor. Orta mesafede LOD'lar arasında gözle görülür fark yok (`media/sc_mask.png`).
- **Pencere:** LOD neredeyse kazanç getirmiyor. Küçük, sert yüzeyli parçalara en fazla 2 LOD yeter.
- **Nanite:** Nanite'li assetlerde kaynak mesh aktarılır; meshopt orada bir şey katmaz.
- **gltfpack:** `-c` / `-cc` (meshopt sıkıştırma) dosyaları UE 5.9'da **0 nesne** olarak içe aktarılıyor. Hata mesajı da yanıltıcı ("BIN öbeğindeki arabellek çok küçük"). `gltf_gate.py` bu dosyaları baştan durduruyor. Unreal'a FBX ile girilir, glTF yalnızca kapıdan geçerse kullanılır.
- **Tuzak:** UE 5.9 içe aktarırken Nanite'i varsayılan olarak AÇIYOR. Açıkken LOD0 sayıları yedek (fallback) meshe ait oluyor.
- **Kahraman koruması:** yüz, vücut, saç ve kıyafetler otomatik sadeleştirilmez; fabrika bunları reddeder.
- **Test assetleri sanat değil, boru hattının kanıtı:**
  - maske yumurta gibi görünüyor ve UE'de malzemesiyle neredeyse siyah çıkıyor;
  - kayanın kökleri yerde düz çubuk gibi okunuyor.
  Teknik sonuç PASS, görsel sonuç PARTIAL. Kullanıcı kabulü bekleniyor.

Görseller:
- `media/af2.png`, `af_mask.png`, `af_window.png`: Blender'da aynı ışıkta kaynak ve LOD'lar;
- `media/af_rock_ESKI_run1_burusuk.png`: kayanın eski, buruşuk kâğıt görünümlü üretimi;
- `media/sc_*.png`: UE içindeki çekimler ve maliyet ızgaraları.

## Dosyalar

- **`data/`:** laboratuvar özetleri (run6, run7, run13, run14), showcase özeti, fabrika raporları, UE içe aktarma raporu, glTF kapı raporu.
- **`tools/AssetFactory/`:** `asset_factory.py`, `meshopt_bridge.py`, `gltf_gate.py`, `ue_import_test.py`.
- **`tools/SphirusJolt/`:** Unreal eklentisinin kendi kaynakları. Jolt kaynakları yok: MIT lisanslı ve sabit commit'ten indirilebilir.
- **`skills/`:**
  - `sphirus-advanced-physics-human-sim`: laboratuvarı çalıştırma, aktarılacak yöntemler, Jolt entegrasyon referansı ve tuzaklar;
  - `sphirus-asset-production-geometry`: 10 adımlı boru hattı, kabul kuralları, ölçülen sonuçlar ve format matrisi.

Satın alınmış asset dosyası yok. Görsellerdeki karakter Epic'in UEFN mankeni; assetler projeye ait prosedürel orijinaller.
