# Sphirus — birleşik oynanabilir karakter

3 Aralık 2026 · UE 5.9 CL60738873 · V559 sonrasındaki uygulama

Tek bir GameMode artık ev/orman dünyasında ve traversal laboratuvarında aynı karakteri normal PlayerStart üzerinden başlatıyor. Üretim oyuncusuna iki fizik düzeltmesi kaydedildi. Yeni koşu, durarak tutunma, bağlamsal aksiyon kadrajı, el başına parmak pozu ve destek kazanıldığında oyuncu girdisiyle kalkıştan çıkış oynanabilir alternatifte etkin. Genel animasyon, temas, fiziksel toparlanma ve kamera için görsel kabul açık.

## Oyuncu erişimi ve geri dönüş

Aktif `sphirus_UE59` projesinde `Tools/Play-Rehab.cmd` dosyasını açın. **1** ev/orman dünyasını, **2** traversal laboratuvarını başlatır. Komut satırında `Tools\Play-Rehab.cmd house` veya `Tools\Play-Rehab.cmd lab` aynı seçimi yapar. Olağan hareket, bakış ve Space kontrollerini kullanın. Oturumu kapatıp projede olağan Play komutunu kullanarak üretim karakterine dönün. Kayıt geri yükleme veya harita düzenleme gerekmez.

Açık editörde PIE konsolundan ev için `open /Game/GraceRanger/Maps/L_GR_SphirusHouse?game=/Game/Sphirus/Playable/Rehabilitation/BP_GM_SphirusRehab.BP_GM_SphirusRehab_C` komutu kullanılabilir. Laboratuvarın yolu `/Game/Sphirus/Test/L_Sph_TraversalLab_Play`. Her iki harita bağımsız, render açık UE oyun süreçlerinde de başlatıldı. Loglarda doğru GameMode, gerçek oyuncu örneği ve etkin aday ayarı okundu. Proje tanımı, korunan iki harita ve bulunan kullanıcı kayıtları SHA-256 karşılaştırmasını geçti. İki dünya için kanıt `Saved/CodexRehab_20261201/standalone-1796316078247390600/{lab,house}-result.json`. İki dünyada mevcut `BP_PC_GR_GraceRanger` normal possession ile adayı devraldı; gerçek kamera oyuncuyu hedefledi. Yeni bir PlayerController veya girdi eşlemesi eklenmedi. Fiziksel gamepad ve kayıt/hikâye turu kullanıcı kabulü bekliyor.

## Sahipler, birleşim ve üretim durumları

| Kapsam | Kaydedilen davranış | Kanıt ve sınır |
|---|---|---|
| **Üretim** — `BP_HybridA_Player.ReceiveHit` | Simülasyon yapan karşı bileşenden gerçek, sıfırdan farklı Chaos darbesi geldiğinde oyuncuya iletilen temas normali yönü belirler. Geri sekmiş nesnenin çarpışma sonrası hızından işaret çıkarmak hafif darbeyi ters yöne çeviriyordu. | 1 kg, 600 cm/s yanal darbe. Önce komut Y +138,20, sonra −138,64 cm/s. Ters taraftaki kabul edilen aday darbesinde işaret pozitifti. Her temas mevcut şiddet eşiğini geçmiyor. |
| **Üretim** — `SphApplyContactVelocity`, `IMP_Push`, CMC | Aynı veya sonraki karede tüketilen, fizik olayına ait zemindeki yatay itiş CMC AddImpulse yolunu kullanıyor. Asıl zıplamanın LaunchCharacter bağlantıları korundu. | 30 kg, 600 cm/s testinde yapay Falling iki örnekten sıfıra indi. Üretimde ilk komut Y −392,24, ölçülen hız −132,81 cm/s. Aynı sonuç birleşik oyuncuda da doğrulandı. |
| **Oynanabilir aday** — `BP_SphirusRehabCandidate`, `BP_GM_SphirusRehab` | Mevcut oyuncunun alt sınıfı. Aynı yüz/beden yüklemesi, kıyafet yolu, sürücü/görünür AnimBP, normal kontrolcü, envanter ve hikâye bileşenlerini miras alır. Normal ileri koşu seçimi, tutunma ve tek aksiyon kamera çözücüsü adayda etkin. | İki dünya giriş kaydı ve oyuncu kimliği aşağıdaki kanıt dizininde. Harita varsayılanları değişmedi. |
| **İzole** | PBIK, bütün bacağı/pelvisi tutarlı karıştıran adaylar, V542 orman kamera yolu, gerçek ağaç hedefi, alternatif fiziksel toparlanma. | Aday paketinin transitif bir bağımlılığı olmak özelliğin etkin olduğunu kanıtlamaz. Envanter, 163 uasset ve bir test haritası için sahip ailesini, sınıfı, paket bağımlılıklarını, aday erişimini ve aile düzeyindeki kabul durumunu verir. Kayıtların altısı aday veya modu üzerinden erişilen deney paketidir. |

Üretim Blueprint’inin büyük ReceiveTick grafiğini toplu olarak yeniden üretme denemesinde Windows commit belleği tükendi ve editör kapandı. Önceki kayıt diskte yedekle aynıydı. Temiz yeniden açılıştan sonra `IMP_Push` kullanan tek çağrı hedeflendi. Yaklaşık 13.789 düğümlük grafikteki ikinci LaunchCharacter çağrısı gerçek zıplamaya aitti. Sonuçlar ayrı üretim ve aday PIE dünyalarında alındı. Yazılan oyun paketleri iki yeni oynanabilir Blueprint, üretim oyuncusu ve mevcut adayın `AC_RehabLedge` ile `AC_RehabCamera` bileşenleridir. Dünya, kaynak karakter mesh’i ve üçüncü taraf animasyon paketlerine bu değişiklikler uygulanmadı.

## Beden kimliği ve koşu

Aynı açık koridorda 415 cm/s ileri koşuda normal ileri döngü seçimini değiştirdik. Normal ve tempolu yürüyüşte aktif varsayılanlar ve canlı AnimBP `PSD_Sph_N_Walk_F_Loops` kullanıyordu. Eski kayıttaki genel azaltılmış salınım ataması güncel oyuncuyu tarif etmiyordu. Yürüyüş ailesi ve depar seçimleri korundu.

| Eşleştirilmiş koşu gözlemi | Üretim kaynağı M_Neutral_Run_Loop_F | Aday CM_af_Loco_Jog_Fwd |
|---|---:|---:|
| Görünür boyun → baş segmentinin ileri eğimi, medyan | 45,1° | 22,2° |
| Sürücüde aynı ölçüm | 47,4° | 24,4° |
| Görünür üst omurga segmenti | 25,0° | 7,2° |
| Eller arası mesafe | 34,4 cm | 30,0 cm |

İki koşuda da ilgili duruş katsayısı `PS_LocoK` sıfırdı. Eğilme sürücü pozunda zaten vardı ve yalnız döngü kaynağı değişince görünür bedende de azaldı. Bu sonuç ileri koşunun kaynak seçimindeki payı gösterir. Boyun segmenti bakış yönünün ölçümü değildir. Adayda mevcut chooser’ın yalnız normal ileri koşu yuvası Core Motion döngüsüne yönlendirildi. Ayrı bir taze başlangıçta döngü, kararlı hızda 50 örnek boyunca seçildi. Omuz kamerasında kamburluk azaldı. Koşuya girişte hâlâ öne kapanma var. Yürüyüş, depar, bilekler, parmaklar, yan görünüş ve bütün geçişlerde aynı beden kimliği henüz kabul edilmedi. Kaynak ailelerin tamamını geri açmak için kanıt yok.

## Destek, traversal ve kamera

- **205 cm kenar.** Durarak Space ile gerçek CMC sıçraması yaklaşık 0,75 s, tutunma 0,90 s, platforma çıkış 3,08 s, Walking 5,71 s ve bir sonraki sıçrama 5,96 s. Aynı kurulumdaki 300 cm hedefte gerçek sıçrama yaklaşık 41,8 cm yükseldi ve tutunma gerçekleşmedi. Her yükseklik için fiziksel erişilebilirlik kanıtlanmış değil.
- **Sahiplik.** Tutunmadan tırmanmaya geçişte iki hareket aynı destek bileşenini kullanıyor. Referansı el bırakıldığı anda temizleyen sürüm geçişi kesiyordu. Yeni sürüm referansı iç devir boyunca koruyor ve son sahip bitince temizliyor. Son testte tırmanma 104 örnek sürdü, Walking geri geldi ve eski destek referansı kalmadı.
- **Aksiyon kamerası.** Aynı çözücü içinde ağırlık, gerçek tutunma ve çıkış evrelerine göre sürekli değişiyor. Önceki aç/kapa denemesinde bir örnekte göze göreli 134,3 cm sıçrama vardı. Kaydedilen sürümde en büyük örnekler arası kamera hareketi, karaktere göre 12,0 cm oldu. Kafa, iki el bileği ve iki ayağın tümü %5 ekran kenar payı içinde ve dünya ışınları açık olan örnekler temel kamerada asılıyken 0/43, tırmanırken 38/110 idi. Güncel adayda 85/85 ve 80/104. Ölçüm karakterin kendi saçını, kıyafetini ve parmaklarını örtüp örtmediğini ispatlamaz. Kullanıcının bakış kontrolü özgün yolunda kaldı.
- **Görsel açıklık.** Oyun kamerasından hâlâ avucun yüzeyden kopması, diz/ayakların birbirine yaklaşması ve platforma çıkış kadrajında eksik örnekler görüldü. Merdiven yön değiştirme ve bekleme önceki deneyde ölçülmüştü. Yeni birleşik karakter için merdiven tepesinin ve hareketli desteğin görsel kabulü açık.
- **EnviroSense.** Önceki V522 gerçek ev/orman denemesinde pine HISM112, instance 131 için 74/74 hedef alındı. Sol deri yüzeyinde en derin penetrasyon yaklaşık 2,14 cm, sağda yaklaşık 0,11 cm. Gerçek ağaç algılama ile son el pozu farklı sonuç verdi. Aday standart EnviroSense/Hand Pack yolunu miras alıyor. Yeni HISM müdahalesi izole kaldı. Birleşik adaydaki dar kapsamlı, gerçek el denemeleri aşağıdadır.

Beden durumu için üretimde CMC hareket, Chaos gerçek darbe, traversal bileşeni bağlı destek ve temas evresi, animasyon sürücüsü seçilen kaynak, görünür beden ise son poz üzerinde yetkilidir. Aday kamera bu evre bilgisini tüketir. Güncellenen ortak uzmanlık; segment kütleleri, temas noktaları ve geçerlilik bilgisi bulunmadan pelvisten tam ağırlık merkezi veya yorgunluk sonucu çıkarmaya izin vermez. Çalışma zamanında tam kütle dağılımı, açısal momentum, hareketli destek ve çoklu temas kuvvet çözümü henüz entegre edilmedi.

## Gerçek düşüş ve kontrol

90 kg, 1300 cm/s fizik nesnesinin çarpması dört ayrı yeni oyuncuda tam fizik düşüşü tetikledi. Test, FL durumunu doğrudan kurmadı. Girdisiz, W basılı, W bırakılan ve ters girdi koşullarında fiziksel pelvis simülasyonu 47–49 örnek sürdü. Düşüş anında CMC MOVE_None idi. W ile ivme sinyali 500 cm/s² görülebilmesine rağmen bu sinyal simüle edilen bedene sürekli kuvvet uygulandığının kanıtı değil. Darbe yönünde yaklaşık 320–332 cm yer değiştirme görüldü. Düz zemindeki bu 13 saniyelik denemelerde W ile sınırsız ilerleme üremedi. Toparlandıktan sonra W ile olağan ileri yürüyüş yaklaşık +180 cm/s, ters yönde −150 cm/s, girdisiz ve bırakılmış koşullar sıfırla sonuçlandı. Önceki zemin ışını kaynaklı CT döngüsü ayrı bir doğrulanmış hatadır.

Dört düşüşte toparlanma durumu yaklaşık **6,74–6,76 s** sürdü. Bu ölçüm destekle kesinti eklenmeden önceki dört düşüşü tarif eder. Son adayın dört karşılaştırması aşağıdadır. Hafif ve ağır temas artık farklı davranabilir. Doğal kurtarma adımı, koruyucu eller ve bütün gerçek fizik pozlarından kaliteli kalkış açık.

## Jolt ve meshoptimizer kararı

Projedeki mevcut JoltLab ve AssetFactory kullanıldı. Jolt 5.7.0 commit `cf16769bb0ede9c45d57d06068ff0689e9702f5c` ve meshoptimizer 1.3 commit `9e1f07b159d3cb777f1c67ed31fc11fd117986f4`, ikisi de MIT. Jolt’un eğim, basamak, hareketli platform, duvar yanı, karakter–karakter, quaternion ve mesh shape cast testlerinden yedisi bu çalışmada geçti (6065 assertion). Önceden kaydedilmiş genel test paketinde üç başarısızlık vardı. İzole JoltLab aynı projede Chaos, Jolt ve yalnız animasyon modları ve 14 senaryoyu içeriyor. Ölçek çevirisi cm→m 0,01, yerçekimi −Z. Aynı kahramanın tüm eklem, moment, sürtünme ve kurtarma koşullarında eşlenmiş sonuçları eksik. Bu kanıtla oynanabilir karakterin CMC ve Chaos sahipliği korundu. [Jolt kaynak kodu](https://github.com/jrouwe/JoltPhysics) · [Jolt belgeleri](https://jrouwe.github.io/JoltPhysics/)

Proje sahipli eğimli/dar sırt geometrisinde meshoptimizer 1152 üçgeni 91’e indirdi. 448 dikey sorgunun tümü kaynak ve azaltılmış yüzeye isabet etti. Ölçülen yükseklik farkı makine hassasiyetindeydi. Bu örnek yalnız bu yüzeyin yükseklik sorgusuna ait. Önceki izole 400 nesneli GPU-yüklü sahnede LOD0→LOD3 GPU süresi 28,12→3,74 ms, normal pencerede 2,02→1,80 ms idi. Üretim ormanında aynı kazanım veya VRAM farkı ölçülmedi. Sonuç araç zincirinde proje sahipli sorgu geometrisi için kullanılabilir. MetaHuman, saç, yüz, skin ağırlıkları ve morph hedeflerine indirgeme uygulanmadı. [meshoptimizer](https://meshoptimizer.org/)

## Yerel kanıt ve devam sırası

Aktif proje köküne göre aşağıdaki yollar, ölçümlerin ve görüntülerin asıllarıdır.

| Kanıt | Yol |
|---|---|
| Aday envanteri ve bağımlılıklar | `Saved/CodexRehab_20261201/playable-candidate-inventory.json` |
| Laboratuvar ve ev, normal oyuncu ve kamera | `Saved/CodexRehab_20261201/playable-join-L_Sph_TraversalLab_Play-1796313414439319700.json`, `playable-join-L_GR_SphirusHouse-1796314422600835600.json` |
| Üretim gerçek darbe karşılaştırmaları | Aynı dizinde `joined-hit-light_before-*`, `joined-hit-light_after-*`, `joined-hit-heavy-*` |
| Kayıtlı seçim, 205 cm, erişilemez 300 cm ve son aksiyon kadrajı | Aynı dizinde `playable-motion-1796313415776801800.json`, `1796314552384385400`, `1796314572171491200`, `1796315345105624900` |
| Dört gerçek düşüş | Aynı dizinde `joined-hit-physicalfall_{none,held,release,reverse}-*.json` |
| Önce / sonra gerçek koşu kamerası | `Saved/Recordings/Viewport_20261203-184605_6G2V08EW9Y5WPUXU9DN6OWD30.mp4`, `Viewport_20261203-184930_EVJ92TI56NXTXI90R2QEZ1WNM.mp4` |
| Son tutunma, tırmanma, kamera ve kontrol | `Saved/Recordings/Viewport_20261203-192904_AOUXJP7TGD1BV084II86X9309.mp4` |
| Yazım öncesi yedekler ve izinli paketler | `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/playable_*` |
| Tekrar kullanılabilir uzmanlık | `.agents/skills/sphirus-feminine-motion-direction`, `sphirus-embodied-character-intelligence`, güncellenen GASP teşhis, ileri fizik ve geometri uzmanlıkları |

**A** — İki dünyada tek normal oyuncu teslim edildi. Fiziksel gamepad, envanter/kayıt ve hikâye regresyonu açık. **B** — İleri koşu kaynağı adayda düzeltildi. Ön ve yan A/B çekildi. Depar girişinde ayrı bir öne kapanma var; bilekler, bütün açılar ve karakter kimliğinin nihai kabulü açık. **C** — Destek sahipliği düzeltildi. Gerçek taban/avuç, hareketli temas ve birden çok destek açık. **D** — İki kütüphanenin izole ölçümleri var. Kahraman eşlemeli fizik karşılaştırması ve gerçek dünya GPU/VRAM profili açık. **E** — Gerçek darbe yönü ve zemindeki itiş üretimde. Destekli erken çıkış adayda çalışıyor. Fiziksel poza uygun kalkış seçimi, denge adımı ve koruyucu eller açık. **F** — Adayda durarak tutunma ve aksiyon kadrajı birleşti. Avuç, merdiven tepesi, sol ağaç teması ve orman örtülmesi açık. **G** — Kullanıcı kabulü, bütün hareketlerin tam hız çok açılı incelemesi ve kayıtsız gerçek 30/60 FPS ölçümü açık.

## Son adayın görsel, temas ve kontrol testleri

**Ön/yan beden karşılaştırması.** Üretim oyuncusu ile aday aynı koridorda olağan girdilerle dört kez oynatıldı. Ön/yan her koşu 299–312 oyun örneği üretti. Tanı kamerasının konumu ve geçici ışık sabit kuralla oluşturuldu. Oyun omuz kamerası ayrıca kaydedildi. Yandaki kararlı jogda baş daha dik, önden kollar daha toplu. İvmelenmede, fren geçişinde ve bazı ayak basışlarında sertlik sürüyor. Bir laboratuvar bloğu yan görüntüyü kısa süre tamamen kapatıyor. Birleştirilmiş video gerçek zaman hızındadır; dört ayrı koşunun adım fazları kare kilitli değildir. Dosya `Saved/CodexRehab_20261201/playable-motion-comparison.mp4`, kaynak videoların listesi `playable-standard-views-1796316756424783200.json`.

**Gerçek girdi.** C çömelme, LeftControl depar. 527 örnekli oyun kamerası kaydında 89 örnekte karakter çömelmişti. Normal sıçrama ve iniş de seçildi. Deparda 41 örnekte `M_Relaxed_Sprint_Loop_F` izlendi. 581,7 cm/s medyan hızda görünür boyun segmenti 43,5° eğildi. Öncesinde 122 örneklik `M_Relaxed_Transition_Run_to_Sprint_Rfoot` geçişi 48,4° medyan eğim üretti. Normal ileri jog düzeltmesi bu iki ayrı kaynağa uygulanmadı. `playable-motion-1796317691161465500.json` ve `Saved/Recordings/Viewport_20261203-200811_*.mp4`.

**El pozu ve algılama.** Adayın `GR_Contact` olayı önce ebeveyni yürütür. Mevcut `SphEnviro` bileşenini BeginPlay’de görünür Manny bileşenine ve Visibility kanalına bağlar. Uygun yer hareketinde her elin Hand Pack parmak açma ağırlığı yalnız kendi güncel EnviroSense ağırlığını izler. Taşıma, başka montaj, tırmanma, bağlı tutuş ve fiziksel düşüş bu müdahaleyi dışlar. İlk birleşimde sensör nesnenin doğru tarafıyla örtüşmesine rağmen sürücü mesh’inde ve Vine Wall kanalında her iki elin ağırlığı sıfır kaldı. Aynı düzenekte görünür beden ve Visibility ile sol/sağ değerleri sırasıyla 1/0 ve 0/1 oldu. Diskte kayıtlı adayla yeni başlangıç da aynı sonucu verdi. Son örnekte iki taraf sıfıra döndü. Kanıt `playable-hand-context-1796316786285253500.json`, `1796316796309792400` ve `1796316987251431300`.

**Gerçek ev duvarı.** Olağan oyuncu ve gerçek duvarla aynı rotada, kayıtlı olmayan yüzey 0 temas örneği üretti. Geçici Sensable kaydı ile sağ elde 57 temas örneği ve aynı mesh’e 53 doğrulanmış ışın elde edildi. En yakın gözlenen bilek merkezi yüzeyin 3,23 cm dışındaydı. Ayrı, yerleşmiş tek pozda görünür sağ el/önkol çevresinden her üçüncü vertex örneklendi. Gerçek duvara vuran 2053 örneğin **555’i 1 mm’den fazla içerideydi**, en derin penetrasyon **3,29 cm**. Bu CPU LOD0 ve collision ölçümü morph, kumaş veya WPO kapsamıyor. Parmak ve önkolu ayıran kesin anatomik etiketler kullanılmadı. Otomatik duvar kaydı bu sonuçla açılmadı. Test kaydı, etiket ve overlap ayarı geri alındı. Kanıt `playable-house-hand-1796317020611229100.json`, `1796317033446260500`, `1796317184706552700`.

**Düşüşten gerçekten kontrol edilen çıkış.** Ön ölçümde aktif montaj kaynağı `SphF_am_InjuredBelly_DropToFloor_GetUp`, `FL_Len=7.6` ve `FL_Rate=1.12` idi. W ile ivme hazırken eski FL durumu sabit süreyi bekliyordu. İki görünür ayak bileği ve gerçek yüzey, baş/pelvis dikliği, desteğe göre pelvis izdüşümü ve ayaklar arası yüzey farkı ilk kez 7,81 s’de destek gösterdi; eski çıkış yaklaşık 9,18 s’deydi. Bunlar destek vekilleridir. Adayın yeni `RehabHasUprightSupport` ve `RehabEvaluateRecoveryExit` fonksiyonları yalnız bu gerçek montaj oynarken, pelvis fizik simülasyonu bitmişken ve aynı hareketsiz zeminde 0,1 s kesintisiz destek doğrulanınca gelen hareket girdisini kabul eder. Sadece sahip olduğu montajı bırakır. Yeni hareket veya kamera yöneticisi eklenmedi.

| 90 kg gerçek darbe | FL2 süresi | Destekli erken çıkış | Sonuç |
|---|---:|---:|---|
| W basılı | 5,62 s | 1 | Çıkış örneğinde ileri hız +11,4, sonraki örnekte +39,7 cm/s; normal yürüyüşe döndü |
| Ters girdi | 5,48 s | 1 | Çıkışta −38,2, sonraki örnekte −50,0 cm/s |
| W bırakıldı | 6,75 s | 0 | Yeniden hareket tetiklenmedi |
| Girdi yok | 6,75 s | 0 | Dinlenimde kaldı |

Dört iz `joined-hit-supported_exit_{held,reverse,release,none}-*.json`, karşılığı `joined-hit-support_observe_held-1796317181386432800.json`, oyun kamerası `Saved/Recordings/Viewport_20261203-200400_8TJJ0CFPTLHH3VU0XMJGB85S1.mp4`. Videoda zeminden ayrık görünen kalkış ve karın tutma hâlâ belirgin. Şiddete ve son poza göre kalkış seçimi üretimde çözülmedi. Bu kazanım kontrol zamanlamasıyla sınırlıdır.

**Paylaşılan bilgi.** Aktif proje için Codex app-server skills/list 104 giriş içinde 90 ortak skill’in tamamını döndürdü. Claude tarafında eksik veya adı farklı wrapper yok. İki kütüphanenin 187 girişini tarayan denetleyici sıfır hata ve sıfır uyarı verdi. Yerel `Docs/CharacterRehab_20261201/PLAYABLE-INVENTORY.json` hangi paketlerin hangi sahibi, çakışma riski ve kabul koşuluyla değerlendirileceğini listeler. Kullanıcı kabulü bekleniyor.

**Bağımsız oyun performansı.** Son aday, yeni motor süreçlerinde, normal GameMode ile, 960×540 pencere isteğiyle, sabit zaman adımı ve video kaydı olmadan başlatıldı. İki süreçte de gerçek oyuncuda `RehabSupportExit=True` okundu. UE CSV profiler her dünyada 300 kare kaydetti. Başlangıç ve çıkışı dışarıda bırakan 230 örnekten ölçümler aşağıdadır. Sahneler başlangıç konumunda ve kullanıcı girdisizdir.

| Dünya | Ortalama FPS | Ortalama kare | P95 kare | Ortalama GPU | Ortalama oyun iş parçacığı |
|---|---:|---:|---:|---:|---:|
| Traversal laboratuvarı | 53,6 | 18,67 ms | 20,89 ms | 17,08 ms | 16,86 ms |
| Ev/orman | 36,1 | 27,69 ms | 35,17 ms | 25,92 ms | 19,04 ms |

Evde P95 kare 30 FPS bütçesini aşıyor. 60 FPS kabulü iki sahnede de açık. Arka plandaki editör ile kayıtsız PIE denemesi iki dünyada da yaklaşık 3 FPS’ye kısıldı; bağımsız ölçüm için kullanılmadı. Bu sonuçlar paketlenmiş oyun, tüm rota veya üretim çözünürlüğü garantisi vermez. Loglar `Saved/CodexRehab_20261201/playable-performance-1796317755996306600`. CSV'ler `Saved/CodexRehab_20261201/standalone-1796316078247390600/lab-user/Saved/Profiling/CSV/Profile(20261203_200935).csv` ve aynı dizinde `house-user/Saved/Profiling/CSV/Profile(20261203_201135).csv`. Ev açılışındaki mevcut göl bitki örtüsü ve lab kontrolcüsündeki zamanlayıcı uyarıları ayrı açık konulardır.

**Depar için karşılaştırılan ikinci mimari.** Aynı rota, aynı bedende 4,9–8,0 s aralığında mevcut GASP döngüsü ve Core Motion Run yaklaşık 577 cm/s medyan hızda karşılaştırıldı. Görünür boyun segmenti 43,1°→35,2°, üst omurga 24,1°→17,7° oldu. Geri taşınan el pelvise göre yaklaşık 3,7 cm daha arkaya gitti. Yan kayıtta iki koşuda da bir duvar kısa süre tanı kamerasını örtüyor. Düşük ayak örneklerinin yatay hızı solda 67,2→27,1, sağda 58,4→52,8 cm/s medyan ölçüldü. Her ayak için yalnız 8–10 çift var. Bu ölçüm taban basıncı veya kesin kayma kanıtı değildir.

Mevcut veritabanı ileri döngünün yanında sağ/sol ayakla iki yürüyüşten depara ve iki koşudan depara geçiş içeriyor. Karşılaştırılan Core veritabanında tek klip var. Doğrudan takas dört geçişi kaldırdığı için varsayılan yapılmadı. Geçişleri koruyan karma veritabanı bu turda çalışma zamanı doğrulaması almadı. UE5.9 kaynak kodunda editör C++ yolunda `GetDatabaseAnimationAsset` ve `SetAnimationAssetAt` mevcut. Kullanılan Python ve ObjectToolset arayüzleri özel üye dizisini düzenlemeye açmadı. Sonraki teknik adım, proje sahipli veritabanı kopyasında sadece ileri döngüyü değiştirip dört geçişin ayak fazlarını ve yeni döngüye geçişi yeniden ölçmek. İki geçerli kaydın eşlemesi `Saved/CodexRehab_20261201/playable-sprint-architecture-comparison.json`.

Son kayıtlı beş oyun paketinin SHA-256 değerleri ve yerel tekrar betiklerinin sürümleri `Saved/CodexRehab_20261201/playable-file-verification.json` içindedir. Eski V559 raporundaki ev haritası özeti daha önce yapılmış kullanıcı kaydı nedeniyle güncel başlangıç noktasından farklıdır. Bu turda açılış testleri arasında alınan dünya ve kullanıcı kayıtları karşılaştırması esas alınmıştır. İki yeni uzmanlığın ve çalışan adayın ardından kullanıcının sanatsal/oynanış kabulü hâlâ bekleniyor.
