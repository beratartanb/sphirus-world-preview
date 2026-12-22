# SPHIRUS UE 5.9 | Hareket kalitesi, devralma oturumu (22–23 Aralık 2026)

Canlı oyuncu karakteri ve ev haritası üzerinde çalışıldı. Beden, yüz, kıyafet, kamera ve hareket klipleri değişmedi. Görsel son karar proje sahibinde.

## Kısa sonuç

| Konu | Sonuç | Durum |
|---|---|---|
| Koşuda kolların fazla açılması | El, gövde ortasından en çok 39 → 34 cm uzakta | Daha iyi, sahibin kararı bekleniyor |
| Geri koşu freninde sol kolun savrulması | 36,5 / 39,8 → 32,8 / 34,5 cm (iki deneme) | Daha iyi, sahibin kararı bekleniyor |
| Geri koşu freni | 0,75 sn / 137 cm → 0,67 sn / 124 cm | PARTIAL, ani çöküp doğrulma sürüyor |
| Yürüyüşten duruş | 0,50 sn / 44 cm → 0,45 sn / 38 cm | PASS (sayısal) |
| Yeni yön komutuna tepki | 83–100 ms, değişmedi | PASS |
| Yaprak ve duvardan el çekme | Ani bırakma yerine yumuşak geçiş | PASS (sayısal) |
| 45 / 90 / 180° dönüş | Hız korunuyor, dizler çarpışmıyor (merkezler arası en az 12,9 cm) | PARTIAL, bir ayak sıçraması ve bir gövde çökmesi var |
| Koşudan çömelme | Video çekilmeyen denemelerin hepsinde çalıştı | PASS, aşağıdaki nota bak |
| Yatak odası kapısı | Kapıdan geçiş ve dönüş | PASS |
| Salon penceresi | Perde, kanat, dışarı çıkış ve dönüş | PASS (işlev), görüntüsü incelenmedi |
| Omuz değiştirme (Q) | 3 / 3 | PASS |
| Envanter (G) | Açıkken yürüme kapalı, kapanınca geri geliyor | PASS |

## Önce / sonra

Aynı girdi, rota, hız ve kamera. Önce normal hızda, sonra çeyrek hızda oynar. Kaydın kendi saati sağ üstte yazar.

- [Koşu ve yürüyüşe dönüş](kosu-once-sonra.mp4)
- [Geri koşu ve fren](geri-fren-once-sonra.mp4)

![Geri koşu freni: üst sıra önce, alt sıra sonra](geri-fren-kareler.jpg)

### Bakılacak anlar (kaydın saati)

| Video | An | Ne görülüyor |
|---|---|---|
| Koşu | 10,6 sn | Sol el gövdeye daha yakın |
| Koşu | 12,3 sn | Sağ dirsek hâlâ yana açılıyor (iki sürümde de) |
| Koşu | 12,6–12,8 sn | Yürüyüşe dönerken iki kol birbirine uymuyor |
| Geri fren | 17,0 sn | Sol kol önceden savruluyordu, şimdi daha toplu |
| Geri fren | 16,9–17,4 sn | Gövde hızla alçalıp doğruluyor (açık kusur) |
| Geri fren | 17,4 sn sonrası | Duruş biraz kasılı, kollar bedenden ayrık |

## Bağımsız inceleme

Kareler karışık adlarla, neyin değiştiği söylenmeden verildi.

- Koşuda yeni sürüm seçildi, ama "çok az" farkla. Oyuncunun fark edeceğine güven düşük (yaklaşık %60).
- Geri frende yeni sürüm seçildi (yaklaşık %70 güven).
- Yeni sürümlerin ikisi de AAA ölçütüne göre PARTIAL. Eski geri fren FAIL aldı.
- İnceleme yalnız arka oyun kamerasından duran karelerle yapıldı. Ayak teması, yan duruş ve zamanlama bu karelerden değerlendirilemedi.

## Nedenler ve yapılan değişiklikler

1. **Kol açıklığı.** Kaynak klipte zaten var (33 cm). Görünen pozda, yalnız yerdeyken ve başka eylem yokken 26 cm'yi aşan kısım üst koldan yumuşakça daraltılıyor. Nişan, kayma, denge, kenar ve ev etkileşimleri dışarıda.
2. **Fren.** Yavaşlama eğrisi hıza göre artırıldı. Klibin kendi hızını izleyen ikinci yöntem denendi, sağ ayak kaymasını 40 cm'den 78 cm'ye çıkardığı için kaldırıldı.
3. **El çekme.** Yaprak ve duvar temasında elin tek karede bırakılması yumuşatıldı.

Değişen kaynaklar (SphMover eklentisi): `SphHouse.h`, `HousePose.inl`, `SphAstra.cpp`, `SphAstraBody.cpp`, `SphAstraBody.h`. Hiçbir .uasset, proje ayarı veya veritabanı değişmedi.

Etkin ayarlar: `sph.ArmFold 1`, `sph.StopFit 1`. Karşılaştırma için konsolda 0 yazmak eski davranışı getirir. El çekme düzeltmesinin anahtarı yok. Oyuncu profili aynı: `59.2/2/2/4/8/7/3/3`.

## Denenip bırakılanlar

- Duruş kliplerinin erken bölümünü seçime kapatmak (yalnız bellekte): bir ayakta kayma 40 → 28 cm, diğer destek evrelerinde kazanç yok. Dosyalar değişmedi.
- "Sağ ayak 40 cm kayıyor" bulgusu geri çekildi. Değişmemiş klip de zemine çok yakın 50–64 cm ilerliyor; bu ölçü tek başına kaymayı göstermiyor.

## Açık kusurlar

1. Geri koşu freninde pelvis yaklaşık 13 cm alçalıp 0,3 sn içinde 20 cm yükseliyor. Hareketin büyük kısmı duruş klibinden geliyor, görünen poz en derin noktada yaklaşık 4 cm ekliyor.
2. Geri frenin sol ayak evresinde kayma 35 cm (klibin kendisinde 15–22 cm).
3. Koşarken sağa 90° dönüşte pelvis hız düşmeden 24 cm alçalıyor (`M_Relaxed_Run_Turn_R_090_Rfoot`). Kaynak pozda da 23 cm, yani dönüş klibinden geliyor.
4. 180° dönüşten hemen sonra 90° dönüşte sağ ayak tek karede 5,9 cm sıçrıyor. Kaynak pozda da var.
5. Sprintte kollar hâlâ geniş: en çok 41 cm.
6. Sprint duruşunda sağ baldır tek karede 3,0 cm oynuyor. Kaynakta yok, görünen katmandan geliyor.
7. Yandan bakınca bekleme duruşu hâlâ biraz kasılı.
8. Yürüyüşten duruşta arkadaki ayak yaklaşık 10 cm kayıyor.
9. Taş ve basamakta ayak bir kare yukarı fırlayabiliyor (önceden beri açık).
10. Sprint duruşunda gövde 28–30 cm çöküyor. Kaynak klipte de aynı.
11. Oyun, video çekimi sırasında üç kez grafik belleği hatasıyla kapandı. Test açılışında geçici doku belleğini daha geç bırakan bir ayarla sonraki çekimlerde yinelenmedi. Normal oyunda olup olmadığı bilinmiyor.

## Test edilemeyenler

- Yandan ve ayakları gösteren görüntüyle ayak teması: yan çekimler fazla parlak çıktı.
- Pencere geçişinin görüntüsü: yalnız konum ve hareket modu ölçüldü.
- Kapıda elin kola teması.
- Oyun kolu ve paketlenmiş oyun.

Çömelme notu: C tuşu tam video çekilirken basılan iki kayıtta algılanmadı. Video çekilmeyen veya çekimi sonradan başlayan yedi kayıtta 0,05 sn içinde çömelme klibi geldi. Bu yüzden çekim duraklamasından şüpheleniliyor, kesin nedeni kanıtlanmadı.

## Temiz açılış

Editör grafik geçici çözümü ve sabit kare adımı olmadan yeniden açıldı, ev haritasında Play başlatıldı ve tuşlar betikle basıldı.

- Yürüyüş, sprint, dönüşler, çömelme, omuz değiştirme, envanterden çıkış ve pencereden gidip gelme yeniden çalıştı.
- Çökme olmadı, ev kayıtları değişmedi.
- Ortanca kare süresi 31–36 ms (yaklaşık 28–33 kare/sn). Ölçüm editörde ve hareket kaydı açıkken alındı, oyunun gerçek performansı sayılmamalı.
- Yatak odası kapısı bu açılışta tekrarlanmadı, önceki açılışta denendi.

## Codex için devam notu

1. Geri koşu freni: duruş klibinde daha az çöken bir geçiş gerekli. Klibe veya veritabanına yazmak sahibin onayını ister.
2. Koşarken 90° dönüş: 24 cm çökme ve ayak sıçraması kaynak pozda başlıyor. Klip seçimine ve klibin kendisine bakılmalı.
3. Sprint kol açıklığı: `sph.ArmFold` sınırı sprint için ayrıca ayarlanabilir.
4. Kimodo motor eklentisi ve hareket modelleri (v1.1, v1.2) kurulu. Yerel model önbelleğinde Qwen bulunmadı. Yeni klip üretilmedi: daha önce editör açıkken GPU üretimi sırasında bilgisayar iki kez kapandı, nedeni kanıtlanmadı. Üretim yapılacaksa editör kapalı olmalı.
5. A67 görev dosyasındaki yüz, saç, boyun çizgisi ve 30 kare/sn kabulü bu oturumda ele alınmadı; güncel durumları ayrıca kontrol edilmeli.
6. Ölçüm araçları `Tools/MotionQA/seq` içinde, geri dönüş noktası `Saved/AV12/backup_motion_M0_20261222`.
