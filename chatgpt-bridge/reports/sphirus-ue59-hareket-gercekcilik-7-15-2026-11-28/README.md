# SPHIRUS UE 5.9 — Beden, duruş ve hareket: tur 7–15 (2026-11-26 → 2026-11-28)

Başlangıç: tur 6 raporu (commit fa4228f, `sphirus-ue59-hareket-gercekcilik-6-2026-11-26`). Bitiş: kayıt **p17save56**.
Oyuncu: `BP_HybridA_Player` (sürücü UEFN mankeni + görünen MetaHuman beden `Manny`, ABP `ABP_Sph_Body_GASP`). Test haritası `L_Sph_MoveTest`.

**Bu raporda hiçbir madde kullanıcı tarafından kabul edilmiş değildir (USER_ACCEPTED yok).** PASS'ler teknik doğrulamadır: kaydedilmiş sürüm, editör yeniden açıldıktan sonra kayıtlı test çekimleri ve ölçümler. Görsel ve oyun hissi onayı, kullanıcının oynamasına bağlıdır.

## Son durum (p17save56, yeniden açma sonrası)
- Logda "Accessed None" hatası: 0.
- Kullanıcı kayıt dosyası değişmedi: `SFSaveSlot.sav` sha1 `10201b8b41b7`.
- Varsayılan değerler `scripts/c_p7_defaults.py` ile BP CDO'ya yazılıyor; listede sonra gelen değer öncekini geçersiz kılar.
- Ham doğrulama çıktısı: `data/ver56_son_dogrulama.txt`.

## Özet tablo

| Konu | Durum |
|---|---|
| Beden oranları (B39 → B127) | Teknik olarak yapıldı. Omuz üstü / boyun dibi yapılmadı (yüz mesh'i sınırı). |
| Kadın bekleme duruşu, öne eğiklik, eller ve parmaklar | PASS |
| Kadınsı yürüyüş ve koşu (kalça salınımı, dar adım) | PASS |
| Ellerin kalçaya girmesi | Büyük ölçüde düzeldi. Kalan temaslar 1–2 cm parmak ucu sıyırması. |
| Dönüşlerde görünen beden sıçraması | PASS: baş 12.2 → 4.7, ayak 18.7 → 13.1 |
| Kamerada "sağa eğik" görünme | Azaldı: ekranda +2.5..3.5° → +1.3..1.9° |
| Duvara tırmanma tetiklenmesi ve zıplama tamponu | PASS |
| Serbest asılma (ayaklar ayrık, dizler duvar dışında) | PASS |
| Engel aşarken içinden geçme ve geri sıçrama | PASS (100 cm: içinden geçme 0, geri sıçrama 0) |
| Kol "jelibon" hissi | PASS (duruş sarsıntısı sürücünün 1.9× → ~1.1×) |
| Avuç yönü | KISMİ: yürüyüş ve beklemede düzeldi; deparda sol avuç ~28° önde |
| Bırakınca duruş süresi | PASS: depar 1.09 → 1.35 s, koşu 0.65 → 0.92 s |
| Yürüyüşten koşuya ivmelenme | KISMİ: ~0.9 → 0.77 s, az değişti |
| İnişte belin ~90° bükülmesi | KISMİ: görünen tepe 40° → 38° (sürücü klibi 76°) |
| Koşu → depar giriş sıçraması | AÇIK: Python'dan düzeltilemiyor |

## Tur 7–12: beden, duruş ve kadınsı hareket (2026-11-26 akşam → 2026-11-27)

### Beden (B39 → B127)
Referans A-pose sayfasıyla aynı boya ölçeklenmiş üst üste koyma (overlay) ölçümü yapıldı. Her yükseklikte genişlik ve derinlik farkı ölçülüp şekil alanlarıyla düzeltildi. Çıplak kil görüntüleri bu rapora konmadı.

- **B39:** önden genişlikler ±0.7 cm, yandan derinlikler çoğunlukla ±1 cm içinde. Kalça 102 cm, bel 69 cm. Koltuk altı kaynaşması ve omuz çöküntüsü giderildi.
- **B60 / B66 (bacaklar):**

  | Bölge | Önce | Sonra | Referans |
  |---|---|---|---|
  | Uyluk derinliği | 14.4–17.4 cm | 15.6–18.4 cm | 15.2–18.3 cm |
  | Diz genişliği | 10.6 cm | 11.0 cm | 11.3 cm |
  | Baldır genişliği | 10.6–11.2 cm | 11.2–11.7 cm | 11.6–11.7 cm |

- **B99 → B103 (kullanıcının seçimi) → B109:**
  - Ölçüm aracındaki boy hatası düzeltildi: "A-POSE" başlığı boyun tepesi sanılıyordu, boy %4.6 uzun ölçülüyordu.
  - Göğüs küçültmesi göğsün üst/iç kısmına ulaşmıyordu; düzeltildi, uç noktası ref'ten +0.3–0.9 cm.
  - Karın hattı neredeyse dikey hâle getirildi; sırt ~0.5 cm dolgunlaştırıldı.
  - Boyundan inen üst göğüs 0.4–0.9 cm geri alındı.
- **B117 → B127:**
  - Üst kol derinliği 8.3 → 9.3 cm.
  - Diz genişliği 10.8 → 11.1 cm.
  - Kalça-bel-sırt kıvrımı yumuşatıldı: eğrilik 0.54 → 0.31 (referans 0.27).
  - Bel yanlarında fazlalık yok: en fazla +0.3–0.5 cm.
- **Sınırlar:**
  - Omuz üstü ve boyun dibi MetaHuman yüz mesh'ine ait. n3–n5 denemeleri kullanıcı tarafından beğenilmedi ve yüz mesh'i orijinaline döndürüldü. Trapez hattında ~3 cm fark kaldı.
  - Kas ayrım çizgileri tek 2B referanstan aktarılamıyor.
- **Geri dönüş:** her gövde bir anahtarla bir öncekine dönebiliyor (`B127_OFF` → B125 vb.).

### Duruş
- **Bekleme klibi:** erkek GASP bekleme klibi yerine Core Motion kadın bekleme klipleri kullanılıyor. Ağırlık bir bacakta, bilekler arası ~30 → 17–24 cm.
- **Öne eğiklik:** kadın klibi gövdeyi 6.5° öne eğiyordu. Beklemede pelvisten 6° geri döndürme ve ayak kaydırması 2.5 cm ile gövde eğimi ~1°'ye indi. Pelvis, göğüs ve baş bilek üstünde dikey hatta.
- **Etrafa bakarken kolların açılması:** herhangi bir montaj başlayınca kol düzeltme katmanı kapanıyordu. Bekleme varyasyonları bu kuraldan çıkarıldı; kol açısı 22–32° → 2–16°.
- **Omuzlar:** genişlik 28 → 25.5 cm. Köprücük kemiği indirildi (PS_ShL 6.5 → 4.0).
- **Dirsek ve eller:**
  - Dirsek beklemede 6° (kilitli) → ~15° bükülü.
  - Kol açıklığı 9 → 7.5°.
  - Eller gevşek: kıvrım işaret parmağından serçe parmağa artıyor.
- **Parmaklar:** EnviroSense açık ve kavrama pozları karakterin kendi iskeletinde, yalnızca bükülme ekseninde yeniden kuruldu; parmaklardaki yamukluk giderildi. Hızlandıkça el yumruğa kapanıyor.

### Kadınsı yürüyüş ve koşu
- **Kalça salınımı:** adım fazına bağlı; havadaki bacak tarafı ~5° düşüyor.
- **Adım çizgisi:** yürüyüşte ayaklar arası en dar mesafe 10.5 → 5.5 cm.
- **Koşuda kollar:** gövdeye yakın, açı 22–24° → 15.7–16.5°.
- **Koşuda boyun:** gövde eğimini izliyor (6.9° → 20.5°). Görsel: `evidence/r12_kosu_boyun_once_sonra.jpg`.
- **Gözlem tulumu:** gri, kolsuz, gövdeden türetilmiş bir tulum eklendi. Kalıcı kıyafet değil.

## Tur 13 (2026-11-27 gece)
- **Ellerin kalçaya girmesi:**
  - Ölçüm, pozlanmış mesh üzerinde gerçek temasla yapıldı (`scripts/skinclear.py`). Önce yürüyüşte karelerin ~%30'unda, tempoluda %17–36'sında, beklemede %80–100'ünde el 1.7–2.2 cm içerideydi.
  - Neden: kol servosu ~1 s'de açılıyordu; 0.2 s'lik temasa yetişemiyordu.
  - Çözüm: hıza bağlı üst kol dış rotasyonu (`m_catw13`, `m_twff13`) ve küçük bir emniyet servosu.
  - Sonuç: yürüyüş %0–6, tempolu %0–14, koşu %5–8, bekleme %17.
- **Dönüş sıçraması:**
  - GASP, kapsülü PreCMCTick'te 1 karede 90° çeviriyor. Görünen MetaHuman sürücüden tam 1 kare geride olduğu için o kare sıçrıyordu.
  - `m_rotrate13b` kapsülü yerde 900°/s ile döndürüyor.
- **Kamera eğimi:** HeadX 0.34 → 0.40 (`c_cam13`).
- **Zıplama:** kolları başın üstüne kaldıran Core Motion montajı kapatıldı; GASP zıplama ve iniş klipleri oynuyor.
- **Kenar tırmanma:**
  - Kullanıcı iki kolla kalkışı reddetti. Yerine bacağını kenara atıp çapraz çıkış geldi (`m_mclimb13`, AAMS Vault_MantleClimb).
  - Kenar el IK'sı: avuçlar kenar üstünde, hata 11.6 → 2.2 cm.
- **Kritik bulgu (ik_foot):** sürücü ABP'si montajdan sonra LegIK'yi ik_foot kemiklerine çekiyor. Retarget edilen klipler sabit ik_foot taşıdığı için tüm tutunma kliplerinde iki ayak yan yana kilitliydi. `w_ikfoot13` ile ik_foot = foot pişirildi.
- **Yeni hareketler (p17save45):**
  - kenarda yana ilerleme;
  - asılıyken bacak atarak çıkış;
  - kenarda çömelince arkasını dönüp sarkma;
  - diz hizası engele elini dayayıp adımla çıkma.
- **Koşu kol salınımı:** GASP koşu klibinde el hep göğsün önündeydi (+34 / −2 cm). Salınım katmanından sonra tempolu +33 / −17 cm, koşu +43 / −29 cm. Bu katman tur 15'te "jelibon" kaynağı olarak kapatıldı; aşağıya bakın. Görsel: `evidence/r13_kosu_kol_salinimi.jpg`.

## Tur 14 (2026-11-28 sabah)
- **Duvar tırmanma tetiklemesi (`m_travtry14`, `m_travtry14b`):**
  - Traversal kontrolü `GR_TravTry` olayına taşındı.
  - Hıza göre pencere: 0..450 cm/s hız → 130..380 cm.
  - Kapsül taraması 600 cm'ye kadar bakıyor.
  - Zıplama tamponu: erken basılan zıplama, duvar bu hızla 0.9 s içinde pencereye girecekse bekletilip tırmanmaya dönüşüyor.
- **Koşarak gelince:** GASP koşu tırmanması oynuyor; ayak duvara basıyor, uzanıyor, diz yukarı. Görsel: `evidence/r14_duvar_230cm_kosarak_tirmanma.jpg`.
- **Eski kenara el çekilmesi:** TR_Fail yere indikten 0.25 s sonra sıfırlanıyor; eller artık eski kenara çekilmiyor.
- **Kollar:**

  | Ölçüm | Önce | Sonra |
  |---|---|---|
  | Depar sol kol açıklığı | 28.5° | 22° |
  | Dirseğin omuz üstüne kalkması | +6.5 cm | −2.4 cm |

## Tur 15 (2026-11-28, p17save56)

### Asılma
- **Kök neden:** AAMS "braced" asılma pozu bir kurbağa pozu: dizler duvara açık, ayaklar birleşik. Retarget ayakları 0 cm'ye kapatmıştı.
- **Klipler:** FreeHang klipleri retarget edildi (`w_freehang15`, kök hareketi ve ik_foot pişirildi).
- **El IK:** her asılmada el üst yüzeyde (`m_freehang15`).
- **Kapsül oturtma:** kapsül asılırken duvara doğru oturuyor (`m_hangsettle15`).
- **Sonuç (300 cm duvar):**
  - Avuçlar kenar hizasında.
  - Dizler duvardan 21–27 cm dışarıda, ayaklar ayrık.
  - Üste çıkış tamam.
- Görsel: `evidence/r15_serbest_asilma_yana_ilerleme.jpg` (üst sıra asılma, alt sıra yana ilerleme ve çıkış).

### Engel aşma
- **Kök neden:**
  - GASP traversal klipleri kenardan 441 / 389 / 391 cm önce başlıyor (hurdle / mantle / climb). Bizim kontrol bunları hep t=0'dan oynatıyordu.
  - 166 cm'den basınca kapsül kutunun içinden geçip 150 cm geri sıçrıyordu.
- **Düzeltme (`m_travstart15`):** başlangıç zamanı clamp((R0 − mesafe) / kök hızı).
- **Sonuç:**
  - 70 / 100 / 125 cm engelde geri sıçrama 0.
  - 100 cm'de içinden geçme 0 (önce kalça 13 cm, bacak 19 cm içerideydi).
  - 125 cm'de 3 cm ayak ucu kaldı.
- Görsel: `evidence/r15_engel_100cm_kosarak.jpg`.

### Kollar ve avuçlar
- **Jelibon hissi:** tur 13'teki koşu salınım katmanı kapatıldı (AS_K / AS_N / AS_KS 0). Duruşlarda sarsıntı oranı sürücünün 1.6–1.9× → 0.86–1.28× (`scripts/jelly15.py`).
- **Depar el hızı:** sol / sağ 450 / 443 (dengeli).
- **Avuçlar:** ön kol dönüşü eklendi (`m_palmroll15`, PR_L 25 / PR_R 32).

  | Durum | Sol | Sağ |
  |---|---|---|
  | Bekleme | −10° (geriye) | +10° (öne) |
  | Yürüyüş | −13° | −18° |
  | Depar | +28° (öne) | — |

  Depar sol avucu KISMİ.
- **Alt kolların dışa açılması (yürüyüş):** sol / sağ 11° / 7° (sürücü 8° / 9°).
- **Bekleme geçişi:** sol el sürücüden ~3 cm daha açık (KISMİ).
- **Yorgunluk:** omuz çökmesi, nefes ve efor genliği ~%40 azaltıldı. Görsel olarak doğrulanmadı.

### Duruş, durma ve ivmelenme
- **Durunca boyun:** gövde geriye yaslanıp baş öne çıkıyordu. PS_B2 / B3 / B4 ile bekleme −6° → −1°, durma sonrası −4° → −2°. Görsel: `evidence/r15_yurudur_boyun.jpg`.
- **Bırakınca durma:** CS_Dec 340, CS_K 0.3. Depar 1.09 s / 342 cm → 1.35 s / 472 cm; koşu 0.65 → 0.92 s.
- **Hızlanma:** GaitUpAcc 0.30 (`c_acm15`). Yürüyüş→koşu 0.77 s, koşu→depar 0.83 s (KISMİ). Başlangıçlar klip hızına eşlendiği için ivme ayarı az etkili.

### İniş
- Kaynak GASP Land_Run / Sprint_Light klipleri: gövdeyi 75–76° öne büküyor.
- `m_landcap15` görünen gövdede sınır uyguluyor: tepe 40 → 38° (KISMİ).
- Daha güçlü ayar (LD_S −3) 33° verdi ama gövde geri sekti; bu yüzden kullanılmadı. Gerçek çözüm muhtemelen başka bir iniş klibi.
- Görsel: `evidence/r15_zipla_inis.jpg`.

## Açık / bilinen sorunlar
- Koşu → depar giriş sıçraması. Kaynak hazır geçiş klibi; PoseSearch veritabanı Python'dan düzenlenemiyor.
- İnişte bel bükülmesi.
- Yürüyüşten koşuya geçişin aniliği.
- Depar sol avucu.
- Bekleme geçişinde sol el ~3 cm açık.
- Asılıyken klip geçişlerinde eller ~0.15 s kenardan aşağı kayıp geri geliyor.
- Yürüyerek engel aşmada başlangıç sabitleri koşu klibine göre ayarlı.
- Omuz üstü / boyun dibi formu (yüz mesh'i sınırı).
- Gözlem tulumunun göğüs/koltuk altı kaplamasında gri/ten yamalar (kalıcı kıyafet değil).
- Editör tur 13'te bellek yetersizliğinden bir kez çöktü: C: diski %98 dolu. Kaydedilmiş iş kaybolmadı.

## Kanıt kuralları
- Kareler, kaydedilmiş sürümle yapılmış sabit adımlı (33 ms) test kayıtlarından alındı. Bunlar FPS ölçümü değildir.
- Test videoları bu rapora konmadı: bazı kayıtlarda kıyafet geçişinde gövde bir an kıyafetsiz görünüyor. Yalnızca tek tek kontrol edilmiş kare tabloları eklendi.
- Çıplak gövde kili, referans fotoğrafları ve yakın beden çekimleri yayınlanmadı.

## Klasör
- `evidence/`: kare tabloları (dosya adındaki `rNN` turu gösterir).
- `scripts/`: bu turların MCP / editör betikleri ve ölçüm araçları. MCP betikleri bellekte düzenler; kayıt `w_save13.py` ile yapılır.
- `data/`: son yeniden açma doğrulaması.
