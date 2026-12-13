# SPHIRUS · A70 / F80 / H80 / T79

![Unreal · aynı T79 dokusunda F77c ve F80](UE80_quarter.png)
![Unreal · tam göz kırpma, F77c ve F80](UE80_expression01.png)

**F80 göz kapağı** · Kapanış testinde F77c’nin üst kapaklarındaki iki koyu nokta T79 öncesinde de vardı. F80’de kapak merkezindeki önceki şekil değişimini geri aldım. F67 merkezini çevreye yumuşak biçimde bağladım. [Açık göz](UE80_front.png) · [Yandan](UE80_left.png)

[İki göz kırpma çevresinden sekizer ardışık kare](blinkframes80.png) · Mimik kaydında 14–21 ve 97–104 numaralı kareler, ilk kare 0. Üst kapaktaki iki nokta bu örneklerde de görünmüyor.

### T79 doku çalışması • F77c üzerinde karşılaştırma

![Unreal · F77c önceki malzeme solda, T79 sağda](UE79_quarter.png)
![Blender · göz altı ve burun kenarı](T79_eye.png)

**14 Aralık 2026 · T79** aynı başta F72b malzemesinin yerini aldı. Blender makrolarında ışık, kamera, yüz ve poz sabit. Gözlerde inceleme malzemesi var. Unreal karşılaştırmalarında aynı kamera programı ayrı açılışlarda çalıştı. Küçük poz ve gölge farkları olabilir.

[Önden Unreal](UE79_front.png) · [Çapraz Unreal](UE79_right.png) · [Çene altı yakın kontrol](T79_chin.png)

### Önceki yüz geometrisi çalışması

![Unreal — F76d solda ve F77c sağda, çapraz](UE77_right.png)
![Unreal — ön karşılaştırma](UE77_front.png)

**14 Aralık 2026 · Test adayı · Beden, yüz ve saç ayrı ayrı REVIEW_REQUIRED.** Üretim karakteri değişmedi. Solda önceki kayıtlı F76d, sağda F77c. Bu iki kare geometri değişiminden sonra, T79 öncesinde alındı. Aynı ev haritası, çekim programı ve kadraj kullanıldı. Ayrı açılışlar arasında küçük poz ve ışık farkları olabilir. Aşağıdaki Blender yanak karşılaştırmasında F77a ve F77c aynı pozda.

| Bölge | Neden | Kaynak değişikliği | Görüntü | Oyun ve LOD | Kalan |
|---|---|---|---|---|---|
| Kapak | Önceki şekil kapak merkezini geriye taşıyordu | F80 yerel nötr geometri düzeltmesi, dört LOD | [Kapanış](UE80_expression01.png) | Test klibinde iki koyu nokta kayboldu | Diğer bakış yönlerinde ve doğal grafikte tüm kombinasyonlar sınanmadı |
| Göz altı | Geniş bir koyu bant var | Geniş tonu hafifçe açtım, ince kapak kıvrımını normal haritasında işledim | [Yakın](T79_eye.png) | [T79 oyun görünümü](UE79_quarter.png) | Göz çukuru gölgede hâlâ koyu |
| Burun yanı ve çene altı | T78 testinde başka yüz parçalarının UV alanı deri maskesini örtüyordu | T78 elendi. T79 yalnız dış deriye yazıldı. Burun kanadına sıcaklık, çene altına ince yüzey farkı ekledim | [Çene](T79_chin.png) | [Ön](UE79_front.png) | Çene altındaki değişiklik oyun mesafesinde çok hafif |
| Çene | Arka kenar kulak önünde erken yükseliyordu | Arka bölgeyi yerel olarak en çok 5,31 mm indirdim | [Profil](UE77_left.png) | Dört baş LOD’u kaydedildi | Köşe ve boyun altı gölgesi çapraz açıya duyarlı |
| Yanak | F77a’da orta yüzü genişleten katman elmacık altını da doldurdu | Genişliği yukarı taşıdım, elmacık altında hafif içe dönüş bıraktım | [Kaynak farkı](F77c_r_detail.png) | [Diğer çapraz](reverse.png) | Kamera farkı nedeniyle fotoğrafla tam eşleşme iddiası yok |
| Ağız, burun ve göz | Önceki ağız köşeleri fazla içerdeydi | F76d’deki genişletilmiş burun kanadı, açılan dudak yayı ve çene ucu korundu | [Ön](front.png) | [Yüz hareketi](UE_A70_F80_T79_H80_face.mp4) | Göz çevresi koyu, ağız köşesi çizgisi ve mimik benzerliği açık. Yüz DNA’sı yeniden üretilmedi |
| Omuz, boyun ve gövde | Yüksek açılarda yüzey geçişi sertleşiyor | A70 formu, omuz kaldırma, ileri uzanma ve boyun şekilleri güncellendi | [140° kaynak](F77native0shd_abd140_rear.png) | MI_A50_Body, A51 anatomisi ve omuz son işlemi etkin | Arka çizgi, uzanış, boyun katı, sırt ve U hattının tam kabulü açık |
| Saç | Baş geometrisi değişti | H70 ana topuz ve H72 serbest teller için yeni bağlar, kaş ve kirpik de yeniden bağlandı | [Ense](rear.png) · [Tepe](top.png) | H80 bağları SKM_F80_Head hedefli. MI_H73 materyalleri korundu | Şakak tutamları, tepedeki aşırı açık yansıma, hareketli temas ve yaka uyumu açık |

![Blender sabit poz · F77a ve F77c](F77c_r_detail.png)

![Unreal · karşı çapraz](reverse.png)

Blender kaynak testinde gözlerde geçici materyal var. Aynı yüz noktaları arasında çeneden arkaya doğru yükseliş 19,05° ve 18,60° değerlerinden 15,56° ve 15,11° değerlerine indi. Bu açılar tasarım değişimini ölçer. Referans üst üste görüntüleri özel yerel pakette.

## F80, H80 ve T79 oyun kaydı

| Klip | Kare | Ortalama kare/sn | p95 ms | 33,33 ms üstü kare aralığı | Aynı piksel içeriği |
|---|---:|---:|---:|---:|---:|
| [Hareket](UE_A70_F80_T79_H80_walk.mp4) | 185 | 37.7 | 30.9 | 5 | 0 |
| [Yön değişimi](UE_A70_F80_T79_H80_turn.mp4) | 172 | 34.2 | 37.0 | 15 | 0 |
| [Mesafe](UE_A70_F80_T79_H80_lod.mp4) | 262 | 37.2 | 30.1 | 9 | 0 |
| [Mimik testi](UE_A70_F80_T79_H80_face.mp4) | 191 | 35.2 | 30.6 | 2 | 0 |

MP4 zaman damgaları kaynak saatini izliyor. Yapay ara kare eklenmedi. Hareket klibinde görüntünün üst %65’i kullanıldı. Girişler otomatik klavye komutları. Yüz testi kayıtlı klibi tek düğümde açıp göz, ağız ve kaş eğrilerini kontrollü biçimde sürer. Düşük örnekli veya takılma içeren aralıklar kısa süreli temas ve titremeyi dışlamaz. Bu deneme normal yüz grafiğinin bütün ifadelerini doğrulamaz.

## Kalıcılık ve maliyet

UE 5.9 CL61469031 · L_GR_SphirusHouse · 1152 × 720 · bağımsız -game · BP_GM_F80_Test_H80 → BP_F80_Test_H80 · SKM_A70_Body ve SKM_F80_Head. Üretim piyonuna geçiş yapılmadı. Editör kapatıldıktan sonra yeni süreçte kayıtlı aday yüklendi. Baş yuvası 8 üzerinde MI_T79_Head yüklendi. 4096² sanal renk dokusu sRGB, normal haritası doğrusal. Mevcut pürüzlülük ve cilt shader’ı korundu. Yeniden açılışta 103 paket arasında 0 hash farkı var. F77c geometri aşamasında önceki 89 dosyada 0, çalışma alanındaki 86 pakette ölçüm sırasında 0 hash değişikliği.

| Koşu | Kare ms | Game ms | Render ms | GPU ms | Cihaz MiB |
|---|---|---|---|---|---|
| F76Game | 25.83 / 30.23 | 18.38 / 24.11 | 25.68 / 28.82 | 24.94 / 26.51 | 6362.50 / 7058.25 |
| F77Game | 25.60 / 38.24 | 18.09 / 23.64 | 25.47 / 29.96 | 24.73 / 27.07 | 6690.00 / 7149.00 |
| T79Game | 25.69 / 29.36 | 17.70 / 21.49 | 25.51 / 29.08 | 24.77 / 25.84 | 6043.00 / 7075.80 |
| F80Game | 25.58 / 30.31 | 18.08 / 24.34 | 25.37 / 28.66 | 24.83 / 25.79 | 6116.00 / 7177.00 |
| F75Clean | 25.60 / 29.41 | 17.84 / 22.02 | 25.50 / 28.39 | 24.72 / 25.65 | 884.00 / 6547.00 |

Değerler p50 / p95. Kareler 6–11,7 saniye aralığından, GPU belleği süreç boyunca tüm cihazdan. F75Clean önceki kayıtsız kontrol. F77Game eski dokulu karşılaştırma. Kayıt yükü ve örnek sayısı değişebilir. Ölçüm toplam maliyeti gösterir. Kayıtlarda ışın izleme geometri belleği uyarısı görüldü. Üretim çözünürlüğü ve yalnız saç maliyeti doğrulanmadı.

F80 otomatik mesafe örnekleri beden / baş / ana saç / serbest saç sırasıyla 9.9 m = 0 / 0 / 1.608 / 1.787, 14.5 m = 0 / 0 / 1.997 / 2.272, 22 m = 0 / 0 / 2.553 / 2.737, 32 m = 1 / 1 / 2.901 / 3, 45 m = 1 / 1 / 3 / 3, 6.6 m = 0 / 0 / 1.143 / 1.466, 1.2 m = 0 / 0 / 0 / 0. Elle zorlanan LOD kareleri bunlardan ayrıdır.

Dört seviyede F77c ve F80 başlarının kaynak konumlarına göre eşlenen yönlü üçgen ve ağırlık kümeleri karşılaştırıldı. LOD0–3 render köşe sayıları [19283, 19283], [4200, 4200], [1017, 1017], [334, 334]. Alt seviyelerde eksik laboratuvar dönüşümleri yalnız çevrimdışı nötr yüz testinde üst kemiğin dönüşümüyle temsil edildi. U4_Clav alt LOD’larda eksik. 1364 yapay açı girdisi bağımsız canlı kare sayısına eklenmedi.

Serbest saçın 98 kaynak pozunda baş ve bedenle merkez çizgisi kesişimlerinin tepe sayıları {'head': 0, 'body': 0}. Başta ilk iki parça hariç. Simülasyonun ve son yakanın teması ayrıca incelenmeli.

Kaynakta 98 pozda 92 sınır eşleşmesi izlendi. Örneklerde baş ve boyun kenarları ayrılmadı. Bu kontrol tüm mimiklerin veya hareketli gölgelerin kabulü anlamına gelmez.

## Sınırlar

Referansla aynı olmayan göz açıklığı ve gölge, burun ucu, çene geçişi ve saç yansımaları yeniden incelenmeli. T79 yüz dokusu F80 başına taşındı. Dört bağ yeniden oluşturuldu. Uzaklık klibinde kamera hareketi ve ekran görüntüsü alımı akıcılığı etkileyebilir. Bu kayıtlar performans garantisi sağlamaz.

## Açılış

Yerel projede editör boşken `Saved/AgentHandoff/Anatomy/AV12_A70/Play-A70-F80-H80-T79.cmd` ile açılır. BpGeneratorUltimate yalnız test başlangıcında devre dışı. Standart proje açılışı için eklenti bağımlılıkları ve FromSlide / ToSlide üzerindeki Break Simulation Tick Params düğümünün eski Moving Comps bağlantısı ortak sahipte. Önceki T79 oyun günlüğünde ayrıca Chaos Cloth Terminal ve StaticMeshImport v2 düğümleri yüklenirken kayıt hatası var. Etkisi kıyafet sahibine devredildi. Hareket, kıyafet ve üretim paketlerine müdahale edilmedi.
