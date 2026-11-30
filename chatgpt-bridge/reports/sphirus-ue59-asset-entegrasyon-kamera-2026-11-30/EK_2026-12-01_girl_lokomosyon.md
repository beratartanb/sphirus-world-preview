# Ek (2026-12-01): Yürüyüş / koşu / sprint üretimde Girl Walk&Run

Kullanıcı yönlendirmesi: yürüyüş, koşu ve sprint Girl Walk&Run'dan alınsın; klip yavaşsa karakter yavaşlasın, kısaysa ona göre kurulsun,
paketin içermeyen diğer hareketler bunlara uydurulsun.

| Öğe | Önce | Şimdi |
|---|---|---|
| İleri yürüyüş döngüsü | PSD_Sph_N_Walk_F_Loops (M_Neutral_Walk_Loop_F, 200 cm/s klip) | PSD_Sph_G_Walk_F_Loops: SphG_Loco_Walk (Girl Walk_Cool, kalça salınımı B seviyesi) + GASP run→walk geçişleri |
| İleri koşu döngüsü | PSD_Sph_N_Run_F_Loops | PSD_Sph_G_Run_F_Loops: SphG_Loco_Run (Girl Run) |
| Sprint döngüsü | PSD_Relaxed_Stand_Sprint_Loops (eşlemesiz) | PSD_Sph_G_Sprint_F_Loops: SphG_Loco_Sprint (Girl Sprint) — yeni eşleme anahtarı |
| Piyon hızları (ileri/yan/geri) | Walk 180/170/150, Run 415/350/300, Sprint 585 | Walk 112/110/100, Run 396/340/290, Sprint 797 (kliplerin kök hızı) |
| Analog yürüyüş tabanı RcAnalogMin | 150 | 100 (yürüyüş hızının altında olmalı) |

Kısa klipler: Walk 1,33 s / Run 0,67 s / Sprint 0,53 s, birer tam döngü. Walk ve Run dikiş kalıntısı (en fazla 6 cm) döngüye yayılarak 0'a indirildi;
Sprint farkı tek karelik hareket içinde. Her biri loop = True, root motion + root lock, contact_l/r (hıza göre eşik), movedata_speed, enable_warping, Phase eğrileri.

Kök neden bulundu: piyon, tempo kademesine giriş/çıkışta kendi `GR_NormVals` / `GR_TempoVals` dizilerini ABP'nin `CM_Vals`'ine yazıyor; yalnızca ABP'yi
değiştirmek ilk tempo geçişinde eskiye dönüyordu. Üç dizi birlikte güncellendi. Önceden kalma tutarsızlık da düzeltildi: koşu duruşu (indeks 34) ABP'de
PSD_Sph_R_Run_Stops, piyonda Relaxed idi → piyon ABP ile eşitlendi.

Paketin içermediği hareketler (kendi sistemimizde kalan): yürüyüş/koşu başlangıçları (N starts), yürüyüş duruşu (R stops), pivotlar, yan ve geri
yürüyüş (Dense), tempo kademesi (Core Motion kadın jog), idle (CM idles). Bunlar yeni hızlara Motion Matching + mevcut hız/ivme ayarlarıyla geçiyor.

Yeni PIE doğrulaması (kaydedilmiş varsayılanlar, çalışma zamanı müdahalesi yok, W basılıyken Shift ve Ctrl eklendi):

| Bölüm | Hız cm/s | Seçilen DB | Ayak taban kayması p50 / p90 cm/s |
|---|---|---|---|
| Yürüyüş | 112 | G_Walk 59/59 | 11 / 19 |
| Yürüyüş → koşu | 330 ort. | N_Run_F_Starts | — |
| Koşu | 396 | G_Run (başlangıç sonrası) | 26 / 65 |
| Koşu → sprint | — | GASP geçiş → G_Sprint | — |
| Sprint | p50 722, maks 787 | G_Sprint 85/85 | 12 / 65 |
| Bırakma → duruş | 141 → 0 | R_Walk_Stops + CM idle | 1 / 11 |
| Geri yürüyüş (S) | 100 | Dense walk loops | 8 / 27 |

Video: `media/girl_locomotion_pie_20261201.mp4`. Durum: ÇALIŞMA ZAMANI-PASS; görsel/oynanış kabulü KULLANICIDA.
Geri dönüş: manifestler `girl_promote_*`, `girl_pawnmaps_*` (doğrulanmış yedekler), `Saved/UE59Work/intake/c_p7_defaults_before_girl.py`.
