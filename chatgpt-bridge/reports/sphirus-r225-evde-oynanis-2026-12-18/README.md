# SPHIRUS R225 · Evde normal Play

18 Aralık 2026 · UE 5.9.0 CL 61469031 · Geliştirme projesi · Kısmi oynanış doğrulaması

**L_GR_SphirusHouse → Play** tek oyunculu editör oturumunda C ile başlar. Konsol, özel harita, yükleme komutu veya karakter seçimi gerekmez. Aşağıdaki test girdileri yalnız ölçüm oturumlarında üretildi. Estetik karar ve yayımlama bekliyor.

**Deneme.** Önce yürüyüp Shift ile koşun. Hızlanınca Ctrl ekleyin. Fren ortasında yana veya geriye dönün. Erişilebilir bir kenara karşı Boşluk ile tutunup W + Boşluk ile çıkın. Tepede yönü değiştirin. Önceki oyuncuyla kıyaslamak için Play kapalıyken editör konsolunda bir kez `sph.R225.PreviousOnce` çalıştırın. Sıradaki ev Play’i A, ondan sonraki C olur. İsteğe bağlı `sph.R225.Version` oyun içinde etkin seçimi gösterir.

## Önce eski ve yeni oyuncuyu izle

| Kayıt | A veya C | Süre ve örnekleme |
|---|---|---|
| [YardA 1×](YardAV.mp4) | A · Önceki | 56,273 sn · 1308 kare · 0 ardışık eş kare · en uzun aralık 107 ms |
| [Yard7 1×](Yard7V.mp4) | C · Son | 56,379 sn · 1287 kare · 0 ardışık eş kare · en uzun aralık 500 ms |
| [CompoundA 1×](CompoundAV.mp4) | A · Dar rota | 53,914 sn · 1098 kare · 4 ardışık eş kare · en uzun aralık 632 ms |
| [FinalC 1×](FinalCV.mp4) | C · Dar rota, önceki kamera | 53,275 sn · 1230 kare · 0 ardışık eş kare · en uzun aralık 127 ms |
| [Track6 1×](Track6V.mp4) | C · Koşu tekrarı | 42,604 sn · 946 kare · 1 ardışık eş kare · en uzun aralık 567 ms |
| [Nook7 1×](Nook7V.mp4) | C · Odunluk | 14,588 sn · 335 kare · 0 ardışık eş kare · en uzun aralık 588 ms |

| Aynı giriş zamanı | Önceki A | Son C |
|---|---|---|
| Tutunma, 1,7 s | ![A](YardAframe0.jpg) | ![C](Yard7frame0.jpg) |
| Çıkış, 8 s | ![A](YardAframe1.jpg) | ![C](Yard7frame1.jpg) |
| Koşu, 23,6 s | ![A](YardAframe2.jpg) | ![C](Yard7frame2.jpg) |

İlk deneme harekete açık gerçek ev çevresinden başlıyor. İnceleme platformu 195 cm. İlk tutuşu bırak, yeniden yaklaş, tutun ve çık, tepede yön değiştir, tekrar hızlan, depar iste, fren, geri komut, çömelme ve sıçrama dizisi. Oyuncuya konum veya poz sıfırlaması uygulanmadı. Oyunun görsel saatine bağlı ışık ve ilk destek ayağı değişebilir.

**Yeniden açılış.** Son kurulu iki oturumda UE 5.9.0 CL 61469031 yalnız proje dosyasıyla açıldı. Otomatik tuşlar normal Play çağrısından ve possession kontrolünden sonra verildi. Tırmanış ve yeniden doğuş ayrı ölçüldü. Ana haritalar ve karakter Blueprint’leri yerinde kaldı. Eklentinin 18 dosyası dağıtılan sürümle, denetlenen 16 korunmuş proje dosyası öncesiyle aynı özeti verdi. İki Slide geçişinin geri dönüş kopyaları yerelde doğrulandı.

**Ne değişti?** Güncel görünüm ve M katmanı normal ev oyuncusuna taşındı. Giyinik görünür bedenin tutuşu onarıldı. Yaprakta ve odunlukta kapanan kameraya yerel koruma, yüksek kenardan çıkış için geçiş düzeltmesi geldi. Yakın ve sert dönüşte kamera hareketi hâlâ hissedilebilir.

**Kamera tekrarları.** Sağ komutu aynı tutuldu. Grip6’da oyuncu kısa süre kayboldu. Son iki tekrarda 205 cm üstüne yerleşti ve 5,06 s civarında kadrajda kaldı. İki son kayıt da aynı omuz tarafından geldi. Eski denemedeki karşı taraftan devir birebir yeniden oluşmadı. Kadraj sorununun her durumda çözüldüğü söylenemez.

**Rota sınırı.** Dar dönüşte FinalC arka arkaya birkaç kez yavaşladı. Hız eşiğini değiştirmeden daha açık bir çemberde A ve C’yi yeniden çalıştırdım. Bu rota, sorunlu dönüşün düzeldiğini göstermiyor. Aşağıda iki rotanın verisi de bulunuyor. 315 cm/s üzerindeki kesintisiz bölüm, depar isteğini de içeriyor. Başlangıç dışarıda olduğundan iç mekân zinciri sınanmadı.


**Kesintisiz rota.** YardA 19,187–41,839 s arasında 22,652 s, Yard7 19,431–41,515 s arasında 22,084 s boyunca 315 cm/s üstünde kaldı. Son C’de iki tutuş, en yüksek 501,79 cm/s, kapsül yarı yüksekliği en az 60 cm. Eski ve son oyuncu aynı rota ve giriş planıyla denendi. Denetleyici aynı rotaya yönlendiriyor, dünyada birebir aynı iz garanti edilmiyor.

**Kötü örnekler.** Yard7 kamera adımının 190,18 cm olduğu iki örnek arasında oyun zamanı 400 ms ilerledi, kapsül 162,52 cm katetti. Bitişik kayıt aralığı 500 ms. Kamerayı tek başına suçlamak için yeterli kanıt yok. 205 cm tekrarında da erken bir 594 ms boşluk görülüyor. Bu yüzden kamera sürekliliği açık. Kırmızı bütçe uyarıları, sert arka ışık, koyu köşeler ve giysideki kesişimler korunmuş görüntülerde incelenebilir. Otomatik pozlama, ışığın yönü ve kahverengi şortun cilde yaklaşan rengi değerlendirmeyi zorlaştırıyor.

**Yön karşılığı.** Son C’de sağdan sola girişte ilk yönlü ivme 84 ms, hız 211 ms, geriden ileriye 83 ve 208 ms. YardA ve Yard7 toplamında dört ters girişte hız yanıtı medyan 209,5 ms, en yüksek 234 ms. On bırakmada hızın 5 cm/s altına inmesi medyan 256 ms, en yüksek 358 ms. Son C’nin iki ters girişinde de daha alçak eklem sağdaydı. İki karşı destek fazının eşit başarısı kanıtlanmadı.

**Serbest Play.** Ölçüm oturumu bitirildikten sonra yeni Play açıldı. Otomatik tuşlar ve geçici platform olmadan kamera hedefi kontrol edilen oyuncuydu. Hareket ve bakış engellenmiyordu. Aktif karakteri kullanıcının incelemesine bıraktım.

![Serbest Play başlangıcı](Free700000.png)


| Son inceleme | Koşuda yere yakın XY, cm/s | Kamera adımı, cm | Uzuv uzunluğu aralığı, cm |
|---|---|---|---|
| YardA | 151 / 18,34 / 131,878 | 1528 / 13,38 / 56,016 | 8 / 0,026 / 0,263 |
| Yard7 | 172 / 5,874 / 113,401 | 1325 / 15,087 / 190,176 | 8 / 0,025 / 0,184 |

Hücreler örnek sayısı / medyan / en yüksek değer sırasındadır. Ölçüm koşulları aşağıda.

## Sürüm ve görüntü

| Evde ilk oyuncu A | Güncel birleşim C |
|---|---|
| ![A önden](Then4View000000.png) | ![C önden](Now4View000000.png) |
| ![A yandan](Then4View100000.png) | ![C yandan](Now4View100000.png) |
| ![A arkadan](Then4View200000.png) | ![C arkadan](Now4View200000.png) |
| ![A çapraz](Then4View300000.png) | ![C çapraz](Now4View300000.png) |

Gerçek PIE, sabit tanı kameraları. Ortam ışığı ve canlı bekleme pozu değişiyor. Ölçülü hız karşılaştırmaları aşağıdaki omuz kamerası kayıtlarında. Duruşta şort, yeşil tişört ve gevşek kol hattı seçiliyor. Gölge yüzü değerlendirmenin önünde engel. Bu turda yüz, saç ve beden yeniden şekillendirilmedi.

- **A** evin özgün BP_SphirusRehabCandidate_C oyuncusu. Eski görünüm ve hareket zinciri karşılaştırma için korunuyor. A, BP_HybridA_Player sınıf adından tahmin edilmedi. Gerçek possession okundu.
- **B** aynı evde BP_F219_Test_R219_C gövdesi ve güncel görünümle M kapalı tanı. **C** aynı sınıf, M ve tutuş düzeltmesi açık. Bu sınıf mevcut Rehab oyuncusundan türemiş. Harita GameMode’u BP_GM_GR_GraceRanger_C ve BP_PC_GR_GraceRanger_C korunuyor. SphAnatomyML evde ilk girişten önce oluşturulacak sınıfı seçiyor. Sonradan ikinci oyuncu bindirilmiyor. Paketlenmiş sürüm ve ağ oyunu kapsam dışı.
- CharMoveComp kapsülü, ABP_Sph_GASP ve UEFN son işlemi görünmeyen CharacterMesh0 sürücüsünü yönetiyor. Görünür Manny üzerinde SKM_A215_Body, MI_A202_Body, ABP_A51_Anatomy ve ABP_A164_Anatomy, PHYS_AV11d_Body var. SKM_F219_Head, H215 Main ve Loose, R219 bağlantıları, kaş ve kirpikler, Wear48 tişört ve şort birlikte. ML_R216 ağırlığı 1. Bu değer öğrenilen yüzey faydasını ölçmüyor.
- Hareket ayarları M 66708627, Style222 2147479743, Layer221 2147352535. Tırmanışın el hedeflerini AC_RehabLedge sağlar. Omuz görünümünü BP_Sph_CameraManager ve Rehab kamera zinciri taşır. Jolt veya Kimodo için burada çalışan ikinci bir sürücü kanıtı yok. Eski, reddedilmiş yalnız kol stili eklenmedi. Tam beden alternatif set, özellikle karşı ayaktan fren, koşu–depar ve tekrar hızlanma için yeni karşılaştırma gerektiriyor.
- UE 5.9’da FromSlide ve ToSlide içindeki eski MovingComps erişimleri mevcut Mover getter’ına taşındı. Eşikler korundu. Yeniden yüklemede iki derleme hatası tekrarlamadı. Kayma hareketinin bütün dalları denenmedi.

## Tutuş ve kontrol iadesi

A195 tutunabildi. B195 ve ilk C195 aynı yükseklikte iki el şartını sağlayamadı. C195 sağ bilek arama hatası medyanı 60,39 cm idi. Görünür kolda hedefe kalan mesafe son pozda yeniden çözülüyor. Omuz–dirsek ve dirsek–bilek yarıçapları ve avuç yönü korunuyor. Yalnız arama ve tutuş durumlarında çalışıyor. Kabul mesafesi ve çıkış animasyonu süresi değiştirilmedi. İlk arama ile tutmuş el ayrı değerlendirildi. Clean195 tutuşunda 22 örnekte sol/sağ medyan 5,97/5,83 cm, en büyük 6,60/6,46 cm. Yakalamada kısa süreli daha iyi hizalanma sürekli sıfır hata anlamına gelmiyor.

| 195 cm, aynı geç giriş | Destek zamanı | Kendi hareketi | İlk ayak ayrılması | Son konum X, Y |
|---|---:|---:|---:|---|
| Bırak | 4,896 s | Yok | — | 901,2 / −219,9 |
| İleri | 4,922 s | 77 ms | 233 ms | 1160,5 / −219,8 |
| Geri | 4,920 s | 115 ms | 231 ms | 741,8 / −219,9 |
| Sağ | 4,919 s | 143 ms | 241 ms | 900,2 / −151,2 |

Her dal bir koşu. Üç yön için medyan ve en uzun yanıt 115 ve 143 ms. Ayak ayrılması 233 ve 241 ms. Eşleştirilmiş denemelerde 4,20 s’ye kadar aynı giriş, ardından istenen yön. Destek ölçütü ardışık iki örnekte kapsül merkezi kenardan en az 25 cm içeride, altı üst düzleme 5 cm yakın, pelvis en az 75 cm yukarıda, baş pelvisin en az 45 cm üstünde, iki ayak bileği kenarı geçmiş ve yüzeyden 3–12 cm uzakta. Ardından uçuş dışında komut doğrultusunda 40 cm/s² üstü ivme ve 3 cm/s üstü hız arandı. İlk adım göstergesi bir bileğin 14 cm’yi aşması. Bunlar taban kuvvet sensörü veya animasyon bitişi ölçümü değil. Kayıt aralığı kadar zaman belirsizliği var. Tepede sürekli girdi için ek bir bekleme dayatılmadı.

**Eğik ve erişilemeyen yüzey.** Slant5 rotasında 28° görüşle ilk yaklaşma kaçtı, ikinci deneme tuttu ve bırakıldı. Tall5, 355 cm geçici duvarda tutuş sayısı sıfır. Deney engelleri normal evde kalmaz. Bunlar gerçek haritadaki bütün duvarları temsil edemez.

| İlk yaklaşma | İkinci tutuş | Erişilemeyen duvar |
|---|---|---|
| ![İlk](Slant5frame0.jpg) | ![İkinci](Slant5frame1.jpg) | ![Duvar](Tall5frame0.jpg) |

## Dış temaslar

Geçici simülasyon küpü gövde yanına yöneldi. [Temaslar](Hits.csv) hem çarpışma bileşenini hem normal impulsu içerir. 6 kg ve 280 cm/s ile sürüklenme görülmedi. 30 kg ve 600 cm/s ile A tek temasta 23.776, C tekrarında 23.586 impuls aldı. İlk kullanıcı girdisinden önce tepe hızları 135,02 ve 133,60 cm/s, yanal yer değiştirmeleri 26,31 ve 25,92 cm. İkisinde de montaj devreye girdi. Aynı başlangıcın diğer C koşusunda iki ayrı temas 7.882 ve 11.932 verdi, tepki montajı ve yer değiştirme görülmedi. Tepkinin temas bölünmesine duyarlılığı açık. Pelvis simülasyonu ve düşme durumu devreye girmedi. Ağır düşüş, ayağa kalkış ve bunlarda kontrol iadesi doğrulanmadı.


## Koşu, fren ve hareketin okunması

[Hız ve süreler](Motion.csv) · [Dağılımlar](Stats.csv) · [Yere yakın örnekler](NearGround.csv) · [Fren ve ters giriş](Stops.csv) · [Açılışlar](Sessions.csv)

A ve C için aynı tuş zamanlaması, normal oyuncu kamerası ve aynı rota takip kuralı kullanıldı. Dönüşler ve çarpışmalar farklı konumlara götürüyor. Aynı zaman, her kayıtta aynı dünya konumu demek değil. Kamera doğrultusunu ölçüm betiği değiştirdi. Betik dışarıdan girdi üretti, kapsülün konumunu ayarlamadı. Gerçek insanın serbest oynanış hissi açık.

**TrackA ve TrackC.** Koşu bandı 355–445 cm/s, kapsül ayakta, zemin hareketi. Görünen sekiz uzuv parçasının en yüksek uzunluk aralığı A’da 0,205 cm ve C’de 0,265 cm. İnce esneme hissini büyük bir kemik uzaması açıklamıyor. Bedeni topluca kalınlaştırmadım. C’de pelvisin kapsüle göre dikey konumu medyan −4,84 cm. Göğsün hareket yönünde pelvise göre öne mesafesi medyan 12,75 cm. El–omuz yön izdüşümünün mutlak medyanı 11,30 cm. Hacim ve temas kalitesi için bu üç değer tek başına yetmez.

| İz | Yere yakın örnek | XY hız medyanı ve en yüksek | Kamera adımı örnek | Medyan ve en yüksek |
|---|---:|---:|---:|---:|
| A | 146 | 21,11 / 316,09 cm/s | 1076 | 13,29 / 141,29 cm |
| C | 141 | 4,71 / 111,69 cm/s | 962 | 16,41 / 36,71 cm |

Ayak ön eklemi iki ardışık ölçümde zeminden 0,5–5,5 cm, dikey değişim 1,4 cm’den az, süre 7–100 ms aralığında. Bu tarama itişi de içerir. Dizinin sonundaki hızlı ayrılmayı kesin ayak kayması saymıyorum. Adım fazı ve karşılaşılan engel farklı olduğundan değişimi yalnız M’ye bağlamıyorum. Kamera adımı da kare süresinden etkilenir. TrackC’de 4,008–27,727 s aralığında yatay hız 315 cm/s üstünde kaldı. Bu 23,719 s içinde depar isteği de var.

En baskın yığın kaydında BHouse içinde M_Neutral_Walk_Loop_F, TrackC içinde M_Neutral_Run_Loop_F ve M_Relaxed_Transition_Run_to_Sprint_Lfoot görüldü. Farklı koşu–depar geçişi seçilse de sürekli bağımsız depar döngüsü doğrulanmadı. A ve C çömelme girdisinde kapsül yarı yüksekliği 86 → 60 cm. Tam hızda kolların ve topukların karşı açıdan uzun kaydı, destekten desteğe adım aralığı, el–şort ve gövde karşı dönüşü açık.

Çıkış ölçümünde ilk destek anında kontrolcü girdiyi genel olarak yoksaymıyor. Ancak hareket modu 5 ve montaj hâlâ etkin. İleri 4,960, geri 4,999, sağ 5,018 ve bırakma 4,974 s’de tutuş durumu ve ağırlığı sıfırlanıp montaj sonlanıyor. Böylece destekten sonraki kalan zorunlu hareket ve giriş karşılığı ayrılabiliyor. Kontrol kaybı pahasına montaj hızlandırılmadı.

## Omuz kamerası

| Önce | Son aday |
|---|---|
| ![Yaprak](CHouse_5.7800000.png) | ![Geçit](Nook7frame0.jpg) |
| ![Karakter görüş dışında](Corner4_10.800000.png) | ![Köşede görüş](Nook7frame1.jpg) |
| ![Yalnız aşağı eğme](Test5_10.800000.png) | ![Geri çıkış](Nook7frame2.jpg) |

Normal omuz kamerası. İlk satır yaklaşık 5,78 s, diğerleri aynı bölgedeki farklı geçiş anları. Dinamik ışık değişiyor. Görüşü kapatan çarpışmasız sarmaşık parçaları yalnız yerel oyuncu için geçici olarak gizleniyor. Odunluk kamerayı sıkıştırdığında iki hat boyunca küre taramasıyla boş alan kontrol edilip kamera yukarıdan omuza bakıyor. Yön kontrolü, mekân ve engelin çarpışması korunuyor. Geri çekilince omuz kadrajı geri dönüyor. En sıkışık anda bakış hâlâ dik, ışık karanlık ve omuz–kumaş kesişimi görülebiliyor.

![Sıkışma sırasında omuz ve tişört](Nook6frame1.jpg)

## Nasıl okunur

[Örnek zamanları ve kayıp aralıkları](Frames.csv) · [Dosya özetleri](SHA256.txt)

- 1280 × 780 PIE görüntü alanı, HUD ve kenar boşluklarıyla, gerçek duvar saatiyle 1× değişken kare aralığı. Kare eklenmedi, boş anlar atılmadı. Kare CSV’sinde özetler kodlama öncesi JPEG verisine aittir. Oyun FPS’si bu dosya sıklığından çıkarılamaz.
- Oyun dosyasında t_s test başlangıcına göre oyun zamanı, elapsed_s kayıt başlangıcına göre duvar saati, game_s motorun dünya zamanıdır. input ölçüm betiğinin en yakın tuş isteği, move alanları son hareket girdisi, ignore kontrolcü engeli, mode hareket modu, state tutuş aşaması, reach el ağırlığı, L ve R hedef hataları. Boş hücre gözlenemeyen alan. claim, pelvis_sim ve FL yaklaşık 5 Hz örnekten gelir. Bilek hatası yalnız geçerli hedefte anlamlıdır. Yükseklik 999 ise zemin bulunamadı. clip ve weight animasyon yığınında en baskın kaynak ve kalan karışım payıdır. Son kemik pozunun ağırlığını göstermez.
- Stops, gelen hız en az 60 cm/s iken giriş değişimini izler. Yön hızının 3 cm/s, ivmesinin 40 cm/s² üstüne geçmesi veya komut bırakıldığında hızın 5 cm/s altına inmesi aranır. Sonraki komuta kadar sonuç yoksa hücre boş kalır. Mesafe net XY yer değiştirmesidir. Düşük eklemin tarafı yalnız yaklaşık destektir.
- A195, B195, C195 ve Clean serisi ara denemeler. Track, Exit, AHit4 ve diğer kısa kayıtlar ilgili değişiklik turundan. Nook6, Grip6, Track6, YardA, Yard6 ve FinalC kamera düzeltmesinden önceki derlemeden. Nook7, Grip7 ve Yard7 son derlemeden. Oyun dosyaları tam kayıtları içerir, örnek görüntüler seçili anlardır.



## Çıkış kamerası

| 205 cm, sağa devam | Hemen önce | Kontrol geçişi | Sonra |
|---|---|---|---|
| [Grip6](Grip6V.mp4) | ![Önce](Grip6frame0.jpg) | ![Sıçrama](Grip6frame1.jpg) | ![Geri](Grip6frame2.jpg) |
| [Grip7](Grip7V.mp4) | ![Önce](Grip7frame0.jpg) | ![Geçiş](Grip7frame1.jpg) | ![Geri](Grip7frame2.jpg) |
| [Repeat7](Repeat7V.mp4) | ![Önce](Repeat7frame0.jpg) | ![Geçiş](Repeat7frame1.jpg) | ![Geri](Repeat7frame2.jpg) |

- Grip6 kamera yer değişimi, n / medyan / en büyük cm, 162 / 6,308 / 221,846
- Grip7 kamera yer değişimi, n / medyan / en büyük cm, 160 / 5,57 / 121,445
- Repeat7 kamera yer değişimi, n / medyan / en büyük cm, 158 / 4,229 / 121,288

Kayıtların üçünde de hedef 24 kare/sn sınırı ve aynı sağ komutu kullanıldı. Eski durumda kamera oyuncuyu kısa süre kadraj dışında bırakıyordu. Çözüm yalnız uzun kameralı çıkıştan dönüşün ilk 0,56 saniyesinde büyük yanal fark varsa devreye girer. Konum için iki çarpışma kontrolü yapılır. Kök hareketi ve kontrolcü yönü değiştirilmez. Kamera tarafı girişler aynı olsa da değişebildiğinden bu üç sayıyı tüm çıkışların başarısı olarak genellemiyorum.

## Teslim kapsamı

İki son başlatmada yalnız proje dosyası kullanıldı. Normal editör Play isteği gönderildi. Geçici tanı aktörleri ve girişler doğuştan sonra PIE içinde kullanıldı. [Oturum ve bileşen tablosu](Sessions.csv) içinde Proof1/2 önceki kamera, Check1/2 son eklenti. Yeniden doğuş testi GameMode RestartPlayer yoluyla yapıldı. Ölüm ekranı ve kayıt yükleme sınanmadı. Eski oyuncu seçiminden sonraki normal Play’de C geri geldi.

Hâlâ açık olanlar arasında gerçek iç mekândan başlayan tek rota, bütün küçük engeller, sert düşüşte kontrol dönüşü, hızlı darbe eşikleri, kıyafet teması, kesintisiz yakın kamera, depar ve karşı ayaktan fren var. BP_LakeSpline GetStaticMeshes kontrol uyarısı, ekran kartı bellek bütçesi ve kayıt aralıkları ayrıca izlenmeli. Bu verilerde tek başına sorumlu bir kaynak ayrıştırılamadı.

## Kanıt dizini

| Deneme | Video | Kaynak kare zamanları | Çalışan oyuncu |
|---|---|---|---|
| BHouse | — | — | [Oyun](BHouse_data.csv) |
| A195 | — | — | [Oyun](A195_data.csv) |
| B195 | — | — | [Oyun](B195_data.csv) |
| C195 | — | — | [Oyun](C195_data.csv) |
| Clean195 | — | — | [Oyun](Clean195_data.csv) |
| Clean205 | — | — | [Oyun](Clean205_data.csv) |
| Grip5 | — | — | [Oyun](Grip5_data.csv) |
| CompoundA | [1×](CompoundAV.mp4) | [Kare](CompoundAV.csv) | [Oyun](CompoundA_data.csv) |
| TrackA | [1×](TrackAV.mp4) | [Kare](TrackAV.csv) | [Oyun](TrackA_data.csv) |
| TrackC | [1×](TrackCV.mp4) | [Kare](TrackCV.csv) | [Oyun](TrackC_data.csv) |
| ExitAhead | [1×](ExitAheadV.mp4) | [Kare](ExitAheadV.csv) | [Oyun](ExitAhead_data.csv) |
| ExitStill | [1×](ExitStillV.mp4) | [Kare](ExitStillV.csv) | [Oyun](ExitStill_data.csv) |
| ExitBack | [1×](ExitBackV.mp4) | [Kare](ExitBackV.csv) | [Oyun](ExitBack_data.csv) |
| ExitSide | [1×](ExitSideV.mp4) | [Kare](ExitSideV.csv) | [Oyun](ExitSide_data.csv) |
| Soft4 | [1×](Soft4V.mp4) | [Kare](Soft4V.csv) | [Oyun](Soft4_data.csv) |
| Hard4 | [1×](Hard4V.mp4) | [Kare](Hard4V.csv) | [Oyun](Hard4_data.csv) |
| Again4 | [1×](Again4V.mp4) | [Kare](Again4V.csv) | [Oyun](Again4_data.csv) |
| AHit4 | [1×](AHit4V.mp4) | [Kare](AHit4V.csv) | [Oyun](AHit4_data.csv) |
| Tall5 | [1×](Tall5V.mp4) | [Kare](Tall5V.csv) | [Oyun](Tall5_data.csv) |
| Slant5 | [1×](Slant5V.mp4) | [Kare](Slant5V.csv) | [Oyun](Slant5_data.csv) |
| Nook6 | [1×](Nook6V.mp4) | [Kare](Nook6V.csv) | [Oyun](Nook6_data.csv) |
| Grip6 | [1×](Grip6V.mp4) | [Kare](Grip6V.csv) | [Oyun](Grip6_data.csv) |
| Track6 | [1×](Track6V.mp4) | [Kare](Track6V.csv) | [Oyun](Track6_data.csv) |
| FinalC | [1×](FinalCV.mp4) | [Kare](FinalCV.csv) | [Oyun](FinalC_data.csv) |
| YardA | [1×](YardAV.mp4) | [Kare](YardAV.csv) | [Oyun](YardA_data.csv) |
| Yard6 | [1×](Yard6V.mp4) | [Kare](Yard6V.csv) | [Oyun](Yard6_data.csv) |
| Nook7 | [1×](Nook7V.mp4) | [Kare](Nook7V.csv) | [Oyun](Nook7_data.csv) |
| Grip7 | [1×](Grip7V.mp4) | [Kare](Grip7V.csv) | [Oyun](Grip7_data.csv) |
| Repeat7 | [1×](Repeat7V.mp4) | [Kare](Repeat7V.csv) | [Oyun](Repeat7_data.csv) |
| Yard7 | [1×](Yard7V.mp4) | [Kare](Yard7V.csv) | [Oyun](Yard7_data.csv) |
