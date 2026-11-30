# SPHIRUS UE 5.9 — Tur 18–23: koşu kolları, duvar teması, kıyafet, yüzme, tırmanma, iniş, duruş, yürüyüş (2026-11-29 … 2026-11-30)

Proje `sphirus_UE59` (UE 5.9). Oyuncu `BP_HybridA_Player`:
- sürücü `Mesh` (UEFN manken) `ABP_Sph_GASP` çalıştırır;
- görünen MetaHuman `Manny` `ABP_Sph_Body_GASP` çalıştırır.

Bu rapor, son GitHub raporundan ([Tur 17, commit 646bb7d](https://github.com/beratartanb/sphirus-world-preview/tree/main/chatgpt-bridge/reports/sphirus-ue59-tur17-karakter-dunya-2026-11-29)) sonra yapılan her şeyi kapsar.

**Hiçbir madde kullanıcı tarafından kabul edilmedi (USER_ACCEPTED yok).** Buradaki PASS'ler teknik doğrulamadır: kaydedilmiş sürüm, kayıtlı test çekimleri ve ölçümler. Oyun hissi ve görsel kabul, oyunu oynamana bağlı.

Kayıt ve geri alma koşulları:
- Tüm varlık kayıtları `job9` / `manifest233` geçitli koşucusuyla, yedek alınarak yapıldı.
- Haritalar `gsave.sh` ile kaydedildi.
- Son kayıt: **p23save83**.
- `SFSaveSlot.sav` sha1 `10201b8b41b7`; Tur 17 raporundakiyle aynı, değişmedi.

**Görsel kanıt yok.** Test haritasındaki dar giysi çıplak gibi okunabildiği için video ve kare yayınlanmadı. Sayısal kanıtlar `data/`, ölçüm ve değişiklik betikleri `scripts/` altında.

## Özet tablo

| Tur | İş | Durum |
|---|---|---|
| 18 | Koşu kol taşıma, kamera ortam sallantısı + sinematik lens, göl sisi, çevreye dokunma (avuç/parmak ucu) | Kaydedildi (p18save66–68, r18_haze) |
| 18b | Referans kıyafetleri: bedenden türetilmiş gömlek/örgü üst/ev pantolonu/çorap/terlik | Kaydedildi (p18save69). Prosedürel; yaka, etek ucu ve düğme yok, referans kalitesinde değil |
| 19 | Unarmed paket (115 klip) yeniden hedeflendi; yakın mesafe tırmanma, duvara koşup çıkma, yüzme, göl su hacmi | Kaydedildi (p19save70–74, pond19) |
| 20 | Beden bütünlüğü test bataryası; çarpmada diz çökme yerine ayakta tepki; duvar tutunma seti; iniş kademeleri; merdiven | Kaydedildi (p20save76–77) |
| 21 | Tırmanış sonrası eller, avuç ekseni, merdiven titremesi, yürüyüş sağa dönmesi, iniş sonrası koşma, fiziksel düşme | Kaydedildi (p21save79) |
| 22 | Kayarak duruş, çömelme elleri ve duruşu, merdivende sendeleme, yürüyüş hızı | Kaydedildi (p22save80) |
| 23 | Adım boyu / yürüyüş stili, kolların bele girmesi, koşu titremesi, duvar bileği | Kısmen. Ayrıntı aşağıda (p23save82) |
| 23b | Kalça sallanması geri alındı (kullanıcı oynayıp istedi) | PASS teknik (p23save83) |

## Tur 18 (2026-11-29)

- **Koşu kolları:** `RA_*` kol taşıma katmanı ve `CA_Tgt 16` (`m_runarm18*.py`).
- **Kamera:** Black Eye ortam sallantısı `BE_AmbShake 0.08` ve sinematik lens.
- **Göl sisi:** gölet hacim sisi (yoğunluk 0.022, sönüm 180) ve güneş hacim saçılımı 0.55.
- **Çevreye dokunma (`m_touch18*`):**
  - İz, karakter yüksekliğinden ve yanlardan atılır.
  - Duvar 50 cm'den yakınsa avuç, 72 cm'den yakınsa parmak ucuyla dokunulur.
  - Görünen gövde animasyonundaki el IK'sını ve el pozlarını sürer.
- **Tur 18b kıyafetler:** Referanstaki kıyafetler `GR_Outfit 6/7/8` olarak eklendi. Bedenden türetilen yeni giysiler: `SKM_Sph_Shirt`, `KnitTop`, `LoungePants`, `Socks`, `SlipOns_B127` (`g_outfit18.py`). Açık kalanlar:
  - örgü üst göğüs formunu gösteriyor;
  - yaka, etek ucu ve düğme yok.
- **Açık kalan:** depar sırasında diz yüksekliğindeki taşa takılma.

## Tur 19 (2026-11-29)

- Unarmed paketin 115 klibi `/Game/Sphirus/Player/Anim/Unarmed/` altına yeniden hedeflendi (`w_unarmed19.py`).
- **Yakın mesafe tırmanma:**
  - 30–80 cm: basamak.
  - 80–140 cm: ellerle çıkma.
  - 140–270 cm: tırmanma.
  - Duvara koşup 1–2 adım atarak çıkma: `WR_*`.
- **Havada kenar yakalama aslında hiç çalışmıyordu.** İki hata birlikte düzeltildi:
  - oda kontrol kapsülü hep duvarın içindeydi;
  - kenar araması duvarın içinden başlıyordu ve kalkışta sahte bir kenar buluyordu.
- **Yüzme (`SW_*`):**
  - Gövde yüksekliği, sürücü pelvisine göre kapalı döngüyle suda tutuluyor.
  - Kaldırma kuvveti 1.25.
  - Ellerde düz referans parmaklar.
- **Göl:** su hacmi eklendi. Eski su yüzeyinin çarpışması BlockAll idi; oyuncu suyun üstünde yürüyordu. Çarpışma kapatıldı.
- **Duvara el basma:** parmak ekseni omuz→bilek çizgisinin duvara izdüşümü (`m_r19e`).
- **Açık kalan:** küçük zıplama inişinde gövde −12° geriye yatıyor.

## Tur 20 (2026-11-30)

Yeni test bataryası `diag20b.sh` ve ölçüm araçları:
- `body20.py`: el kalçada, ters diz, ters dirsek, ani sıçrama, duvar içi;
- `st20.py`: durum zaman çizelgesi;
- `land20.py`: iniş sonrası gövde eğimi.

Değişiklikler (`m_r20_mcp.py`, `m_r20b_mcp.py`):
- **Çarpma:** 2. seviye ve üstü çarpmada ayakta tepki var, diz çökme yok.
- **Duvara tutunma:** Unarmed tutunma seti eklendi:
  - yakalama;
  - bekleme;
  - 20 cm yan kayma;
  - `push_up` ile çıkma.
- **Duvar korumaları:** ayak hedefi ve mesh duvardan dışarı itiliyor (`WG_*`).
- **İnişler:** gövde eğimi alçak geçişli süzülüyor. İniş hızına göre kademeler:
  - 700 cm/s altı: sendeleme;
  - 700–900 cm/s: ağır iniş;
  - 900 cm/s üstü: yuvarlanma.
- **Merdiven:** hız sınırı 170 → 300 cm/s ve pelvis en fazla 20 cm iniyor (önceden 47 cm çöküyordu).

Önce (d20a) → sonra (d20f):

| Ölçüm | Önce | Sonra |
|---|---|---|
| Merdivende el kalçada | %24.9 | %5.3 |
| Koşarak tırmanmada duvar içi | %51.9 | %2.8 |
| Duruşlarda el kalçada | %6.7 | %3.6 |
| Düşüşlerde el kalçada | %4.4–7.1 | %0.5–1.1 |

## Tur 21 (2026-11-30, fotoğraflı oyun incelemesinden sonra)

Ölçülen kök sebepler ve düzeltmeler:
- **Duvarın üstünde elin arkada kenetli kalması:** tırmanma sırasında el IK ağırlığı, sürücü eli kenarın üstündeyken de 1'de kalıyordu. Kenarın 12–35 cm üstünde sönüyor.
- **Duvarda ters el:** görünen el kemiğinin parmak ekseni Y. Avuç dönüşü buna göre kuruldu.
- **Basamak titremesi:** karakter tick'i hareket bileşeninden önce çalışıyor, düzeltme bir kare geç kalıyordu. Hareket güncellemesinden sonraki olaya (`GR_PostMove`) taşındı. Merdivende titreme p95 11.7 → 5.9.
- **Yürürken sağa dönme:** kalça çizgisi −4.3° → −0.6°.
- **Koşu döngüsünde seğirme:** kalça açıklık servosu her adımda pompalıyordu; yükselme hızı düşürüldü.
- **İnişten sonra koşarak uzaklaşma:** girdi yokken duruş mesafesi 388 → 123 cm.

Diğer:
- Yere düşmüşken zıplama kilitli.
- 215 cm üstü duvarlar: zıplama → tutunma → `push_up`.
- 3. seviye takılma: fiziksel düşme.
- 4 m üstü düşüş: fiziksel düşme.

## Tur 22 (2026-11-30)

- **Duruş yavaşlaması:** sahibi, ham girdiye bakan kayarak duruş bloğu `CS_*`. `CS_VEnd 320 → 205` ile koşu duruşu artık kademeli: 415 → 168 cm/s, 0.8 s, sonra yürüme duruşu. Toplam 1.3 s / 3.0 m (önceden son 207 cm/s 0.25 s'de bitiyordu).
- **Çömelme:**
  - elleri 29 → 14 cm önde;
  - duruşu 1.48 s → 0.54 s.
- **Merdivende sendeleme:** depar isteğine bağlı.
- **Yürüme hızları** artık oyuncu sınıfının varsayılanında (`WalkSpeeds`).

## Tur 23 (2026-11-30) — istek: adım boyu, yürüyüş stili ve çözülemeyenlere farklı yaklaşımlar

Ölçümler `data/metrics_r23.txt` içinde. Sabit adımlı kayıtlar 30 Hz; "v" etiketli kayıtlar değişken kare süreli (22–60 fps, gerçek oyuna yakın).

### Kolların kalçaya / bele girmesi — iyileşti

Kök sebep (`hipwhy23.py`): neredeyse her karede giren şey elin uyluğa değil, **sol önkolun bele** sürtünmesiydi. İki sebebi vardı:
- Depar için yapılmış sol kol içe çekme ayarı (−6°) 30–150 cm/s'de devreye giriyordu, yani yürürken tam açıktı. Artık yalnız 420–560 cm/s'de çalışıyor (`m_r23e`).
- Duruş servosu kolu 6°'lik hedefe çekiyordu. Hedef 9°'ye çıkarıldı.

Ayrıca kol açıklık sistemine önkol ile gövde ekseni arasındaki mesafe eklendi (`m_r23d`, `WC_*`).

| Test | Tur 23 başı | Son (p23save83) |
|---|---|---|
| Yürüyüş (walk7) | %9.3 | %3.0 |
| Küçük zıplama | %13.3 | %4.9 |
| Karışık | %3.9 | %2.4 |
| Duruşlar | — | %1.5 |
| Geri yürüme | — | %1.4 |
| Koşu (değişken kare) | — | %4.9 |
| Çömelme | %7.4 | %7.4 (değişmedi) |

Ters diz ve ters dirsek her testte %0. Ölçüm kutusu köşelerde kaba; kalan karelerin bir kısmı gerçek gövdenin dışında.

Denenip bırakılan: el konumuyla çalışan kalça koruması (`m_r23`, `m_r23b`, `m_r23c`). Ters dirsek ekledi (%3), faydası yoktu.

### Koşu / depar titremesi — düzeltildi (teknik)

- Sabit kare süresinde görünmüyor. Değişken kare süresinde görünen ayaklar sürücünün 1.6–2.0 katı ivmeyle titriyordu (`jit23b.py`). Baş, pelvis ve eller sürücüyle aynıydı.
- Sebep: görünen ayak IK hedefleri dünya konumu olarak, hareket güncellemesinden önce okunuyordu. Kare süresi değiştikçe hata da değişiyordu (hız × dt).
- Düzeltme: hedefe hız × dt eklendi, yalnız koşu hızında (250–350 cm/s arasında devreye giriyor). Yürüyüşte eklenince basan ayak kayıyordu (7 → 15 cm/s), o yüzden yürüyüşte kapalı.
- Sonuç: koşu ve deparda ayaklar sürücünün 1.0–1.1 katı. Yürüyüşte ayak kayması aynı kaldı (p50 7–8 cm/s).
- İşe yaramayıp bırakılanlar: ayağın kendi yer değiştirmesiyle düzeltme ve yalnız havadaki ayağa uygulanan düzeltme. Hiçbiri etki etmedi.

### Adım boyu ve yürüyüş stili — kısmen

- Motion Matching oynatma hızının alt sınırı 0.85 → 1.0 (`c_mmrate23.py`). 150 cm/s'de adım 79 cm, dakikada 117 adım; yeni ayak kayması eklenmedi. Yürüyüş klibinin kendisi 99 cm adımlıydı.
- Ayak IK'sıyla adım bükme denendi. Adımı kısaltmadı, ayak kaydırdı; kapatıldı.
- **Açık:** Unarmed yürüyüş döngüsü (147 cm/s, 76 cm adım) eğrileriyle birlikte yürüyüş veritabanına eklendi (`w_uwalk23.py`). Veritabanında görünüyor ama Motion Matching onu hiç seçmiyor. Düz yürüyüş hâlâ çoğunlukla iniş, koşudan yürüyüşe geçiş ve Neutral döngü klipleriyle oynuyor; doğal olmayan yürüyüşün kök sebebi bu.
- **Açık:** yürüme hızı 128 cm/s ayarına rağmen 150 cm/s.

### Duvara el basma bileği — çözülmedi

- Parmak yönü ve avuç ağırlığı değişiklikleriyle denenen üç varyant aynı sonucu verdi: bilek bükümü 72–99°, avuç duvara tam yaslanmıyor (−0.7…−0.8).
- Dönüş görünen ele ulaşmıyor. Sahibi, gövde animasyonundaki avuç düğümü.

### Tur 23b — kalça sallanması geri alındı

Kullanıcı oyunda denedi: "Kalça sallaması hem yürüyüşte hem koşularda karakteri çok fazla sallandırmış, geri al."

- Kadın yürüyüşü kalça katmanı (`FM_Drop` / `FM_Shift`) Tur 22'de yükseltilmişti ve koşularda da tam çalışıyordu. Pelvisin yan salınımını klibin iki katına çıkarıyordu.
- Yalnız Tur 22 yükseltmesini geri almak yetmedi (yürüyüş hâlâ 7.4 cm). Katman tamamen kapatıldı.

| | Katman açık | Kapalı (= klibin kendisi) |
|---|---|---|
| Yürüyüş yan salınım / yuvarlanma | 8.4 cm / 16.5° | 4.2 cm / 8.4° |
| Koşu | 6.0 cm | 2.5 cm |
| Depar | 7.7 cm | 3.1 cm |

## Bilinen tuzaklar (bu turlarda öğrenilen)

- **Editör çökmeleri:** uzun kayıt serilerinden sonraki Blueprint DSL okuması editörü iki kez bellek yetmezliğiyle düşürdü. İlkinde kaydedilmemiş Tur 23 düzenlemeleri kayboldu; işe yarayanlar yeniden uygulanıp kaydedildi. Artık her düzenlemeden sonra hemen kaydediliyor.
- **Yeniden açılış sonrası harita:** editör ev haritasıyla açılıyor. Test bataryasından önce test haritası, kaydedilmemiş değişiklikler atılarak yükleniyor; bir seri yanlışlıkla boşlukta düşerken kaydedildi ve geçersiz sayıldı.
- **Aynı işte derleme ve kaydetme:** AnimBP derlemesi ile oyuncu kaydı aynı işte yapılmamalı; editör sessizce ölüyor.
- **CoPilot:** yazma çağrıları bu editörü çökertiyor. Yalnız okuma için kullanılıyor.

## Oyunda denenmesi gerekenler

- Yürürken ve koşarken kalçanın artık sallanmaması.
- Kolların bele ve kalçaya girmemesi.
- Koşu ve deparda ayak titremesinin gitmiş olması.
- Duruşlar ve çömelme.

Bunların hiçbiri insan oynayarak kabul edilmedi.
