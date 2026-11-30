# Ek 2 (2026-12-01): kalça salınımı, boyun/duruş/eller klipten, koşu-sprint zıplaması

Kullanıcı: kalça salınımı biraz daha az; boyun garip → animasyondan al; yürüyüşte duruş eğik; eller yanlış → animasyonun ellerini kullan;
koşu ve sprintte animasyon çok atlıyor.

Ölçüm (görünen gövde vs sürücü/klip, PIE L_Sph_MoveTest, aynı kamera): yürürken görünen gövdeye duruş servosundan spine_03 +15°, neck_01 −13°,
head +10°, kollar −15°, ön kollar +25..32° ekleniyordu → gövde 11,7° öne (klip 0,8°), baş +9° öne, kol yanal salınımı klibin 2,7 katı.

Uygulanan:
| Değişiklik | Nerede | Sonuç |
|---|---|---|
| Yürüyüş kalça salınımı C seviyesi (pelvis yanal ×0,65, rot ×0,45, göğüs korunur, bacaklar orijinal temasa yeniden çözülür) | SphG_Loco_Walk (yerinde) | roll 15,8→11,9°, yanal 4,2→3,6 cm, karşı rotasyon −0,98 |
| Koşu/sprint pelvis dikey salınımı ×0,5 / ×0,4 (yerdeki ayak sabit, uçuş fazı tüm gövdeyle alçalır) | SphG_Loco_Run / Sprint (yerinde) | klip 19,5→9,8 / 23,5→9,4 cm; oyunda 15,8→10,2 / 17,4→9,6 cm |
| `PS_LocoK`: duruş servosu (VI_* 10 kanal) ve parmak pozu katmanları (HandOpenW/HandGripW) hızla söner: 40 cm/s altı 1, 100 üstü 0; çömelme ve yüzmede 1 | BP_HybridA_Player (m_g01 + m_g02) | yürüyüş gövde 11,7→3,7° (kalan ≈3° iskelet farkı), baş +9,0→−3,9°, kol açısı = klip (8,9/10,6 vs 8,4/10,5), kol yanal salınımı 17→11°; koşu gövde 20→14,5°, sprint 25,9→18°; idle değişmedi; el sıçraması 0 |

Kalan / açık: koşu→sprint geçişinde GASP Relaxed `Run_F_GaitTransitions` klibi (gövde öne kapanıyor, kol savruluyor) — Girl paketinde geçiş klibi yok;
görünen eller klibe göre ~4 cm gövdeye yakın (MetaHuman beden oranı). Video: `media/girl_posture_fix_20261201.mp4`. Görsel kabul kullanıcıda.
