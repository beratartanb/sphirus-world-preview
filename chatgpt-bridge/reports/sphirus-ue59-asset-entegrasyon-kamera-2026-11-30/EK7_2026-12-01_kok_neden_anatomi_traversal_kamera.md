# EK7 — Kök neden analizi, anatomik bütünlük, doğal traversal girdileri, kamera yönetmeni v1 (2026-12-01)

Kullanıcı görevi: karakter hareketlerindeki anatomik bozulmaların ortak kök nedenini bul, düzelt, doğrula; traversal'ı doğal girdilere bağla;
EnviroSense'i tamamla; Black Eye Organic Cinematic Camera Director'ı uygula.

**Özet durum.** Kök neden bulundu ve ölçümle kanıtlandı; zıplama, çömelme, tırmanış/merdiven, bölge çıkışları ve el temasları düzeltildi ve
kaydedildi. Doğal traversal girdileri ve kamera yönetmeninin ilk sürümü uygulandı. **EnviroSense'in MetaHuman'a bağlanması yapılmadı**, kamera
yönetmeninin bir kısmı (aşağıda) açık. Sonuçlar teknik ölçümdür (TECH); görsel ve oynanış kabulü kullanıcıdadır.

Ölçüm yöntemi: PIE'de her karede sürücü iskeletin (UEFN) ve görünen bedenin (MetaHuman) 30 kemiği, kapsül, montaj ve katman değişkenleri kaydedildi
(`tools/anatomy/anat_rec.py`); klipler editörde örneklenip (`clip_sample.py`) oyundaki pozla kare kare karşılaştırıldı. Kemik noktaları üzerinden
ölçümdür: gerçek mesh penetrasyonu ölçülmedi, yalnızca kemik konumu / segment yönü / temas mesafesi. Görseller çevrimdışı "Unlit" kamerayla alındı.

## 1. Sorun tablosu

| Sorun | Kök neden | Kanıt | Uygulanan çözüm | Sonuç | Açık kalan |
|---|---|---|---|---|---|
| Zıplama fazla yüksek, garip | (a) UT "Jump_InPlace" klibi yerinde oynayan bir kliptir: sıçrama yüksekliği pozun içine gömülü (ayak kökten 125 cm yukarı). Kapsül fiziği zaten zıplatıyor: ikisi toplanıyordu. (b) Klip bir "tuck" sıçraması (dizler göğse); sıradan zıplama için yanlış aile. (c) Durarak zıplama hızı 400 → tepe 65 cm | `audit_clips.py`; kayıt j1: kapsül tepe 65 cm + poz 40-50 cm, görünen ayak yerden 113 cm (gömülü kısım düzeltilmeden önce buna ~96 cm daha ekleniyordu); görüntü j2_ut_apex | 20 paket klibinde gömülü hareket kök izine taşındı (`cap_norm.py`, poz değişmedi ≤ 0,01 cm). Sıradan zıplama + hafif iniş GASP Relaxed veritabanlarına geri alındı. Zıplama hızları 400/385/400/380 → 320/325/345/360 | Tepe 42 cm (durarak) / 48 cm (koşarak), görünen ayak en fazla 46 cm; koşarken ileri atlayış klibi seçiliyor, havada adım açan bacak pozu (PJ_ katmanı) korunuyor | Yüksek bir yere tutunma atlayışı ayrı bir yetenek olarak yok |
| Koşarken zıplama ileri atlayış gibi değil | Aynı tuck klibi + gömülü dikey hareket | j4: `Relaxed_Stand_Sprint_Jump` → `Run_Lands_Light`, hız 311-460 cm/s korunuyor; görüntü ja_on / ja_off | GASP koşu zıplaması; hava-bacak katmanı A/B ile sınandı ve korundu (kapalıyken iki bacak altta toplanıyor, açıkken adım açıyor) | İleri atlayış | — |
| Merdivende eller duvarın içinde, bazen uzakta bazen içinde | (1) Zincirdeki kliplerin kök tabanı farklı: merdiven bekleme klibi kökü yerde, döngü klibi 38-41 cm yukarıda → her geçişte beden 40 cm zıplıyordu. (2) Laboratuvar geometrisi kök yoluna göre kurulmuştu, el/ayak temasına göre değil (merdiven düz bir levhaydı). (3) Görünen bedenin kolları FK ile aktarılıyor; omuz genişliği 25,1 cm (sürücü 35,6): temas pozlarında el 12-14 cm sapıyor (7 cm yüzeyin içine). (4) Duruş servosu hız 0'da tam açık: +5-7 cm daha | a0_gladder: bekleme başlayınca eller 168 → 209 cm; a1: servo kapalıyken el sapması (−4, +7, +11,5) cm; `a_seg.py` oranlar | Bölge oynatıcısı v5: geçiş başına kök telafisi (125 geçiş + 60 bitiş), montajla eşzamanlı. Geometri beden yoluna göre yeniden kuruldu, merdivenlere gerçek basamak. Traversal sırasında (TZ_W) duruş servosu ve parmak katmanı kapalı, görünen el sürücü ele IK ile bağlı | Geçişlerde el 167,8-168,2 cm sabit; görünen el–sürücü el farkı 19 → 1,2 cm (bekleme), 4-5 cm (hareket); görüntü g2_ladder | El hareket ederken 1 karelik gecikme (hızlı savrulmada 14-34 cm anlık) |
| Yalnızca sol kol/bacak çalışıyor gibi | Her adım klibi arasında ≥ 1 kare montajsız kalıyor (lokomosyon pozu görünüyor), sonraki klip bu pozdan harmanlanıyor: döngünün ilk yarısı (sol el + sağ ayak) bozuluyor, ikinci yarısı temiz. Klipte dört uzuv da hareket ediyor (çapraz çiftler) | a0: montaj adı boş kareler, o karelerde el 229 → 180 cm; ilk 0,2 sn'de ayak hatası 30 cm | Montajlar son karede bekliyor (otomatik sönüm kapalı), sonraki klip konum eşiğiyle başlıyor; harman 0,1 sn doğrusal | Boş kare yok; sürücü–klip hatası geçişlerde 2-8 cm, sonra ≤ 2 cm | Bazı birleştirilmiş zincirlerde poz gerçekten farklı (bkz. açık) |
| Platforma çıkınca anlamsız çömelme | (1) Bölge bitişi "düşüyor" moduna alıyordu → iniş klibi oynuyordu. (2) O iniş/zıplama veritabanlarındaki klipler gömülü hareketli: beden kapsülün 85-90 cm altında çiziliyordu | a0 son kareler: pelvis platform seviyesinde, ayak 82 cm aşağıda | Çıkış = yürüme modu (zemin yoksa kendiliğinden düşer); klipler normalleştirildi; bitişte kapsül bedenin altına montaj sönümüyle taşınıyor | b3: çıkıştan sonra pelvis 618 (kapsül 620), doğrudan yürüyüş | — |
| Traversal'da kalça/kol/bacak iç içe, yanlış yerde başlama/bitme | Yukarıdaki kök tabanı farkları (72/114 geçişte > 8 cm, 43'ünde > 20 cm; kenar asılmada 126-170 cm, direkte 82 cm); bazı çıkış kliplerinin sonunda beden kökün üstünde değil (Freehang mantle 675 cm, GateVault 148 cm, StepUp 100 cm) | `audit_clips.py` bölüm 2; `lab_sim.py` | Geçiş + bitiş telafileri; kapalı çevrim kök yolu (harmanda kaybolan yol düzeltilir) | 72 bölge: hepsi başlıyor, hepsi yürür modda, çömelik kalan yok, pelvis 70-100 cm; 67 temiz, 5'inde bitiş yüksekliği 12-26 cm farklı (simülasyon tahmini) | Aşağıdaki "poz farkı" listesi |
| Normal çömelmede kollar/bacaklar garip | (1) UT "Sneak" klipleri çok alçak bir gizlenme yürüyüşü (arka diz neredeyse yerde): normal çömelme için yanlış aile. (2) Görünen beden ABP'sinde çömelmeye özel sabit ofsetler (VC_*: kol −14°, ön kol −13°/+17°, omurga +7°/−8°). (3) Çömelme el IK'sı (CR_HA 0,7). (4) Duruş servosu çömelmede tam açık | `a_seg.py`: ön kol klipten 39-50° (sol), el 35-40°; görüntü c0 (kollar yana açık, bilekler kırık) | Çömelme GASP Relaxed'e alındı (hız 165/150/140); VC_* sıfırlandı; CR_HA 0; çömelmede servo 0 (PS_CrouchK) | Üst kol 2-5°, ön kol 2,5-8,6°, el 4-7°; görüntü c5 (kollar doğal sarkıyor); çömel-kalk-koş zinciri sonunda ayakta, yürür modda | UT Sneak "gizlenme" stili olarak duruyor, bir oyun durumuna bağlı değil |
| Hareketlerden sonra normal hareketin bozulması | Bölge bitişinin sıfırlamadığı durumlar (düşme modu + iniş klibi, kapsül bedenin altında değil) ve test sırasında gördüğüm: önceki bölge meşgulken girdinin kilitli kalması | `a_reg.py` END satırı; `lab_test2.json` | Bitiş sözleşmesi: mod, çarpışma, girdi kilidi, montaj, kapsül, çömelme, kamera türü, bölge bayrakları tek olayda (ZFinish); bölge girişinde UnCrouch | Uzun zincir (yürü→çömel→kalk→koş→zıpla→in→depar→kay→kalk) temiz bitti | Ev haritasında uzun parkur koşturulmadı |
| Ellerin duruşu hemen her harekette sorunlu | Tek bir neden yok; üç sahip: (1) FK kol aktarımı + dar omuz (sabit 7-8 cm), (2) duruş servosu (bekleme: üst kol 20°, ön kol 23-29°, köprücük 13°), (3) duruma özel katmanlar (çömelme sabitleri, çömelme el IK'sı, gevşek-düz parmak katmanı hız 0'da tam açık → merdivende kavrama yerine açık parmak) | `a_hand.py`, `a_seg.py` durum tablosu | Traversal, hava, çömelme ve hareket halinde eller klipten; temasta sürücü ele IK. Beklemede servo A/B ile sınandı ve **korundu** (kapalıyken gövde geriye yatıyor, baş arkaya düşüyor) | Yürüyüş/koşu: segment hatası 2-11°; çömelme 2-9°; tırmanış el hatası 1-5 cm | İnişte görünen el sürücüden 20-50 cm sapıyor (iniş gövde yumuşatma katmanı LD; dokunulmadı) |
| Kendi yürüyüşümüzün kalça salınımı azaltılmıştı | Girl denemesindeki azaltma, geri alırken kendi yürüyüş döngümüze de uygulanmıştı (SphN_Walk_Loop_F_Sway) | CHANGELOG 2026-12-01 | Yürüyüş döngüsü özgün `PSD_Sph_N_Walk_F_Loops` veritabanına döndü; FM_Drop/FM_Shift kapalı kaldı | Pelvis yanal salınım 8,8 cm, görünen = sürücü (eklenen yapay salınım yok) | — |
| Fare tuşuyla hazır zincir başlatma | Deneme yöntemi | — | Bölgelere doğal giriş: (1) hedefe doğru hareket ederken Space / pad A (çit, engel, pencere, koşarak tırmanış: 31 bölge), (2) yüzeye doğru 0,2 sn ileri girdi (merdiven, duvar, direk, dar geçit, denge: 13 bölge), (3) havada yakalama (2 bölge). Asılı/tırmanırken hareket artık karakterin ham hareket girdisinden (kamera yönlü, klavye + gamepad). Fare tuşu / pad X yedek olarak duruyor; kapı, yardım alma, takla gibi bilinçli eylemler onda kaldı | Ölçüm: koşarken Space ile çit (263 cm) ve pencere (905 cm); duvara yürüyünce tırmanış tepe 380 cm; merdivene yürüyüp ileri basılı tutunca tepeye çıkış | Bunlar yerleştirilmiş traversal işaretleridir; serbest geometri algılama yalnızca mevcut vault / 170 cm tırmanma / 100 cm basamak için var (bu turda yeniden test edilmedi) |
| Kamera yönetmeni uygulanmamıştı | — | — | `AC_Sph_Camera` içinde yönetmen v1: çömelme/hava durum ağırlıkları, iniş yayı (sarsıntısız), bakış girdisine yol veren hareket yönü önderliği, traversal türüne göre kadraj (merdiven, duvar, asılma, vault, akrobasi, eşli), Reduce Motion ölçeği, ana anahtar | Çömelmede mesafe 167 → 152 cm; havada +16 cm; merdivende 223 cm, ortalanmış ve yükseltilmiş; kare başı dönme ≤ 0,11° (kamera kendi başına dönmüyor) | Bölüm 4 |

## 2. Kesin cevaplar

1. **Genel anatomik bozulmaların kaynağı:** iskelet değil. İki ortak neden: (a) kliplerin kök sözleşmesi (yerinde oynayan kliplerde gömülü hareket; zincirlenen kliplerde farklı kök tabanı; aralarda montajsız kare), (b) başka klipler için yazılmış düzeltme katmanlarının yeni kliplerin üstünde de çalışması.
2. **Ortak iskelet/retarget sorunu:** kemik eşlemesi ve sağ/sol simetri doğru (el sapması sol (−4,2; 7,1; 11,6), sağ (4,5; 7,5; 11,8) cm: ayna simetrik). Yapısal olan oran farkı: görünen beden omuzları 10,5 cm dar, uylukları 5,4 cm uzun, pelvisi 4,5 cm yüksek; kollar FK aktarıldığı için her temas pozunda el 12-14 cm kaçıyor. Çözüm temas durumlarında tek sahipli el IK'sı.
3. **Animasyonu bozan kendi sistemlerimiz:** duruş servosu (traversal, hava ve çömelmede), çömelme poz sabitleri VC_*, çömelme el IK'sı, gevşek parmak katmanı (traversal'da), eski bölge oynatıcısının zamanlaması.
4. **Core Motion:** bozulmanın kaynağı değil. Bekleme veritabanı Core Motion (`PSD_CM_Idles`); bekleme A/B'sinde servo açıkken duruş daha iyi. Core Motion lokomosyonu yeniden açılmadı.
5. **Kapatılan sistemler:** aşağıdaki bölüm 3.
6. **Ellerin gerçek nedeni:** yukarıdaki üç sahip (FK + oran farkı, duruş servosu, duruma özel katmanlar).
7. **EnviroSense MetaHuman'da çalışıyor mu:** **Hayır, yapılmadı.** Paketin el IK AnimBlueprint'leri demo manken iskeletine bağlı. Önerilen yol kayıt defterine yazıldı: EnviroSense'i sürücü iskelette çalıştırıp görünen eli mevcut IK sahibiyle sürücü ele bağlamak (bu turda TZ_W ile kanıtlanan yöntem). Duvara dokunma şimdilik karakterin kendi iz sürme sistemiyle (EN_*) çalışıyor.
8. **Merdiven ve tırmanışlarda dört uzuv:** evet; klip dört uzvu çapraz çiftlerle oynatıyor, oyundaki sürücü pozu klibe ≤ 2 cm uyuyor, görünen eller sürücüye 1-5 cm, ayaklar 1-2 cm.
9. **Çevresel temaslar:** laboratuvarda geometri artık klibin el/ayak temaslarına göre (merdiven basamakları, duvar yüzü, kenar, direk). Kutu düzeyinde kemik-yüzey kontrolü; mesh penetrasyonu ölçülmedi. Birleştirilmiş bazı zincirlerde (aşağıda) temas doğrulanmadı.
10. **Zıplama:** evet (tepe 42-48 cm, doğru aile, ileri atlayış).
11. **Çömelme ve traversal sonrası durumlar:** evet (teknik ölçüm).
12. **Girl denemesine özel kalça azaltması:** evet, kendi yürüyüşümüzden kaldırıldı.
13. **Doğal oyuncu girdileri:** 46 bölgede evet (işaretli noktalarda); serbest geometri algılama kapsamı genişletilmedi.
14. **Black Eye'ın uygulanan özellikleri:** yalnızca sarsıntı varlıkları (önceden). Black Eye Camera Manager benimsenmedi (önceki kaynak incelemesindeki engeller geçerli; bu turda çalışma zamanında yeniden sınanmadı). Yönetmen `AC_Sph_Camera` içinde yazıldı.
15. **Uzun oynanışta tutarlılık:** laboratuvar haritasında 72 bölge + birleşik lokomosyon zinciri temiz. Ev haritasında uzun parkur, 30/60/120 FPS (yeni oynatıcıyla) ve paketlenmiş oyun **test edilmedi**.

## 3. Kapatılan / değiştirilen özel sistemler

| Sistem | Bozduğu davranış | Durum | Geri açmadan önce |
|---|---|---|---|
| Duruş servosu (VI_* 10 kanal) — havada, çömelmede, traversal montajında | Klibin üstüne gövde +5-10°, kol 12-20°, ön kol 20-30° ekliyordu | Bu durumlarda 0; **beklemede açık** (A/B ile faydalı) | `a_seg.py` ile ilgili durumda segment hatası ≤ 10° |
| Çömelme poz sabitleri VC_* (beden ABP) | Çömelmede kol/ön kol/omurga sabit ofset | Sıfırlandı | Yeni çömelme klibiyle A/B görüntü |
| Çömelme el IK'sı (CR_HA) | Sol ön kol klipten 39-50° | 0 | El–uyluk mesafesi ölçümü |
| Gevşek/kavrama parmak katmanı — traversal'da | Merdivende kavrama yerine açık parmak | Traversal'da 0 | — |
| Yürüyüş salınım kopyası (N2) | Kendi yürüyüşümüzü kısıtlıyordu | Kullanım dışı | Kullanıcı isteği |
| UT zıplama / UT Sneak — sıradan zıplama/çömelme için | Yanlış aile | GASP'a dönüldü; UT klipleri akrobasi/gizlenme için duruyor | Ayrı yetenek olarak bağlanınca |

"Bu sistemlerin yukarıdaki davranışları karakteri bozuyordu. Kök neden, başka klipler için ayarlanmış olmaları ve kaynak klibin üstüne durum
ayırt etmeden eklenmeleri olduğu için ilgili durumlarda devre dışı bıraktım. Şu anda karakter bu durumlarda kaynak animasyonla çalışıyor. Bu
özellikler ileride ayrı ve güvenli bir çalışmada yeniden ele alınabilir."

Korunanlar: fiziksel tökezleme/çarpma tepkileri (FL/CT), iniş gövde yumuşatma (LD), hava-bacak katmanı, bekleme servosu, momentum sistemi
(AC_Sph_Motion) — bunlara dokunulmadı.

## 4. Açık kalanlar

- **EnviroSense entegrasyonu yapılmadı.**
- **Kamera:** durum başına profil veri varlığı, Black Eye geçiş listeleri / çekim kameraları, korku-gizlenme ve keskin dönüş durumları, lens/psikolojik katman genişletmesi, ev haritasında kalibrasyon (merdiven kadrajı ayakları kesiyor) yapılmadı.
- **Poz farkı olan birleştirilmiş zincirler** (paketin kendi sırası değil, benim birleştirdiklerim; geçiş harmanla örtülüyor): DropDownToClimb→BracedHang_Loop (64 cm), BracedHang_Struggle_Loop→Mantle (56), duvar tutunma→CliffTop (53), Window_BreakGlass→BustThrough (47), Freehang zinciri (37-38). Bunlar yeniden kurulmalı.
- **Fiziksel düşme kararı** yeniden değerlendirilmedi (FL_LandV −5000 duruyor: yüksek düşüşlerde hazır ağır iniş klipleri).
- İnişte görünen el sapması (LD katmanı), direk tırmanışında el hatası 16 cm (ayrı koşuda doğrulanmadı), braced hang üst çıkışı ayrı koşuda doğrulanmadı.
- Serbest geometri algılama (vault/170/100) bu turda yeniden test edilmedi; ev haritası, 30/60/120 FPS (yeni oynatıcı), paketlenmiş oyun test edilmedi.

## 5. Kalıcı kayıtlar

- `registry/motion-intake-standard.md`: her yeni klip/hareket ailesi için zorunlu doğrulama standardı (kök sözleşmesi, aile uygunluğu, temas, katman sahipliği, çıkış temizliği, regresyon bataryası). Proje talimatlarına (CLAUDE.md) bağlandı.
- `registry/CHANGELOG.md`, `registry/capability-map.md`, `registry/registry.json` (UT, PAS2, EnviroSense kayıtları), `camera/organic-camera-director.md` (uygulanan durum tablosu).
- Araçlar: `tools/anatomy/`. Veriler: `data/anatomy/`. Görseller: `media/anatomy_*.png`.
- Kayıtlar kapılı çalıştırıcıyla yapıldı (manifestler z05a…z07, p01tz, p02jump, p03crouch, p03b, vczero, capnorm, labrefit, labtrig, labcam, cam26). Depoya asset dosyası gitmedi.
