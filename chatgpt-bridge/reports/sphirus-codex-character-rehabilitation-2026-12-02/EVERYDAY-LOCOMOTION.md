# Sphirus · Gündelik yürüyüş, hız geçişleri ve dinlenme

4 Aralık 2026 · sphirus_UE59 · UE 5.9 CL60738873

Ev haritasındaki **normal Play**, `BP_GM_GR_GraceRanger` üzerinden kaydedilmiş `BP_SphirusRehabCandidate` sınıfını açıyor. Kısmi analog girdi gündelik Girl yürüyüşünü, tam ileri girdi tempolu yürüyüşü, Shift koşuyu ve Ctrl ile hızlanma deparı kullanıyor. Son ev rotasında bu dört ailenin de görünen oyuncuda seçildiği kaydedildi.

[1× önce/sonra videosu](everyday-evidence/once-sonra.mp4) · [Ön ve yan karşılaştırma](everyday-evidence/beden-karsilastirmasi.jpg) · [97 saniyelik kesintisiz omuz kamerası](everyday-evidence/kesintisiz-rota.mp4) · [Ev ve ormanda normal Play](everyday-evidence/ev-orman.mp4)

## Yürüyüşte podyum etkisi

Girl Cool tabanlı proje klibinde ayağın öne erişimi, karşılaştırılan GASP Relaxed kaynağından zaten daha kısaydı. Fark özellikle kalçanın destek değiştirirken yükselmesinde ve serbest dizin öne taşınışındaydı. Yeni `A_Sph_Everyday_Walk` klibinde sağ ve sol destek değişimi ayrı eşlendi. Pelvisin yana eğilmesindeki vurgu yumuşatıldı. Serbest bacağın taşıma zamanlaması değiştirildi. Omuz, dirsek, bilek ve parmak hareketi göğüs kafesinin aynı adımındaki hareketle eşlendi.

Çevrim **1,333 saniye**, kök hareketi **149,09 cm**. Kök yolunda ölçülebilir değişiklik yok. Yazarak düzenlenen klipte destekli ayak bileğinin eski yoldan en büyük ayrılması 0,21 cm. Serbest ayağın çevrim içindeki ilerleyişi bazı anlarda 3,73 cm değişiyor. Klipte tam pelvis eğim aralığı 18,41°’den 13,49°’ye indi. Gerçek Play'de aynı hız ve açıyla önden görüntüde adımın ritmi sürüyor, pelvisin iki yana verdiği vurgu azalıyor. Parmak ve ayak derisinin tüm karelerdeki karşılıklı mesafesi bu ölçümün kapsamı dışında.

## Oyuncu hangi klibi gerçekten oynuyordu?

Önceki çalışmada bir veritabanını seçiciye vermekle görünür oyuncunun o aileye geçmiş olması aynı kabul edilebiliyordu. Aktif `ABP_Sph_GASP.Get_MMInterruptMode` eski pozun devamına izin veriyordu. Ayrıca 150 cm/s kısmi analog yürüyüş yalnız hıza göre tempolu aileye giriyordu. Tam W koşulunda doğru veritabanı tek başına uygunken eski yürüyüş başlangıcı **2,56 saniye**, koşu ve depar girişleri sırasıyla **2,25 ve 1,79 saniye** devam etti.

Oyuncunun `SphUpdateContinuousWalkPhase` fonksiyonu kısmi analog girdiyi tanıyor. AnimBP, tek bir proje hız ailesi uygun olduğunda önceki veritabanının devam eden pozunu bırakıyor. Başlangıçta eski bekleme zaten oynuyorsa yeni beklemeye geçebiliyor. İlk uygulamada bu kural frenlemeyi yaklaşık 0,2 saniyede kesiyordu. Bu sürümde bekleme istisnası yalnız eski bekleme klibi ailesi varken çalışıyor. Son yan çekimde frenleme yaklaşık 2,1 saniye sürerken kısa girdi, zıplama ve çömelme normal şekilde işlendi.

## Koşu, depar ve sekiz hız geçişi

Tempolu yürüyüşte Core'un adımı ve Girl ailesinin üst beden hareketi korundu. Girl tabanlı koşuda sol el her çevrimin aynı bölümünde dışarı savruluyordu. Bunun izi kaynakta, sürücü iskelette ve görünür MetaHuman’da vardı. Aynı anda izlenen prosedürel sol kol değeri sıfırdı. GASP Relaxed koşu ve Core Motion referansları, aynı destek ayağına göre karşılaştırıldı. Sabit bir postür eklemeden iki ileri döngüde ve sekiz sağ/sol ayaklı hız geçişinde omuzdan ele yolu ve dirseğin bükülme yönünü yeniden eşledim.

Düzenlenen kliplerde başın, omurganın, pelvisin, kökün ve iki ayağın korunan yollarındaki en büyük ölçülen fark sıfırdı. Ön çekimde koşan görünür sol elin göğüs kafesine göre tepe hızı yaklaşık **661 → 289 cm/s**. Deparda geniş ve güçlü kol hareketi kaldı. Düz yürüyüşteki pelvis düzenlemesi diğer hız ailelerine uygulanmadı. Döngülerin ayak ritmi ve koşudan depara geçerken kaynakta bulunan gövde eğimi korunuyor.

## Fren, rahat idle ve yön değiştirme

Eski iki ayaklı fren kaynakları dirseklerde yaklaşık 24° ve 22° bükülmeyle kapanıyordu. Ardından üç Core bekleme kaynağında dirsekler çoğunlukla 9–11°’ye açılıyordu. Postprocess katmanını geçici olarak devre dışı bırakmak bu farkı gidermedi. Duruş sistemini bütünüyle kapatan karşılaştırmada gövde öne çöktü. Her üç beklemenin özgün nefesi ve destek değişimleri korunarak omuzdan parmaklara dinlenme hareketi uyarlandı. İlk sürümde eller fazla önde asılı kaldı. Son sürüm gevşek dirseği koruyarak elleri özgün dinlenme hattına geri aldı.

Aynı sağ ayak freninden sonraki 7,5–9,7 saniye penceresinde görünür dirsekler önce **15,8° ve 8,9°**, son oyuncuda **24,7° ve 21,2°**. Frenin içindeki ilk destek adımı korunuyor. Kısa girdiyle yeniden hareket, koşudan yürüyüşe dönüş ve geriye geçiş kaydedildi. 45° ve 90° ilerleme yönü değişimlerinde ayak desteği sürerken göğüs kafesi dönüşü birkaç kareye yaydı. Ani ters girdiyle kayıtta önden arkaya pivot ve 180° dönüş klibi de seçildi. Kamera, bu geçişlerde oyuncunun bakışını izlemeye devam etti. Her zeminde ayak ve kıyafet penetrasyonuna ilişkin görsel kabul açık.

## Oynanış ve kalan sınırlar

Son omuz rotası yavaş yürüyüşten tempolu yürüyüşe, koşuya, depara ve tekrar yavaş yürüyüşe sürekli girdiyle geçti. Ardından dönüş, fren ve kısa girdi iki tur tekrarlandı. **62 girdi olayı, 3.725 örnek** kaydedildi. Hareket girdisi hiçbir lokomosyon örneğinde kilitli değildi. Dört hız tablosu tek uygun tablo olduğunda 468/468, 484/484, 568/568 ve 253/253 örnekte aynı tablo gerçekten oynuyordu. Düzenleme sırasında Pose Search indeksi ilk kez oluşturulurken önceki soğuk denemede 12 örnekte henüz bir klip seçilmemişti. Son kaydedilmiş rotada bu sayı sıfır. Yeni bir bilgisayarda veya silinmiş DDC ile ilk açılış ayrıca doğrulanmalı.

Evde 46 saniyede yaklaşık 67,9 metre ve 1.096 örnek kaydedildi. Başlangıçtaki yakın omuz kamerasının pitch açısı yaklaşık −7,9°. Üçüncü şahıs tam beden çekimleri laboratuvarda ön, yan ve arkadan alındı. Kayıt sırasında elde edilen hız laboratuvarda 27,9, evde 23,7 kare/sn. Bunlar kesintisiz 30 veya 60 FPS görsel doğrulaması sağlamıyor. Dış Standalone sürecinde görüntüsüz alternatifle laboratuvar haritası yüklendi ve normal oyun modu başlatıldı. Kullanılabilir Windows commit belleği 3.459 MiB’ye düşünce ikinci süreç durdu. Standalone görsel kabul açık.

195 cm deneme kenarında aynı oyuncu durarak sıçrama, tutunma, yukarı çıkma ve yeniden yürümeyi gerçekleştirdi. Gerçek merdivende W bırakıldığında 5,4–6,4 saniye arasında dikey konum yaklaşık 0,04 cm değişti. S ile indi ve W ile yeniden çıktı. Tüm hareketli platformlar, basamakların görsel deri teması ve tepeden kesintisiz çıkış ayrı kabul gerektiriyor. 12,5 m fiziksel düşüşte W basılıyken ragdoll evresinde kapsül yatayda ilerlemedi. Sol yatıştan sol kalkış seçildi. Önceki testte de görülen görünür bedenin ilk kalkış karesindeki sıçrama açık. Önceki zemini delen geçiş alternatifi kapalı.

## Ev duvarı, orman ağacı ve kalkış

Sağ el ev duvarına değerken bilek dirsekten yaklaşık 10,5 cm aşağıda. Orta ve yüzük parmaklarının uçları bileğin yaklaşık 9 ve 10 cm üstünde. Görünen bedenin 2.055 deri noktasından 45’i yüzeye 5 mm içinde kaldı. Ölçülen en yakın nokta duvarın 0,50 mm dışındaydı. Yaklaşma, teması sürdürme ve uzaklaşma aynı ev oturumunda izlendi. [Duvar ve ağaç görüntüsü](everyday-evidence/el-temasi.jpg)

Sol elde gerçek orman ağacının 131 numaralı HISM örneği doğru algılanıyor. Üretim karakteri yürüyerek yaklaşınca başparmak derisi kabuğun çarpışma yüzeyine yaklaşık 5–6 mm giriyor. Dokuz el noktasından iz sürüp son bilek hedefini değiştiren deneme, durağan temasta deriyi yüzeye yaklaşık 1,6 mm mesafede tuttu. Yürüyerek yaklaşıldığında ise geç evrede en yakın deri 1,15 cm dışarıda kaldı. Bu nedenle deneysel el hedefi çağrısı oynanabilir karakterden çıkarıldı. Çözülmesi gereken kısım, avuç ve diğer parmaklar desteğini korurken başparmağın ayrı uyumlanması.

Durarak tutunma ve yüksekten düşüş aynı oynanabilir sınıfta kaydedildi. Düşüş kaydı kalkışın ilk karesindeki beden geçişini de gösteriyor. [195 cm kenara tutunma](everyday-evidence/kenar.mp4) · [W basılı fiziksel düşüş ve açık kalkış kusuru](everyday-evidence/dusme-kalkma.mp4)

## Performans ve görsel inceleme sınırı

Son ev oturumunda kayıt ve kemik ölçümü kapalıyken 1.510 × 922 görünümde 480 karelik CSV alındı. Yürüme, koşma, yön değiştirme ve durma sırasında ortalama **27,83 ms / 35,94 FPS** ve 95. yüzdelik **30,54 ms** ölçüldü. Oyun iş parçacığı ortalama 25,04 ms, render iş parçacığı 27,21 ms. Bu örnek evdeki belirli rotayı kapsıyor. Dosya `Saved/Profiling/CSV/Profile(20261204_041046).csv`.

Önce/sonra montajı normal hızda çözüldü. Görsel değerlendirmede zaman sıralı kare örnekleri, eş adım fazındaki ön/yan görüntüler ve normal omuz kamerası birlikte kullanıldı. Tüm kareleri bir insanın gerçek zamanlı izlediğine ilişkin bir değerlendirme yok. Laboratuvarın karanlık zemini ve kameraya yakın kadraj nedeniyle ayakların görünmediği bölümler ayak teması kanıtı sayılmadı. İlk kalkış pozu, hareketli desteklerden çıkış, farklı geometrilerde parmak teması ve karakterin yaratıcı kabulü açık.

## Nasıl denenir ve geri alınır?

`sphirus_UE59` içinde `L_GR_SphirusHouse` veya `L_Sph_TraversalLab_Play` haritasında **Play**. Önce analog çubuğu kısmen itin, ardından tam ileri, koşu ve depar girdilerine geçin. W’yi bırakıp fren ve rahat beklemeyi izleyin. Fren sürerken kısa bir ters girdi verin. Proje karakterinin sınıf varsayılanındaki `SphContinuousLocomotion` geniş kapsamlı önceki lokomosyon seçimine döner. Bu sürümün tam geri dönüşünde `casual_owned_search_1204` pawn ve AnimBP’nin, `casual_walk_tables_1204` üç yürüyüş tablosunun, `casual_effort_swing_1204` iki döngü ve sekiz geçişin bu çalışmadaki ilk değişimden önceki doğrulanmış yedeklerini tutar. Yeni proje kliplerini kullanımdan çıkarmak için bunları silmek gerekmez. Daha sonra kaydedilmiş kullanıcı düzenlemelerini geri yüklemeden önce karşılaştırın.

Ham yerel kayıtlar, girdi ve kemik zaman serileri `Saved/LivingLocomotion` altında. Öne çıkanlar `daily-owner-before`, `daily-shipping-rest`, `daily-shipping-chain`, `daily-shipping-house`, `everyday-ledge`, `everyday-fall` ve `everyday-closing-editor`. Yayına yalnız oyun görüntüsü ve proje raporu alındı. Yaratıcı kabul kullanıcının normal Play değerlendirmesine açık.

