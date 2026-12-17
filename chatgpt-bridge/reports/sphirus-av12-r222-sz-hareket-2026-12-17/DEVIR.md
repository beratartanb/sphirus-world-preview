# R222 SZ · Video dizini ve teknik devir

[İnceleme raporu](README.md) · [Görseller](GORSELLER.md) · [Kabul tablosu](SZ_Kabul.csv) · [Video süreleri ve SHA-256](recordings.csv)

## Kayıtlar

GitHub oynatıcı göstermiyorsa ilgili MP4 sayfasında **Download raw file** seçeneğiyle dosyayı açabilirsiniz. Kayıtlar 1152 × 720 çözünürlükte. Zaman damgaları korundu. Görüntü örnekleme sıklığı motor performansını tek başına göstermez. Oyun zamanıyla video zamanı özellikle uzun aralıklardan sonra ayrışabilir.

| Video | İnceleme | Kare | Süre (sn) | En uzun aralık (ms) | 100 ms üstü |
|---|---|---:|---:|---:|---:|
| [NZControl](NZControl.mp4) | Kontrol · çömelme öncesi hatalı kayma | 538 | 17,90 | 43,63 | 0 |
| [NZSZFloor](NZSZFloor.mp4) | SZ · aynı çömelme girdisi | 536 | 17,88 | 101,05 | 1 |
| [NZSZRun](NZSZRun.mp4) | Koşu, dönüş ve fren | 748 | 24,92 | 70,68 | 0 |
| [VerifySZA](VerifySZA.mp4) | Yürüyüşten duruşa · son temas solda | 687 | 22,86 | 41,25 | 0 |
| [VerifySZB](VerifySZB.mp4) | Yürüyüşten duruşa · son temas sağda | 687 | 22,87 | 35,91 | 0 |
| [VerifySZC](VerifySZC.mp4) | Yeniden açılış · A tekrarı | 687 | 22,87 | 36,00 | 0 |
| [VerifySZD](VerifySZD.mp4) | Yeniden açılış · B tekrarı | 687 | 22,87 | 40,10 | 0 |
| [NZSZIdle](NZSZIdle.mp4) | Önden bekleme | 537 | 17,87 | 37,57 | 0 |
| [NZSZProfile](NZSZProfile.mp4) | Profilden bekleme | 537 | 17,88 | 68,39 | 0 |
| [NZSZLift](NZSZLift.mp4) | Omuz ve kol kaldırma | 781 | 28,84 | 1693,92 | 2 |
| [NZSZLiftB](NZSZLiftB.mp4) | Kol kaldırma · ikinci açılış | 785 | 29,77 | 3306,26 | 2 |
| [NZSZLiftC](NZSZLiftC.mp4) | Kol kaldırma · doğrudan disk yazımı | 786 | 32,66 | 6174,28 | 4 |
| [NZSZEntry](NZSZEntry.mp4) | Duvara önden yaklaşma | 717 | 17,90 | 30,44 | 0 |
| [NZSZWall](NZSZWall.mp4) | Duvara yan yaklaşma ve elin ayrılması | 597 | 19,87 | 36,66 | 0 |
| [NZSZSteps](NZSZSteps.mp4) | Basamak ve kenar desteği | 538 | 17,90 | 48,60 | 0 |
| [NZSZLive](NZSZLive.mp4) | Oyuncu kamerası · çalışma anında değişen girdiler | 928 | 38,48 | 5323,69 | 3 |
| [NZSZ30](NZSZ30.mp4) | Rota · 30 kare/sn sınırı | 537 | 17,87 | 60,26 | 0 |
| [NZSZ40](NZSZ40.mp4) | Rota · 40 kare/sn sınırı | 717 | 17,90 | 33,74 | 0 |
| [NZSZ60](NZSZ60.mp4) | Rota · 60 kare/sn sınırı | 1007 | 22,32 | 4726,94 | 3 |
| [NZSZ60B](NZSZ60B.mp4) | Rota · 60 sınırı, ayrı oturum | 740 | 24,28 | 1557,35 | 17 |

## Oyuncu ve sürüm

UE 5.9 · 61469031 · L_Sph_MoveTest · BP_F219_Test_R219 · BP_GM_F219_Test_R219 · A215 / F219 / H215 · Wear48 · ML_R216

Yerel inceleme klasöründe `Open-R222-SZ.ps1 -CheckOnly` adayın açılış komutunu denetler. Varsayılan mod SZ, `-Mode Z3` önceki kontroldür. İki seçenek ayrı oturumlarda çalışır. İzole süreci kapatmak çalışma zamanındaki değişiklikleri geri alır. Kaynaklar ve çalıştırma araçları yerel projeye bağlıdır. Korunan 11 proje dosyası ve 19 aday dosyası yerel denetimde eşleşti. Üretim GameMode’u ve ortak GASP varlıkları değişmedi.

### Çömelme kararı

Girdi okunduktan sonra, hareket bileşeni işlemeye başlamadan önce normal çömelme kararı kontrol ediliyor. Aday yalnız zeminde ve henüz kaymaya geçmemiş oyuncuda, 230 cm/sn veya altındaki durumda devreye giriyor. Daha hızlı kayma yolu önceki OZ denemesinde ayrıca kontrol edildi. Kalıcı uyarlama incelenirse BP_HybridA_Player içindeki SphBeginCrouchInput ve SphReadHeldCrouch dikkate alınmalı. Aynı koruma iki kez uygulanmamalı.

### Ölçümlerin yorumu

- [Omuz açıları](sz_lift_angles.csv), [önceki uzanma ölçümleri](compare_reach.csv), [R221 eğrileri](../sphirus-av12-r221-z3-durus-2026-12-16/active_curves.csv), [katmanlar](sz_layers.csv), [koltuk altı denemeleri](sz_axilla.csv) ve [yüzey normalleri](sz_normals.csv).
- [Bekleme](sz_settle.csv), [sekiz fren](sz_brake_steps.csv) ve [dönüşte kol hareketinin aşamaları](sz_turn_stages.csv). Fren için hızın 4 cm/sn altına indiği an esas alındı. Taban 1,5 cm üstünden gelip en az üç örnek 0,75 cm veya altında kalırsa yeniden temas kaydedildi. running, main ve late sırasıyla başlangıçtan 0,04, 0,75 ve 1,40 sn sonrasına kadarki son teması gösterir. Küçük denge adımları nedeniyle sonuç değişebilir.
- [Önkol–gövde](sz_elbows.csv), [dirsek alternatifleri](sz_bvh.csv), [sol parmaklar](sz_fingers.csv), [sağ parmaklar](szr_fingers.csv), [uyluk desteği](sz_seat_results.csv), [aynı pozda yardımcılar](sz_comparison.csv) ve [oyun pozuyla eşleme](sz_matched.csv).
- [Basamak](sz_stairs.csv), [düşüş](sz_drop.csv), [Jolt düz zemin](NZSZFloor_JoltChecked.csv) ve [Jolt basamak](NZSZSteps_JoltChecked.csv). Son iki tabloda sırasıyla 1.072 ve 1.074 ayak örneği var.
- [Oyuncunun okuduğu girdiler](sz_live_actual.csv), [kayıt boşlukları](sz_gaps.csv), [ana kayıtlar](sz_runs_stats.csv). Arc süreleri yalnız ilgili animasyon düğümüne aittir. Ortanca, P95 ve en yüksek süre mikrosaniyedir. Kayıt aralıkları milisaniyedir.

### Açık engeller

Normal açılışta BpGeneratorUltimate içindeki UECPSteamRuntime modülünün sürüm bildirimi 60738873, motorun sürümü 61469031. İzole denemede bu eklenti kapalıydı. BP_MovementTransition_FromSlide ve BP_MovementTransition_ToSlide içinde Break Simulation Tick Params üzerindeki eski Moving Comps bağlantıları ayrıca derleme hatası veriyor. Normal oyun kabulü açık.

Sağ kol için retarget çıkışı ile Arc girişi arasındaki katkı, duvar için eşzamanlı giysi yüzeyi ve el hedefi birlikte değerlendirilmeli. ML eğitimi için yeni hedef yüzey, yüksek uzanma ve yük altında kavrama henüz doğrulanmadı. Omuz kayıtlarında disk yazımını değiştirmek zaman boşluklarını gidermedi. Bu boşlukların nedenini kesinleştirmek için motor ve kayıt izleri birlikte incelenmeli.

[Geçmiş deneyler](CALISMA.md) · [23 satırlık ayrıntılı kayıt](R222_Kabul.csv) · [Yayın dosyalarının SHA-256 değerleri](SHA256.txt)
