# SPHIRUS · Evde Play ve GASP Mover 5.9

19 Aralık 2026 · Unreal Engine 5.9.0 CL 61469031 · L_GR_SphirusHouse

**Evde Play, A215 bedeni, F219 yüzü, H215 saçı ve D1 atletle açıldı.** Mover, Motion Matching, Physics Control ve ML_R216 etkin. Denetleyici düşüp kalkma, zıplama ve kayma denemesinin sonunda yürüyüş kontrolüne döndü. Tırmanıştaki el teması ve son duruştaki ayak desteği hâlâ sorunlu. Görsel kabul açık.

[Hareket videosu](Home13/frames.mp4) · [Dış kamera](Home13/witness.mp4) · [Yandan darbe ve tırmanış](Reach6/frames.mp4) · [Alçak engel](Reach7/witness.mp4) · [Ölçümler](Play.json)

![Son normal Play sırasında evin dışındaki karakter](Final63860_534000000.png)

## Normal Play

Son kontrol yalnız proje dosyasıyla açılan editörde yapıldı. Ayrı örnek proje ve ölçüm eklentisi gerekmiyor. Evde WASD ile hareket, sol Ctrl ile yavaş yürüyüş, sol Shift ile hızlanma, C ile çömelme, E ile yakın kapı, R ile kontrollü düşüş, Boşluk ile kalkış veya zıplama denenebilir.

60,42 oyun saniyesinde 1.538 gözlem, 27 ekran görüntüsü ve 381 farklı karede 385 giysi örneği kaydedildi. Hareket durumu 1.413 kez Walking, 54 kez Ragdoll, 34 kez Falling ve 37 kez Sliding olarak okundu. [Önceki veranda rotasında](Porch1/frames.mp4) merdiven ve kapı denendi. Bu rota önceki kıyafeti kullanıyor. Son kamera rotasında bir nesne kapıya görüşü kesti.

| İnceleme | Gözlem |
|---|---|
| Kamera | [Düşüş başında](camera.md) en büyük eğim adımı 19,98° → 3,50°, en büyük konum adımı 33,74 → 7,22 cm. İlk oyun zaman adımları farklıydı. |
| Atlet | D1 r11 kaynağı korunarak A215 kopyasına küreklerde en fazla 6,8 mm pay verildi. [Önce](Home11/frames-0329.jpg) ve [sonra](Home12/frames-0306.jpg) benzer kalkış anları. Etkin nefes eğrileri uyumlu. 89 şeklin hepsi etkinleşmedi. |
| ML_R216 | [Aynı 342 kemik dönüşümünde](mlstage/Home13/pair.json) ve aynı kamerada [kapalı](Home13/witness-0084.jpg) ile [açık](Home13/witness-0062.jpg) karşılaştırıldı. LOD0 üzerinde 30.455 köşenin hesaplanan yer değişimi P95 1,22 mm, en yüksek 5,87 mm. Bu bir CPU tahmini. Giysi üzerinden görsel fark küçük. Model yeniden eğitilmedi. |
| Yanal darbe | [Son dört fiziksel çarpışmanın](Reach6/contact.json) dördünde ilgili üst kola sınırlı tepki aktarıldı. Koruyucu adım veya kendiliğinden düşme doğrulanmadı. |
| Engel | [Ölçeklenen test bloğunun tutunma çizgisi](engeller.md) yenilenince yanal sapma 2,5 m engelde 40,96 → 0,10 cm, 1 m engelde 41,96 → 0,01 cm oldu. Her iki geçiş sonunda yürüyüşe dönüldü. |
| Süreler | Editörde iki Python gözlemi arasındaki ortanca süre 32 ms, en uzun süre 748 ms. 35 aralık 100 ms'yi geçti. Bunlar GPU kare süreleri değildir. Açılışta ekran belleği kullanımı 7,16 GB, bütçe 6,86 GB idi. |

[Normal Play yürüyüşü](Final63860_098500000.png) · [Kontrollü düşüş](Final63860_151000000.png) · [Çapraz](Final63860_511000000.png) · [Yan](Final63860_558000000.png) · [Ters yan](Final63860_580000000.png) · [Arka](Final63860_601000000.png)

## Kalan sorunlar

- Yüksek engelde 329–334. karelerde iki el de bloğun içine girdi. Diz, önkol ve ayakta da kesişmeler var. [Son alçak denemede](mlstage/Reach4/Reach7/witness_45.jpg) el girişi solda 6,31 cm, sağda 6,13 cm olarak hesaplandı. İlk alçak denemede bu görülmemişti. İki montajın temas aralıklarını ayrı çözmek gerekiyor.
- Son duruşta dizler bükülü ve ayaklar havada görünüyor. 71 örnekte de zemin sorgusu BP_GR_DayStation_C_12 nesnesini buldu. Kemik noktasından çarpışma yüzeyine mesafe, gerçek taban boşluğunu vermiyor. Yavaş ve normal giriş pencerelerinde en yüksek hız yaklaşık 165 cm/sn ile aynı kaldı.
- Omuzdaki ince iz, çömelmede paça yükselmesi, dış kamerada bitki örtüsü ve koyu bölgeler sürüyor. [641 karelik el taramasında](mlstage/Home13/hand-totals.json) şüpheli tek sol el temasını ikinci hesaplama doğrulamadı. Bu ölçüm kumaşı veya engelleri kapsamaz.
- Hareketli destek, sürekli duvar desteği, her eğim ve fren evresi, iki kalkış yönü, yeniden doğuş ve tüm ML LOD'ları doğrulanmadı. Işın izleme bütçesi ve BP_LakeSpline uyarıları açık.

![Yüksek tırmanışta ellerin bloğa girdiği 331. kare](mlstage/Reach4/Reach6/frames_331.jpg)

## Kanıtları inceleme

Normal Play görüntüleri son editör oturumundan. Videolar bağımsız oyun denemelerinden. Home13, son temas kodundan önceki kamera ve kıyafet kontrolüdür. 2,5–5,5 saniye arası ML ölçümü için poz sabitlendi. Reach6 ile Reach7 aynı son oyuncu sürümünü kullanıyor. Test bloğu ve küreler ev haritasına kaydedilmedi.

[Kaynak, araç komutu ve disk alanı](aktarim.md) · [Önceki B47 raporu](../sphirus-r226-b47-gasp-jolt-2026-12-19/README.md) · [Engeller ve tüm geçiş videoları](engeller.md) · [Kamera karşılaştırması](camera.md) · [ML bölge grafiği](mlstage/Home13/pair.png) · [ML ölçüm kontrolü](mlstage/Home13/ml59-crosscheck.json) · [Video süreleri](videolar.json) · [SHA-256](SHA256SUMS.txt)

[Karşılaştırma sayfası](compare.html) indirildiğinde medya klasörleriyle aynı dizinde açılabilir. GitHub önizlemesinde videoları doğrudan yukarıdaki bağlantılardan açabilirsin.
