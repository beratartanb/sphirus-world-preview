# SPHIRUS AV10 — CC0 gövde, CC0 iskelet oranları, bizim baş (2026-12-06)

> Durum: **laboratuvar adayı**. Ana üretim karakteri değişmedi. Teknik doğrulama ile görsel onay ayrı tutulur; görsel onay sahibindedir.
> Önceki rapor: `sphirus-av7-ai-studio-anatomy-2026-12-05` (AV6 kök nedenleri, Studio kurulumu, AV7 denemeleri). AV3–AV7 çizgisi kapandı.

## 1. Yön değişikliği

AV7_D4 reddedildikten sonra sahibin kararı: gövde, Blender Studio "Human Base Meshes" paketindeki gerçekçi kadın heykeli (CC0) **olduğu gibi** olacak; yalnızca baş bizim karakterimizden. Ardından: iskelet de heykelin oranlarını kullanacak, baş gövdeyle heykelin tasarım oranında duracak, karakter boyu 174 cm olacak.

## 2. İlk aktarım neden başarısız oldu (AV8)

![AV8](media/av8_first_transfer_failed.jpg)

Teknik okuma temizdi, görsel sonuç başarısızdı: ince boyun üstünde geniş ve köşeli omuz. Ölçülen nedenler:

| Neden | Ölçüm |
|---|---|
| MetaHuman baş mesh'i yalnızca baş değil | boyun, omuz üstleri (orta hattan 13,4 cm), üst göğüs ve üst sırt da onun parçası; eski gövde biçiminde kalmıştı |
| Gövde bilekten hizalanmıştı | heykel rig'e göre gövdede 2–5 cm, başta ~5 cm öndeydi; köprücük pozu 12° çıkmıştı (gövdeden hizalayınca 4–5°) |
| Uzuv uyumu yanlıştı | üst kol sabit sayılmış, el ölçeği sınıra dayanmıştı: el, heykelin ön kolunun 7 cm yukarısındaydı |
| Ölçek | gövde tek başına 174 cm'ye büyütülünce bizim başa göre %6,3 iri kalıyordu |

## 3. Yöntem (AV10)

1. **Eklemler heykelin kendisinden.** CC0 paketinde gerçekçi kadın gövdesinin eklem pivotlu parçalı modeli var. Eklem seviyesi pivotlardan, merkez heykelin kesitinden alındı (`data/cc0_joint_centres.json`). Aynı boya ölçeklenmiş eski iskelete göre: üst kol ×1,10, ön kol ×1,01, uyluk ×0,97, baldır ×0,96; kalça eklemleri her yanda 2,4 cm, omuz eklemleri 3,3 cm daha dışarıda.
2. **Tek yüzey.** Gövde ve baş mesh'inin çene altındaki derisi tek yüzey olarak heykele oturtuldu. Bölgeler baş mesh'inin kendi kemik ağırlıklarından: gövde ağırlıklı kısım heykelin yüzeyinde, tamamen baş ağırlıklı köşeler sabit, arası kotanjant çift-Laplace karışımı.
3. **Rig ile ters çözüm.** Sarılan mesh heykelin kendi pozunda bırakıldı; Unreal'ın o pozda (düzeltici kemikler çalışırken) hesapladığı kemik dönüşümleri dışa aktarıldı ve skinning tersine çevrildi. Elle yazılmış LBS tahmini yok, genel yumuşatma yok.
4. **Yardımcı kemikler.** RigLogic yardımcı ve burulma kemiklerini DNA'daki yerel ofsetlerine geri koyuyor (ilk denemede en çok 2,8 cm). Son referans iskelet bu kemikleri motorun koyduğu yere yerleştiriyor; motor denetiminde referans ve poz farkı en çok 2,5e-6 cm (`data/engine_check_av10c.json`).
5. **Baş.** Bizim baş gerçek boyunda; kafatası heykelin başına ortalama 1,5 mm farkla oturuyor, çene ve tepe yükseklikleri 3 mm içinde. Karakter doğal boyunda 163,9 cm; 174 cm, tüm karakter (baş dahil) tek oranla ×1,0634 büyütülerek elde ediliyor.
6. **İnce detay.** Heykelin en yüksek çözünürlüklü yüzeyi (677 bin köşe) karakterin kendi UV'sine 8K normal haritası olarak pişirildi ve gövdenin mevcut haritasının üstüne eklendi; boyun için aynı işlem baş haritasının yalnızca boyun bandında yapıldı. Yüz ve el pikselleri değişmedi.

## 4. Sahibin sanat yönlendirmesi ve uygulanan düzeltmeler

| İstek | Uygulanan |
|---|---|
| Boyun biraz ince ve daha dik | heykelin boynu %7 inceltildi, baş 1 cm geri alındı |
| Eller gövdeye göre büyük | el uzunluğu boyun 0,116'sından 0,106'sına (174 cm'de 18,5 cm) |
| Baldırlar biraz dolgun | arka +%6, yanlar +%3,6 |
| Göğüsler çok az küçük | çizgisel −%3 |
| Bilek–el geçişi daha doğal | bilek bölgesi heykelden; el bizim el mesh'imiz olarak kaldı |
| Yandan bakınca el, ön kolun gerisinde; bilek "jelibon" gibi | iki ayrı neden ölçüldü ve giderildi (aşağıda) |

![AV10c genel](media/av10c_relaxed_review.jpg)
![AV10c yakın](media/av10c_details.jpg)
![AV10g genel](media/av10g_relaxed_review.jpg)
![AV10g bilek](media/av10g_wrist_side.jpg)

### Bilek: iki neden

1. **Eklem düzeni.** MetaHuman kemikleri uzvun kesit merkezinden geçmez (üretim gövdesinde mesh merkezi kemikten 0,5–1,7 cm kaçık; bilek eklemi ön kol ucunun merkezinden 0,9 cm başparmak tarafında). İlk kurulumda dirsek, bilek, diz ve ayak bileği eklemleri heykelin kesit merkezine konmuştu; bu yüzden bizim el mesh'imiz ön kol ucunun 1,0–1,2 cm gerisinde kalıyordu. Eklemler cildin beklediği yere taşındı (dirsek 1,3 cm, bilek 1,4 cm, diz 0,4 cm, ayak bileği 0,2 cm; kemik dönüşleri aynı). El tabanı ile ön kol ucu ilişkisi: üretim gövdesi 0,42 / −0,63 cm, yeni aday 0,36 / −0,66 cm (önce −0,60 / −0,28).
2. **Poz.** Laboratuvarın rahat duruş pozu bileği büküyordu (el ekseni ön kol eksenine göre yandan 7,9°, önden 22°; her gövdede). Poz, el ekseni ön kol ekseniyle çakışacak biçimde adayın kendi mesh'i üzerinde yeniden çözüldü.

Motor denetimi (yeni iskelet): referans ve poz farkı en çok 3,1e-6 cm (`data/engine_check_av10g.json`).

### Bilek yüzeyi (AV10h)

Sahibin notu: başparmak hizasındaki çıkıntı fazla sert içeri giriyor, serçe parmak tarafındaki bilek kemiği fazla dışarıda. Bilek bandının yüzeyi (eklemin 9 cm üstünden 4,5 cm altına) dinlenme uzayında biçim ölçeğinde yumuşatıldı; çevre ölçüsü korunacak biçimde yer değiştirme yüzey normali boyunca geri eklendi (ağırlık 0,8). Kol başına yaklaşık 1.400 köşe değişti, en büyük hareket 0,77 cm (içe 0,38, dışa 0,29); elin geri kalanı, ön kolun üstü ve gövde aynı (0,0000 cm), ters dönen üçgen yok. İskelet değişmedi.

![AV10g ve AV10h bilek](media/av10h_wrist_relief.jpg)

Sütunlar: AV10g | AV10h, sağ el ve sol el. Satırlar: başparmak tarafı, serçe parmak tarafı, el sırtı, avuç içi, sonra aynı iki yan görünüm sıyırma ışıkla. Karelerde görülen: başparmak kökünün üstündeki girinti ve kanca biçimli basamak (en belirgin sol elde) sığlaştı; serçe parmak tarafındaki yumru alçaldı. Sütunlar arasında el pozu çok az farklı (her aday kendi rahat pozuyla çözüldü). Motor denetimi: en çok 2e-5 cm (motorun kemik dönüşümleri + mesh ağırlıkları; motorun kendi köşe çıktısı değil). Sahibin görsel kararı bekleniyor.

Denenip elenenler: Taubin yumuşatma (en çok 0,2 cm, görünmüyor); tam ağırlık ve 120 yineleme (bilek biçimi siliniyor, yumuşatmanın başladığı yerde sırt kalıyor; rampa 9 cm'e uzatıldı).

### Oyun kıyafeti

![AV10g oyun kıyafeti](media/av10g_game_outfit.jpg)

Oyun kıyafetinin üç parçası yeni gövdeye ve yeni iskelete uyarlandı (laboratuvar kopyaları). Son iki kare yalnızca yaklaşık bir oyun çerçevesidir; gerçek oyun kamerası, ev ve orman görünümü değildir.

## 5. Elenen denemeler

- Heykelin elini tümüyle almak (AV10d): parmak eşlemesi düzeltildikten sonra kil üzerinde çalıştı, ancak sahibi kendi el mesh'imizin korunmasını istedi. Bir ara denemede "en yakın yüzey" eşlemesi iki parmağı heykelin aynı parmağına oturtmuştu; her parmak yalnızca kendi parmağıyla eşleşecek biçimde düzeltildi ve parmak ucu aralıkları her kurulumdan önce ölçülüyor.
- Boynu z eşikleriyle karıştırmak (balıkçı yaka basamağı), karışımı Laplace ile yumuşatmak (kolye çizgisi), çene altını sabit tutmak (boğazda şişkinlik).

## 6. Doğrulanmayanlar ve bilinen kusurlar

- Oyun içinde değil: gerçek oyun kamerası, ev ve orman görünümü yok (yalnızca laboratuvarda yaklaşık bir çerçeve).
- Alt LOD'lar, fizik varlığı, oyun kıyafetlerinin kalıcı sürümü, animasyon yeniden hedefleme, Chaos Flesh, ML Deformer ve nefes morfu yeni gövdeye göre kurulmadı.
- 174 cm şimdilik aktör ölçeği; varlıklara işlemek için baş DNA'sının ölçeklenmesi gerekiyor.
- Laboratuvarda baş ve gövde cilt malzemeleri arasında açık renkli bir bölge var (üretim gövdesinde de var); areola dokusu lekeli. İkisi de doku işi.
- Bağımsız inceleme bu aday için henüz yapılmadı.

## 7. Araçlar

`Tools/Anatomy_V7/`: `av10_joints.py`, `av10_fit.py`, `av10_skeleton.py`, `av10_reskel.py`, `av10_conform.py`, `av10_joint_convention.py`, `av10_joint_shift.py`, `av10_wrist_check.py`, `av10_fingers.py`, `av10_bake_detail.py`, `av10_compose_normal.py`. Ham lisanslı varlık, özel referans ve çıplak laboratuvar görüntüsü bu depoda yoktur.
