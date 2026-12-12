# Retarget ve gerçek ayak teması ölçümleri (oyun zinciri, dünya koordinatı)

Kaynak: Saved/AV12/game/REPORT.md (G5, tur 2–3), G5_P1_table.md, G5_P2_table.md, G5_PK_calibration_table.md, Saved/AV12/STATUS.md (laboratuvar T5, tur 11, 28d). Koşullar: PIE, sabit 60 Hz adım, oyunun kendi piyon / kamera / giriş yolu, L_Sph_MoveTest (düz çarpışma zemini z 0). Her yapılandırma için tek koşu; uzuvlarda koşudan koşuya gürültü 0.5–2 cm.

## Diz ölçüm yöntemi
- Eski tarama işaretsiz arccos + bileşen uzayı çarpımından işaret alıyordu; eklem düzlemi dönünce işaret dönüyordu. 10 klipte negatif kare: 7'si düzlem dönmesi (sahte), 3'ü belirsiz, kanıtlanmış hiper-ekstansiyon 0.
- Yeni ölçü: dizin kendi ekseni etrafında swing-twist (sıfır = kalça-diz-bilek aynı doğruda). Laboratuvar T5 (40 klip): yürüyüşte gerçek en küçük açı B127 +0.1° / AV11c −0.4°. "Yürüyüşte −5° hiper-ekstansiyon" iddiası çürütüldü.

## Bacaklar "sola dönük" (sahip kusur raporu 1)
| dilim | üretim | aday, üretim tarifi (AV11c) | aday, AV11d (iskelet rev 3) |
|---|---|---|---|
| uyluk ekseni burulması yürüyüş L / R (°) | 16 / 0 | 104 / 90 | 18 / 1 |
| çömelerek yürüme | −4 / −14 | 94 / 77 | 3 / −16 |
İlk hatalı aşama: retarget tarifindeki Pole Vector Alignment işlemi, rev 2 iskeletinin uyluk ekseninde yanlış ekseni seçiyordu. AV11d ile çözüldü.

## Diz bükümü (en küçük açı L / R, °)
| dilim | üretim | aday (son) |
|---|---|---|
| yürüme | 7.8 / 6.4 | 6.8 / 0.0 (150 karenin 3'ünde sağ diz < 1°) |
| koşu (jog) | 15.0 / 15.7 | 17.1 / 17.6 |
| depar | 12.2 / 15.1 | 22.2 / 20.2 |
| çömelerek yürüme | 42.8 / 45.9 | 39.7 / 43.7 |

## Taban yüksekliği (çarpışma zemini üstü destek seviyesi, cm)
| dilim | üretim | aday tur 3 | aday tur 11 sonrası |
|---|---|---|---|
| yürüme / jog / depar / çömelerek | 1.96 / 1.07 / 0.62 / 1.44 | 1.38 / 0.27 / −0.36 / 0.85 | her yürüyüş tipinde üretimin 0.0–0.3 cm içinde |
Neden: AV11d ayak bileği tabandan 8.09 cm yüksek (B127 7.56). Düzeltme: aday retargeter'ında bacak hedefi Z +0.53 cm.

## Basma fazında kayma p95 (cm)
| dilim | üretim | aday |
|---|---|---|
| yürüme | 6.5 | 7.1 |
| yürüme duruşu | 2.8 | 2.8 |
| jog | 4.6 | 4.0 |
| depar / depar duruşu (plan P1) | 4.0 / 4.1 | 5.3 / 6.5 |
Tur 11: aday ayak bilekleri üretimle aynı hedeflere 0.01–0.08 cm içinde gidiyor; depar farkı basma algılama artefaktı (aynı girişte sürüklenme eşit). Durum: ölçüm artefaktı olarak kapandı, sahip bakışı açık.

## Merdiven
- Tur 2–3: jog ile çıkarken sol diz 2 karede −21…−24° dönüyordu (5.1 cm kısa bacak, IK erişimi); inerken taban basamak burnundan geçiyordu (522 karenin 9'unda > 1 cm, en çok −10.4 cm; üretim 2 kare, −2.7).
- Tur 11 (taban düzeltmesinden sonra): jog çıkışındaki diz dönmesi yok, inişte tabanlar üretimle aynı; evin ana merdiveni (alt kat) ilk kez denendi, dönme yok. Havada uzanma kareleri kaldı.
- Tur 28d sonrası merdiven görüntüleri karanlık çıktı: görsel denenmedi.

## Tırmanma (tur 28d, aday retargeter'ında ön diz bükümü + Pole Vector kapalı)
- Sağ diz düzlem hatası (STANDARD_R_T182) en çok / p90: 35.9 / 28.1° → 12.0 / 10.4°. Duvara giren kareler 54 → 51 (sağ klip), 119 → 74 (sol klip): çözülmedi.
- Yürüyüşte dizin sürücüye göre düzlem hatası p90 14.5 → 6–9°; büküm, ayak, kayma, pelvis değişmedi.

## Ölçülmeyenler
El–uyluk penetrasyonu (laboratuvar eklentisi gerekir), ağaç teması, sendeleme / toparlanma, tempolu yürüyüş, son durumda 45/90/180 dönüş seti, yağmur ve rüzgâr.
