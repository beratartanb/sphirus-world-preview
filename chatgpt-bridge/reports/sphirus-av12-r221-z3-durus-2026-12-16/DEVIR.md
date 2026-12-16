# R221 Z3 · Video dizini ve teknik devir

[Rapora dön](README.md) · [Kayıt zamanları ve SHA-256](recordings.csv) · [Yayın dosyalarının SHA-256 listesi](SHA256.txt)

## İzleme sırası

İlk üç kayıt fren, yön değişimi ve omuz kamerasını gösterir. Altındaki iki Z3 kaydı uzun aralık içerir. Kayıtlar gerçek saatlerine göre kodlandı. En uzun aralık, video örnekleme kararlılığına ilişkindir. Motorun kare hızı ayrı değerlendirilir.

| Koşu | Görünüm | Kare | Süre (sn) | Kayıt hızı (kare/sn) | En uzun aralık (ms) |
|---|---|---:|---:|---:|---:|
| [ZB4](ZB4.mp4) | Z3 · İki fren ve iki dinlenme | 733 | 22,88126 | 31,99 | 41,99 |
| [ZTurn4](ZTurn4.mp4) | Z3 · Dönüşler, 40 sınırı | 996 | 24,8938 | 39,97 | 35,168 |
| [ZC3](ZC3.mp4) | Z3 · Oyuncu kamerası | 716 | 17,88992 | 39,97 | 35,879 |
| [ZTurn3](ZTurn3.mp4) | Z3 · Dönüşler, 30 sınırı, sona yakın zaman boşluğu | 676 | 30,93253 | 21,82 | 2711,085 |
| [ZW6](ZW6.mp4) | Z3 · Duvar tekrarı, son bölümde zaman boşluğu | 792 | 19,90374 | 39,74 | 150,952 |
| [ZTurn](ZTurn.mp4) | Z2 · Sol el–şort kesişimi, 16,68 sn | 748 | 24,90936 | 29,99 | 42,358 |
| [ZSide](ZSide.mp4) | Z2 · İki profil | 718 | 17,92994 | 39,99 | 33,106 |
| [ZR](ZR.mp4) | Z2 · R219 komutları, ML açık | 717 | 17,92475 | 39,94 | 36,064 |
| [C0](C0.mp4) | R219 · R221 katkısı kapalı | 702 | 17,51628 | 40,02 | 34,497 |
| [ZF2](ZF2.mp4) | Z2 · Zemine sabit kamera | 717 | 17,90347 | 39,99 | 33,269 |
| [ZO](ZO.mp4) | Z2 · ML kapalı, sona yakın zaman boşluğu | 636 | 20,82599 | 30,49 | 1362,881 |
| [ZB3](ZB3.mp4) | Z2 · İki fren | 734 | 22,90956 | 32,0 | 43,308 |

## Sürüm ve test koşulları

UE 5.9.0 CL 61469031 · L_Sph_MoveTest · BP_F219_Test_R219 · BP_GM_F219_Test_R219 · A215 / F219 / H215 · Wear48 Chaos · GASP · ML_R216. Görüntüler 1152 × 720 çözünürlükte, değişken zaman damgalı H.264 ve sessizdir. İzole oyun açılışında test girdileri kullanıldı. Z2 ve Z3 aynı gövde ile ayak hedeflerini taşıyor. Z3 uyluk hareketine göre geçici el açıklığı ekliyor.

Aynı bilgisayardaki düzenlenebilir yerel R221 klasöründe Open-R221.ps1 varsayılan olarak Z3'ü seçiyor. Ayrı oturumda -Mode Control ve -Mode Z2 ile karşılaştırılabilir. Başlatıcı ve proje bağımlılıkları yerelde tutuldu. Klasörün GitHub kopyası bir inceleme yayınıdır. NumPad 0 kontrolü, NumPad 5 önerilen katmanı seçer. Manuel tuş yolunun tamamı oynanarak doğrulanmadı. İzole süreci kapatmak değişikliği geri alır. Sürüm seçimi ve estetik kabul açık.

## Ölçüm tablosu

- [İki fren ve destek tahmini](support.csv) · [Omuz, bilek ve diz](positions.csv) · [Basış aralıkları](supports_near.csv) · [İleri yürüyüş ayrımı](ground_review.csv)
- [Sağ ve sol ön ayak, işlem aşamaları](footcheck.csv) · [Desteğin bırakılması](gait_transfer.csv) · [Kısa taban boşlukları](support_switch.csv)
- [El teması ve performans](results.csv) · [Hızlı dönüşte ek pay](sweep_ticks.csv) · [Önkol hareketi](forearm_motion.csv) · [Omuz yüzey yönleri](shoulders.csv)
- [Aynı kaydedilmiş pozda ML etkisi](ml_pose.csv) · [Katsayılar](active_curves.csv) · [Kayıt ve simülasyon süreleri](signals.csv)

Süreler saniye, konumlar ayrıca belirtilmedikçe cm. Boyutlar ve ağırlıklar fiziksel kuvvet ölçümü sayılmaz. Tablolardaki farklı zaman aralıkları, farklı poz ve video örneği sayıları korunmuştur. Yayımlanan 12 tam süreli kayıt seçildi. Ölçüm tabloları diğer karşılaştırmaları da içerir.

## Kalan doğrulamalar

Wear48 üst giysinin ön eteği ZSide 2,79–3,59 sn'de öne kalkıyor. ZW6 14,58–15,01 sn ve ZC3 7,35–7,50 sn için ayağın dönüşünü ve yük altında yanal hareketi sabit zemin kamerasında ayrıca doğrulamak gerekiyor. D2b giysi entegrasyonu açık.

İzole açılışta BpGeneratorUltimate kapalı. BP_MovementTransition_FromSlide ve BP_MovementTransition_ToSlide üzerinde Break Simulation Tick Params çıkışına bağlı Moving Comps pininin derleme sorunu sürüyor. Normal proje açılışı ve üretim oyuncusu için kabul verilmedi. Karşılaştırılan 11 korumalı dosyanın başlangıç ve son SHA-256 değerleri eşleşti.
