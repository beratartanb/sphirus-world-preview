# SPHIRUS UE 5.9 — Tur 17: karakter + dünya + Black Eye kamera + Calysto göl (2026-11-29)

Proje: `sphirus_UE59` (UE 5.9.0-60738873), harita `/Game/GraceRanger/Maps/L_GR_SphirusHouse`, oyuncu `BP_HybridA_Player`, kamera sahibi `AC_Sph_Camera`.

**Hiçbir madde kullanıcı tarafından kabul edilmedi (USER_ACCEPTED yok).** PASS'ler teknik doğrulamadır: kaydedilmiş sürüm, editör yeniden açıldıktan sonra yapılan okuma, kayıtlı test çekimleri ve ölçümler. Görsel kabul ve oyun hissi onayı, oyunu oynamana bağlı.

Tüm kayıtlar `job9` / `manifest233` geçitli koşucusuyla yedekli yapıldı: p17save64, p17save65, r17_pbl_040040, r17_gs, r17_cw, r17_intexp, r17_cwpocket.
Editör yeniden açıldıktan sonra doğrulandı: kamera, dönüş freni, göl, güneş ve GravityScatter (39 aktör / 115 örnek) kayıtlı haliyle geliyor. `SFSaveSlot.sav` sha1 `10201b8b41b7`, değişmedi.

## Özet tablo

| İş | Durum |
|---|---|
| 1. Doğrulama (proje, eklentiler, araçlar) | PASS. CoPilot araçları **BLOCKED**: lisans etkinleştirmesi gerekiyor (senin yapman gereken adım). |
| 2. Karakter: dönüşte hız kaybı, hız ve açıyla ilişkili | PASS (ölçüm aşağıda) |
| 2. Karakter: bekleme duruşu, duruşlar, merdiven, ayak kayması | Ölçüldü, sağlıklı; değişiklik yapılmadı (önce/sonra aynı) |
| 3. Ana yerleşim | İncelendi; değişiklik yok (rota yürünebilir, göl görüş hattı açık) |
| 4. Black Eye kamera (4 davranış + seçici adım sallantısı) | PASS (teknik ölçüm). Görsel/his onayı bekleniyor. |
| 5. PBL ışık ve pozlama kalibrasyonu | PASS. Son kontrolde iç mekânın fazla karanlık olduğu görüldü ve düzeltildi. |
| 6. GravityScatter doğal ayrıntı | Teknik PASS; görsel etkisi **düşük / ince**. |
| Ek istek: Calysto Water göle kuruldu | PASS (teknik). Görsel: daha koyu, daha ince dalgacıklı; ağaç yansımaları eski düz su yüzeyinden daha yumuşak. |
| 7. Son ışık / gölge / okunabilirlik / performans kontrolü | PASS (editör PIE ölçümü; paketlenmiş oyun ölçülmedi) |
| 8. 60–90 s gerçek oynanış videosu | Üretildi: 68.9 s. **İnsan oynaması değil**, enjekte edilmiş GOTO girdisiyle oyuncu kamerası. |
| Bridge dışa aktarma + GitHub | PASS. `LATEST.json` run_id `2026-11-29_065339_389212_f1e6d2` doğrulandı. |

## Karakter (yalnız anatomik ve fiziksel inanılırlık; kıyafet ve oran değişikliği yok)

Dönüş freni `m_turnbrake17`, `BP_HybridA_Player` içinde:
- Hız ile girdi yönü arasındaki açı 20–80° iken devreye girer; 120–150° arasında söner (geri dönüşlerin kendi sistemi var).
- Etkisi hızla artar: 250 → 580 cm/s arası. Sabit değerler `TB_K 4.5`, `TB_A0 20`, `TB_A1 80`, `TB_V0 250`, `TB_V1 580`.
- Sendeleme ya da girdi gecikmesi eklemez.

Dönüşte en düşük hıza kadar kayıp. Aynı plan, aynı test haritası; önce = `c17_turns`, sonra = `a17_turns`:

| Dönüş | Yürüyüş (180 cm/s) | Koşu (~410) | Depar (~530) |
|---|---|---|---|
| 45°, önce | %1 | %4 | %4 |
| 45°, sonra | %1 | %5–6 | %7–8 |
| 90°, önce | %27 | %19 | %9–13 (ters orantılı) |
| 90°, sonra | %27 | %31–32 | %32–39 |

Önceden hız kaybı hızla ters orantılıydı. Sebebi, GASP'ın depar zemin sürtünmesini 5 → 3'e düşürmesiydi. Şimdi kayıp hız ve açıyla birlikte artıyor.

Koşu ya da deparda geri basınca alınan mesafe de kısaldı:
- koşu: 514 → 133 cm,
- depar: 916 → 120 cm.

Değişmeyenler (önce ≈ sonra, `data/cmet_c17_a17.txt`):
- Yere basan ayağın kayması: yürüyüşte p95 1.4–1.5 cm/kare; beklemede p95 0.1 cm.
- Duruşlar: yürüyüşte 0.10–0.20 s, 2–11 cm.
- Gövde eğimi: yürüyüş 8°, koşu 26°, depar 28°.
- Merdivende kalça yüksekliği: 81 cm.
- Bekleme duruşu sürücüyle tutarlı ölçüldü; değiştirilmedi.

Kanıtlar:
- `evidence/char_fixedcam_compare.jpg`: sabit yan kamera, önce/sonra. Duruşlar ve merdiven aynı.
- Oyun kamerası çekimleri (`a17v_turns`, `a17v_mix`, `a17v_back`) yerelde duruyor. Test haritasındaki dar giysi çıplak gibi okunabildiği için **yayına konmadı**.

## Black Eye kamera (tek kamera sahibi `AC_Sph_Camera` içinde; paralel kamera yok)

- **İç mekân ve bahçe/orman:** mevcut kapalılık sondası `Open` zaten mesafe, omuz ve yükseklik ayarını yapıyor; değiştirilmedi. Rota kaydında iç mekânda `Open` 0.27–0.31, açık alanda 0.8–1.0.
- **Maske inceleme** (`CtxBegin` Kind 20, maske tezgâhı): `BP_CameraShake_Handheld_Mild` × `BE_InspShake 0.15`. Ölçülen hafif el kamerası nefesi: pitch aralığı ~1.0°, yaw ~0.5°. `CtxEnd` ile durur.
- **Rezonans / halüsinasyon** (`ResPulse`): 1 saniyelik `BP_CameraShake_Handheld` × yoğunluk × `BE_ResShake 0.5`. Ölçülen ~0.4°; nabızla biter.
  - Mild sınıfı 35 s sürdüğü için nabızdan sonra da sallanıyordu; bu yüzden değiştirildi.
- **Seçici adım sallantısı** (`SB_*`): kamera yüksekliği, görünen bedenin gerçek kalça iniş-çıkışının bir kısmını izler, yani ayak temaslarıyla aynı fazda.
  - Açık alanda (`SB_K` 0.35 testinde): yürüyüş ~1.6 cm, koşu ~2.2 cm, depar ~1.5 cm tepe-tepe. Kayıtlı değer 0.3, bu yüzden biraz daha az.
  - İç mekânda ×0.35.
  - Beklemede, istasyonlarda, bakış kilitliyken ve ReduceMotion açıkken kapalı. ±2.5 cm ile sınırlı.

## Dünya (sabit sıra: yerleşim → PBL → GravityScatter → son kontrol)

**3. Ana yerleşim:** değişiklik yok.
- Ağaç yoğunluğu 10 m hücrede 0–11 arası.
- Verandadan göle görüş açık.
- Rota yürünebilir: iç mekân → arka kapı → basamak taşları → doğu koridoru → ön → kıyı.

**5. PBL kalibrasyonu** (`evidence/pbl*_compare.jpg`):

| Ayar | Önce | Sonra |
|---|---|---|
| Güneş `EX_PostRain_Sun` | 900 | 10000 lux (PBL "Cloudy Sky Late Afternoon" ort. 10940) |
| `EX_PostRain_NeutralExposure` otomatik pozlama | −1..10 | 7..12 EV |
| İç mekân PPV | −10..20 | 4..7.5 → son kontrolde **1..6.5** |
| HearthGlow | 100 | 600 lm |

- Gökyüzü yeniden yakalandı.
- Sanatsal pozlama sapmaları korundu.
- Not: PBL, sıra gereği Black Eye'dan önce yapıldı; bu bir sıra kaymasıydı. Işık son kontrolde oyun kamerasından yeniden değerlendirildi.

**6. GravityScatter** (`evidence/gs_compare.jpg`):
- Python API'si olmayan GravityScatter editör modu, Epic MCP SlateInspector ile açıldı. Fizik yalnız bu modda çalışıyor.
- `UGravityScatterSubsystem.SpawnSingleObject` ile 6 bölgeye düşürüldü: kıyı, rota kenarları, arka bahçe, basamak dipleri, çit dibi, odun yığınları. Yalnız arazi (landscape) yüzeyine, eğim < 35°.
- Sonuç: 39 HISM aktörü, 115 örnek:
  - küçük taş 48,
  - çubuk 35,
  - dal 25,
  - odun yongası 7.
- Hepsi yere oturmuş (taban −4..0 cm), havada kalan yok.
- Çarpışma kapalı (kamera ve ayak takılmasın), 25–45 m'de soluyor.
- Satıcı (vendor) meshleri değişmedi: eklentinin otomatik çarpışma üretimi kapatıldı.
- Yaprak eklenmedi: mevcut yeşillikte zaten yoğun, yaprak meshlerinin çarpışması da yok.
- Görsel etki inceleme kameralarından düşük.

**Ek istek — Calysto Water** (`evidence/cw_compare_final.jpg`):
- Calysto'nun göl sistemi `BP_LakeSpline` göle kuruldu (`EX_Pond_CalystoLake`):
  - su seviyesi −100;
  - gerçek kıyı çizgisinden izlenen 36 noktalı kapalı spline;
  - su yüzeyi kıyının 150 cm altına uzatıldı;
  - göl sesi `CUE_CalmRiver`.
- Calysto'nun PCG demo bitki/ayrıntı üretimi kapatıldı (göle orman bitkisi basmasın).
- Yeni malzeme `/Game/Sphirus/World/Water/MI_Sph_PondCalystoLake`, ebeveyni Calysto `M_Lake` (satıcı dosyasına dokunulmadı): koyu, tanenli orman gölü.
- Eski düz su yüzeyi gizlendi, çarpışması korundu; oyun davranışı aynı.
- Eski gölün güneşi bilerek ışık kanalı 1 ile dışarıda bıraktığı bulundu. Yeni göl de aynı kanala alındı; yoksa 10000 lux güneş suyu süt beyazı yapıyordu.
- Su seviyesinin altındaki tüm arazi noktaları artık su altında (açıkta kalan 0 nokta).
- Bilinen yan etki: harita editörde her açılışta Calysto yapı betiği "MassiveWorld" için *Accessed None* uyarısı yazıyor; haritada `BP_CalystoWorld` yok. Yalnız editörde; oyunu etkilemiyor.

**7. Son kontrol:**
- **İç mekân okunabilirliği:** oyun kamerası kaydında ev içi neredeyse siyahtı. PBL iç mekân alt sınırı EV 4 gözün uyumunu engelliyordu; 1..6.5'e açıldı, iç ışıklara dokunulmadı (`evidence/int_exp_compare.jpg`). Ön holde başlangıç noktası hâlâ karanlık.
- **Performans** (editör PIE, aynı başlangıç noktası, 40 örnek, medyan):

| Ölçüm | Kare | GPU | GameThread | RenderThread |
|---|---|---|---|---|
| GravityScatter gizli | 29.1 ms | 27.2 ms | – | – |
| GravityScatter açık | 30.6–30.8 ms | 27.8–28.1 ms (≈+0.7 ms) | – | – |
| Son durum (göl dahil, yeniden açılmış editör) | 28.2 ms | 25.7 ms | 13.9 ms | 27.3 ms |

Editör ölçümüdür; paketlenmiş oyunu temsil etmez. Başlangıç noktasından göl görünmüyor.

## Video ve kanıtlar

- **Oynanış videosu:** `Saved/Codex/Day_20261107/videos/r17_route_final2.mp4` (yerel), 68.9 s, oyuncu kamerası. Rota: ev içi → arka kapı → arka bahçe → patika/koridor → kıyı → göle bakış.
  - Enjekte edilmiş GOTO girdisiyle, **insan oynaması değil**.
  - Ham test videoları yayına konmaz; kare dizisi `evidence/route_final2_sheet.jpg`.
- **Önce/sonra görüntüler:** aynı kameralar (cap17 / Nwiro ekran görüntüleri) `evidence/` içinde.
- **Bridge çalıştırması:** `2026-11-29_065339_389212_f1e6d2` (12 görüntü, hata 0, dünya değişmedi doğrulaması geçti).

## Değişen asset yolları

- `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player`: TB_* dönüş freni + kamera şablonu varsayılanları.
- `/Game/Sphirus/Player/Camera/AC_Sph_Camera`: Black Eye sarsıntıları + SB_* adım sallantısı.
- `/Game/GraceRanger/Maps/L_GR_SphirusHouse`:
  - güneş ve PPV pozlamaları;
  - GravityScatter_R17 klasörü;
  - `EX_Pond_CalystoLake`;
  - eski su yüzeyi gizli.
- `/Game/GraceRanger/Maps/L_GR_CurrentHouseContent`: HearthGlow.
- YENİ: `/Game/Sphirus/World/Water/MI_Sph_PondCalystoLake`.
- p17save64/65 ile aynı paketlerden yeniden kaydedilenler (içerik niyeti değişmedi): `ABP_Sph_GASP`, `ABP_Sph_Body_GASP`, `AC_Sph_Motion`, `RTG_Sph_UEFN_to_MH`, `BP_Sph_GASPCharacter`.

## Gerçekten kullanılan araçlar

- **Epic Unreal MCP:**
  - BlueprintDsl düzenlemeleri;
  - kamera konumu, PIE başlat/durdur;
  - SlateInspector (GravityScatter modunu açmak için);
  - PerfToolset kare süreleri.
- **Nwiro Integration Kit MCP:** ekran görüntüleri; ışık ve post-process yazımı.
- **Black Eye:** el kamerası sarsıntı sınıfları.
- **PBL Database:** lux ve EV tabloları.
- **GravityScatterTool:** alt sistem + editör modu.
- **Calysto World:** `BP_LakeSpline`, `M_Lake`, `CUE_CalmRiver`.
- **ChatGPTBridge:** dışa aktarma ve yayın.
- **Kullanılamayan / kullanılmayan:**
  - Ultimate Engine CoPilot: lisans gerekli.
  - Nwiro Pro MCP: başlatılmadı.

## Açık konular

1. CoPilot lisansını eklentinin BpGenerator ayarlar sekmesinden etkinleştirmen gerekiyor.
2. GravityScatter ayrıntısı ince; daha görünür isteniyorsa yoğunluk artırılabilir.
3. Calysto göl yansımaları eski düz yüzeyden daha yumuşak. `M_Lake`'te normal şiddeti parametresi yok; daha ayna gibi bir göl için proje kopyası malzeme gerekir.
4. Ön hol başlangıç noktası karanlık; iç mekân PPV hacmi orayı kapsamıyor olabilir.
5. Unarmed animasyonları oyuna bağlı değil; Ultra Volumetrics / Electric Dreams / MeshBlend indirilmedi (bu turun kapsamında değildi).
6. Performans yalnız editörde ölçüldü.
