# SPHIRUS AV11 — Living Human entegrasyonu, ara rapor (2026-12-06)

Bu rapor, AV10 CC0 gövdesinin (bkz. `sphirus-av10-cc0-body-2026-12-06`) üretime hazırlanmasının ilk üç aşamasını kapsar: ölçek, iskelet, deformasyon denetimi, fizik varlığı, retarget taraması ve et simülasyonu / ML Deformer aktarımı. **Oyundaki üretim karakteri değişmedi.** Oynanabilir aday henüz kurulmadı; bu bir ara rapordur.

Görsellerin tümü inceleme kıyafetiyle alınmıştır. Kıyafetsiz laboratuvar kareleri yerelde tutulur ve bu depoya girmez. Lisanslı ham varlık, model ağırlığı veya özel karakter dosyası bu depoda yoktur.

## Hüküm tablosu

| Katman | Kurulu (laboratuvar) | Teknik | Görsel | Oyunda | Sahip onayı |
|---|---|---|---|---|---|
| 174 cm ölçek, DNA ile birlikte (AV11) | evet | geçti | geçti (yüz rig'i aynı) | denenmedi | bekliyor |
| Kol kökü daraltma (AV11b) | evet | geçti | geçti | denenmedi | bekliyor |
| İskelet revizyon 2 (AV11c) | evet | geçti | kısmi (aşağıda) | denenmedi | bekliyor |
| Fizik varlığı (yeniden oturtma) | evet | kısmi: ragdoll 5 sn'de durulmuyor | bakılmadı | denenmedi | — |
| Retarget (laboratuvar toplu) | evet | kısmi: yürüyüşte diz aşırı açılıyor | bakılmadı | denenmedi | — |
| Et simülasyonu + ML Deformer (K5) | evet | sınırlı geçti | **kaldı** | adaya konmuyor | — |
| Kas atlası v1 | çevrimdışı | üretildi | ilk nesil | kullanılmadı | — |

## 1. Ölçek: 174 cm varlığa işlendi (AV11)

- Boy, aktör ölçeğiyle değil varlığın kendisinde: K = 174 / 163,986 = 1,0610662. Ölçülen boy 174,0004 cm.
- MetaHuman DNA'sı Epic'in kendi DNACalib ölçekleme komutuyla ölçeklendi (küçük bir laboratuvar eklentisi üzerinden). Çift ölçek yok: aktör ölçeği 1,0.
- Yüz rig'i ölçek altında: dokuz ifadede kemik dönüşleri 0,0006° içinde, köşeler 8e-5 cm içinde aynı.

![Yüz rig'i: aktör ölçeği ile işlenmiş ölçek](media/av11_face_rig_scale.jpg)

- LOD1–3 eski gövdeden kalmıştı. LOD0'ın yer değiştirmesi en yakın noktadan aktarılarak yeniden üretildi; baş–gövde dikiş halkası LOD0–3'te 0 / 9e-5 / 0,03 / 0,004 cm.

## 2. Kol kökü (AV11b) — sahibin gözlemi

Sahip, gövdeden çıkan kolun ilk genişliğini fazla buldu. Ölçüm: humerusun %40'ında çevre 27,6 cm (eski gövde 26,1), önden genişlik 9,0 cm, derinlik 8,7 cm. Çevre bir kadın kolu için olağan; önden görünen genişlik fazlaydı (kesit derinliğinden genişti). Düzeltme yalnızca ön düzlemde daraltma: kök 26,4 / 8,3 / 8,7 cm. 995 köşe, en çok 0,62 cm.

Denenip elenen: maskeyi kol ortasına kadar uzatmak kola bel açtı (8,1 / 7,6 / 8,0).

![Kol kökü: önce ve sonra](media/av11b_armroot_close.jpg)
![Kol kökü: genel](media/av11b_armroot_review.jpg)

## 3. İskelet revizyon 2 (AV11c)

İlk hareket açıklığı incelemesinde (bağımsız inceleyici) AV11'de koltuk altında kese, boyun dönüşünde pürüz ve çene altında kıvrım bulundu.

**Kök neden.** Her eski eklemi, sürdüğü derinin eski gövdeden yeni gövdeye ağırlıklı afin eşlemesiyle taşıyınca şu çıktı:
- Pelvis ve omurga 1–4 eklemleri 3–4 cm yüksekteydi: heykele hiç oturtulmamışlardı.
- 35 yardımcı / burulma / düzeltme kemiğinin 24'ü sürdüğü deriden 1–4,3 cm uzaktaydı.
- Omuz eklemi 2,75 cm, kalça eklemi 2,76 cm sapıyordu.
- Boyun derisini süren yüz ağına ait boyun kemikleri de eski konumlardaydı.

**Düzeltme.** Omuz, kalça, pelvis, omurga 1–5, köprücük, boyun 1, tüm gövde yardımcı kemikleri ve 38 yüz-boyun kemiği sürdükleri deriye taşındı. Dirsek, bilek, diz, ayak bileği, baş, eller ve ayaklar yerinde kaldı; dönüşler değişmedi. Heykel pozundaki şekil birebir aynı (0,0000 cm).

Kural, daha önce deri kuralıyla yerleştirilmiş eklemleri yeniden üretiyor: dirsek 0,14, bilek 0,26, diz 0,24, ayak bileği 0,06, baş 0,30 cm.

**Motor denetimleri** (`data/engine_checks.json`): referans pozda gövde kemikleri 9,3e-6 cm; dikiş halkası LOD0–3'te 0 / 9e-5 / 0,029 / 0,0044 cm; yüz rig'i dokuz ifadede 3,8e-6°; boy 174,0004 cm.

**İkinci inceleme, AV11c:**
- Azalan: koltuk altı kesesi (90° öne kaldırmada AV11'in yaklaşık üçte biri), boyun dönüşü pürüzü.
- Değişmeyen: boyun 40° öne eğilmede çene altı kıvrımı.
- Yeni: kol 90° ve üstündeyken omuz başı tümsek yapıyor; 120° öne kaldırmada omuz arka-dış hattında basamak.
- Eski gövdeye göre: öne kaldırmada (120°) ve boyunda daha kötü; yana kaldırmada karışık; dirsek, ön kol, bilek, kalça, diz, ayak bileği, omurga aynı veya daha iyi.

Omuz ekleminin konumunu veya düzeltme kemiklerinin kazancını değiştirmek deformasyon ölçüsünü kötüleştirdi; kalan omuz / boyun kusurları eklemle çözülmüyor, deformasyon katmanının işi.

![Omuz: B127 | AV11 | AV11c](media/av11c_rom_shoulder.jpg)
![Boyun](media/av11c_rom_neck.jpg)
![Dirsek, ön kol, bilek](media/av11c_rom_elbow_forearm_wrist.jpg)
![Diz, ayak bileği](media/av11c_rom_knee_ankle.jpg)

Görsellerde görülen bilinen kusur: baş ile gövde arasında göğüs üstünde ton basamağı (malzeme; henüz ele alınmadı).

## 4. Fizik varlığı

Üretimdeki fizik varlığının kısıt çerçeveleri kendi eklemlerinden 1–7 cm uzaktaydı (daha eski bir gövde için yazılmış). Yeni gövdede şekiller köşelere oturtuldu, kısıtlar gerçek eklemlere kondu; kütle kapalı hacimden 64,2 kg (`data/phys_av11c_fit_report.json`).

Açık: ragdoll düşürme testinde patlama yok ama 5 saniyede durulmuyor; gövde kapsülleri deriden 5 cm'e kadar taşıyor (kumaş çarpışması için yetersiz).

## 5. Retarget taraması (laboratuvar, 40 klip)

`data/retarget_metrics.json`. 1 cm'den derin iç içe geçme kare sayısı: eski gövde 634, AV11 446, AV11c 381. Yeni: yürüyüşte diz −5°'ye kadar aşırı açılıyor (eski gövde −2,4°) ve ayaklar daha alçak. Bu, oyunun çalışma anı zinciri değil; ayak kayması ölçülmedi.

## 6. Et simülasyonu ve ML Deformer (K5)

Önceki gövdenin tarifi yeni gövdeye taşınırken altı kurulum hatası bulundu (RigLogic çıktısı taban pozda yoktu; çözücünün z 0'daki zemini kök-kilitli bacakları itiyordu; yerçekimi iki kez sayılıyordu; eller birleşik kafeste simüle ediliyordu; kemik ölçeği altında yedek kaplama yanlıştı; karşılaştırma aracı yanlış kareyi gösteriyordu). Eski oranlar bu yüzden hedef değil, geçmiştir.

Denenen ve elenenler:
- Şişirilmiş kafes: bacakları kasıkta, kolu göğüsle birleştirdi.
- Çözücünün kendi kendine temas seçeneği: yürüyüşte 18 cm, koşuda 28 cm sapma.
- Kemik vekilini iç çapa yapmak: koşu 6,8 → 10,4 cm, tırmanma 9,1 → 15,1 cm.

Kalan düzen: gövde hacmine oturan dörtyüzlü ağ (270.086 dörtyüzlü), yerçekimi kapalı, klip başına kalite kapısı. 40 klipte 6 cm'den fazla sapan köşesi olan klip sayısı 14 → 0. Bedeli: yüzeyin ortanca %24'ü, tırmanma ve sert inişte %50'si düz kaplamaya geri dönüyor (`data/D_tables.md`).

Model: 25 giriş kemiği, 3.524 eğitim karesi, 151 morf hedefi, GPU belleği 6 MB.

| Klip | Düz kaplamanın hatası (cm) | Modelin hatası (cm) | Oran |
|---|---|---|---|
| Yürüyüş (eğitimde yok) | 0,050 | 0,020 | 0,40 |
| 90° dönüş (eğitimde yok) | 0,052 | 0,047 | 0,92 |
| Koşu | 0,066 | 0,026 | 0,39 |
| Tırmanma | 0,032 | 0,022 | 0,68 |
| Çömelme | 0,069 | 0,016 | 0,23 |

Eğitimde olmayan pozlarda (kollar yukarı, derin çömelme) patlama yok; en büyük sapma 2,6 cm.

**Görsel hüküm: kaldı.** Bakılan karelerde model düz kaplamadan ayırt edilemiyor. Simülasyon verisinde doku milimetre düzeyinde oynuyor (göğüs yürüyüşte 1–2 mm, kalça koşuda ortalama 6 mm). Simülasyon verisinin kendisi de düz kaplamadan daha iyi görünmüyor: karın bölgesinde dörtyüzlü ölçeğinde pürüz ve kasıkta maske sınırında düz bir basamak var. K5 oynanabilir adaya konmuyor.

Sonraki tur için koşullar: bölgesel ve daha yumuşak malzeme (yerçekimi kapatılarak değil, dinlenme şekli telafisiyle); eğitimden önce veriyi dörtyüzlü ölçeğinde süzmek; kapı kuralını kaplamanın kendi kıvrımlarında tetiklememek; dönüş ailesi için daha fazla kaynak klip. Bu model zamansal değil: görünür sallanma dinamik katmanın işi.

Ölçülmeyen: çalışma anı maliyeti (değerlendirme çağrıları editör belleğini iki kez tüketti).

## 7. Kas atlası v1

Gövdenin kendi hacminden oyulmuş, yan başına 28 kapalı kas ağı ve 29 parçalı kemik vekili. İlk nesil: uzuv bölmeleri kemiğe kadar dolu değil, kürek kemiği yok, bazı kaslar modellenmedi. Simülasyonda henüz kullanılmadı.

## 8. Doğrulanmayanlar ve açık işler

- Oyun içinde hiçbir şey denenmedi: oynanabilir aday, gerçek oyun kamerası, ev / orman / tırmanma çekimleri, performans.
- Deri ve yüz–gövde malzeme birliği, saç bağlamaları, üretim kıyafetlerinin yeni gövdeye uyarlanması (sürüyor).
- Kas katmanı, efor aktivasyonu, MallangPhysics, TensionFX, nefes, yüz / göz mikro davranışı yeni gövdede yeniden ayarlanmadı.
- Omuz başı tümseği, 120° basamağı, çene altı kıvrımı.
- Uyluk ekseni kalça–diz hattından 2,9° sapıyor (dönüşler yeniden hizalanmadı).
- Kaynak pozda koltuk altında 0,34 cm'lik açıklanamayan kalıntı.
- Hareket açıklığı poz setinde dizlerin geriye büküldüğü pozlar var (üç gövdede de); set yeniden kurulacak.

## 9. Veri

`data/`: `engine_checks.json`, `retarget_metrics.json`, `meta.json`, `arm_sections.json`, `phys_av11c_fit_report.json`, `D_tables.md`, `E_eval.json`, `E_engine_eval.json`.
