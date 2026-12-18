# SPHIRUS R226 · B45 ara teslimi

18 Aralık 2026 · Unreal Engine 5.9.0 CL 61469031 · L_GR_SphirusHouse · Editörde Play

**Genel sonuç FAIL.** Kullanıcının isteğiyle çalışma burada durduruldu. B45 kurulu ve geri alınabilir durumda. İki temiz açılış testi yapılmadı. Görsel onay ve yayımlama kararı kullanıcıya ait. Bu kayıt yalnızca inceleme amaçlıdır.

**Kaldığımız yer**  
B45'in ilk beş oyun kaydı tamamlandı. Yavaş yürüyüşte önceki destek kayması belirgin biçimde azaldı. Eğik kenardan sağa inerken kamera hâlâ başa çok yaklaşıyor, ardından karakterin büyük kısmı alt kenardan kayboluyor. İnişte kollar, giysi ve saç birlikte yeniden incelenmeli. Sonraki adım [tamamlama isteğinde](#tamamlama-isteği) yer alıyor.

## Karakter ve kayıt koşulları

- [R225 başlangıcı](../sphirus-r225-evde-oynanis-2026-12-18/README.md) evde seçili C oyuncusuydu. B44, B45'ten hemen önceki teknik denemedir.
- B45'te PlayerController'ın yönettiği nesne `BP_F219_Test_R219_C_0`, görünür beden `SKM_A215_Body`, baş `SKM_F219_Head`, saç H215, üst ve şort Wear48, ML_R216. Sürücü CharacterMesh0 ve görünür Manny ayrı bileşenler. Anatomik son işlem `ABP_A164_Anatomy`, kamera yöneticisi `BP_Sph_CameraManager`. ML bileşeninin etkinliği tek başına anatomik kaliteyi doğrulamıyor.
- Proje normal dosyasıyla açıldı. Videolar aynı ev oyuncusunda betikli girdilerle kaydedildi. V oyuncu bakışı, W eşzamanlı tanı kamerası. Yürüyüşte bakış sabit tutuldu. Tırmanışta ev haritasına yalnız test için 195 cm kenar eklendi. Bu koşular serbest kullanıcı kontrolünü, gerçek ev engelini veya 205 cm sınamasını karşılamıyor.
- Önceki ve sonraki sürümler ayrı oturumlardır. Tek kayıt içindeki iki kamera aynı örneklere bağlıdır. Kayıtlar normal hızda, kesilmemiş ve zaman damgaları korunmuş MP4 dosyalarıdır. 24 Hz sınırı kullanıldı. Kayıt sıklığı motor performansı olarak yorumlanmamalı. Bellek ve ışın izleme uyarıları görüntülerde görülebilir.

## 1. Yavaş yürüyüş ve ağırlık aktarımı

Önceki denetim yalnız kilit sürdüğü sırada kaymayı ölçüyordu. Kilit çözülünce sağ ayak hâlâ yükteyken zeminin üzerinde ileri kaçabiliyordu. B45, karşı ayağın desteğini ve bacağın erişimini denetliyor. Ayrılan ayak, yatay düzeltme çözülmeden önce yerden kalkıyor. Karakterin bacak boyu ve beden oranları korundu.

![Üstte B44, altta B45. Aynı basış evresinin üç anı.](Stride45.jpg)

Aynı yönde 1,90 saniyede ileri eksene 0,32 girdi, 9,55 saniyede bırakma uygulandı. Yan kamera gövdeyi takip ediyor. Aşağıdaki değerler doğrudan temas yüzeyinin yerel koordinatlarından hesaplandı.

| Ölçüm | B44 | B45 |
|---|---:|---:|
| Seçili destek aralığı, oyun saniyesi | 6,180–6,349 | 6,154–6,325 |
| Sağ ön taban noktasının beş karedeki en büyük konum farkı | 15,290 cm | 0,096 cm |
| Karşı tabanın en yakın mesafesi, aynı beş kare | 2,06–2,74 cm | 2,02–2,74 cm |
| 3,25–9,31 sn arası gözlenen kare | 137 | 141 |
| Önceki örnekte kilitliyken en az kayan ortak yakın noktanın bile 2 cm'yi aştığı geçiş | 15 | 0 |
| Tüm kayıt, görüntü başına kare | 257 | 274 |

[Beşer karenin ham konumları](taban.csv) · [B44 yan görüntü](SwingFwd44W.mp4) · [B45 yan görüntü](SwingFwd45W.mp4) · [B45 oyuncu görüntüsü](SwingFwd45V.mp4)

B45'te 7,466 sn sırasında serbest sol ayağın bir dış noktası zemine yakınken 11,72 cm hareket etti. Karşı tabanın açıklığı yaklaşık 0,09 cm idi. Bu, yükteki destek kaymasıyla aynı olay olarak sayılmadı. Salınım sırasında sürtme ihtimali açık. Kilit aralıklarını tek başına kullanan ölçüm B44'te dahi yalnız 0,055 cm gösteriyordu. Bu yüzden iki ayrı ölçü korunuyor.

![B45 oyuncu kamerasında yaklaşma, yavaş yürüyüş ve duruş](Care45.jpg)

B45'te 3,45–9,18 sn arasındaki 134 örnekte göğse göre bileğin ileri–geri hareketi yüzde 3 ile 97 sınırları arasında solda −7,03 ile +8,74 cm, sağda −6,73 ile +7,83 cm. Yükte görünen diz bükümü medyanı solda 26,21°, sağda 23,01°. Kolların rahatlığı, farklı hızlardaki dirsek–el fazı ve uzun beklemedeki parmak hareketleri için değerlendirme açık.

## 2. Kenardan iniş ve kamera

Başlangıçta R225 C ile 205 cm çıkışta TopC kaydının 5,017–5,059 saniyeleri arasında kapsül 0,8 cm, kamera 121,4 cm hareket etti. Aşağıda eski Grip7 örneği görülüyor. Bu sorun için son B45'te iki omuzda üçer geçerli tekrar henüz yok.

![R225 C, önceki Grip7 kontrolü](Kopma.jpg)

B45, çıkış sürerken oyuncunun tüketilmiş yön komutunu daha erken okuyor. Yakındaki alt yüzeyi birkaç uzaklıkta sorguluyor. Kamera yüksekliğini görünür baş ve gövdeye göre sınırlandırıyor. Son konumun yanı sıra kameranın oraya giderken izleyeceği yol da kontrol ediliyor.

![195 cm eğik çıkış. B44 oyuncu, B45 oyuncu, B45 eşzamanlı dış açı.](Cam45.jpg)

İki sürümde aynı eğik yaklaşma, 28° bakış ve 4,70–6,50 sn arasında sağ yön kullanıldı. B44'te 6,293 sn'de öngörülen konuma göre 16,11 cm sapma, o kare için 8,00 cm sınırı aştı. B45'in 4,40–7,34 sn penceresindeki 51 ölçümünde konum sınırı aşılmadı. **Açı ve görünürlük başarısız.** 5,958 ve 6,522 sn'de açı artıkları 2,688° ve 2,655°. İki karede izin verilenler yaklaşık 2,67° ve 2,64°. Daha önemlisi, 6,02 sn civarında saç kadrajı kaplıyor, 6,27–6,41 sn arasında gövde kesiliyor.

[B44 oyuncu](SlantRb44V.mp4) · [B45 oyuncu](SlantRb45V.mp4) · [B45 dış açı](SlantRb45W.mp4) · [Kamera sınır aşımları](kamera.csv)

## 3. Önceki deneylerden kalanlar

Bunlar B45 için yeniden doğrulanması gereken gözlemlerdir.

- B44'te sağ ve sol koşu frenleri yaklaşık 413 ve 414 cm/sn'de tetiklendi. İki depar denemesinde gerçek ön taban ölçümü ile yaklaşık 477 ve 533 cm/sn görüldü. Bazı önceki tetikler destek şartını kaçırdı.
- B44 RoadGrip gerçek ev turunda 38,744 sn'de sol önkolun kenara giriş tahmini 5,52 mm idi. B45'te dirsek yayı ve avuç dönüşü değişti. Aynı ev turunda tekrar ölçüm bekliyor.
- Ağır düşüşün önceki denemelerinde sol önkolun göğse girişi azaldı. İki ardışık karede saçın tepe kısmı açıldı. Saçın güncelleme sırasını ve görünürlük sınırını değiştirmek tek başına yeterli olmadı. Kök neden açık.
- B44'te 56 saniyelik ev rotasında 1.117 kare ve 128 ms'ye varan kayıt aralığı görüldü. B45'te rota, ekran kaydı açık ve kapalı maliyet farkı ve farklı gerçek hızlar yeniden ölçülmedi.

![B44 ağır düşüş sırasında saç tepesinin açıldığı önceki başarısız denemeler](Sync44.jpg)

## 4. Kabul tablosu

**FAIL** gözlenen kusuru veya geçersiz kanıtı gösterir. **NOT RUN** zorunlu kapsamın B45'te tamamlanmadığını gösterir. Tekil denemeler ayrıca yazıldı. Hiçbir ana teste eski derlemeden sonuç taşınmadı.

| Test | B45 | Elde olan ve eksik kalan |
|---|---|---|
| T1 iskelet ve temas | NOT RUN | Yavaş destek düzeldi. Tüm yüzeyler, iki yönlü erişim, parmak itişi ve sert sınırlar açık. |
| T1a kol | NOT RUN | Yan yürüyüş var. Dört bakış ve üç bekleme pozu eksik. |
| T1b el | NOT RUN | İki elin yakın çekimleri, parmak zincirleri ve iki bırakma eksik. |
| T2 hareket | NOT RUN | Yavaş yürüyüş var. Sürekli koşu, depar, çift yönlü dönüş ve çömelme dizisi eksik. |
| T2a salınım | NOT RUN | İki hız ve koşuda üçer çevrim ile geniş dönüşler eksik. |
| T2b fren | NOT RUN | Üç hızda iki destek ve farklı anlarda yeniden yön verme eksik. |
| T2c titreme | NOT RUN | Altı frenden sonra beşer saniye ve üç kesintisiz bekleme geçişi eksik. |
| T3 destek ve kontrol | NOT RUN | 195 cm sağa iki tanı denemesi var. İki yükseklik, omuz, bütün yönler, iptal, tekrar ve ev kenarı açık. |
| T4 darbe ve denge | NOT RUN | Son sürümde iki yanda tekrar, düşüş, kalkış, saç, giysi ve kontrol doğrulanmadı. |
| T5 kamera | FAIL | Eğik inişte iki açı ihlali ve görünür kadraj kaybı. 205 cm ve diğer engeller açık. |
| T5a koşu kadrajı | NOT RUN | Sabit görüş açısında iki omuz ve üç çevre kıyası eksik. |
| T5b takip | FAIL | İnişte aşırı yaklaşma var. Hareketli bakış, ters yön ve dar alandan çıkış ayrıca ölçülecek. |
| T6 rota ve maliyet | NOT RUN | B45'te kesintisiz ev turu ve karşılaştırmalı maliyet ölçümü yok. |
| T7 kalıcılık | NOT RUN | Tek normal açılış ile beş otomatik Play kaydı var. İki bağımsız temiz açılış, yeniden doğuş ve son serbest Play yapılmadı. |

[Kayıt başına kare, medyan, p95 ve en kötü aralık](kayitlar.csv) · [İki örnek süresini aşan kayıtlar](araliklar.csv) · [Dosya özetleri](SHA256SUMS.txt)

B45'te Knock45, SwingFwd45, SwingRaw45, StillEdge45 ve SlantRb45 için kamera başına toplam 1.045 kare var. Eşleşmeyen video örneği sıfır. Bu, kayıt boşluğu olmadığı anlamına gelmiyor. SwingFwd45'te en uzun aralık 57 ms. SlantRb45'te 117 ms, StillEdge45'te 507 ms, Knock45'te 637 ms görüldü. Birleşik testler için kayıt koşulları iyileştirilmeli.

## Tamamlama isteği

> B45'ten devam et. İlk olarak SlantRb45'in 5,78–6,53 saniyelerini yeniden üret. Oyuncu bakışını korurken karakterin kadrajdan çıkmasını önle. Aynı yaklaşmayı karşı omuz ve son anda vazgeçme ile tekrarla. 195 ve 205 cm çıkışları birbirinden ayır. Yürüyüşün destek kazanımını koru. Sol ayağın serbest geçişini, önkol temasını, ağır düşüşte saç köklerini ve giysi temasını incele. Açık T1–T7 maddelerini aynı son sürümde tekrar çalıştır. İki temiz açılış ve serbest Play sonrasında teknik sonucu bildir. Estetik kabul kullanıcıda kalsın.

Yerelde B45 kaynakları, derleme özetleri, eski sürüme dönüş kaydı ve ham ölçümler saklandı. Kurulu eklentinin 53 dosyası derleme kaydıyla eşleşti. Korunan 12 varlıkta başlangıca göre dosya farkı bulunmadı. Derleme kayıt dosyasının SHA-256 değeri `12f1421c9c68449791de4f537e6ffb94c26d5f70a60c6a35cc7252a0d7e09e27`.

Oyuncu ve ev paketleri bu rapora dahil edilmedi. Normal evde karşılaştırma için Play kapalıyken editör konsolunda `sph.R226.PreviousOnce` bir sonraki Play için R225 C seçer. Bu seçimin otomatik geri dönüşü son sürümde T7 ile sınanmalıdır. Daha eski seçici `sph.R225.PreviousOnce` ayrı bir işleve sahiptir.

