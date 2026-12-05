# SPHIRUS Garment Studio — 2026-12-05

Amaç: SPHIRUS karakteri için gerçek terzilik mantığıyla çalışan bir kıyafet hattı. Önce gerçek beden ölçülüyor, sonra dikiş kalıbı çiziliyor, kalıp beden üzerinde dikilip dökülüyor, ardından Unreal'da hareket halinde test ediliyor. **Beden kıyafete göre değiştirilmedi; kıyafet bedene uyduruldu.**

Oyun projesinde hiçbir `.uasset`/`.umap` değişmedi. Bütün Unreal işi ayrı bir sandbox projede yapıldı (`GarmentLab`, oyundan kopyalanan içerik). Geri dönüş noktası: `Saved/Checkpoints/GarmentStudio_20261205`.

**Donanım notu:** brief RTX 4090 16 GB varsayıyor. Bu makinede **RTX 4060 Laptop (8 GB)** ve 32 GB RAM var, ve kullanıcının açık oyun editörü yaklaşık 20 GB commit tutuyor. Sonuçları:
- offline drape Blender CPU cloth ile yapıldı;
- sandbox editörü düşük bellek profilinde ve commit watchdog'u altında çalıştı.

## Durum özeti (ayrı ayrı)

| Bölüm | Teknik | Görsel / oyun hissi | Not |
|---|---|---|---|
| Dijital terzi (beden ölçümü) | PASS | PASS (halkalar 4 açıdan incelendi) | 24 GarmentCode parametresi + ekler; iki yöntem farkı göğüs/bel/kalça < %2, boyun %5.3, uyluk %6 |
| Kalıp üretimi (GarmentCode 2.0.2, MIT) | PASS | — | 6 tasarım, dikiş boyu farkı < 0.4 cm (manşetler 2.1 cm) |
| Kumaş kütüphanesi (11 kumaş) | PASS (iki çözücüye de besleniyor) | PARTIAL | kalibrasyon testi PLANLI |
| Blender dikiş + dökülme | PASS (6/6: penetrasyon 0, kayma yok) | PARTIAL | omuz/manşet/bel bandı kırışıklığı açık |
| UE 5.9 Chaos Cloth import | PASS (6/6) | PARTIAL | izotropik PBD; aniso XPBD devre dışı (açıklama aşağıda) |
| Hareket QA laboratuvarı | C: 19/19 hareket, runaway yok; A: 7/19; B: 4/19 | PARTIAL | A/B'nin kalan hareketleri NOT_TESTED (bellek watchdog'u) |
| Performans | C, cloth açık: duvar saati p50 14.5 ms / p95 18.9 ms | — | cloth kapalı karşılaştırması NOT_TESTED (watchdog) |
| Gardırop | veri sözleşmesi + API tasarımı | — | runtime bileşeni PLANLI |
| Skill / docs / lisans | PASS (95 canonical skill, Claude wrapper senkronu 0 hata) | — | `sphirus-garment-studio` |

## Kıyafetler (orijinaller korunuyor; bunlar alternatif)

| Kıyafet | Parça | Kumaş | Penetrasyon | Gerilme p50 / p95 / p99 | Kırışma (>60°) |
|---|---|---|---|---|---|
| A İç mekân rahat | A1 tişört | pamuk jarse | 0 | 0.996 / 1.042 / 1.102 | 6.3 % |
| | A2 ev şortu | kalın pamuk | 0 | 1.002 / 1.127 / 1.318 | 6.3 % |
| B Orman rahat | B1 keten gömlek | keten | 0 | 0.995 / 1.037 / 1.102 | 6.3 % |
| | B2 kot | denim 12 oz | 0 | 1.002 / 1.061 / 1.156 | 1.7 % |
| C Orman korucusu | C1 korucu gömleği | kanvas | 0 | 0.996 / 1.038 / 1.100 | 6.0 % |
| | C2 kargo pantolon | kanvas | 0 | 1.000 / 1.062 / 1.173 | 2.8 % |

Görseller: `img/drape_*`. Pantolon görselleri, çıplak kil bedenin üst gövdesi görünmesin diye belden aşağı kırpıldı.

## Bu turda bulunan ve düzeltilen kök nedenler

Drape hatalarının hepsi çözücüden değil, **yerleştirmeden** çıktı. Her biri per-panel snapshot'larla bulundu.

- **B1:** gövde silindiri bacakları dışarıda bırakıyordu. Kasık altındaki etek halkası uylukların içinden geçti, dikiş sırasında gömlek 16.5 cm kaydı. Düzeltme: silindir bacakları kapsıyor.
- **Kollar:** kol, omuz→bilek doğrusundan 10–12 cm sapıyor; 6.7 cm'lik kol tüpünü deliyordu. Düzeltme: kolun kendi merkez çizgisine sarma.
- **Pantolonlar:** kalça üstünde yan dikişler 30 cm aralıkla başlıyordu ve bacaklar ~15–17 cm kısalıyordu. Düzeltme: her satır gövdenin gerçek kesit kabuğuna (polar hull) eşleniyor. Sonuç: B2 etek yükselmesi 17 → 5 cm.
- **Yaka:** GarmentCode ayaklı yakayı başın üstüne koyuyor, bu da gömleği 20 cm kaldırıyordu. Düzeltme: yaka paneli dikildiği yaka kenarına taşınıyor.
- **C1:** kalça payı yoktu, etek dar olduğu için bele kadar sıyrıldı. Düzeltme tasarımda (flare 1.12).
- **Unreal import'u ilk denemede kumaşı parçalara ayırdı.** İki bulgu:
  - Kesin test (yalnız skin vs simülasyon) sorunun **ters üçgen sarımı** olduğunu gösterdi. Blender sağ elli, UE sol elli; normaller bedenin içine bakınca Backstop kumaşı içeri itti.
  - **XPBD anizotropik** stretch/bending düğümleri kumaşı üçgen üçgen dağıttı; izotropik PBD kullanılıyor.

  Ayrıca UV elemanları köşe başına değil, vertex+panel başına paylaşılıyor; render mesh `CopySimulationToRenderMesh` ile sim mesh'ten üretiliyor.

## Hareket QA (Unreal, sabit 30 Hz)

Kullanılan hareketler: UEFN kütüphanesinden projenin kendi `RTG_UEFN_to_B127` retargeter'ı ile 14 klip, artı MetaHuman iskeletli düşme ve mücadele klipleri:
- idle, walk, run, sprint;
- run start/stop, 90° ve 180° dönüş;
- çömelme ve çömelik yürüme;
- zıplama-iniş-sendeleme, vault, tırmanış, yerden kalkış;
- düşme, mücadele, rüzgârda idle.

**Kıyafet C:** 19 hareketin hepsinde kumaş patlamadı (bounds runaway yok). Kumaş en uç pozlarda da (çömelme, düşme, tırmanış) bedende kaldı. Görsel kusurlar:
- küçük deri sızmaları;
- yaka çömelmede buruşuyor;
- üst ile pantolon katman sınırında birbirine giriyor (ayrı cloth bileşenleri birbiriyle çarpışmıyor);
- ışık karanlık, malzeme düz renk.

Görseller: `img/ue_*`, `img/ue_C_walk.gif`, `img/ue_C_turn180.gif`. Black Eye sandbox'ta yok; "close" görünümü yaklaşık omuz-üstü çerçevedir.

## Açık kusurlar (dürüst liste)

1. Kol başı, manşet, bel bandı ve yaka kırışması (kırışma indeksi: bel bantlarında ~%30, yakada ~%42).
2. Kaynak kenarında 16–49 non-manifold üçgen; UE'ye hazırlıkta atılıyor, kaynağında düzeltilmeli.
3. Katmanlama: üst kıyafet ile pantolon birbirine giriyor. Çözüm planlı: şişirilmiş collider PA varyantı (GD47'de kanıtlı yöntem).
4. Render mesh = sim mesh: kalınlık, inşa detayları (düğme, cep, perçin, kemer köprüsü), dokulu PBR, LOD yok. **finish** aşaması PLANLI.
5. A/B kıyafetlerinin kalan hareketleri ve cloth-kapalı performans karşılaştırması NOT_TESTED: kullanıcının açık editörü yüzünden sandbox ~8 GB ile sınırlı. Editör kapalıyken tek oturumda tamamlanabilir.
6. Kumaş farkları şimdilik kütle, sertlik ve bükülme düzeyinde. Aniso (atkı/çözgü) yönü, UV↔kumaş çerçevesi doğrulanınca açılacak.
7. Çevresel tepkiler (rüzgâr dışında ıslaklık, çamur, oturma/yaslanma kıvrımları) yalnız veri profili olarak var; runtime PLANLI.

## Lisans

GarmentCode/pygarment MIT. GarmentMeasurements (GPL-3) yalnız incelendi; tanımlar bağımsız yazıldı. NvidiaWarp-GarmentCode ticari olmayan lisanslı, hariç tutuldu. SMPL tabanlı örnek bedenler kullanılmadı. Marvelous Designer gerekli değil. Ayrıntı: `Docs/GarmentStudio/licence-inventory.md`.

## Nerede
- Kod: `Tools/GarmentStudio`. Hat kullanıcı ve bakıcı için `Docs/GarmentStudio/README.md`'de anlatılıyor.
- Skill: `.agents/skills/sphirus-garment-studio`.
- Kayıtlar: registry `garment-studio`, capability-map, CHANGELOG.
- Sandbox: `C:/Users/berat/SphirusBuild/GarmentLab`.
