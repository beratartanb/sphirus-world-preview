# Ek 3 (2026-12-01): Girl Walk&Run lokomosyonu GERİ ALINDI

Kullanıcı: "Girl walk/run animasyonlarını geri al, karakteri kendi hâline getir; kendi hâlindeki boyun, el düzeltmesini ve kalça salınımını (bu denemedeki gibi) yap."

| Öğe | Durum |
|---|---|
| Yürüyüş / koşu / sprint döngüleri | Kendi GASP Neutral/Relaxed döngüleri (Girl veritabanları kullanım dışı, dosyalar duruyor) |
| Hızlar | Walk 180/170/150, Run 415/350/300, Sprint 585; RcAnalogMin 150 |
| Boyun / duruş / eller | KORUNDU: `PS_LocoK` - hareket ederken (40..100 cm/s üstü) duruş servosu ve parmak pozu katmanları söner, kendi klibimizin boynu/duruşu/elleri; idle, çömelme, yüzme eski ayarlarla |
| Kalça salınımı | Kendi yürüyüş döngümüzün proje kopyası `SphN_Walk_Loop_F_Sway` (satıcı klibi değişmedi): pelvis yanal 7,1→3,6 cm, roll 14,6→11,7° (denemedeki seviye), göğüs ve karşı rotasyon aynı, bacaklar orijinal ayak temasına yeniden çözüldü, ayak sesi notify'ları korundu; `PSD_Sph_N2_Walk_F_Loops` (CM index 0: ABP + GR_NormVals + GR_TempoVals) |
| Doğrulama | PIE: yürüyüş 140/142 kare yeni DB, gövde 3,5°, pelvis yanal p-p 2,6 cm; yeniden başlatma sonrası değerler kalıcı; satıcı DB'leri temiz |

Tuzak (kayda geçti): satıcı klibi çoğaltılınca BranchIn notify'ları kopyayı bellekte satıcı veritabanlarına ekliyor - hemen silinmeli, o veritabanları kaydedilmemeli.
