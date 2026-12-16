# SPHIRUS · Grace Ranger · R219
**16 Aralık 2026 · Unreal Engine 5.9 · karakter incelemesi**  
**REVIEW_REQUIRED** · A215 beden / ML_R216 / F219 baş / T215 cilt / H215 saç. R196 ve R205 korunuyor. Üretim varsayılanı ve estetik kabul değişmedi.

**Unreal Engine video kayıtları**  
[Yüz ve mimik](R219Study.mp4) · [Kol ve destek deneyi](R219Rig.mp4) · [Tam boy hareket](R219Play.mp4) · [Orman](R219House.mp4) · [Orman tekrarı](R219Shade.mp4)

GitHub oynatıcı göstermezse dosya sayfasındaki **Download raw file** seçeneğini kullanın. [Dosya bütünlüğü](SHA256SUMS.txt) · [R205 raporu](../sphirus-av12-r205-2026-12-15/README.md)

Özgün portre karşılaştırma paftalarındadır. Bağımsız referanslar, kaynaklar ve betikler yerelde korunuyor. Açılış komutlarındaki kurulum yolları kısaltıldı.

![Özgün portre ve iki Blender kaynağı](F219comp.jpg)
![Gerçek Unreal Engine, karşılaştırılabilir ifadeler](aligned219.jpg)

[Diğer taraftan oyun kontrolü](ueface219.jpg) · [Kayıtlar ve kaynak konumları](R219_Handoff.json)

## Kısa değerlendirme

| Alan | Durum | Kanıt ve açık nokta |
|---|---|---|
| Kimlik | Kısmi | Bakış, iç kaş ve ağız çizgisinde ilerleme var. Burun altının açıklığı, yanak düzlemi ve alt çene referanstan ayrılıyor. |
| Yüz çalışması ve rig | Kısmi | F215 kapak taşması F219'un üç kontrollü kırpmasında görünmedi. Doğal konuşma ve bütün dil, diş temasları açık. |
| Beden ve duruş | Kısmi | Aynı yapının alt ve üst uzuvları çok açıdan incelendi. Eller, aşil ve omurga hattı özellikle düz ışıkta hâlâ yumuşak. Giyimli oyunda her bölge okunmuyor. |
| Omuz ve ML | Kısmi | Epic Neural Morph Model kaydedildi, gerçek oyuncu ve aynı poz hedefleri karşılaştırıldı. Yüksek kolda kalan iz ve üst koldaki iki yerel hata açık. |
| Yük | Kontrollü deney | Gerçek bilek, pelvis ve ayak kemiği örnekleri var. Temas kuvveti ve gerçek yük tepkisi doğrulanmadı. |
| Deri ve saç | Kısmi | Dört bağlantı yenilendi. Gölgede saç kütlesi birleşiyor. Sert ışıkta doku ve tepe ayrımı ile tüm mesafelerde temas açık. |
| Oyun | Kısmi | Ayrı test GameMode'u ve karakteri. Normal üretim akışı ve ortak paketler korunuyor. |

## Yüzü yeniden kurma

Özgün portre ana hedef. Küçük özgün ön görünüş oran yardımcısı. Yapay profillerden derinlik veya kesin ölçü alınmadı. [Kamera denemeleri](lens.jpg) ve [eski çözüm](solver.jpg) ayrı. Perspektif ve baş eğimi tahmini. F204 karşılaştırması aynı Blender kamerasında. Oyun karşılaştırmasında aynı kontrollü zaman ve kamera yolu kullanıldı. Saç, bakış ve ikincil hareket anlık farklılık gösterebilir.

Önceki Maker202 ve GNM202 çıktısı tekrar açıldı. Alt yüz uzamasının bir bölümü hizalamada beliriyor. Gözden ağza mesafe yaklaşık 6,48'den 6,95 cm'ye, gözden çeneye 10,05'ten 10,49 cm'ye çıktı. Bunlar sahne ölçüsü. Temiz A70 tabanı, yüz derisi ayrımı ve dört LOD korundu. F195–207 yerel yüz katmanları kopyalanmadı. Göz, diş ve mevcut rig korundu. Yeni DNA üretilmedi.

[İlk kil karşılaştırması](triClay.jpg) ve [saçsız cilt](triPlain.jpg). F210'da geniş bölgesel yüzeyler, F211'de GNM destekli nokta ve yüzey uyarlaması denendi. İlki ağız içini açığa çıkardı, ikincisi fazla keskin kaldı. İlk [kör seçimde](anon.jpg) bağımsız incelemeci F204'ü tercih etti. F213 ve F215'te göz yuvası, kaş akışı, ağız ve elmacık geçişi tekrar kuruldu. F218'de yanak ve köpek dişi çevresi daha geniş bir yüzeyle değiştirildi. Son [saçsız](blind219.jpg) ve [kil](blind219Clay.jpg) diziliminde 1 F204, 2 F219, 3 F215, 4 F218. Bağımsız inceleme 4'ü, ardından 2'yi seçti. F218'de burun kanadı ve elmacık ayrımı güçlü. Kapanış kontrolü yapılmış oyun kopyası F219. Kullanıcı tercihi bekliyor.

![Ölçüm amaçlı bindirme](fit219.jpg)

Sarı referans, mavi model. 646 piksellik kadrajda [bölgesel MediaPipe değerleri](identity219.csv). F204'ten F219'a göz ortalaması 3,30 → 1,94 px, dudak 4,10 → 2,48 px, kaş 7,97 → 5,93 px. Burun 2,33 → 4,23 px, çene 4,29 → 5,00 px, geniş yüz çevresi 5,62 → 7,37 px. Saç açıkken tespit de değişiyor. Bu ölçüm kimlik puanı vermiyor.

![F219, Blender](F219FullAngles.jpg)
[Kil ve göz açıklığı](F219ClayAngles.jpg) · [Saçsız yüzey](F219PlainAngles.jpg) · [Kaynak ve oyun, farklı ışık ve perspektif](sourceUE219.jpg)

![Özgün portre, Blender ve Unreal, aynı yön ve farklı ışık](sourceUE219.jpg)
Saç ve çiller olmadan kapakların açıklığı, iç kaş hizası ve ağız çizgisi portreyi kısmen çağrıştırıyor. Yine de referanstaki elmacık altı geçişi daha belirgin, burun altı daha az açık ve çene daha yumuşak. F219 nötrde hâlâ fazla düzgün ve simetrik. Oyundaki profil, göz yönü ve ışık tam olarak özgün kamerayı tekrarlamıyor. Dört LOD aktarım verisi yüzeydeki sürekliliği sınar. Aynı kamera ile birebir piksel eşliği kanıtlanmadı.

## Kapak hareketi ve aktarım

![Üstte R205, ortada R215, altta R219](blink219.jpg)
F215'te kapanırken göz küresi yüzeyi kapaktan görünüyordu. Gözleri taşımadan üst kapağın orta kısmındaki hareket payını yüzeyde artırdım. F219'un dört LOD'unda aynı sürekli alanı ve değişim matrisini kullandım. Blender katmanları yeniden açıldığında mesh ile aktarım verisi arasındaki en büyük bileşen farkı 0,000046 cm altında kaldı. [Kapanışlar](blinkAll219.jpg) · [Bakış, ağız ve baş dönüşü](mimic219.jpg) · [Normal hızda kontrollü kayıt](R219Study.mp4). Bunlar geçici test eğrileriyle alınmıştır. Oyundaki kendiliğinden ifadelerin tamamı için geçerli değildir.

## Beden ve omuz

![Omuz, 150 derece, aynı poz ve kil ışığı](scap219.jpg)
Üst solda ML kapalı, üst sağda R205, alt solda ML_R216, alt sağda yeni hedef. Ayrı gerçek Unreal oturumları. [Kürek düzlemi ve öne](ue219_0.jpg) · [Yana ve çapraz](ue219_2.jpg) · [p28 ve p32](ue219_4.jpg) · [p126 ve p452](ue219_6.jpg). Hedef görüntüsü karakter için üretilen geometri önbelleğinden alındı.

[Kaynak beden](litwhole216.jpg) · [Eller, diz, ayak, sırt ve karın](litdetail216.jpg) · [Pozlar](litpose216.jpg) · [Hareket örnekleri](litmotion216.jpg). Beden paftalarındaki baş önceki F215 kontrolüdür. Bedenin anatomik şekil katmanları, malzeme ve giysiden ayrı okunmalı. Bu paftalar hareketli oyunun yerine geçmez. Duruşta beli inceltecek veya kalçayı küçültecek güvenilir referans farkı saptanmadı. Ölçülmeyen kıyafet altı yüzeyler çıkarımsal. Kalibrasyonda omurga sabit. Yana iki kol örneğinde kol 149,24° iken köprücük 16,29°, kürek kontrolü 8,24°. [Dokuz tarama](kinematics.csv) 1.080 kaynak örneği içeriyor.

[Teğet ve gölge ayrımı](light216.jpg) · [İkinci poz](light216scap.jpg). Aynı ML_R216'yı kullanan R215 oyuncusu alt sırada. Bölüm teğet yeniden hesabı dört LOD için açıldı. Üst kol kenarı iyileşti. Gölge kapatma yalnız teşhis. Arka 150°'de kısa paralel iz sürüyor. Tanı ve hedef çekimi ayrı açılarda. Işığı tam sabit poz etrafında döndürme ve her bir normal katmanını oyunda ayırma eksik.

## Öğrenilen fark

R205 temel yüzeyinin ilk 636 ve ek 108 örneği [denetlendi](audit.csv). Nötr form tek kez uygulanacak şekilde ortak temel kullanıldı. [p28 incelemesinde](p28exact.json) 3809 köşesindeki fark önceki R189 hedef alanına kadar izleniyor. Ağırlık farkı saptanmadı. R205 sabit hedefi üzerindeki eski değerler yeni hedefle doğrudan kıyaslanamaz.

Sırt, kol ve kürek çevresindeki geniş geçişleri yeniden kurdum. 12 yönlü katman, nötr düzeltme, yüzey komşuluğuyla dağıtılmış değişim ve pozla değişen omuz hedefleri kullanıldı. Eğitimde 744 örnek, 15 kemik, 90 giriş var. Önceki çıktılar korunup iki tarafta sekizer artık bileşen öğrenildi. Çevrimdışı ELU ve PCA uyarlamasından çıkan 80 katsayı ve ortalama şekil, Unreal'da 81 kanal olarak okunuyor. Kas sayısı değildir. Eğitim özel sayısal işçiyle, çıkarım Epic Neural Morph Model ile yapıldı. İlk ağ motor karşılaştırma eşiğini geçtiği için elendi. Düzenlileştirme 0,011'den 0,032'ye alındı. Yeni ağ doğrulama farkı yaklaşık 0,000073.

| Yeni hedefe göre bölgesel tepe, mm | Kapalı | R205 | R216 |
|---|---:|---:|---:|
| Yana çift kol 150° | 16,303 | 4,860 | 1,177 |
| Kürek düzlemi 150° | 16,589 | 4,710 | 0,962 |
| Öne 120° | 13,514 | 3,838 | 1,370 |
| 38972_188 | 4,800 | 4,788 | 4,582 |
| c48_414 | 4,816 | 3,193 | 2,754 |

[Ölçüm tablosu](ml216.csv) · [Köşe halkaları](development216.json). Geliştirme örneklerinde 65 eski poz ve 30 sentetik poz ayrı tutuldu. p28, p32, p126, p452 eğitim örneği. Eğitim dışı D ailesinin iki yönlü kesintisiz 240 kaynak örneğinde R205 ve R216 için kare tepesinin ortalaması 2,464 → 0,529 mm, en yüksek hata 4,819 → 1,403 mm. Yeni ağın en kötü örneği ikinci yön, kare 78, köşe 9193. Ters üçgen sayısı 0. Mutlak hacim farkı en çok 11,77 cm³, ardışık hata değişimi en çok 0,291 mm. [Kare bazında veriler](holdout216.csv). Bu karşılaştırma kaynak hedefe uyumu ölçüyor.

29422 çevresinde 38972_188 için üç halkadaki ortalama 2,881 → 2,796 mm. Kapalı halde 0,357 mm. Sağ üst kol öne ve burgu kontrolünü birlikte alan bölge. [Alternatif azaltma](local_ablation.csv) aynı köşeyi 0,816 mm'ye getirdi ama 150°'de 0,112 → 8,173 mm ve 63 örnekte halka ortalamasında 0,3 mm'den fazla gerileme verdi. Kaydedilen oyuncuda uygulanmadı. Sonraki güvenli değişiklik, aynı yükselme düzeyinde iki ayrı üst kol burgu yönü için yeni anatomik hedef ve bağımsız karşı klip gerektiriyor.


[İkinci yerel deneme](arm219alt.csv) sağ kol çevresinde 744 eğitim örneğinden dönüşleri en yakın sekizinin biçim farkını kullandı. Temel şekil tek kez eklendi. 95 geliştirme kontrolünde 29422 çevresi ortalama hatası 0,243 → 0,176 mm. 38972_188 için aynı halka 2,796 → 0,431 mm, bölge tepesi 4,582 → 3,460 mm ve tepe köşesi 7609. c48_414 halkası 1,643 → 0,208 mm. Ancak c48_570 halkası 0,439 → 0,851 mm, twistReach15 tepesi 0,916 → 1,525 mm. Bölgesel tepelerin ortalaması da 0,847 → 0,852 mm oldu. Bu geçici hesap oyuncuya aktarılmadı. İki zıt dönüşte yeterli kapsama olmadan yalnız yakınlıkla yön seçmek güvenilir görünmüyor.

D ailesinde karelerin ortalama bölge hatası 0,237 → 0,046 mm, karelerin p95 değerinin ortalaması 1,179 → 0,195 mm. [Ayrıntılı D verisi](holdoutD216.json). A ve B, D ile birleştirilmedi.

## Yumuşak doku denemesi

![Erken çevrimdışı Blender çalışması](solverBody.jpg)
[Sayısal koşullar](mechanics.json). Aynı pozu koruyarak elle tanımlı yer değiştirmeyi, iç yüzeye bağlı doğrusal kenar yayları ve birinci dereceden hacim kısıtıyla denedim. Omuz kaldırmada en büyük şekil farkı 1,72 → 1,19 mm ve mutlak hacim değişimi 97,69 → 0,13 cm³. Çömelmede 2,16 → 1,66 mm, hacim 194,90 → 0,12 cm³, yerel yüz ters dönmesi 8 → 1 oldu. Bir ters yüz hâlâ var. Bu kısıtlı yüzey çözümü doğrudan eğitim hedefine alınmadı. İnsan kası veya fiziksel temasın tamamını simüle etmez. Son model kontrollü anatomik hedefleri kullanır.

## Kontrollü destek, hareket ve ışık

[Normal hızda çift kaldırma, çapraz erişim ve destek](R219Rig.mp4) · [Gerçek oyun girdileriyle tam boy](R219Play.mp4) · [Ev önünde oyun kamerası](R219House.mp4) · [Tekrar çekimi](R219Shade.mp4).
![Geniş kadrajda UE test oyuncusu](R219RigSeq.jpg)

Üç ayrı 90 anahtarlı, 30 Hz kontrollü dizi yaklaşık üçer saniye peş peşe oynatıldı. Geçişler ve yeniden hedefleme burada doğal oyuncu hareketi kabulü vermiyor. İlk dar çekim eli kesiyordu. SphLab217 ile kamera uzaklığını artırıp aynı ölçümü SphLab219'a taşıdım. Transfers195 dizinindeki adlar aktarım aracının giriş yuvalarıdır. step_4813 çift kaldırma, walk_8662 D ailesinden karşı eğimli çapraz kol ve turn_4961 B el desteği için ayrıldı. [Kaynak eşlemesi](Mapping.json) saklandı. Claude'un klipleri değişmedi.

B desteğinin orta aralığında oyuncunun sol el kemiği başlangıçtan en çok 2,36 mm, iki ayak kemiği sırasıyla 0,16 ve 0,12 mm, pelvis 22,26 mm uzaklaştı. Omuz yüksekliğinin aralığı yaklaşık 8,1 mm. [Ham dünya konumları](supportUE219.csv). Bunlar kemik merkezi verileri. Gerçek taban basıncı, el değmesi veya engelden gelen kuvvet ölçülmedi.

[Çevrimdışı yük deneyi](barProof.jpg) · [Sayısal koşullar](bar.json). B aynı elde kısıtlı destek için tanımlı sentetik örnek. Ayrı elastik denemede üst sınır vücut ağırlığının 0,24 katı, yerel fark en çok 3,39 mm. Bu görüntü önceki deney aşamasına ait. ML_R216'nın 90 girdisinde dış kuvvet yok. Aynı kemik girdisiyle iki farklı yük öğrenilemez. Oyuncuya varsayımsal kuvvet eklenmedi. Denge, gerçek tutunma ve yük altında çekiş açık. Claude için gerekli kayıt, sabit dünya hedefiyle eşleştirilmiş yüksüz ve destekli klipler, ayak teması, el destek durumu, mümkünse ölçülen tepki kuvveti ve bırakma zamanıdır.

## Cilt, saç ve oyun

![UE yüz çevresi ve tepe](playR219Play.jpg)
[Topuz, ense, evre farkı ve oyuncu](gameR219Play.jpg) · [Üç açıdan hareket](R219PlaySeq.jpg) · [Orman gölgesi](R219HouseSeq.jpg).

T205 tabanı korunarak T215 yerel renk ve dudak sınırı, T212 normal katmanı ve MI_T215_Head içindeki 1,015 roughness çarpanı kullanıldı. MI_A202_Body kayıtlı beden materyali. Boyun ve baş soketlerinin ölçülen konum farkı 0. Bu, yüzey dikişi, renk veya normal uyumunun tamamına güvence vermiyor. Dinamik ifade dokuları, eller ve ayağın nihai oyun materyali, evin içi ve doğrulanmış iki omuz kamerası açık.

H205'e dokunulmadı. MI_H202_Auburn iki grupta kullanılıyor. H215'te ön, tepe ve topuz akışları, kulak önü ince tutamlar ve kalınlık dağılımı düzenlendi. 104.623 ana, 2.103 serbest tel. F219 kaşı iki tarafta toplam 938 eğri. Sıralı Alembic kontrolünde eksen dönüşümü sonrası bileşen farkı sıfır. F219 için ana, serbest, kaş ve kirpik bağları ayrı üretildi. Kök ve uç çarpanları 1, kalınlıklar 0,076 ve 0,062 mm. Kaynak ve oyunda aynı kurulumun ışık yanıtı farklı. Orman gölgesinde koyu blok, ensede tutam ayrımı ve alında yoğun çizgi sürüyor. F219 topolojisi, referans pozu, UV, saç sırası veya LOD değişirse dört bağlantı ve hareketli temas yeniden doğrulanmalı.

Gerçek oyun testinde baş ve beden LOD0 → 1 geçti. Bildirilen sürekli saç LOD değerleri ana 0,61–2,72 ve serbest 0,87–2,91. Uzakta her düzeltmenin eşdeğer kaldığı veya serbest tel temasının hiç bozulmadığı sonucuna varılamaz. Ev önündeki gerçek karakter kamerasında gölge altında yüz ve giysi birlikte koyulaştı. Görüşü açmak için albedo veya pozlama değiştirilmedi. İçerideki aydınlatma, iki omuz değişimi ve kıyafetli fiziksel temas doğrulanmadı.

[F213 ara sürüm oyun yakınları](playR210Play.jpg) · [Orman tekrarının temas sayfası](R219ShadeSeq.jpg)

## Kayıt ve yeniden açma

Tüm videolar 1152 × 720 kaynak, MP4 H.264, özgün değişken sunum zamanları, ses kapalı. Aynı kare eklenmedi. Kaynak ve MP4 zamanları 90 kHz zaman tabanında en çok bir adım farkla karşılaştırıldı. Aralarda kamera hareketi, yakınlaşma ve kıyafet örtüsü var. Kayıt örneklemesi motor FPS'si değildir. [Motor ve kayıt değerleri](runtime219.json) dizilerinde sıra en küçük, ortanca, yüzde 95 ve en büyük değerdir.

| Video | Kare | Süre (sn) | Örnek/sn | Aralık ortanca / p95 / en uzun (ms) | GT / GPU ortanca (ms) |
|---|---:|---:|---:|---:|---:|
| [R219Study](R219Study.mp4) | 702 | 17,529 | 39,99 | 25,05 / 27,65 / 33,11 | 12,86 / 14,45 |
| [R219Rig](R219Rig.mp4) | 373 | 9,305 | 39,98 | 24,83 / 28,62 / 33,64 | 10,84 / 9,53 |
| [R219Play](R219Play.mp4) | 702 | 17,535 | 39,98 | 24,95 / 28,61 / 38,02 | 12,82 / 9,58 |
| [R219House](R219House.mp4) | 697 | 17,523 | 39,72 | 25,07 / 27,59 / 134,37 | 17,96 / 23,96 |
| [R219Shade](R219Shade.mp4) | 704 | 17,547 | 40,06 | 24,91 / 27,58 / 45,47 | 17,26 / 23,93 |

En uzun aralıkların iki tarafındaki gerçek kareler [yüz](R219Studygap.jpg), [kontrollü kol](R219Riggap.jpg), [tam boy](R219Playgap.jpg), [orman ilk çekim](R219Housegap.jpg) ve [orman tekrar](R219Shadegap.jpg) paftalarında yer alıyor. [Kayıt bazında ölçüm](recording219.json) içinde recording alanı video zamanlarını, all alanı o aralığa düşen motor ölçümlerini tutuyor. [Yakın motor örnekleri](gaps219.log) ayrıca bulunuyor. Kamera hazırlığı dahil bütün oturuma ait maksimumlar videodaki en uzun aralıkla aynı anda gerçekleşmeyebilir.

R205Play'deki 3,319 saniyelik boşluk bu beş videoda tekrarlanmadı. Eski boşluğun nedeni kesinleşmedi. İlk ev önü çekiminde 187–188 arasındaki 134,37 ms aralığa yakın oyun iş parçacığı 150,07 ms, GPU 24,88 ms, sonraki motor adımı 152,03 ms. Tekrarda 189–190 arasında 45,47 ms, yakın motor değerleri 55,72 / 24,64 / 60,70 ms. Her iki kayıtta da aynı geçişte oyun iş parçacığı yükseliyor. İşlev bazında profil olmadan sorumlu sistemi belirlemek mümkün değil. Her iki çekim kesintisiz bırakıldı.

![Orman tekrarı, geçişin iki yanı](R219Shadegap.jpg)

Rig için sayaç satırı “373 373 374 0”. Zaman günlüğünde ve okunabilen dosyada 373 kare var. 374. kareyi varsaymadım. Kayda alınan çözünürlük, zaman damgası ve özetler [devir dosyasında](R219_Handoff.json) ve Kayitlar altındaki ham zaman çizelgelerinde. Her çekimin dosya bütünlüğü ve tekrarsız kare sayısı denetlendi. Kayıt hızını değiştirmedim.

Aynı test düzeneğinde yeniden çalıştırılan R205 yüz kontrolünde ortanca oyun iş parçacığı / GPU 12,99 / 14,57 ms, R219Study'de 12,86 / 14,45 ms. Tam boy rotasında ara R210Play 13,48 / 11,05 ms, R219Play 12,82 / 9,58 ms. R210Play, F213 ara sürümüdür. Kayıt uzunlukları, oturum ısınması ve bazı bileşenler farklı. Değerler saç, ML veya yüzün tek başına maliyetini göstermiyor. R215 için süreç ve tüm aygıt gözlemi var. R205 ve R219 için eşleştirilmiş bellek ölçümü doğrulanmadı.

## Yeniden açma ve devir

**Doğrulandı** · UE 5.9.0 CL61469031, izole test. Yeni editör oturumunda 23.629 baş köşesinin en büyük farkı 0,000001066 cm. Dört bölüm, kayıtlı gövde ağırlık örnekleri, tek ML bileşeni, 1,0 ağırlık ve dört bağlantı kontrol edildi. Bekleyen paket listesi boştu. [Yeniden açılan varlıklar](reopened_asset_slots219.json) · [Baş denetimi](verification219.txt) · [Motor ve kayıt günlükleri](Repro219.txt).

1. UE59 proje kökünde, ortak editör sırası boşken, [elle açma komutu](Open-R219.txt) tek satır olarak CMD'de kullanılabilir. Bu komut kayıt ve otomatik çıkış seçenekleri çıkarılarak türetildi. Elle kullanılan bu biçim ayrıca denenmedi. [Gerçekte çalışan komutlar](KayitKomutlari.txt) kayıt araçlarını tetikler ve test sonunda çıkabilir. Bir komutun yeniden kullanılması aynı isimli test günlüğünü yenileyebilir.
2. Harita /Game/Sphirus/Test/L_Sph_MoveTest. İkinci rota /Game/GraceRanger/Maps/L_GR_SphirusHouse. İzole sınıf /Game/Sphirus/Anatomy/AV12_A70/BP_GM_F219_Test_R219, oyuncu BP_F219_Test_R219. Ortak oyuncunun ve haritaların varsayılanları korunuyor.
3. Yerel UE59 proje ağacında Saved/AgentHandoff/Anatomy/AV12_A70/ML160/Review186/R210 klasörü temel alınır. Blender 5.3.0 ile F219_layers.blend içindeki baş, kaş ve H215 eğrileri, A215_R216_anatomy.blend içindeki beden katmanları açılır. Beden incelemesindeki F215 başı karşılaştırma amaçlıdır. Oyundaki son baş F219. Ana kaynaklar ve 21 Unreal paketinin SHA-256 değerleri devir dosyasında. Yerel paket, lisanslı kaynakları ve oyun ikililerini içermiyor.
4. Gövde SKM_A215_Body, baş SKM_F219_Head. ABP_A51_Anatomy ve ABP_A164_Anatomy kayıt izinde. Çalışan Epic modeli ML160/ML_R216, hedef bileşen Manny. Eğitim çiftleri AS_R216 ve GC_R216, ayrı kontrol çiftleri AS_Pair215 ve GC_Pair215. R216 altındaki R202_NM adlı dosyalar bu sürümün eğitim çıktıları. [Eğitim öncesi ayırma](reserve215.txt), [kamera ve ışık](F219Full_master.json), [dört LOD denetimi](guard219.log) ve [eğrilerin geri okunması](abc215_roundtrip.json) kayıtlı.
5. Teste özel SphAnatomyML ve SphLab219 dışarıdan yüklendi. A164Read düzenleme ve teşhis tarafında. BpGeneratorUltimate yalnız test komutlarında kapalı. Geri dönüş için Review186/R202/Play-R205.ps1 ile BP_GM_F204_Test_R205 kullanılabilir. R196 da korundu. Bu teslim için etkin oyuncu seçimini geri almak gerekmiyor.

**Engelli** · Normal eklenti yüklemesiyle yapılan başlatma kontrolünde BpGeneratorUltimate, UECPSteamRuntime modülünü bulamadı. NullRHI ve çıkış komutu kullanan bu deneme sahneye geçemedi. Kullanıcının ortak dosyalara dokunmama sınırı korundu. Paketli oyun denenmedi.

**Hareket ve proje entegrasyonu** · Hareket tarafında FromSlide ve ToSlide içindeki Break Simulation Tick Params düğümünün Moving Comps pini çözümlenmiyor. Göl rotasında BP_LakeSpline, GetStaticMeshes ve CreateMeshKeys zincirinde MostRecentPropertyAddress denetimine takılıyor. Ormanda yukarıdaki iki geçiş için aynı noktada oyun iş parçacığı izi alınmalı. Bu kayıtlar tek başına siyah gölge, saç teması veya takılmanın bu hatalardan doğduğunu göstermiyor. Ortak kod, harita, kıyafet, Kimodo, GASP, IK ve Jolt paketlerine yazılmadı.

**Açık kalan denetimler** · Gerçek yüklü tutunma, çekiş ve bırakma için eşleştirilmiş destek sinyali yok. Koşu, yön değiştirme ve fren girişleriyle görülenler bütün geçişlerin kabulü sayılmadı. Çömelme girdisinin tüm hareketi tamamladığı, iki Black Eye omuz tarafının gerçekten değiştiği, ev içi aydınlatma ve tüm uzak LOD temasları doğrulanmadı. Tüm vücudun giysi altında kalan kısımları ve hareketli yüzün bütün ifadeleri açık. Üretim adayı seçilmedi. İlk tekrar noktaları 38972_188, c48_414, twistReach15, 150° sağ kürek, F218–F219 alt yüz farkı ve orman geçişi.

Bu turdaki geçici ham kayıt tamponları video ve zaman kontrolünden sonra kaldırıldı. Kaynaklar ve son hareket kanıtları saklandı. Yerel teslim yeniden üretim betiklerini ayrıca Scripts altında tutar. Betikler tek tıkla çalışan bir kurucu değildir. Çalışma kökü, R194, R196 ve R202 bağımlılıkları devirdeki konumlarda kalmalıdır.
