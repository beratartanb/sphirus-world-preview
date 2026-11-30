# SPHIRUS UE 5.9 — Tur 25: açık kalan ve yapılmayan işler (2026-11-30)

**Kapsam:** [Tur 24 raporundan](https://github.com/beratartanb/sphirus-world-preview/tree/main/chatgpt-bridge/reports/sphirus-ue59-tur24-hareket-ogrenme-2026-11-30) (commit 6731046) bu yana yapılanlar.

**Kayıt:**
- Son kayıt **p25save97**. Ara kayıtlar p24save95 … p25save97 ve PA/override işleri, hepsi `job9` geçitli koşucusuyla, yedek alınarak.
- `SFSaveSlot.sav` değişmedi.

**Durum:**
- **Kullanıcı kabulü yok.** Videolar script ile oynatıldı, insan oynamadı.
- Hepsinde opak normal kıyafet var (`GR_Outfit 6`).

## Sonuçlar

| Açık iş | Bulgu | Değişiklik | Durum |
|---|---|---|---|
| Fiziksel düşüşte ters diz/dirsek | Önceki "%16–25 ters diz" **ölçüm hatasıymış**: body20 aktörün ileri yönüne göre ölçüyor; yerde yatan ve kalkan bedende anlamsız. Yeni ölçüm (`jointq25.py`) kemik dönüşlerinden, normal yürüyüşte kalibre edilen menteşe eksenine göre işaretli bükülmeyi hesaplıyor | Proje kopyası `PA_Sph_UEFN_Mannequin` iki menteşe yönüyle denendi. Satıcı PA'sı daha iyi çıktı; sürücü yeniden satıcı PA'sına bağlandı | Teknik test. 4 m düşüş: diz %0.5 (yalnız kalkışta), dirsek %3–5, en fazla 9–12°. Takılma: 0. Değişiklik gerekmedi |
| Tutunurken eller duvarda | Eski 17 cm değeri, artık engellenen dururken duvar adımı rotasındandı. Koşarak tırmanışta asıl sorun: duvar adımından **önceki** uçuşta zıplama klibi bacakları 43–47 cm duvara sokuyordu | Duvar adımı ayak duvara değdiği anda (`WR_DMax 115`, `WR_VzMin 400`). Duvar koruması uçuşta da açık (`m_r25a`, `WG_FallD 140`) | Teknik test: duvara giren karelerin oranı %6.5 → %2.0; ayak 46 → 3 cm. Yakalama anında sağ el ~0.1 s, 18 cm içeride (açık) |
| Duvar adımı zıplama koşulu | Kısa düşen zıplamadan sonra çarpışma da duvar adımı tetikliyordu | `JumpCurrentCount > 0` ve `WR_VMin 120` | Teknik test: dururken 360 cm duvar reddediliyor; koşarak 300 cm duvarda tırmanış var |
| Black Eye ile duruma göre kamera | Tek sahip `AC_Sph_Camera`: kol uzunluğu, ofset ve FOV'u o yazıyor. Hız, depar, dar alan, zıplama, etkileşim ve rezonans durumları zaten var; Black Eye yalnız sarsıntı için kullanılıyor. **Tırmanış/tutunma durumu eksikti** | Tırmanış kadrajı (`m_cam25` + `c_cam25`): Flying modunda kol +70 cm, yükseklik +40 cm, yumuşak geçiş; ReduceMotion'da yarıya iner | Uygulandı + görsel kontrol: `evidence/camera_hang_frame.png`'de eller, kenar, üst yüzey ve beden kadrajda. Yeni bir Black Eye sınıfı eklenmedi |
| EnviroSense | Demo harita ve demo karakter: UE 5.9 PIE'de ~30 s çökme ve hata yok. Paketin el IK AnimBP'leri (`ABP_DT_HandIK_L/R`) UE5 manken iskeletine göre yapılmış | MetaHuman'a entegre edilmedi | **NOT_TESTED** (MetaHuman ve oyun kombinasyonu). Yan dokunuş kendi sistemimizle |
| 90–120 s birleşik parkur | — | `videos/d2025course3_small.mp4`: 96 s, oyun kamerası, değişken FPS, test zemininde kesintisiz | Teknik test: görünen/sürücü ayak ivmesi 1.1–1.2×, plant başına kayma 4.7 cm, kalça kesişmesi %3.6 (p50 1.3 cm), ters diz/dirsek %0–0.2 |
| FPS / performans | Editör PIE, test haritası, karakter boşta (`GetFrameTimings`) | — | Kare 41.7 ms (24 fps sınırı; editör arka planda kısılıyor olabilir), GameThread 19.2 ms (p95 21.7), GPU 15.1 ms. 30/60/120 FPS hedefleri, paketlenmiş oyun ve animasyon maliyetinin ayrıştırılması: **NOT_TESTED** |

**Tuzak:**
- Test zemini x ≈ 10 000'de bitiyor; ilk iki uzun parkur bu yüzden haritadan düştü.
- Kamera karakterin arkasına toplandığı için W+A tutmak karakteri döndürmüyor. Geri dönüş için S (geri yürüme) kullanıldı.

## Hâlâ açık

- Yakalama anında yaklaşık 0.1 s, el 18 cm duvarın içinde: tutunma el IK'sı `LG_PullT`'den önce devreye girmiyor.
- Çömelme: kalça kesişmesi %5.8. Kalanı kaynak kliplerden geliyor.
- EnviroSense'in MetaHuman iskeletine taşınması.
- Paketlenmiş oyun performansı ve 30/60/120 FPS testleri.
- Tırmanış taşımasının root motion ve Motion Warping'e geçirilmesi; efor modeli.
