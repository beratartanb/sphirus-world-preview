# EK5 — Paket hareketleri karaktere geçti + dünyanın altında deneme alanı (2026-12-01)

Kullanıcı isteği: "Bu projeler hangi özelliklere sahipse hepsini, demo oynanışındaki her özelliği karakterimize geçir. Dünyanın altındaki deneme alanına deneme bölgelerini bırak. Kendi hareketlerimizi sil ve oralardan çek. Zıplama, çömelme ve kayma da dahil."

Durum etiketleri:
- **TECH-PASS:** PIE'de ölçüldü.
- **Görsel/oynanış kabulü:** kullanıcıda, henüz yapılmadı.

## 1. Zıplama, düşme, iniş, çömelme, kayma: kendi veritabanlarımızın yerine paketler

Ultimate Traversal ve Parkour Animation Set Vol2 kliplerinden 8 Motion Matching veritabanı kuruldu. Hepsi `/Game/Sphirus/Player/GASP/DB/Pack` altında.

| Veritabanı | Kaynak klipler | Yerine geçtiği eski anahtarlar |
|---|---|---|
| PSD_Sph_X_Jumps | UT Jump_* (yerinde zıplama, koşudan zıplama), PAS2 Midair_* | Stand / WalkAndRun / Sprint / FromTraversal Jump |
| PSD_Sph_X_Lands_Light | UT Jump_InPlace_Landing, PAS2 RunningDrop_1m | 4 hafif iniş anahtarı |
| PSD_Sph_X_Lands_Heavy | PAS2 StandingDrop_3m, RunningDrop_3m, Frontroll_HardLanding; UT Landing_Roll | 4 sert iniş anahtarı |
| PSD_Sph_X_Crouch_Idles / Turns / Loops | UT 2.2 Sneak: idle, 90° dönüşler, 8 yön | çömelme idle, dönüş, yürüme, başlama, pivot, duruş |
| PSD_Sph_X_Slides / Slide_Exits | UT Run_n_Slide ve KneeSlide, PAS2 RunningSlide | Slide_FeetOut / KneesOut ve 6 çıkış anahtarı |

**Bağlantı:**
- Eşleme ABP `CM_Keys`/`CM_Vals` ve pawn `GR_NormVals`/`GR_TempoVals` üzerinden yapıldı. Üç dizi birlikte değişti; 26 anahtar eklendi, toplam 63.
- 37 klip GASP sözleşmesine hazırlandı: contact, movedata_speed, enable_warping ve Phase eğrileri, döngü dikişi, ik bake.

**Kayma (yeni):**
- CMC karakterde gerçek bir kayma durumu yoktu, bu yüzden eklendi (`BP_Sph_GASPCharacter`, m_s01).
- Kural: çömelmiş + yerde + hız > 200 → zemin sürtünmesi 0.3, fren 200, hareket modu `SLIDING`.
- Bu mod gelince seçici X_Slides ve X_Slide_Exits veritabanlarını seçer.

**Kendi sistemlerimiz:**
- Kendi iniş katmanlarımız kapalı (LS_On 0).
- Yüksek düşüşte devreye giren kendi fizik düşüşümüz kapalı (FL_LandV −5000).
- Sert iniş artık paket klibiyle oynuyor.

**PIE ölçümü** (`data/pack_pie_warm.json`, ısınma turundan sonra):

| Senaryo | Seçilen veritabanı |
|---|---|
| Duruştan zıplama | X_Jumps → X_Lands_Light |
| Koşudan zıplama | X_Jumps → X_Lands_Light |
| Depardan zıplama | X_Jumps → X_Lands_Light |
| 2.5 m düşüş | X_Jumps → X_Lands_Heavy |
| 4.5 m düşüş | X_Jumps → X_Lands_Heavy |
| Çömelme | X_Crouch_Idles ↔ X_Crouch_Loops |
| Depar + çömel (556 cm/s) | 1.8 s X_Slides → X_Slide_Exits → X_Crouch_Idles |

Açık: çömelme yürüme hızı 150 cm/s; kliplerin hızı 131 cm/s. Pawn'ın analog minimum hızı (150) CrouchSpeeds değerinin üstüne çıkıyor.

## 2. Diğer bütün demo özellikleri: deneme alanı bölgeleri

**Tek sahip:** `BP_Sph_TravZone`.
- Bölgedeki pad'in üstünde Use tuşuna basılır (IA_Sph_Use'un tuşu sol fare tuşu; gamepad'de X).
- Karakter bölgenin başlangıç pozuna hizalanır.
- Çarpışma kapatılır, mod Flying yapılır.
- Bölgenin montaj zinciri root motion ile oynar; capsule gövdeyi izler.
- Bittiğinde çarpışma açılır, mod Falling yapılır ve CMC karakteri indirir.
- Pawn'a dokunulmadı.

**İçerik:**
- 113 tek-klip montajı: `/Game/Sphirus/Player/Traversal/Zones/Clips/AM_Z_*`.
- 69 bölge; liste `tools/zone_spec.py` içinde.

**Gruplar:**
- **Tırmanma aparatları:** merdiven çıkma, merdivenden kayarak inme, direk, zip line, bar swing, denge kirişi, dar geçit, kenar yürüme (normal ve çömelik).
- **Duvar, kenar ve uçurum:** 4 uzuvla duvar tırmanma, koşudan duvar tırmanma, kenara asılma ve yanlara kayma, uçurum tırmanma (sıçramalar, tutuş kayması), düşerken kenar yakalama, braced hang (sıçrama, zorlanma, çıkış), freehang zorlanma, duvardan kayma, double tic-tac (kenar yakalama ve ters atlama), "barely made it".
- **Engeller:** 91 / 130 / 345 cm çit (normal, cat jump, sit-spin), 106 cm hurdle, lazy vault, hood slide, roll vault, gate vault, pencil roll, duck under, 100 cm step-up, boşluk atlama, step across, delikten atlama, hero landing, çatı sıçraması.
- **Açıklıklar:** pencereden tırmanma, ayaklarla ve dalarak geçme, cam kırma, alçak pencere, başarısız atlama; kapı açma ve tekmeleme; kapı kaldırma ve yana kaydırma; dolap kaldırma.
- **Zemin hareketleri:** 45° yokuştan kayma (ayakta ve oturarak), zeminde kayma, dizüstü kayma, sürünme, backflip, front flip, cartwheel, front cartwheel, backhandspring, dalış takla, öne takla, frog jump, sol ve sağ duvar koşusu, aşağı hızlı iniş, tek ayak sekme, bound, yüz üstü düşüp kalkma.

**Root motion düzeltmesi:**
- PAS2'nin yerinde (root'u sabit) klipleri: takla, pencere dalışları, asılıp çıkma, tic-tac, BarelyMadeIt.
- Bu kliplerin proje kopyalarında root, pelvis yolundan çıkarıldı (`trav_build.extract_root_xyz`). Bileşen pozu değişmedi.

**Deneme alanı:**
- Seviye: `L_Sph_TraversalLab` (z −20000), `L_GR_SphirusHouse` altına her zaman yüklü alt seviye olarak eklendi.
- Ev içeriği değişmedi; yalnızca alt seviye girişi eklendi (yedek: manifest houselab).
- Oyuncu yine evde doğuyor (PIE'de doğma noktası 832, −220, 190).
- Alana gitmek için:
  - Konsolda `BugItGo -800 0 -19880` (geliştirme derlemesi), ya da
  - doğrudan `L_Sph_TraversalLab_Play` açılır (kendi PlayerStart ve ışığı var).

**Bölge geometrisi** (`tools/lab_build.py`, klip root yolundan hesaplandı, root yaw dahil):
- Her bölgede bir başlangıç pad'i var.
- Aşağı inen hareketlerde pad, hareketin en alçak noktası zemine gelecek kadar yükseltildi.
- Yukarı çıkan hareketlerde bitişte bir platform var.
- Çitler, direk, merdiven, kirişler, barlar, kablo, duvarlar ve pencere/kapı çerçeveleri basit görsel kutular. Hareket sırasında çarpışma kapalı.

**PIE ölçümü** (`data/lab_test1.json`):
- Gerçek Use tuşuyla 69 bölgenin 69'u tetiklendi, tam zinciri oynadı ve Walking modunda bitti.
- Örnek bitiş noktaları:

| Bölge | Bitiş |
|---|---|
| Merdiven | +417 cm, platformda |
| Duvar tırmanma | +354 cm |
| Double tic-tac | +265 cm |
| Delik | −422 cm |
| Yokuştan kayma | −1046 cm, zeminde |

- İlk turda CliffClimb yanlış bitti: klip gövdeyi 180° döndürüyor.
  - Düzeltme: zincir başladığı tepeye geri dönecek şekilde kapatıldı ve root yaw hesaba katıldı.
  - Tekrar ölçüldü: 215 cm'lik tepede bitiyor. Etkilenen 8 bölge de tekrar ölçüldü; hepsi geçti.

## 3. Dürüst durum ve açık işler

- **Bölgeler komut dizisi şeklinde.** Bir bölge, Use ile başlayan sabit bir montaj zinciri.
  - Asılıyken girdiyle sağa/sola kayma, merdivende istenen yükseklikte durma gibi girdiye bağlı durumlar yok.
  - Ledge hang için girdiye bağlı bir durum makinesi açık iş (PLAN #5 PARTIAL).
- **Yerinde döngüler.** Zip line döngüsü, direkten kayma döngüsü ve asılı bekleme döngüleri yerinde. Bu sürede gövde ilerlemiyor (kaynak klip böyle).
- **Koşudan koşuya klipler.** Çit, flip, takla gibi klipler bitişte koşu hızını koruyor. Karakter girdisiz birkaç metre daha kayıyor (ölçülen +200 – +430 cm).
- **Eski kodun silinmesi.** Eski LG/WR/TA/HC/CT_Over ve iniş katmanı kodları bayraklarla kapalı, fiziksel olarak silinmedi. Pawn'ın tamamını DSL ile okumak editörü bellek yetersizliğinden çökertiyor (bu oturumda 2 çökme). Silme, kapsamlı okumayla ayrı bir iş.
- **Paired help-up** (2 aktör) için NPC gerekiyor; eklenmedi.
- **Henüz yapılmadı:** görsel kabul (ekran görüntüsü / video), 30/60/120 FPS ve paketlenmiş derleme testleri.
- **Lisans:** paket asset dosyaları bu depoya konmadı. Burada yalnızca metin, kendi araç kodumuz ve ölçüm JSON'ları var.
