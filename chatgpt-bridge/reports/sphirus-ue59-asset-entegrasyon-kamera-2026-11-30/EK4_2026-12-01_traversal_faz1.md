# Ek 4 (2026-12-01): Traversal - eski sistem iptal, yeni paketler kendi animasyon mantığıyla (Faz 1)

Kullanıcı: "Bizimkileri iptal et, yenilerini kendi mantıkları ile geçir, bizim atlama/zıplama animasyonları ile karıştırma, denediklerimizi sil."

Paketlerde oynanış mantığı yok (yalnız animasyon + demo harita). "Kendi mantığı" = her klibin kendi kök hareketi ve temas zamanlaması,
projedeki tek traversal sahibi `AC_Sph_Traversal` (GASP traversal sözleşmesi: Motion Warping, FrontLedge/BackFloor) üzerinden.

| Engel | Yeni montaj | Kaynak |
|---|---|---|
| İnce, arkası boş, ≤130 cm | AM_Sph_Vault_Window_Idle (yavaş) / AM_Sph_Vault_Window_Run (koşu, TR_SpPk > 250) | Parkour Animation Set Vol2 |
| 35–120 cm, üstüne çıkılır | AM_Sph_StepUp_100 (kök z pelvisten çıkarıldı, 2,6 s'de kesildi) | Ultimate Traversal |
| 120–200 cm | AM_Sph_Climb_170 (eller kenarda, gövde çekiliyor) | Ultimate Traversal |
| >200 cm | reddedilir (Faz 2: tutunma sistemi) | — |

Montaj yapımı (`tools/trav_build.py`): klibin temasından FrontLedge penceresi [0, gövde üste ulaşınca], `attach` warp noktası = el temas kenarı,
atlamalarda BackFloor [üstten ayrılış, iniş], `distance_from_ledge` eğrisi; başlangıç zamanı = t_temas − mesafe / klip yaklaşma hızı.

Silinen / kapatılan (bizim sistem): JU (zıplayıp tırmanma + kaydırma), MS (basamak + kaydırma), MC (yüksek tırmanma + kaydırma), BR (duvara atlayıp
tutunma, Unarmed), GC (GASP tırmanma) dalları `GR_TravTry`'den silindi; duvar adımları (WR), havada kenar yakalama/tutunma (LG, HC), traversal
yardımı (TA), temas-üstünden-geçme (CT_Over) kapatıldı (kod Faz 2'de yeni tutunma sistemiyle kaldırılacak).

PIE (L_Sph_MoveTest, geçici kutular, harita kaydedilmedi): 90 cm yürüyerek/koşarak → doğru atlama montajı, geçip indi; 100 cm → basamak, üstte
(z = üst + kapsül); 150/190 cm koşarak → tırmanma, üste çıktı; 240 cm → reddedildi. 6/6 TEKNİK-PASS. Görsel/oynanış kabulü kullanıcıda.
Bilinen: PAS2 tutunma/tic-tac klipleri yerinde (kök sabit) → Faz 2'de kök çıkarımı gerekli; tic-tac ~4 m kenar (gerçekçi değil).
