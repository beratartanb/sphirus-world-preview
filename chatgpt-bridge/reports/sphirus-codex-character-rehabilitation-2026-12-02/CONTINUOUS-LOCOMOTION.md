# Sphirus · Sürekli beden kimliği ve oynanabilir lokomosyon

4 Aralık 2026 · UE 5.9 CL60738873 · `sphirus_UE59`

**Normal Play** evde ve hareket laboratuvarında `BP_SphirusRehabCandidate` kullanıyor. `SphContinuousLocomotion` bu sınıfın kaydedilmiş varsayılanında açık. Evdeki normal oyun modu, oyuncu kontrolü ve yakın omuz kamerasıyla yürüyüş, duruş, yana yönelme, çömelme ve zıplama kaydedildi. Laboratuvarda aynı sınıf, özellikleri betikten etkinleştirmeden üç tur aralıksız oynatıldı.

[1× oynanış ve eşlenmiş önce/sonra videosu](continuous-evidence/oynanis.mp4) · [Ön ve yan karşılaştırma](continuous-evidence/hareket-karsilastirmasi.jpg)

## Ne değişti?

| Hareket | Normal Play'deki seçim ve gözlem |
|---|---|
| Yavaş yürüyüş | Girl Cool tabanlı proje yürüyüşünün üst bedenine Bouncy ve Moon kaynaklarından destek ayağı fazıyla eşlenmiş omuz, dirsek, bilek ve parmak hareketi aktarıldı. Moon’un destek basış genişliği, bu yürüyüşe özgü alt beden düzenlemesinde kullanıldı. Pelvis ve üst bedenin ritmi korundu. |
| Tempolu yürüyüş | Core ileri yürüyüşün yaklaşık 186 cm/s kaynak adımı korundu. Girl ailesinin göğüs, omuz, kol ve el taşıması buna faz üzerinden uyarlandı. |
| Koşu | Yaklaşık 396 cm/s Girl tabanının sıkı kol taşıması, Girl Run_2 ve Core Jog referanslarından uyarlandı. Düzenlenen ileri koşu döngüsü normal oyuncuda seçildi. |
| Depar | Core’un yaklaşık 502 cm/s temelinde Girl depar ve Run_2 kol taşıması kullanıldı. Sürekli ileri girdi, zemin desteği ve yön uyumu varken seçici sabit depar için ayrı aramaya geçiyor. Kısa hızlanma ile sürmekte olan depar ayrı davranıyor. |
| Başlangıç, dönüş, fren | Ayak değiştiren sol/sağ geçişlerde kaynak adım ve dönüş yolu korundu. Hızdan yürüyüşe dönüş için Epic’in ayrı sol/sağ geçiş pencerelerine sahip tablosu kullanıldı. Geri–ileri yön değişiminde gerçek arama 132 girişli yoğun pivot tablosuna gidiyordu. Proje kopyasında ilgili dört giriş değişti. |
| Duruş ve yeniden hareket | Destek oluşunca mevcut duruş klibinin kol enerjisi o klibin kendi dinlenme pozuna sönümleniyor. Duruş, ağırlık değiştirme, nefes, el teması ve parmak sistemleri normal sahiplerinde çalışıyor. |

## Kök nedenler ve sonuçlar

**Düz kollar ve duruştaki ikinci savrulma.** İlk kayıtta yavaş yürüyüşte görünen sol dirsek ortalama 19° bükülüyordu. Düzenleme sonrasında eşlenmiş hızda yaklaşık 32° ölçüldü. Sağ ayaklı duruş, aynı oyuncu sınıfı ve aynı yan kamera ile yeniden kaydedildi. Beden durmuşken 4,8–5,5 saniye penceresinde sol bileğin göğse göre ileri-geri açıklığı 25,4 cm’den 4,6 cm’ye indi. Geçişin ilk bölümünde kol hareketi devam ediyor. Duruş servosunun ağırlığı iki kayıtta da bu pencerede yaklaşık 0,94’tü. Yürüyüşün sabit hız bölümünde bu ağırlık sıfıra yakındı. Sonuç, sürekli yanlış bir servo açısı teşhisini desteklemiyor.

**Önden çapraz adım.** Girl kaynaklarını ayrı ayrı ölçtük. Cool tabanlı projedeki basışlar vücut ilerleme yönüne göre birbirini geçebiliyordu. MetaHuman son işlemini ve duruş katmanını tek tek kapatmak görüntüyü düzeltmedi. Yalnız yavaş yürüyüş kopyasında iki bacağın kaynak diz bükülme düzlemi ve ayak rotasyonu korunarak ayak yolları dışarı alındı. Üst beden ve pelviste değişim ölçülmedi. Ayak yüksekliğindeki en büyük fark 0,027 cm. Aynı hızdaki 67 görünür beden örneğinde sağ ve sol ayak bileğinin önden izdüşüm sırası önce 25, sonra bir karede tersine döndü. Kalan değer 0,26 cm. Bu ölçü beden yüzeyleri arasındaki üç boyutlu penetrasyonu tarif etmez.

**Depara girişte kapanma.** İlk oyuncu uzun süre yüksek hızı koruduğunda bile arama, koşudan depara giriş klibine geri dönüyordu. Yalnız depar döngüsünü değiştirmek oyuncunun gördüğü hareketi değiştirmedi. Sabit hıza özel seçimden sonra gerçek oyuncuda `A_Sph_Identity_Sprint` oynadı. Yan görüntü giriş klibinde de bağımsız bir üst beden kapanması gösterdi. İlgili proje kliplerinde gövdenin mevcut eğimine bağlı olarak fazla kapanma göğüs ve boyun arasında dağıtıldı, başın bakış doğrultusu ayrı korundu. Hızlı girişte görünen göğüsten başa doğrultunun medyanı karşılaştırılabilir yan rotada yaklaşık 32°’den 19°’ye, sabit deparda yaklaşık 21°’den 15°’ye indi. Düzenleme CMC hızını, karakter boyunu veya diğer lokomosyon ailelerinin pelvisini değiştirmiyor.

## Gerçek girdiler, görüntü ve kontrol

- Son yakın omuz rotası tek oyunda 96,03 saniye sürdü. Analog yürüyüş, W, Shift, Ctrl, çapraz yön, yana hareket, ters yön, kısa dokunuş, fren ve yeniden başlama üç kez tekrarlandı. 1.979 telemetri örneğinin tamamında hareket girdisi açıktı ve seçilen animasyon okunabildi. Kamera açısını koruyan ön, yan ve arka tekrarlar ayrıca kaydedildi. Teşhis açılarındaki dolgu ışığı yalnız o PIE oturumundaydı.
- Uzun duruşta son adım 6,33 saniyede bitti. Normal idle 6,37 saniyede seçildi. Yaklaşık 10 saniyelik bekleme, kısa W girdisi, tekrar yürüme, yürüyüş bırakılırken Space ve çömelip kalkma aynı oyuncuda çalıştı. Girdisiz beklemede el, pelvis ve baş hareketi devam etti. Fiziksel klavye ve analog yaklaşım için Unreal’ın normal girdi yoluna basma/bırakma olayları gönderildi. Fiziksel bir gamepad ile insan kullanıcı testi yapılmadı.
- Oyuncu, durduğu noktadan 195 cm kenara Space ile sıçradı. Gerçek yüzey 14,60 saniyede tutuldu, 16,60’ta tırmanış başladı ve 19,17 saniyeden sonra tırmanış sahipliği bırakıldı. Platformda yeniden yüründü. Bu test merdiven ve hareketli basamak kabulünü kapsamıyor.
- 12,5 m yüksekten W basılı fiziksel düşüşte Chaos simülasyonu, sol yatışa uygun kalkış ve normal yürüyüş durumu tekrar görüldü. Kalkışa ilk geçişte görünen pelvis 16,1 cm, kapsül 39,2 cm yer değiştirdi. Bu görünür sıçrama halen kusurdur. Darbe yönüne göre bütün kalkışlar, günlük kurtarma adımı ve her yüzeyde kamera kadrajı açık.
- Evde normal Play kaydında gerçek omuz kamerası ve güncel karakter kullanıldı. Daha önceki ev duvarı bilek düzeltmesi bu sürümde korunuyor. Elin yukarı, bileğin aşağıda olduğu düz duvar kabulü eğri ağaç gövdesine taşınamaz. Sol çam gövdesinin güncel üretim sonucu aşağıda. Duvar uçları ve iki kolun bütün hareket boyunca deri açıklığı henüz tam doğrulanmadı.
- Oyuncu kamerasıyla çekilen 1.996 karelik laboratuvar videosu ortalama 20,6, ev videosu 12,7 kare/sn kaydetti. İkisi de kayıt ve teşhis yükü altındaki değerlerdir. Videonun zaman çizgisi gerçek süreyi korur. 30 veya 60 FPS performans kabulü verilmedi.

## Ormanda sol el, ev duvarında sağ el

Önceki oyuncu çamın algılama hacmine giriyor, ancak ele gövde hedefi veremiyordu. Kaydedilmiş normal oyuncunun tek EnviroSense bileşeni artık proje sahipli `AC_SphirusWorldHandSensor`. Mevcut stok algılayıcının yerini alıyor. Doğrulanmış `SM_PineTree03` ailesinde sol el için yakın örnekler arasından gerçek çarpışma sonucunu ve aynı örnek numarasını isteyen sorguyu kullanıyor. Sensörün kendi yardımcısı geçici temas kaydını tutuyor. Orman aktörüne genel bir etiket eklenmedi. Düz duvarlar ve sağ el mevcut algılama yolunu koruyor.

- Yeni normal Play oturumunda çamın 131 numaralı örneği işaretsizken bulundu. Sıkıştırılmış bir veri dosyasındaki dinlenme pozundan bağımsız olarak, görünür LOD0 el ve bilek çevresi gerçek oyunda ölçüldü. Sabit yaklaşımda 2.513 örneğin en yakını çarpışma yüzeyinin 0,14 cm dışındaydı. W ile yaklaşık 79 cm ilerlenen geçişte 2.577 örneğin en yakını 0,34 cm dışındaydı. Ayrılırken sol el ağırlığı sıfıra döndü.
- Video kaydı açık tekrarda en yakın örnek 1,48 cm uzakta kaldı. Bu çekimde el bakış yönüne bağlı olarak omuz kadrajının kenarına çıkabiliyor, yapraklar parmakları örtebiliyor. Kabuğun görsel ayrıntıları, her parmağın oturuşu ve hareketli yaklaşımın her karesi hâlâ değerlendirme gerektiriyor.
- Aynı algılayıcıyla ev duvarının sağ elinde 2.053 örneğin en yakını 0,19 cm dışarıda ve 29 örnek yüzeye 5 mm’den yakındı. Orta ve yüzük parmağı uçları bilekten yaklaşık 9–10 cm yukarıda kaldı. Oyuncu ayrıldığında sağ el ve açık el pozu ağırlıkları sıfıra indi.

[Ev ve ormanda yakın el görüntüleri](continuous-evidence/el-temasi.jpg) · [Normal omuz kamerasından kesintisiz orman tekrarı](continuous-evidence/orman-oynanis.mp4)

**Gerçek kare süresi.** Ev dünyasında oyunun 1510×922 editör penceresinde video ve yoğun iskelet izlemesi kapalıyken Unreal CSV Profiler ile 480 ardışık kare ölçüldü. Orman teması da etkin son kayıtta ortalama 29,94 ms (33,4 FPS), 95. yüzdelik 31,93 ms, ortalama GPU 28,25 ms ve oyun iş parçacığı 24,57 ms çıktı. Bu değerler bu ev kesiti içindir. Ayrı Standalone süreçlerinde harita yüklemesi sırasında kullanılabilir Windows commit belleği 3.498, 3.490 ve eşzamanlı derleme azaltılmış üçüncü denemede 3.450 MiB’ye düştü. Test süreçleri koruma sınırında durdu. İki kullanıcı kayıt dosyasının özeti eşleşti. Bu sürümün Standalone oturumu için başarılı açılış kaydı oluşmadı.

## Normal oyuncuyla kesintisiz ev ve merdiven rotası

Evde kendi PlayerStart noktasından başlayan karakter 46,0 saniyede yaklaşık 81,7 m yol aldı. Kısmi analog girdi, W, Shift, Ctrl, fren, yana ve geriye hareket, çömelme ve zıplama sırayla normal girdi sisteminden geçti. Yoldaki engellere yaklaşırken oynanış kontrolcüsüne yatay bakış girdisi verildi. Telemetrideki 571 örneğin tamamında hareket girdisi açıktı. Oyuncu 577 cm/s'ye ulaştı. Dönüşlü orman bölümünde seçici koşu ve depara giriş hareketlerini kullandı. Düz ileri bölümdeki sabit depar döngüsü ayrı laboratuvar kaydında görüldü. Evdeki omuz görüntüsü ayakları sık sık kadraj dışında bırakıyor. Kayıt altında 11,94 kare/sn elde edildi. Hızlı geçişleri ön ve yan laboratuvar kayıtlarıyla birlikte değerlendirmek gerekiyor.

[Ev ve ormanda kesintisiz normal Play](continuous-evidence/ev-orman-rotasi.mp4) · [Laboratuvarda kesintisiz üç tur](continuous-evidence/kesintisiz-lokomasyon.mp4)

Mevcut `Zone_Grid_Ladder` ve normal oyuncu 425 simülasyon örneğinde denendi. İlk yaklaşım testte yerleştirildi, ardından tırmanışı LMB başlattı. W ile yükseliş, W bırakılınca durma, S ile geri iniş, yeniden W ile çıkış ve platformda yaklaşık 2,11 m ileri yürüyüş kaydedildi. 13,47 saniyede merdiven sahipliği bırakılmış, CMC yürüyüşe geçmiş, kapsül çarpışması ve oyuncu hareketi geri gelmişti. Sonraki W ile oyuncu platformun öteki kenarından düştü. Bu merdivenin tırmanış evresinde kapsül çarpışması kapalı. Destek simülasyonu, görünür elin her basamağı kavraması ve serbest çevrede merdiven algılama için kabul bekliyor. Bazı karelerde ayaklar oyun kamerasından görünmüyor.

## Yüksekten düşüş ve kalkışta görünür beden

Düz zeminde 12,5 m düşüşte iki ayrı olay ölçüldü. Fizik sonlandığında mevcut `SphTryPhysicalGetUp` destek doğrulanmış konuma kapsülü yerleştiriyor ve yatış yönüne uyan kalkış montajını başlatıyor. Görünür MetaHuman aynı karede animasyonun başlangıç pozuna geçiyordu. Karşılaştırılabilir sol yatışta mevcut oyuncunun kapsülü 37,8 cm, görünür pelvisi 16,4 cm, başı 37,2 cm ve sol eli 90,5 cm yer değiştirdi.

Görünen 342 kemiğin son fiziksel pozu alınarak yeni kapsül konumuna taşındı. Aynı sol kalkışta pelvis, baş ve iki elin ilk kare yer değiştirmesi yaklaşık 0,1 cm'ye düştü. Sonraki 0,55 saniyede sol elin en büyük kare adımı yine 23,1 cm oldu. Yana tek darbe eklenen tekrarlarda dünya yüzeyine göre gerçek LOD0 deri ölçümü, ilk kare başarısına rağmen geçişi reddetmeyi gerektirdi.

| Aynı yanal darbe, aynı öne kalkış klibi | İlk kalkış karesinde en derin nokta | Geçiş ortasında en derin nokta |
|---|---:|---:|
| Normal oyuncu | Zeminin 13,89 cm altında | 3,76 cm altında |
| Görünür pozdan başlayan deneme | Zeminin 4,54 cm altında | 12,13 cm altında |

Aynı darbenin başka bir tekrarında beden farklı yerleşti ve oyun sol kalkış klibini seçti. Denemenin orta karesinde sol ayak parmakları 24,97 cm zeminin altında kaldı. Darbesiz düşüşte, kalkış başlamadan önce de görünen bedenin en alçak noktası yaklaşık 4,4 cm zeminin altındaydı. Dolayısıyla hem fiziksel sürücü ile görünür bedenin yer teması, hem kalkışın uzuv yolları sorunlu. Yerel eklem rotasyonlarıyla denenen ikinci geçiş de bileği zeminin altına indirdi. Genel bir kalkış filtresi etkinleştirilmedi.

Başarısız yolun normal oyuncu üzerindeki iki çağrısı ve üç deneysel yardımcı fonksiyonu kaldırıldı. Son kayıttan sonra üretim paketinden deneysel animasyon Blueprint'ine bağımlılık kalmadığı, gerçek ev Play oturumunda `ABP_Body_PostProcess` çalıştığı doğrulandı. Karşılaştırma grafiği, tekrar üretim betiği ve işlem öncesi Blueprint yedeği yerelde korundu. Sonraki uygulama için önce görünür beden ve sürücünün aynı destek yüzeyine oturması, ardından diz ve ayakların bu yüzeyi kesmeyen bir yoldan kalkması gerekiyor.

[Kalkış önce/sonra ve normal merdiven oynanışı](continuous-evidence/kalkis-merdiven.mp4)

## Nasıl oynanır ve nasıl geri dönülür?

Aktif projede ev haritasını veya `L_Sph_TraversalLab_Play` haritasını açıp araç çubuğundaki **Play** düğmesine basın. Varsayılan oyuncu aynı sınıftır. Önce analog çubuğu kısmen itip bırakmak, sonra W ile yürüyüp Shift ve Ctrl ile hızlanmak farklı aileleri gösterir. Normal başlangıç için CMD gerekmez.

Bu lokomosyon seçimini geri almak için `/Game/Sphirus/Playable/Rehabilitation/BP_SphirusRehabCandidate` sınıf varsayılanlarında `SphContinuousLocomotion` özelliğini kapatıp yeni Play başlatın. Yalnız çam entegrasyonunu geri almak için aynı sınıfta `SphWorldTrunkTouch` özelliğini kapatın. Sonra yeni Play oturumu başlatın. Bu özelliğin açılmasından önceki yedek `continuous_trunk_default01.json` içindedir. Tam dosya geri dönüşünde bu çalışmadan hemen önceki oynanabilir Blueprint, `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/continuous_player01.json` içindeki doğrulanmış yedektir. `continuous_play_default.json` yalnız son açma adımından önceki yedeği gösterir. Ayak hattı ve üst gövde düzenlemelerinin ayrı yedekleri `continuous_footprint01.json` ve `continuous_effort01.json` içinde. Daha sonraki kullanıcı kayıtlarını korumak için geri yüklemeden önce mevcut dosyayı karşılaştırın.

**Son durum.** Ev haritası son kayıttan sonra normal Play ile yeniden açıldı. Kamera pitch −8,16°, girdi açık, 14 adet kimlik veritabanı eşlemesi, tek EnviroSense sahibi ve dört yardımcı nesne doğrulandı. PIE kapatıldığında yüklü ev haritası ve kullanıcının başlangıçtaki iki kaydedilmemiş harita paketi korundu. Yeni kaydedilmemiş Content paketi kalmadı. İki oyun kaydı SHA-256 karşılaştırmasını geçti.

**Yerel kanıtlar.** `Saved/LivingLocomotion/` içinde `sources.json`, `authored-pilot.json`, `authored-rest.json`, `effort-receipt.json`, `footprint-receipt.json`, `reverse-decel-tables.json`, `final-rest.json`, `final-shoulder.json`, `final-house.json`, `final-ledge.json` ve `final-fall.json` bulunur. Her son çekimin `-video.json` dosyası orijinal kesintisiz MP4'e gider. Proje animasyonları `/Game/Sphirus/Playable/Rehabilitation/Locomotion/Continuous` altında. GitHub teslimatı oynanış görüntüsü ve belge içerir.

**Kabul durumu.** Hangi kliplerin ve geçişlerin gerçek oyuncuda çalıştığı doğrulandı. Yakın omuz ve görünür tam beden kaydında düz kollar, duruş savrulması, çapraz basış ve depar girişinde kapanma için önce/sonra farkı izlendi. Bütün hız ve yönlerde eksiksiz deri teması, her oyuncu ve kamera bağlamında doğal beden dili ve kullanıcı kabulü açık.


Kalkış karşılaştırmaları `Saved/LivingLocomotion/getup-*.json` ve `surface-*.json`; temiz kapanış ve normal ev doğrulaması `closing-editor-integrity.json` ile `closing-house-runtime.json` içinde. Merdiven girdileri, dünya konumları ve çıkış `Saved/CodexRehab_20261201/zone-control-normal-play-ladder.json` dosyasındadır.
