# EK6 — Deneme alanı ışığı, girdiyle kontrol edilen bölgeler, eşli hareketler, eski kodun silinmesi, FPS testi (2026-12-01)

Kullanıcı isteği: "Sıradakileri, açık kalanları yap ve deneme alanında ışık yok, ışık ekle ki oynayabileyim."

Durum: bütün maddeler TECH-PASS (PIE'de ölçüldü). Görsel ve oynanış kabulü kullanıcıda.

## 1. Deneme alanında ışık

Alan, evin arazisinin altında (z −20000). Evin güneşi ve gökyüzü ışığı buraya ulaşmıyor. Evin yükseklik sisi de aşağı doğru yoğunlaştığı için alan bembeyaz görünüyordu.

**Yapılanlar:**
- Alana kendi aydınlatması eklendi:
  - aşağı bakan 24 dikdörtgen ışık (2–3 tanesi gölgeli),
  - yalnızca alanı kapsayan sabit pozlamalı post-process hacmi (bias −8),
  - koyu bir tavan (evin arazisi ve ağaçları alttan görünmesin diye),
  - zeminde ölçek ızgarası, engellerde gri malzeme.
- `BP_Sph_LabEnv`: oyuncu z −10000'in altındayken evin sisini yalnızca oyun içinde gizliyor, çıkınca geri açıyor. Ev haritası değişmedi.
- Görüntü: `media/lab_isik_2026-12-01.png`.

**Hata ve düzeltme:** Unreal Python'da `Rotator(a, b, c)` sırası (roll, pitch, yaw). Bu yüzden etiketler ters ve baş aşağı çıkıyordu, ışıklar yana bakıyordu, oynanış haritasının güneşi yukarı bakıyordu. Üçü de düzeltildi.

## 2. Girdiyle kontrol edilen asılma ve tırmanma

Yeni sistem kurulmadı. Mevcut tek sahibe, `BP_Sph_TravZone`, "ızgara modu" (Mode 1) eklendi.

**Akış:**
1. Bölgeye giriş zinciri oynar.
2. Karakter bekleme pozunda asılı ya da tutunur durumda kalır.
3. W/A/S/D veya sol çubuk bir hücre hareket ettirir (eller sırayla değişir).
4. Yukarı en üstteyse tepe çıkışı, aşağı en alttaysa alt çıkış oynar; alt çıkış yoksa karakter bırakır.
5. Q veya gamepad Y her an bırakır. C çömelme, gamepad B etkileşim olduğu için bunlar kullanılmadı.

Bölge çalışırken hareket girdisi kontrolcüde engelleniyor, bu yüzden kayma ya da dönme olmuyor.

**5 ızgara bölgesi:**

| Bölge | Kaynak | Kontrol |
|---|---|---|
| Kenar asılma | UT | sağa/sola ±3 hücre, yukarıyla üste çıkış |
| Braced hang | PAS2 | ±2 sıçrama, mantle ile karşı kenara |
| 4 uzuvla duvar tırmanma | UT | ±2 yatay, 4 dikey hücre, tepe ve alt çıkış |
| Merdiven | UT | 6 basamak, tepe ve alt çıkış |
| Direk | UT | 3 basamak, alttan çıkış |

**PIE ölçümü:**
- Duvar: 3 hücre yukarı, 2 sağa, tepede 418 cm, yürür durumda.
- Kenar: sağa ve sola kaydı, bloğun üstüne çıktı (224 cm).
- Braced hang: 2 sağa, 2 sola, karşı kenara 130 cm.
- Merdiven: 530 cm.
- Direk: aşağı inip alttan çıktı.
- Bırakma her durumda çalışıyor.

**Düzeltilen hatalar:**
- Hücre geçişlerinde root hareketi kayboluyordu (merdivende basamak başına 57 yerine 43 cm). Hücre montajlarının geçişi 0.03 sn yapıldı.
- Çıkışlarda karakter platformun birkaç cm içine düşüyordu. Çarpışma açılmadan önce 12 cm yukarı alınıyor.

## 3. Eşli hareketler (UT 2.1 paired)

- Bölgeye Partner ve PartnerAnim eklendi. Partner, alanda duran bir UEFN mankeni; bölge başlayınca karşı klibi oynuyor.
- İki aktörün göreli konumu kliplerde yok; paketin demo haritası `LevelUltimateTraversals`'tan alındı:

| Hareket | Partner konumu |
|---|---|
| Boost up | +120 cm önde |
| Pull up | +142 cm önde, +300 cm yukarıda (kenarın üstünde) |
| Help each other | −120 cm arkada |

- Üç bölgede de oyuncu 3 m'lik kenarın üstünde bitiyor.
- Pull up görüntüsünde partner kenarda diz çöküp oyuncuyu çekiyor: `media/lab_paired_pullup_2026-12-01.png`.

## 4. Kendi hareket kodlarımız silindi

Karakterin tamamı, taze açılmış editörde okundu. Çökme yalnızca PIE sonrası okumada oluyordu. 27 ifade silindi:

| Silinen | Açıklama |
|---|---|
| LG | kenar yakalama/asılma |
| HC | asılıyken tırmanma |
| DH | kenarda çömelince asılmaya inme |
| WR | duvar koşusu adımları |
| TA | traversal yardımı ve zıplamadaki dönme hilesi |
| MS / MC | kendi tırmanmalarımız |
| BR | braced rotası |
| LS | iniş katmanı montajları |
| `AM_Sph_Jump` | kendi zıplama montajımız |

- Çömelme artık sade bir aç/kapa.
- **Bırakılanlar:**
  - FL/IMP fiziksel tökezleme ve çarpma tepkileri: hareket değil, vücut tepkisi ve paketlerde karşılığı yok.
  - CT_Over: temas anında paket traversal'ını deniyor.
- Derleme 0 hata.
- Regresyon: yürüme, koşu ve depar, zıplama ve iniş, çömelme, kayma, pencere vault'u (yürüyüş ve koşu), bütün bölge tipleri geçti.

## 5. Çömelme hızı ve kayma

- **Çömelme hızı:** analog minimum hız (150) artık çömelikken çömelme azami hızını aşamıyor. Çömelme 131 cm/s, Sneak klipleriyle aynı.
- **Kayma:** sırasında ivme sıfırlanıyor. Projenin kliplere bağlı kapsül hızı, ileri basılıyken kaymayı klibin hızında sürdürüyor; tuş bırakılınca kayma frenle bitiyor (ölçülen 1.6 sn).

## 6. 30/60/120 FPS testi

Editör bu makinede yaklaşık 25–30 FPS'te çalışıyor. 60 ve 120 için sabit zaman adımı (`-UseFixedTimeStep -FPS=60/120`) kullanıldı. Veri: `data/fps_test.json`.

| Senaryo | ~25 FPS | 60 FPS | 120 FPS |
|---|---|---|---|
| Çit vault | 245 cm | 245 cm | 245 cm |
| Merdiven zinciri | 417 cm | 417 cm | 417 cm |
| Merdiven ızgarası (tepe) | 530 cm | 530 cm | 530 cm |
| Duvar ızgarası, bırakma | zemine iniyor | zemine iniyor | zemine iniyor |
| Kayma (aynı girdi) | 1320 cm | 1409 cm | 1325 cm |

- Kayma kare hızları arasında ±%6 içinde.
- Test sırasında bir kare hızı hatası bulunup düzeltildi: zincir geçişleri 0.15 sn blend ile bir sonraki klibi 0.12 sn erken başlatıyordu. Merdiven 24 FPS'te 26 cm alçakta bitiyordu. Artık blend 0.06 sn, erken başlatma 0.04 sn.

## Açık

- Paketlenmiş (cook) derleme testi yapılmadı. Projenin boyutu ve disk durumu nedeniyle ayrı bir iş.
- Black Eye kamera yönetmeni uygulaması yapılmadı. Tasarım dokümanı var, uygulama ayrı iş.
- UT kenar asılmada kenardan tırmanıp çıkma klibi yok. Çıkış iki klip birleştirilerek yapıldı (4 uzva geçiş + uçurum tepesi). Görsel kabul gerekli.
- Kayma süresi, ileri tuşu basılı tutuldukça uzuyor (klip hızı). İstenirse kayma için süre sınırı konabilir.
