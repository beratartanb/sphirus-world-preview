# Codex Technical Readiness & Skill Parity — SPHIRUS

Denetim: **2026-12-01**. Kapsam: bilgi aktarımı, ortak skill bakımı, salt okunur erişim ve izole teknik örnekler. Ana karakter rehabilitasyonuna başlanmadı.

**Sonuç: ortak bilgi/skill erişimi ve Unreal salt okunur denetim hazırlığı doğrulandı; tam araç eşitliği KISMİ.** Blender canlı sahne bağlantısı, CoPilot yetkilendirmesi ve Nwiro Pro erişimi açık kalıyor. Üretim animasyonu, traversal hissi, fiziksel tepki ve kamera kalitesi bu görevde test edilmedi veya onaylanmadı.

## Doğrulanan proje ve değişmezlik

Aktif proje `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`; canlı motor **5.9.0-60738873+++UE5+Release-5.9**. Çalışma klasöründeki OneDrive ActionAdventureMovementS, eski UE5.8 tabanıdır. Ayrı GameAnimationSample ve iç içe SmartTerrain/DecalPack kaynak projeleri de tespit edildi. `.git` klasörünün varlığı kullanılabilir yerel git deposu kanıtı değildi; GitHub connector yazması403 ile reddedildi; rapor mevcut GitHub CLI keyring oturumuyla yayımlandı.

Başlangıç/son karşılaştırmasında iki projenin Content, Config, Plugins, SourceAssets, SaveGames ve .uproject kapsamındaki **52.463 dosyanın boyut/zaman bilgisi değişmedi**. Seçilen **15 kritik varlık/kayıt için SHA-256 aynı**, iki .uproject hash'i aynı. Bu, bütün 52.463 dosyanın içerik hash'inin alındığı iddiası değildir. Editörde başlangıç ve son kirli paket sayısı 0; PIE kapalı; aynı traversal laboratuvarı açık. [Koruma kanıtı](evidence/production-preservation.json).

Blueprint/animasyon/map/karakter/kamera düzenlemesi, compile, save, PIE başlatma, yeni ChatGPTBridge export veya vendor asset yayını yapılmadı. Mevcut Bridge latest run_id `2026-11-29_065339_389212_f1e6d2` korunur; bu rapor dünya export'u değildir.

## Skill eşitliği ve gerçek keşif

| Kaynak | Önce | Sonra / sonuç |
|---|---:|---|
| Aktif `.agents/skills` |68|**86 canonical skill**, Codex `skills/list` ile tamamı keşfedildi |
| Aktif `.claude/skills` |83|93 giriş: 86 ortak wrapper +7 Claude özel/alias |
| Codex aktif proje toplam keşfi |82|100:86 proje +14 diğer; hata 0 |
| Eski proje canonical / keşif |40 /54|Korundu; yeni kütüphane bu eski cwd'de otomatik keşfedilmez |
| Blender ortak skill'leri |28|28/28 gerçek Codex keşfi; kopya kurulum yok |
| Claude kullanıcı skill klasörü |0|Ayrı kullanıcı skill'i bulunmadı |
| Claude plugin cache |4 skill|Epic 3 + Reference to Game 1; marketplace 63 kayıt kurulu sayılmadı |

Sekiz gerçek Claude skill'i canonical `.agents/skills` altına taşındı: sphirus-ue59-guardrails, sphirus-mcp-operations, sphirus-gasp-motion-lab, sphirus-biomechanics, sphirus-metahuman-deformation, sphirus-camera-and-qa, gasp-motion-matching, sphirus-reference-review. Eski Claude içerikleri yedeklendi, girişler aynı canonical dosyaya yönlendirildi.

Beş istenen uzmanlık oluşturuldu: **sphirus-contact-aware-retargeting, sphirus-player-control-traversal, sphirus-active-physical-reactions, sphirus-organic-camera-director, sphirus-visual-gameplay-validation**. Sonuncusu motion/kamera kabulünde zorunlu. Teknik PASS, görsel PASS ve kullanıcı kabulü ayrı kayıtlar.

Epic için tek `unreal-mcp` Codex uyarlaması; dört C++ uzmanlığı (ue-cpp-foundations, ue-gameplay-tags-messaging, ue-state-trees, ue-async-threading) eklendi. Quodsoler'in sekiz ek rehberi mevcut sahip skill'lere referans olarak birleştirildi. 31 upstream skill'in tamamı körlemesine kurulmadı. Director, karakter/kamera, traversal, asset, editor, QA ve Blender sınırları güncellendi.

86 canonical skill için sağlanan quick_validate ve 179 canonical/wrapper girişi için proje doğrulayıcısı geçti. Önceden var olan beş front matter uyumsuzluğu da düzeltildi (compatibility metadata alanına taşındı, bir açıklama kısaltıldı, ASCII oklar düzeltildi). YAML/isim/description, referans bağlantıları ve wrapper eşleşmeleri kontrol edildi. Gerçek Codex keşfi ve yeni uzmanlıkların bu denetimde kullanımı, yalnız dosya varlığına ek kanıttır. [Tek tek envanter](skill-inventory.md), [keşif çıktısı](evidence/codex-discovery.json), [değişiklikler](changes.md).

## MCP ve araç sonuçları

| Araç | Gerçek doğrulama | Durum |
|---|---|---|
| Epic MCP 8000 | Mevcut sunucu; Codex connected; native çağrıyla güncel seviye; typed Blueprint/AnimGraph/skeleton/Physics Asset okumaları | PASS salt okunur |
| Nwiro Integration Kit 5353 | Codex connected, 227 araç; native get_level_actors(PlayerStart) bir aktör döndürdü | PASS salt okunur |
| Nwiro Pro 5363 | Bağlantı reddedildi | ÇALIŞMIYOR |
| CoPilot 30000 | HTTP401; beklenen session-token dosyası yok | YETKİLENDİRME EKSİK; kimlik doğrulama değiştirilmedi |
| Blender MCP | Pinned 2.3.1 client, 10 araç, Codex connected; get_scene_info “Connection closed before receiving any data” | İSTEMCİ PASS / CANLI SAHNE FAIL |
| Blender 5.3 CLI | Factory-startup env_report; sentetik 2 kemik rig, normalize ağırlık, değerlendirilen deformasyon, FBX export/reimport:2kemik, scale1 | PASS izole örnek |
| Reference to Game | Mevcut 0.1.0 CLI validate: 8 referansın bütünlüğü doğru | PASS bütünlük; görsel kalite hükmü değil |
| Automation | Discovery tamamlandı; Animation filtresinde 750 eşleşme, sınırlı liste okundu | KEŞİF PASS; test çalıştırma NOT_TESTED |
| Rewind Debugger | GetSessionInfo: aktif analiz oturumu yok | Araç erişimi var, kayıt analizi NOT_TESTED |

Blender listener 9876 inceleme anında Unreal PID'sine aitti; Blender uygulaması görülmedi. Portun açık olması Blender kimliği değildir. İkinci sunucu kurulmadı, port sahibi öldürülmedi. Güvenli mevcut client ayarları projeye eklendi: loopback, telemetry off, safe mode. Gerçek Blender add-on/sahne yanıtı ayrıca sağlanmadan canlı karakter incelemesi yapılmış sayılmaz. [MCP kanıtı](evidence/mcp-summary.json).

Epic'te canlı doğrulananlar: player asset bulma; BP_HybridA_Player 9 graph; görünür ABP 2 graph / 113 node; 342 kemik; PHYS_MHC_Sph8 üzerinde 21 body / 22 constraint ve pelvis şekli; güncel engine/log; editör screenshot'ı alma ve inceleme; test keşfi. Screenshot traversal lab editör görünümüdür, oynanış kabul görüntüsü değildir. İngilizce node araması Türkçe başlıkta 0 döndüğünde class/path ile retarget düğümü bulundu.

Motorun ayrıca 87 AgentSkill kaydı keşfedildi; Control Rig/Sequencer kamera/log triage rehberleri GetSkills ile okundu. Header varlığı, MCP exposure ve runtime davranışı ayrı tutuldu. Mevcut logdaki 16:30 startup test hataları ve 16:31 Calysto handled ensure, 19:34 denetim başlangıcından önceydi; temiz log iddiası yapılmadı.

## UE5.9 ve teknik yeterlilik

12 yerel kaynak kontrolü CMC/root motion, animasyon worker update, tick prerequisites, MotionWarping, PhysicsControl, StateTree, tags, Enhanced Input, UObject, test ve Asset Registry sembollerini doğruladı. Bu bir C++ build/ABI veya bütün UE5.8 snippet'lerinin 5.9 sertifikasyonu değildir. [Kaynak hash/satır kanıtı](evidence/source-checks.json), [güncel düzeltmeler ve çökme geçmişi](ue59-compatibility.md).

Önemli çelişkiler: PhysicsControl canlıda açık, registry'deki kapalı ifadesi eski. Integration Kit salt okunur çalışıyor; eski Smart App Control engeli güncel çalışmanın hükmü değil. SHME/AAMS eski ownership notları aktif GASP oyuncusunu değiştirme yetkisi vermez. Black Eye 2.0.7 kaynak kodundaki ControlRotation/modifier yolu riskleri ve tek AC_Sph_Camera otoritesi öğrenildi. İstenen YouTube eğitimi alınamadı; izlenmiş gösterilmedi.

İstenen sekiz yeterlilik egzersizi mevcut kod/grafik/rapor üzerinden sonuçlandırıldı: retarget katman ayrımı; serbest/temas ayağı; Root Motion/CMC sahipliği; traversal kilidinin zone sahibi ve cleanup; fiziksel/klip düşüş farkı; kamera yazıcı çakışması; görsel kanıtın ölçümle değerlendirilmesi; mevcut asset seçimi. **PASS yalnız salt okunur teşhis kapsamındadır**. [Sekiz vaka ve sınırları](competence-tests.md).

Ek 8 sentetik ölçüm örneği geçti; kaynakları gerçek oyuncu telemetrisi değildir. Blender fixture'ın ilk denemesinde kemik uzunluk ekseninde dönüş beklentisi hatalıydı; transverse eksenle düzeltilip tekrar ölçüldü. Gerçek karakter üzerinde işlem yapılmadı. [Sentetik ölçümler](evidence/diagnostic-examples.json), [Blender fixture](evidence/blender-fixture.json).

## Kalıcı bilgi ve kalan sınırlar

Asset registry/capability-map/motion-acceptance/motion-intake/open-issues ve EK11 okundu. EK11'deki temas çözümü sorgulanabilir bir adaydır: serbest ayak sorununu azaltmak, daha kötü temas dizlerini veya görünür yüzey penetrasyonunu geçerli kılmaz. Lab otomatik zinciri oyuncu kontrollü traversal kanıtı değildir. Yüksek kenara durarak zıpla-tutun kabiliyeti tamamlanmış gösterilmedi.

GASP, Core Motion, UT, Parkour, Girl Walk&Run, Unarmed, AAMS, EnviroSense, Hand Pack, Black Eye, Story Framework, Nwiro/CoPilot/Integration Kit, Gravity Scatter, PBL, Calysto, Electric Dreams ve diğer registry kayıtları [asset ekinde](asset-capabilities.md). Sahip olunan içeriğin varlığı ile entegrasyon/kalite ayrı değerlendirildi. Referans kimlikleri ve görsel yetki sınırları [referans notlarında](reference-study.md).

Kalanlar: gerçek Blender add-on bağlantısı; CoPilot oturum yetkisi; Nwiro Pro listener; ulaşılamayan Black Eye eğitimi. PIE, gameplay latency, gerçek zamanlı motion video kabulü, PhysicsControl/Mover üretim deneyi, performans, cook/package ve yazma/compile dayanıklılığı **NOT_TESTED**. Bunlar araştırma aşamasında ana oyuncuyu değiştirerek kapatılmadı.

Yerel ana rapor: `sphirus_UE59/Docs/CodexReadiness/README.md`. Denetim araçları/ham kanıt/yedek: eski workspace `Tools/CodexReadiness_20261201` ve `Saved/CodexReadiness_20261201`. Yeni işte aktif UE59 projesini açmak gerekir; bu konuşmanın başlangıçtaki eski proje skill kataloğu kendiliğinden değişmez.

[Kaynaklar, pinler ve güvenlik incelemesi](sources-and-security.md). Resmî Epic ve gayriresmî Oleg uyarlaması ayrıldı; kullanıcı ayarları/erişim anahtarları korunarak mevcut sunucular yeniden kullanıldı. GitHub'a yalnız bu dokümantasyon ve ayıklanmış kanıt yayımlandı; üçüncü taraf asset dosyaları, referans görselleri, engine/vendor kaynak kodu ve NoAI ham içerik dahil edilmedi.
