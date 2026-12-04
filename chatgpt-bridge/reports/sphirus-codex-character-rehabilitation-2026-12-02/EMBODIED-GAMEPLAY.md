# Sphirus — çömelme, beden sahipliği ve fiziksel oynanış

4 Aralık 2026. Aktif çalışma `sphirus_UE59`, UE 5.9 CL60738873. Önceki temel `RESTORED-LOCOMOTION`, rapor commit’i `4fd1d254fa8e91de3f58ef57a37853010d83f708`. Normal ev dünyasında `BP_GM_GR_GraceRanger`, oynanan karakterde `BP_SphirusRehabCandidate` doğrulandı. Özgün Neutral yürüyüş ve koşu, Relaxed bekleme ve depar kullanılıyor. Girl/Core karma seçeneği kapalı.

## Normal Play’de neler değişti?

| Durum | Girdi ve sonuç | Doğrulama |
|---|---|---|
| Koşudan çömelme | C’ye kısa bas. Aynı Enhanced Input eylemi gamepad sağ çubuk düğmesine bağlı. CMC ve animasyon artık sıradan çömelmeye birlikte geçiyor. Hız yeterliyken C’yi basılı tutmak kasıtlı kaymayla sonuçlanabiliyor. | Önceki koşulda dört yüksek hızlı girişten sonra 27, 26, 27 ve 12 kayma örneği görülüyordu. Kısa basış düzeltmesinden sonra aynı dört girişte sıfır. Kapsül yarı yüksekliği 86’dan 60 cm’ye geçti. |
| Engel ve serbest kollar | Bir duvara doğru yürüyüp hareket girdisini sürdür. Elde nesne yokken eski duruş sistemi kaynak klibin köprücük kemiği, üst kol ve önkol hareketini ezmiyor. | Duvar önünde sürücü elleri 56,4 cm açıkken görünen bedenin el aralığı 14,2 cm’ye iniyordu. Düzeltilmiş oynanışta karşılık gelen engel penceresinde en küçük açıklık 41,8 cm. Hızlı çömelip kalkmada 26,4 → 49,9 cm. Bunlar iki el kemiği arasındaki mesafe; tek başına yüzey veya sanat kabulü sağlamaz. |
| Alçak engele takılma | Normal koşuyla 24 cm yüksekliğindeki engelin üzerinden geç. Görünür ayak yüzeye yaklaşır, diğer ayak destek alabiliyorsa yerinde kurtarma klibi oynar. Ters girdiyle kesilebilir. | Eski tepki ayağın 46–54 cm önünde başlıyor, kök hareketiyle 0,73 s içinde kapsülü 288 cm ilerletiyordu. Yeni örnek 0,60 s içinde 179 cm ilerledi; ters girdi tekrarında 0,16 s sonra tepkiyi bıraktı. İki rotada da hareket girdisi kilitlenmedi. |
| Merdiven | Gerçek basamaklara karşı yürüyüp W’yi tut, W’yi bırak, S ile in ve W ile tekrar çık. | Aynı bölgedeki basamak çarpışmaları PIE içinde kaldırıldığında önceki oyuncu 193 örnekte tırmanıyordu. Yeni kontrol basamaksız duvarda sıfır örnekte başlattı. Basamaklı karşılıkta başlangıç, çıkma, bekleme, inme ve platform çıkışı görüldü. Şu anda yayımlanan doğrulama mevcut merdiven bölgelerini kapsıyor. |
| Kasıtlı kayma | Süratliyken C’yi basılı tut. Ayak ya da diz üzerinden kayma ile farklı çıkışlar, kendi GASP veritabanı bağlamlarına yönleniyor. | Önce aynı paket giriş klibi 34 kayma örneğini dolduruyordu. Ayrı kaynak karşılaştırmasında 37 örnek özgün Relaxed ayak üzerinden kayma hareketini kullandı. Normal çömelme tekrarında kayma örneği sıfır. |

[Çömelme öncesi/sonrası](embodied-evidence/kosudan-comelmeye.mp4) · [Duvar yaklaşması öncesi/sonrası](embodied-evidence/duvarda-kollar.mp4) · [Küçük engele tepki](embodied-evidence/kucuk-engelde-kurtarma.mp4) · [Ters yön girdisi](embodied-evidence/kurtarma-sirasinda-ters-girdi.mp4) · [Normal omuz kamerası](embodied-evidence/kosu-comelme-omuz.mp4)

## Kök nedenler ve değişikliklerin sınırı

`BP_Sph_GASPCharacter` içinde animasyon hareket modu, azami ivme, sürtünme ve frenleme birbirinden bağımsız dört yerde aynı “çömelmiş ve 200 cm/s üzerinde” koşulunu kayma olarak yorumluyordu. Dört karar artık aynı girdi niyetini kullanıyor. `BP_HybridA_Player.SphBeginCrouchInput` ve `SphReadHeldCrouch` mevcut tetikleme zincirini koruyor. Eylemin başlaması için basılı tutma süresi beklenmiyor.

Duvar karşılaştırmasında CT olayı, EnviroSense ağırlığı ve montaj sıfırken daralma üredi. `GR_Posture` hız düşünce `PS_LocoK` üzerinden altı görünür kol dönüşünü tekrar uyguluyordu. Yalnız omuz açısı kazancını kapatmak yetersiz kaldı. `SphResolveFreeArmAuthority` ayakta ve elleri boş oyuncuda bu altı çıkışı kaynağa bırakıyor. Taşıma, fiziksel düşüş ve traversal durumları ayrı sahiplerini koruyor. Yeni bir sabit genişlik veya kadınsı poz filtresi uygulanmadı.

Alçak engelde `SphArmGroundTrip`, `SphCheckTripFoot`, `SphBeginGaitRecovery` ve `SphTickGroundTrip` gerçek yüzeyi, görünür iki ayağı, yaklaşmayı ve olası yeniden basma alanını kullanıyor. Ağırlık merkezi tahmini pelvis, gövde ve iki baldırın ağırlıklı ortalamasıdır. Girdi ve yatay taşıma CMC’de. Kurtarma adımının görüntüsü iki proje kopyasındaki kaynak animasyondan gelir. Her olayda fizik simülasyonu ürettiği veya her kaygan zemini çözdüğü iddia edilmiyor.

`BP_Sph_TravZone.SphValidateLadderApproach` ve `SphMeasureLadderRungs` mevcut grid merdiven sahibine girişten önce ayakta yaklaşmayı, omuzdan fiziksel erişimi, üç basamağı, aralıklarını ve tutuş genişliğini sorguluyor. Dünya haritasına yeni tetikleyici kaydedilmedi.

## Denetim ve güvenlik

### Çömelerek hareket ve geçişin gerçek sahibi

GASP Neutral çömelmenin destek ayağı, pelvis, baş, ilerleme hızı ve 3,70/3,83 saniyelik ileri/geri adım ritmi korundu. İki proje animasyonunda köprücük kemiğinden parmaklara 54 yerel dönüş, aynı ayak fazındaki GASP Relaxed kaynaktan alındı. Proje klipleri `A_Sph_Crouch_F_Supported` ve `A_Sph_Crouch_B_Supported`, veritabanı `PSD_Sph_SupportedCrouchLoops`. Ayağın kaynak konumu yazılan kliplerde 0,05 cm toleransla doğrulandı. Relaxed ailesini tüm yönlere yayma denemesinde geri çapraz harekette ayak kayma hızı 90. yüzdelikte 15,9’dan 31,3 cm/s’ye çıktı. İki klipli karşılaştırmada 16,2 cm/s ölçüldü.

Karakterin normal ve tempolu eşleme dizilerini güncellemek ilk taze oyunda yeterli olmadı. Başlangıçta `ABP_Sph_GASP.CM_Vals` yükleniyordu. Aynı dokuz bağlamı sürücüde de güncelledikten sonra 1.650 örneğin 460’ında yeni ileri, 200’ünde yeni geri çömelme klibi seçildi. Sürücüdeki diğer 54 eşleme korundu. Kısa C basışında hem seçilmiş klip hem gerçek blend stack boyunca sıfır kayma görüldü. Ayrı basılı tutma denemesinde özgün ayak üzerinden kayma ve çömelerek çıkış gerçekten seçildi.

Görünen MetaHuman’ın LOD0 yüzeyinde 40 anda kol–gövde, kol–bacak, iki kol ve iki bacak üçgenleri karşılaştırıldı. Başlangıç karşılaştırmasında 10 örnekte bir veya daha fazla kesişme görüldü. Güncel normal Play kaydında 21,82. saniyede, geri yöne dönülürken sol kol–sol bacak arasında bir örnek kaldı. Kısa koşu→çömelme penceresinde gözlenen kesişmeler temizlendi. Bütün olası başlangıç ayak fazları için genel anatomi kabulü açık.

[Normal hızda ileri/geri ve yön değiştirme](embodied-evidence/comelerek-yon-degistirme.mp4) · [Eşlenmiş ön kamera](embodied-evidence/comelmede-kol-hareketi.mp4) · [Kasıtlı kayma](embodied-evidence/kisa-ve-uzun-c.mp4)

### Gerçek çam teması ve omuz kamerası

Mevcut sol el hedefinin sahibi `BP_HybridA_Player.SphSetLeftHandTarget`, çam sensöründeki yüzey düzeltmesini çağırmıyordu. Bilek hedefini doğru izlemesine rağmen sol başparmağın görünen yüzeyi geç temasta 2,39 cm kabuğun içine girebiliyordu. Normal hedef yolu artık mevcut `AC_SphirusWorldHandSensor` üzerinden aynı HISM örneğine parmak, avuç ve önkol örnekleriyle bakıyor. Erişim sınırının içindeki düzeltme tek el hedefine uygulanıyor. Ev duvarı kendi düz yüzey çözümünü kullanıyor.

Gerçek çamın 131. örneğinde iki farklı yaklaşmanın erken, yüklü ve geç temaslarında en yakın deri yaklaşık 0,05–0,14 cm dışarıda ve 1 mm’den fazla içeri giren ölçülmüş deri noktası sıfırdı. Taze normal Play’de test tarafından açılmış herhangi bir özellik olmadan üç ölçüm 0,15 / 0,13 / 0,13 cm çıktı. Karşılaştırma aynı ağaç örneğinin gerçek collision yüzeyine göre yapıldı. Kabuk materyalinin görsel yer değiştirmesi ve diğer ağaç türleri ayrı kapsamdır.

`AC_RehabCamera` yakın omuz kamerasında görünür baş, göğüs ve aktif eli değerlendiriyor. Engel çevresinden dönerken aynı spring arm'ın ikinci çarpışma kısaltması ara göz konumunu bozuyordu. Aynı kamera sahibi dar geçiş boyunca hacim ve göz yolunu çözüyor, çıkınca spring arm’ın eski çarpışma durumunu geri veriyor. İki eşlenmiş geçişte ağaç teması boyunca aktif sol el görünür 56/56 ve 58/58 örnekte kaldı. İki çıkışta 2 cm yarıçaplı gerçek göz yolu kontrolünde engel kesişmesi sıfırdı. İlk karşılaştırma kaydında elle birlikte baş da bütün temas penceresinde görüntü dışındaydı. Oyuncunun kontrol rotasyonu ve nihai kamera sahibi korundu.

[Elin kabukla teması](embodied-evidence/sol-el-agac.jpg) · [Ağaç teması, normal hız](embodied-evidence/cam-agacina-dokunma.mp4) · [Evden ormana kamera karşılaştırması](embodied-evidence/orman-omuz-kamerasi.mp4)

### Yüksek kenarda durarak sıçrama

Hız sıfır olduğu hâlde eski genel traversal seçicisi 195 cm ön yüzde koşarak aşma montajına girebiliyordu. `BP_RehabLedge.SphStandingLipTakesJump` gerçek yüzey omuz hizasının üzerinde ve oyuncu serbestken Space’i mevcut CMC zıplamasına bırakıyor. Teması havadaki gerçek kol erişimi belirliyor. 178, 195 ve 205 cm sınamalarında sıçrama, tutunma ve ikinci Space ile çıkış gerçekleşti. 228 cm örneğinde tutunma ve tırmanma sıfırdı. `SphStandingLedgeIntent` normal karakterde etkin. Mekanik erişim sonucu, her parmak ve her temas karesi için görsel kabul sağlamıyor.

İlk salt-okunur Blueprint incelemesinde geniş grafik çıktısı Windows bellek ayırma sınırını aştı ve ilk editör kapandı. O sırada iki dünya paketi bellekte değişmişti. Diskteki dünyalar, otomatik kayıtlar, kurtarma bilgisi ve kullanıcı kayıtları `Saved/LivingLocomotion/Embodied-Recovery-20261204-1549/verified.json` ile yerel olarak korunuyor. Son kayıttan sonra yalnız bellekte kalmış değişikliklerin tamamı garanti edilemez. Devamındaki işlemler ayrı editör kullanıcı dizininde, paketleri tek tek seçerek yapıldı. Bir merdiven sınıf varsayılanı derlendiğinde laboratuvar alt seviyesi bellekte kirli işaretlendi; dünya dosyası kaydedilmedi.

Oyuncunun kabulü bekleniyor. Geometri ölçüleri ile görüntüdeki beden dili ayrı değerlendirildi. Kayıt hızları gerçek render performansının alt sınırı veya 60 FPS garantisi olarak kullanılmadı.

## Birleşik rota ve gerçek render süresi

Ev dünyasının normal GameMode’unda tek karakterle 68,31 saniye boyunca 2.021 oynanış örneği kaydedildi. Başlangıçta yerleştirilen geçici platform ve merdiven yalnız PIE dünyasında yaşadı. Rotada yavaş yürüme, koşu, depar, kısa C, çömelerek dönüş, yürürken ve koşarken engele takılma, ters girdi, normal zıplama, 195 cm kenara durarak sıçrama, tutunma, tırmanma, platform üzerinde yeniden yürüme, merdivende durma ve yön değiştirme, yaklaşık 46 m düşüş, fiziksel kalkış, gerçek duvar ve çam teması aynı oturumda gerçekleşti. Bu başarılı tekrarın bütün aşamaları oyuncu girdileriyle geçildi. Diğer tekrarlarda merdivende başlangıç veya yerde katlanmış bedenden kalkış takılabildi. Bir başarılı rota bu iki sorunu kapatmıyor. İlk konumlandırmadan sonra karakter aşamalar arasında taşınmadı. [Normal oyun kamerasından kesintisiz rota](embodied-evidence/normal-play-birlesik-rota.mp4)

Kayıt 68,74 saniye sürdü. 30 FPS hedefi altında ortalama 26,29 görüntü/s elde edildi. Video gerçek zamanında oynar. Ayrı Standalone ölçümünde editör kapalı ve görüntü kaydı kapalıydı. 960 × 540 çözünürlükte 175–849. kareler ortalama 16,15 ms, 95. yüzdelikte 18,50 ms sürdü. Aynı aralıkta ortalama GPU 15,11 ms, Game Thread 11,15 ms idi. 125–959. karelerin ortalaması yaklaşık 48 FPS idi. 158. karedeki grafik PSO derlemesi 3,53 saniyelik takılmayla çakıştı. Bu sonuç tüm ev/orman rotasına veya daha yüksek çözünürlüğe genellenemez.

## Normal karakterde fiziksel kalkış, efor ve iniş kamerası

**Kalkış.** Görünür Hazel bedeninin kendi postprocess grafiği korunarak, fizik sonrası tamamlanmış pozun ve gövde desteğinin aynı bileşende devri eklendi. Önceki deneme simülasyonun bir önceki değerlendirmesinden poz okuyordu. Yeni kod simülasyonun bittiği ilk güncellemede tamamlanmış pozu, eski dünya dönüşümüyle eşliyor. Sonraki kalkış karelerinde 15 bölgenin gerçek destek düzlemlerini ve karakterin ağırlıklı deri örneklerini kullanıyor. Normal pawn bir sonraki başlangıç karesinde yalnızca beklenen Hazel postprocess sınıfını değiştiriyor. Normal yürüyüşte kalkış çözümü çalışmıyor.

Taze normal Play’de eşlenmiş yana kalkışta eski ilk karede pelvis 16,87 cm, baş 28,43 cm, sol el 73,68 cm, sağ el 64,44 cm, ayaklar 36,29 ve 37,98 cm sıçradı. Aynı altı ölçüm güncel karakterde kayıt hassasiyetinde 0,00 cm. Dört fiziksel darbe yönünde ilk 1,35 saniyeye ait 68 yoğun LOD0 örneğinde beden alt yüzeyi zemine göre −0,251 ile +0,149 cm arasındaydı. Gerçek montaj seçimi darbe yönüyle bire bir eşlenmiyor. Fiziksel sonuca göre ön, yan ve sırt kalkış klipleri görüldü. Bütün yatışlar ve katlanmış beden için kabul açık. [Normal hızda eski ve güncel fiziksel kalkış](embodied-evidence/fiziksel-kalkis-once-sonra.mp4)

**Efor.** Normal oyuncunun mevcut nefes evresi ile efor değeri yalnızca boşta olan omza uygulanıyor. Depar, fren ve dinlenmede gerçek üst gövde çıktısı ölçüldü. Eforun azalmasıyla etki sıfıra dönüyor. Dirsek ve parmakların kaynaktan gelen salınımı sürüyor. Özgün Neutral/Relaxed veritabanı etkin. [Önden efor ve dinlenme karşılaştırması](embodied-evidence/efordan-dinlenmeye.mp4)

**Kamera.** Yavaş bir platform inişinde eski kamera kenarın arkasına iniyor, ardından bir karede yaklaşık 177 cm atlıyordu. Aynı omuz kamerası artık üst yüzeyi, kenar yüzünü, alt desteği ve kendi hacminin önceki konumdan geçebileceği yolu değerlendiriyor. Karakter aşağıda durursa kamera kenarın oyun alanı tarafına geçip eski omuz açısını geri alıyor. Yedi senaryoda kafa ve göğüs kadrajda kaldı. Kamera hacmi, kareler arası süpürme ve başa görüş hattında engel kesişmesi görülmedi. 70 cm alçak basamak, hızlı koşu, 195 ve 320 cm düşüş, giriş bırakma ve yaklaşık 177° oyuncu bakışı ayrıca denendi. Yedi kaydın sonunda ek optik eğim sıfırdı. Son üç yol yeni doğmuş varsayılan karakterde ayrıca tekrarlandı. [Platform kenarında eski ve yeni kamera](embodied-evidence/platformdan-iniste-omuz-kamerasi.mp4)

**Merdiven.** Kapsül basamak önünde durunca CMC’nin son girdi vektörü sıfırlanabiliyordu. W fiziksel olarak basılıyken önceki giriş dört saniye boyunca başlamadı. Mevcut merdiven sahibi bekleme sırasında karakterin gerçek hareket niyetini de okuyor. W girdisi 0,80 s, yeni tırmanış başlangıcı 1,06 s. Basamak çarpışmaları kaldırıldığında 223 örnekte tırmanış başlamadı.

## Normal Play’deki kapsam ve açık sorunlar

| Oyuncunun sorusu | Gözlenen sonuç |
|---|---|
| Koşudan çömelince uzuvlar doğal mı? | Kısa C ile geçişte yanlış kayma ve ölçülen kol–bacak kesişmeleri giderildi. Sert geri dönüşte ayrı bir kaynak ve harmanlama sorunu sürüyor. |
| Çömelirken eller ve kollar rahat mı? | Özgün ayak ritmini koruyan ileri/geri klipler etkin. Yana ve çapraza geçişleri izledik. Geri dönüşte el bazen uyluğa giriyor. |
| Engele takılınca ve geçişlerde neden kollar kapanıyordu? | Duvarda baskın neden düşük hızda devreye giren duruş çıktılarıydı. Çömelmede buna ayrı bir yanlış kayma seçimi eşlik ediyordu. Ani geri dönüşün tüm karelerinde aynı mekanizma gözlenmedi. |
| Kadınsı postür bütün hareketlerde korunuyor mu? | Boştaki omuz ve kollar kaynak hareketine döndü. Neutral/Relaxed beden dili korunuyor. Tüm hareket aileleri için yaratıcı kabul açık. |
| Fiziksel kurtarma adımı normal yürüyüş ve koşuda çalışıyor mu? | Aynı geçici engelde, gerçek yürüyüş ve koşuda ayrı sekizer kurtarma örneği kaydedildi. Kaygan zemin ve her eğim için kapsam henüz doğrulanmadı. |
| Düşüş ve kalkış anatomisi tamam mı? | Gerçek fiziksel düşme ve bağlama göre seçilen kalkış normal oyunda mevcut. Katlanmış bazı pozlarda yeterli alan bulunsa da mevcut dört kalkış başlangıcından hiçbiri uyumlu bulunmadı. Normal oyuncuda etkin son fizik–animasyon devri ilk kareyi koruyor. Ağır düşüşte katlanmış bedenin bazı tekrarları hâlâ uygun kalkışa geçemiyor. |
| Hangi PBIK ve retarget sonucu etkin? | Önceki fizik sonrası değerlendirme, düzeltilmiş tırmanış yardımcı kemikleri ve özgün üretim retarget’ı korunuyor. Yeni genel PBIK profili ve genel eşit harman profili etkinleştirilmedi. 122 traversal animasyonu ile 77 bölgenin incelemesinde önceden düzeltilen 160 cm sınıfında başka yardımcı kemik sapması bulunmadı. |
| Hangi traversal oyuncunun kontrolünde? | Destekten zıplama, havada yüksek kenar yakalama, ikinci Space ile tırmanma, platformda kontrol ve tanımlı merdivende W/S/durma etkin. Hareket bileşeni duvarda durduğunda merdiven sahibine gerçek ham girdi aktarılıyor. Tırmanışta parmak yüklenmesi açık. |
| Kamera ve çevre teması ne durumda? | Yakın omuz, dar engelde tek kamera yolu, gerçek ağaçta sol el ve düz duvarda dik avuç etkin. Evde 2.053 deri örneğinde en yakın uzaklık +0,05 cm. Parmaklar bilekten 9,44 cm yukarıda. Tüm orman örnekleri ve tüm dar alanlar doğrulanmadı. |
| Normal Play’de ne denenebilir? | Ev haritasında normal **Play** ile başla. Koşuda kısa C ve uzun C’yi, duvara yürürken kolları, küçük gerçek engele teması, Space ile kenar yakalamayı ve merdivende W/S’yi karşılaştır. Kamera ve çam teması varsayılan karakterde çalışıyor. |

Doğrulama düzeyleri ayrı tutuldu. Teknik sonuçlar girdi, CMC, gerçek blend stack, montaj, iskelet, render yüzeyi ve dünya sorgularından geliyor. Görsel inceleme normal hızdaki kayıt ve geçiş karelerine dayanıyor. Kullanıcı kabulü için oyun içi değerlendirme bekleniyor. Bu rapor çalışma ilerledikçe aynı konumda güncellenir.
