# SPHIRUS R226 · B47 · Evde hareket ve darbe karşılaştırması

19 Aralık 2026 · UE 5.9.0 CL 61469031 · L_GR_SphirusHouse · İnceleme sürümü

**Sonuç** — Evde varsayılan davranış A olarak korundu. Mix, yürüyüşte önkolun dışa açılmasını azalttı. Dirsekler bir miktar dışarı çıktı. Temiz Epic örneği C ve estetik onay açık. Jolt deneysel kaldı.

[Normal Play](Play.mp4) · [Yürüyüş](Kol.mp4) · [Zıplama ve engel](Asma.mp4) · [Fizik karşılaştırması](Darbe.mp4) · [Disk ölçümleri](Alan.md)

## Kurulum ve tekrar

Aynı açılış haritasında PIE başlamadan konsola bir seçenek gir. Sonraki tek Play bu seçimi tüketir. Seçimi iptal etmek için Play öncesinde `sph.ABJ.Next A` yaz. Karakter, giriş ve kamera korunur. Yeni ayarlar için üretim kararı verilmedi.

| Komut | Kapsam |
|---|---|
| `sph.ABJ.Next A` | B45 davranışı, varsayılan |
| `sph.ABJ.Next B` | Serbest harekette özel üst gövde ve kol müdahalelerini ayırır. Giysi payını da etkilediği için yalnız teşhis |
| `sph.ABJ.Next Arm` / `sph.ABJ.Next Torso` | Kol veya gövde katkısını tek tek ayırır |
| `sph.ABJ.Next Mix` | Serbest yürüyüşte kol düzeltmesini azaltır. Giysi ve temas kontrollerini tutar |

C açık. Değiştirilmiş GASP projesi ve içe aktarılan 1.688 paket temiz Epic örneği yerine kullanılmadı. [Envanter, kaynaklar ve tahminler](Alan.md) · [Sonuçlar](cleaned.jsonl).

## İlk ölçüm

Evde BP_F219_Test_R219_C, BP_PC_GR_GraceRanger ve BP_Sph_CameraManager. CharacterMesh0 üzerinde ABP_Sph_GASP, Manny üzerinde A215 ile ABP_A51_Anatomy ve ABP_A164_Anatomy. Yüz F219. ML ağırlığı 1. Hareket sürücüsü tek. Örneklenen hareketlerde M_Relaxed_Stand_Idle_Loop, M_Neutral_Walk_Loop_F ve A_AV12_Walk_Stop_F_Lfoot_Mom2 görüldü. A215 gövdesinin nötr şekli değiştirilmedi.

[İlk A/B videosu](EvAB.mp4) · [Faz eşleşmesi](phase_ArmA46_ArmB46/summary.json) · [Sol fren ve ters kalkış](SolFren.mp4) · [Sağ fren](SagFren.mp4) · [Zıplama ve alçak engel](Atlama.mp4)

![İlk yürüyüş](EvAB.jpg)

- Aynı kaynak klip, zaman, taban evresi ve yakın hızda 85 hareketli eşleşme. Hız farkı en çok 0,79 cm/sn. Aktarım sonrası yönlere göre hesaplanan bilek farkı A ve B'de benzer, sol ve sağda yaklaşık 3,16 ve 3,03 cm. İskelet oranı ve referans eksenleri de bu ölçüyü etkiler.
- İlk büyük ayrışma kol işleminin 1 → 2 bölümünde. A'da medyan bilek değişimi 8,99 / 5,65 cm. Giysi payını içeren 3 → 4 bölümünde 0,96 / 0,62 cm. Birden fazla işlem içeren iki bölümün toplamlarıdır. Özel müdahale kapatılınca sol önkol dışa açılımı 5,51 → 2,61 cm'ye indi. Sağ dirsek 6,13 → 9,00 cm'ye çıktı. B'de sol el şortun önüne geliyor. El ile uyluk ekseni arasındaki en küçük mesafe kumaşa nüfuz ölçümü sağlamaz.
- İlk dönme denemesinde fren zamanı kaçtı. Girişi erkene alıp iki koşulu tekrarladım. PathA/B içinde yaklaşık 150 → 180 → 414 cm/sn. Sol fren 5,979 / 5,995 sn'de 413,45 / 413,49 cm/sn, ardından beş saniyeden fazla bekleme ve ters kalkış. StopA/B sağ fren 4,372 / 4,369 sn'de 412,16 / 412,45 cm/sn.
- BeamA/B gerçek kalkış ve inişten sonra geçici PIE engelinde AM_Sph_Vault_Window_Run ile geçti. Kalıcı harita değişmedi. Yüksek tutunma kapsamı açık.
- İki ardışık karede kilit işaretli ve aynı taban noktaları yere yakınken 0,5 cm üzeri yatay hareket arandı. ArmA/B en yüksek 2,32 / 2,31 cm. PathA/B 0,61 / 0,60 cm. Sağ fren örneğinde eşik aşılmadı. BeamB'de 1,91 cm sapma var. Bu tarama tam ayak kilidi kabulü sağlamıyor. Ayrıntılar [ayak desteği kayıtlarında](support.json).

Kısa karşılaştırmalar kamera kayıtlarının ortak sürelerini gerçek zaman damgalarıyla 1× gösterir. Üst sıra tanı kamerası, alt sıra oyuncu görüşüdür. Farklı örnekleme zamanlarında ilgili anda mevcut son kayıtlı görüntü kullanılır. Kaynakların aralıkları [zamanlama kaydında](video-timing.json). Kayıt örnekleme sıklığından oyunun performansı çıkarılamaz.

## Yeniden deneme · B47

[Üçlü yürüyüş](Kol.mp4) · [A–Mix karşılaştırması](phase_TrialA47_TrialMix47/summary.json) · [A–B](phase_TrialA47_TrialB47/summary.json) · [Yalnız kol kapalı](phase_TrialA47_TrialArm47/summary.json) · [Yalnız gövde kapalı](phase_TrialA47_TrialTorso47/summary.json)

![Evde B47 yürüyüşü](Kol.jpg)

Aynı hareket bölümünde her değişken A ile ayrı eşleştirildi. Sayılar gövdenin dışa bakan ekseninde medyan farklardır. Omuzdan dirseğe ve dirsekten bileğe cm cinsinden ayrı izdüşümler ölçüldü.

| Seçim | A ile eşleşen kare | Sol / sağ dirsek | Sol / sağ önkol |
|---|---:|---:|---:|
| A, Mix ile eşleşen bölüm | 66 | 5,21 / 5,20 | 6,26 / 6,14 |
| Mix | 66 | 6,34 / 6,44 | 5,05 / 5,08 |
| B | 59 | 6,83 / 7,30 | 3,65 / 3,12 |
| Arm | 66 | 6,86 / 7,23 | 3,68 / 3,25 |
| Torso | 64 | 5,12 / 5,31 | 6,25 / 6,21 |

Yalnız kol katmanını ayırmak B'deki değişimi büyük ölçüde tekrarladı. Gövdeyi ayırmak aynı değişimi yaratmadı. Mix, bileğin yandan geride takılmasını azalttı. Şort payını içeren aşamanın etkisi 0,79 / 0,76 cm'den 2,21 / 2,78 cm'ye çıktı. Dirsekler biraz açılıyor. Mix'te kilitli taban taraması 0,60 cm, A'da 0,63 cm. B'nin freninden sonra solda parmak ile uyluk ekseni arası 5,00 cm'ye indi. Mix'i fizik deneyi için seçtim. Serbest dolaşımda, yön değişiminde ve tüm giysi pozlarında kusursuz temas kabulü vermedim.

## Kısa fizik deneyi

[Doğrudan darbe](Darbe.mp4) · [Eşikten geçiş](Kapi.mp4) · [Sabit engel kontrolü](Temas.mp4) · [Ölçümler](reaction.json) · [Eşlenmiş görünür beden](TorsoOff47_deltas.csv)

![Hafif itiş sonrası](Darbe.jpg)

Önceki kayıtların kapsamı ayrı tutuldu. [3 Aralık](https://github.com/beratartanb/sphirus-world-preview/blob/4aeff6a10a7394bbd5d8c3a876f72876ab863bc2/chatgpt-bridge/reports/sphirus-jolt-meshopt-2026-12-03/README.md) laboratuvar, [J192](https://github.com/beratartanb/sphirus-world-preview/blob/2567b8c6426460335cc50ad8209140689233e0b1/chatgpt-bridge/reports/sphirus-av12-post-h184-r189-j193-2026-12-15/README.md) doğrudan darbe ve [R224](https://github.com/beratartanb/sphirus-world-preview/blob/5c46ae027247f1c020b6e0646b896f15e85e7a82/chatgpt-bridge/reports/sphirus-av12-r224-ue59-gecis-durus-2026-12-17/README.md) çevrimdışı yüzey çalışması olarak incelendi.

SphirusJolt ve SphABJ19 yalnız 14008 oturumunun dış modülleriydi. Varsayılan otomatik Jolt sistemi devre dışı kaldı. SphLivingHumanComponent içindeki diğer kullanım yolunun Chaos'a dönüşünden bağımsız, FSphJoltWorld kullanan iki dünya hazırlandı. Birinde itki var, diğerinde yok. Sabit ortam ikisinde de bulunuyor. CMC kök ve ayak desteğini, GASP klip ve geçişleri korudu. Sürücünün spine_02 altındaki poz farkı test adaptöründe sınırlı süreyle uygulandı. Sürekli dışa açık bir fizik katmanı eklenmedi. Sürücüye yazmak ile görünür Manny'de iyileşme ayrı izlendi.

- Mix ile önce temassız yürüme ve durma. İki üst kolun 1,80 kg'lık sürücü gövdelerine kütle merkezinden sırayla 1,98 N·s, 1,98 N·s, ardından sola 2,79 N·s kontrollü itki. Üçü de doğrudan komut, çarpan bir cisim yok. Olaylarda oyuncu hızı sıfır. İlkinde sağ ayak fren klibi, diğer ikisinde rahat bekleme aynıydı. Ayrı Play çalıştırmaları olması nedeniyle poz evreleri kare kare özdeş değil. Önceki 450 ms ile sonraki 580 ms, zaman farkı en fazla 36 ms olacak şekilde karşılaştırıldı.
- Off, Chaos, Jolt kayıtlarında yerde destek kaybı, girdi engeli ve aynı anda iki fizik yazarı görülmedi. Son yürüme komutunun planlanan zamanından 1 cm/sn üzeri hıza 98 / 124 / 128 ms geçti. Bu örnekleme ve komut zamanını da içeriyor. Gecikme farkı bir kareden küçük. Kilitli taban taramasında en büyük hareket 1,07 / 0,98 / 0,95 cm.
- Chaos etkinliği ilk 43–45 ms sonrasında görüldü, son etkin örnek 320–327 ms. Jolt ilk yazımı 44–46 ms, son yazım 319–331 ms. Bu süreler anatomik denge toparlanmasını ölçmüyor. Üç itki boyunca 21 kare yazım, en çok 1,14° döndürme, Chaos simülasyonu kapalı, 120 Hz'de 1.206 adım. Son örnek 1.200, kapanış 1.206. Ana gövdede kapalı koşula göre darbe sonrası en yüksek el farkı Chaos'ta 0,59 cm ve Jolt'ta 0,38 cm. Aynı ölçüm öncesinde 0,65 ve 0,34 cm. Güçlü bir tepki veya belirgin sekme ayrıştırılamadı. Kumaşla bütün parmak temasları ve bağımsız denge adımı açık.
- Oyun iş parçacığı medyan / p95 ms değeri kapalı 28,97 / 38,13, Chaos 29,27 / 38,49, Jolt 29,99 / 37,58. İki dünyanın çözümü medyanda 0,76 ms, adaptör dahil 0,89 ms ve p95 1,15 ms. Tek kurulum 51,29 ms. 24 kare/sn sınırlı çift kameralı gözlemde görüntü belleği uyarıları vardı. Bu koşullardan saf Chaos maliyeti veya bir performans üstünlüğü çıkarılamaz.
- İlk Door serisinde iki başlangıç reddi, Jolt'ta başka poz sahibine karşı koruma oluştu. Reddedildi. Edge serisinde basamaktan sonra durup üçü için aynı yolu tekrar denedim. Jolt 120 sabit şekli aldı, 52 öğeyi atladı. 381 adımda temas başlangıcı sıfır. Farklı pozlama özellikle oyuncu kamerasında görülüyor. Kapı kasasına çarpma veya bağımsız tepki kanıtı yok.
- Pozitif kontrolde Play sırasında yerleştirilen, kapsül ve kamera tarafından yok sayılan sabit küpün ön yüzü Y = −354,5 cm. Jolt sol el, önkol, köprücük ve üst kol dahil 6 temas başlangıcı buldu. Örnek el teması Y = −354,517. Çözücü API'si sabit nesne kimliği vermiyor, noktanın düzlemle uyuşması konumsal kanıt. Temas iki dünyada da bulunduğundan doğrudan itki farkı yok ve yazım sıfır. Bu kontrollü engel kapı kasası testinin yerine geçmez. Hareketli, örneklenmiş veya karmaşık yüzeylerin tamamı taşınmıyor.

Jolt yalnız bu denemede kullanıldı. Otomatik darbe, temasla dengelenme ve kontrol kalitesinde ana sisteme geçişi haklı çıkaran fark görülmedi. [Çözücü ölçümleri](physical.json) test sonuçlarını gösteriyor. Ham izler ve kaynak kod yerelde tutuldu.

![Eşik](Kapi.jpg)

![Kontrol kutusu](Temas.jpg)

## Görüntü ve çalışma kaydı

İlk hareketli eşleşmede ArmA46, 6,547 sn, motor karesi 2751, M_Neutral_Transition_Run_to_Walk_Lfoot. Sol bilek 1 → 2 aşamasında 25,76 cm değişti. Bu değer kısa bir anı gösteriyor. Tüm yürüyüşü temsil etmiyor. Karşılaştırma çiftlerinin zamanları, karşılık gelen ayak ve klip adları her phase_*/pairs.csv içinde.

[Kesintisiz önden bekleme](StillMix47W.mp4) · [Aynı bekleme, oyuncu kamerası](StillMix47V.mp4)

![Kendiliğinden başlayan duruşlar](IdleThree19.jpg)

İki kamerada 1.769'ar kare, 88,946 sn. Aynı piksele sahip ardışık kare yok. En büyük aralık 111 ms. İlk üç katman LookFloor 8,94–19,04 sn, WeightShift 36,94–42,69 sn ve Idle_Break_v02 58,38–63,28 sn. Klip adı anatomik ölçüm sayılmadı. 84,23'te başlayan LookRight kaydın sonunda hâlâ etkin. Önden eller görülüyor. Otomatik pozlama değişimi ve ince bitki titreşimi var.

[Kapanan yan kamera](Engel.mp4) çekiminde dallar aşma anını örtüyor. Bu nedenle görüntüden temas kabulü verilmedi. Zıplama → iniş A'da 2,770 → 3,282, Mix'te 2,737 → 3,269 saniye. İkisinde de AM_Sph_Vault_Window_Run ve 5,429'da normal harekete dönüş var. Mix'te bir kilitli taban çifti 0,59 cm hareket etti.

Testler yerel editörde gerçek zamanlı PIE ve betikli girdiyle yapıldı. Serbest girişte de tuşları ve bakış yönünü test aracı verdi. Ana kamera 1280×780, ikincil kamera 512×640. Sade arka plan kullanılan yan görüntülerde çevre katmanı gizlendi. Videoların yan yana sürümleri ölçeklendi. Tekil kamera kayıtları ve süreleri yerel kanıt klasöründe. Paketli sürüm ve elle oynanış bu denemenin dışında kaldı.

## Dosyalar ve geri dönüş

- UE 5.9 projesi `sphirus.uproject`. [Önceki ev sürümü](https://github.com/beratartanb/sphirus-world-preview/blob/01260178df71e18c2b916293cf24c7af50b0af14/chatgpt-bridge/reports/sphirus-r226-b45-durum-2026-12-18/README.md). [R225 oynanış](https://github.com/beratartanb/sphirus-world-preview/blob/fc9f16f5726be179dd7e9f5ae2a1b473e4a3cfc4/chatgpt-bridge/reports/sphirus-r225-evde-oynanis-2026-12-18/README.md).
- SphAnatomyML eklentisinde B45'e göre farklar ArcSample226.cpp/.h, ArcSwing226.inl, ArcFingers226.inl, SphArc.cpp, Contact226.cpp, ISphABJ19.h, Details226.inl, tanımlayıcı ve iki modül DLL'i. [B45](Build45.json) ve [B47](Build47.json) kurtarma kayıtları ayrı. Yalnız davranış için A yeterli. Dosya düzeyinde dönüşte canlı özetleri denetle, daha yeni çalışmanın üzerine yazma ve B45 kaynaklarını kapalı editörde yeniden derle. Dış fizik modülleri normal açılışa dahil edilmedi.

## Normal açılış ve son Play

[Serbest Play](Play.mp4) · [Alçak engel, açık yan kamera](Asma.mp4) · [Çalışan bileşenler ve seçim](normal-play.json) · [Koruma özetleri](files-verified.json) · [Video denetimi](video-checksums.json)

![Serbest Play](Play.jpg)
![Yan kamera ve ev oyuncusu](Asma.jpg)

- Yalnız .uproject ile yeniden açıldı. Normal GameMode BP_GM_GR_GraceRanger, kontrol edilen karakter BP_F219_Test_R219. HairMain2 ve HairLoose2 görüldü. Pawn dosyasındaki H215 Groom ve F219/H215 Binding adları da okundu. A215 ve F219 canlı kayıtta görüldü. Wear48 üst ve şort, ML Deformer ağırlığı 1. Bu kapsam saç telinin, giysi temasının veya ML'in yeni görsel kabulünü içermiyor.
- C komutunda uyarı ile A'ya dönüldü. Mix ile alçak engelde normal yürüyüşe 5,368 sn'de dönüldü. Yeni yan kayıtta kollar açıkça görülüyor. İlk iki sütun B46 A/B, sağdaki dış fizik modülleri olmadan açılmış B47 Mix. Ayrı koşularda geçiş zamanları aynı kareye denk gelmiyor. Desteğin taramasında 0,53 cm'lik bir sapma kaldı.
- Ardından Mix, B ve seçimsiz Play. Görünür ana zincirde seçim kaydı 4 → 3 → 0, tüketilen üst gövde maskeleri 1 → 49152 → 0. Serbest rotada W, sağa D, geri S ve kontrol dönüşü yaklaşık −90° → −112° → −90°. Üçünde de hız sonunda sıfır. Toplam iz uzunlukları 7,55 / 7,49 / 7,53 m. Son karede kontrol edilen Pawn değişmedi.
- Kalıcı dosya tarafında üretim haritası, oyuncu ve seçilen 12 kritik dosya başlangıçtaki SHA-256 değerleriyle aynı. Kurulan B47'nin 54 dosyası derleme kaydıyla eşleşiyor. Açılıştaki ev paketi için oturum başına ayrı kurtarma kaydı tutuldu. Editör kapanmadan önce boş kayıt kuyruğu, kapalı PIE ve sıfır kirli paket doğrulandı. Oturum kilidi bırakıldı. Daha önce de görülen ScriptCore.cpp 1097 Stack.MostRecentPropertyAddress uyarısı açılışı durdurmadı, kök nedeni açık. Ortak bilgi denetiminin önceki ve sonraki sonuçları 154 biçim hatası ve 2 uyarı, eklenen iki satır ayrı olarak 0 hata ve 0 uyarı verdi.
- İnceleme tercihim Mix. Bir sonraki geçerli karşılaştırma için temiz ve uyumlu Epic örneğinde önce kendi mankenini, ardından aynı A215 zincirini sınamak gerekir. Ana hareket, R226 genel kabulü, estetik onay ve üretim değişikliği açık.

## Süre ve disk

Saatler İstanbul yerel saatiyle 19 Aralık 2026 tarihine ait. Süreler kısmen çakışıyor. İşlemci zamanı ya da birbirine eklenen süreler olarak okunmamalı.

| Aşama | Gözlem |
|---|---|
| Başlangıç ve temizleme | Yaklaşık 00.06.40'ta başlandı. 00.07.52 ilk disk ölçümü, 00.10.59 son temizlik grubu |
| İlk teşhis ve yürüyüş | B46 hazırlığı, derleme, editör ve ilk iki çekimin ardından 00.21.53'te EvAB.mp4 hazırdı, başlangıçtan yaklaşık 15 dk sonra |
| Hareket ve ara ayar | B46 ilk çekim 00.20.25. B47 ayrıştırma 00.48.13'te başladı. Ara süre derleme, açılış ve komut beklemesini de içeriyor |
| Derleme | UBA yerel yürütme B46 83,01 sn ve B47 81,41 sn. Dış adaptörün son iki denemesi 15,54 ve 18,72 sn. Son derleme başarılı |
| Fizik | Kaynak ve adaptör çalışması hareket incelemesiyle birlikte yürüdü. Üç koşul ve olumlu kontrol 00.52–01.02 arasında. İlk başarısız kapı geçişi dahil 10 kayıt |
| Çekim ve bekleme | Üç oturumda toplam 36 kayıt. Planlanan çekim süreleri toplamı 474,33 sn. Kaydedilen başlangıç beklemeleri yaklaşık 293 sn. Video dönüşümü ve bellek beklemeleri bu iki değere dahil değil |
| Normal açılış | 01.07.30 civarında yeniden açılış, motorun bildirdiği 137,69 sn. Son kayıt grubu 01.11.19'da başladı. Editör 01.14.20'de kapandı |
| Doğrulama | 11 karşılaştırma veya kontrol videosu ve iki kesintisiz bekleme kaydı, toplam 13 dosya sonuna kadar çözüldü. C üzerinde kaldırılan 152 kopyanın tamamının bağımsız kaynağı son kontrolde boyut ve SHA-256 ile yeniden eşleşti |

**Son alan ölçümü** · 01.16.24. Başlangıç 4.581.216.256 bayt (4,27 GiB), temizlikten hemen sonra 4.893.675.520 bayt, kapanış sonrası 3.814.170.624 bayt (3,55 GiB). İlk ve son ölçüm arasında net değişim -731,51 MiB. Temizlik anındaki 339,52 MiB artışa karşın testler, derlemeler ve diğer sistem yazımları sırasında sürücüdeki boş alan azaldı. Tüm fark tek bir nedene bağlanamaz. Temiz C için 12–15 GiB tepe tahminine göre hâlâ yaklaşık 8,45–11,45 GiB ek alan gerekiyor. Eski UE 5.8 ve motor, tekil kaynaklar, kurtarma kayıtları, Git geçmişi ve uzak depo korundu.


[13 video için SHA-256](video-checksums.json) · [Kayıt zamanları](video-timing.json) · [Yayın dosyalarının SHA-256 listesi](SHA256SUMS.txt)
