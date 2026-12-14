# SPHIRUS · A70 / F100 / T92 / H86

![Ana portre ve Blender’da aynı kamera ile iki alt yüz biçimi](yuz.png)

![01 orijinalden portre, F91 ve F100 • Unreal ev sahnesi](ana.png)

![03 yardımcı tasarım ve Blender’da F97 ile F100b • boynun çene altına bağlandığı yer](boyun-sol.png)

F100b, SKM_F100_Head paketine kaydedilen kaynak. F100a yalnız Blender’da saklanan önceki deneme. F100 etiketli son oyun ve kaynak kontrolleri F100b’ye ait.

![Önden alt yüz kontrolü, 02 yardımcı cephe ve iki Blender kaynağı](on.png)

![Sol çaprazdaki alt yanak, 03 yardımcı açı ve iki Blender kaynağı](ucceyrek-sol.png)

[Diğer çapraz](ucceyrek-sag.png) · [Sağ profil](profil-son.png). Ana kimlik hedefi 01. 02 ve 03 üretilmiş destek görselleri. Karşılaştırmalarda gri gözler Blender biçim kontrolüne ait.

**İnceleme adayı · REVIEW_REQUIRED** — Test piyonunu ayrı kaydettim. Üretim karakteri ve F91 korundu. Estetik onay açık.

| Bölge | Neden ve kaynak değişikliği | Eş koşullu karşılaştırma | Oyunda kontrol ve sınır |
|---|---|---|---|
| Çene altı | F93’te boyun çene ucunun fazla gerisinden başlıyordu. F95’te üst boynu öne aldım. F97’de çene ucunu indirdim. F100b’de alt yanak ve çene ucundaki fazla kabarıklığı azalttım. Alt boyun sınırı değişmedi. | [Sağ](boyun-sag.png) · [Çapraz](boyun-capraz.png) | [F97 ve F100 sola](ue-profil-sol.png) · [Sağa](ue-profil-sag.png). Saç bazı karelerde çene köşesini kapatıyor. |
| Kapak ve göz çukuru | Üst kapak yayını, göz iç köşesini ve alt kapağın desteğini düzenledim. T92’de bölgesel pigmenti, F93 gözlerinde gölge ve yansıma parametrelerini değiştirdim. | [Kil](kil.png) · [Normal kapalı](normalsiz.png) · [Cilt](blender.png) | [Göz hareketi](goz.png). Oyun ışığında uzak göz çevresi hâlâ koyu okunuyor. |
| Burun | Kanadın iç yanağa bağlandığı yüzeyi, uç ve orta bölmenin eğimini birlikte ayarladım. | [Sabit T91 üzerinde F92](F92.png) · [F100 çapraz](acilar.png) | [Çapraz](ue-capraz.png) · [Karşı yönden](ue-ters.png). Kadraj ve baş eğimi burun altı görünürlüğünü etkiliyor. |
| Dudak ve çene | F92’de orta yayı yumuşattım. F93’te ağız köşelerinin derinliğini, alt dudağın ve çene önünün çıkıntısını azalttım. | [F92 ve F93 aynı T92](F93.png) · [Ön](cephe.png) | [Ağız hareketleri](mimik.png) · [Oyun cephesi](oyun-cephe.png). Profilde ağız köşesi hâlâ yardımcı tasarımdan önde. |

## Çene altında iki taraflı kontrol

![Boyun çizgisi, sola bakan yardımcı profil, F91 ve F100](boyun-nokta-sol.png)

![Boyun çizgisi, sağa bakan yardımcı profil, F91 ve F100](boyun-nokta-sag.png)

[F94 denemesi](boyun-f94.png) üst boynu fazla ileri taşıdı. [F95](onceki.png) için F93’ten tekrar başlayıp ön boynu en fazla 5,88 mm öne aldım. Önceki hizalama çeneyi içeriyordu. F100 kontrolünde çeneyi hizalamadan çıkardım. Eski ve yeni tabloların pikselleri doğrudan kıyaslanamaz.

![Çene hattında takip edilen aynı beş yüzey noktası](cizgi-sag.png)

[Karşı taraf](cizgi-sol.png) · [Oyunda çene detayı](cizgi-oyun.png)

Turkuaz halkalar F97 ve F100b’de aynı beş yüzey noktasını izliyor. Çene köşesine yakın örnekle uç arasındaki düşey fark sağa bakan profilde 33,90 mm’den 30,87 mm’ye, diğerinde 34,02 mm’den 31,05 mm’ye indi. F100a’dan F100b’ye çene dokusundaki en büyük yukarı düzeltme 2,51 mm, geriye düzeltme 1,33 mm. Bunlar kaynak ölçüleri. F97’nin boyun başlangıcı için korunan bölgedeki kaynak koordinatları dört LOD’da da aynı kaldı.

Boynun ön kenarında y = 434, 440, 446 boyunca mutlak fark sola bakarken 13,9 / 11,8 / 9,1 pikselden 4,7 / 2,7 / 1,1 piksele indi. Sağa bakarken 6,8 / 4,7 / 2,6 pikselden 2,6 / 4,2 / 6,1 piksele değişti. Son örnekte fark büyüdü.

## İki profil ve iki çapraz

![Sola bakan yardımcı profil ve F91 ile F100, Blender](sol.png)
![Sağa bakan yardımcı profil ve F91 ile F100, Blender](sag.png)

Sarı halka yardımcı tasarıma, turkuaz nokta modele ait. [Sol çapraz](sol-capraz.png) ve [sağ çapraz](sag-capraz.png) MediaPipe ölçümleri. Tam profilde MediaPipe iki Blender başını algılamadı. Görünen burun kökü, göz dış köşesi, kulak önü ve burun tabanından tek ölçek, dönüş ve öteleme hesapladım. Her yönde F91 için bulunan dönüşümü F100’e aynen uyguladım. Burun ucunu, dudakları ve çene önünü ayrıca dış siluet ve elle seçilen noktalarla kontrol ettim. Yaklaşık 80° ve 90° denemeleri, burun farkının açıya duyarlı olduğunu gösterdi.

| 03 paneli | Hizalama dışında kalan noktalar | F91 medyan px | F100 medyan px |
|---|---:|---:|---:|
| Sola profil | 8 | 10.8 | 6.9 |
| Sağa profil | 8 | 8.7 | 5.4 |
| Sola çapraz | 16 | 10.8 | 10.6 |
| Sağa çapraz | 16 | 13.7 | 12.2 |

Bunlar 724 × 543 yardımcı paneldeki iki boyutlu farklar. Tam profillerde ağız köşesinin yeri, çaprazlarda ise uzak çene kenarı belirsiz. [Oyunda sola](oyun-sol.png) ve [sağa](oyun-sag.png) kontrolünde saç göz kenarını örttüğü için görünür kulak önü, burun ucu ve burun tabanını her oyun pozu için ayrıca hizaladım. Bu kareler Blender tablosunun dışında. Her iki modelde de çenenin en alt noktasını siluetten örnekledim. Yeni hizalamada F91’de sola ve sağa bakan çene uçları hedefin 2,8 ve 4,2 piksel, F97’de 9,4 ve 10,5, F100b’de 5,5 ve 6,9 piksel altında. Çaprazlarda da en alt nokta aşağıda kalıyor. F100b’de bu fark F97’ye göre azaldı. F91’e göre hâlâ daha büyük. Bir üst yüz noktasını sırayla çıkarmak tahminleri değiştiriyor. Orijinal portreden tam profil derinliği ve bakış açısı kesin ölçülemiyor.

## Kimlik ve aktarım

01’in 1448 × 1086 kolajından sağ üstteki 430 × 692 özgün pikseli kullandım. Küçük orijinal cephe destekleyici. 03 sonradan üretilmiş açı kontrolü. [İlk çözüm](erken.png), [ana portre noktaları](noktalar.png), [yarı saydam bindirme](bindirme.png), [Unreal bindirmesi](ue-overlay.png), [kaynak ve oyun](gecis.png). Ana açıda perspektifi F91 üzerinde tahmin ettim, iki Blender sürümü için ortak 148 cm kamera kullandım. İlk oyun cephesi ve hafif çapraz göz kırpmaya denk geldi. Ana oyun karşılaştırmasında F91’in normal yüz grafiğindeki quarter karesi ile F100b’nin kontrollü mimiklerden sonraki test05 karesi var. İki başın yönü ve bakışları az farklı. Önden oyun karşılaştırması iki sürümün expression00 karesidir. Unreal bindirmesinde gözler kapalı. Kadrajı ortak döndürüp ölçekledim. [Ham oyun karesi](oyun-dogal.png).

MetaHumanMaker 0.347.0 (dfd4c401), Google GNM v3 ve MediaPipe ile özgün paneli tekrar çözdüm. Ham GNM yüzü yerel yüzey hedefi olarak kullanıldı. F91 üzerinde sekiz bölgesel katman, ardından dört profil, iki boyun, üç çene ve iki son yumuşatma katmanı var. Ana açıda Blender göz, burun ve ağız ölçüleri F91’e göre yaklaştı. F92’de ağız noktaları daha yakındı. F100’de ana portredeki çene ölçüsü F91’e göre iyileşti. Profildeki konum için yukarıdaki sınırlama geçerli.

Blender 5.3.0, ayrı Python 3.12 worker ve UE 5.9 için Bridge 0.30.0. Bridge sınır okuması yaptı. A70Read, dört LOD’da mevcut MetaHuman derisine kaynak konumlarını ve yerel dönüşüm türevlerini aktardı. SKM_AV11d_Head_DNA korundu. Yeni DNA üretilmedi. Göz küresi, diş, eklem referansı, UV ve ağırlıklar korundu. F100 başına H86 ana ve serbest saç, F92 kaş ve mevcut kirpik için dört yeni Binding kaydedildi.

## Hareket ve mesafe

[Kontrollü yüz](face.mp4) · [Baş ve yön değişimi](turn.mp4) · [Yürüyüş](walk.mp4) · [Otomatik mesafe](lod.mp4) · [Yakın](yakin.png) · [Orta](orta.png)

L_GR_SphirusHouse üzerinde ayrı -game açılışı, 1152 × 720. Yürüyüşte üst bölüm kullanıldı. Kaynak zaman damgaları ve normal oynatma hızı korundu. Hız değiştirmedim ve eksik kare eklemedim.

| Kayıt | Kare | Süre sn | Ortalama kare/sn | En uzun aralık ms | Aynı içerikli kare |
|---|---:|---:|---:|---:|---:|
| walk | 175 | 5.22 | 33.3 | 371 | 0 |
| turn | 146 | 5.00 | 29.0 | 75 | 0 |
| lod | 196 | 6.91 | 28.2 | 369 | 0 |
| face | 153 | 5.42 | 28.0 | 287 | 0 |

F100b’de çene altı daha küçük ve ön köşeler daha yuvarlak. Alt yanak gölgesi yardımcı açıya göre daha yumuşak ve ağız köşesi hâlâ önde. Göz çevresi ve alt dudak altı ana portreden koyu. Kontrollü kapamada eski iki nokta görünmedi. Kapak kenarında ince çizgi ve H86’da sarı yansımalar görülebiliyor. 40° eğilme ve 60° dönüşün birleşiminde boyun köşesi sert kalıyor. Sınır örneklerinde LOD0 en büyük ayrılma 0 mm, LOD1–3 en fazla 0,375 mm. Otomatik mesafede başta 0 → 1 → 0 gözlendi. Elle LOD2 ve LOD3 kontrolü otomatik geçişi kanıtlamıyor. En uzun kare aralığı yürüyüşte 371 ms. Hızlı titreşim ve kısa temaslar için kesintisizlik kabulü açık.

[Boyun bükülmesi A](boyun-donus-a.png) ve [B](boyun-donus-b.png) Unreal’dan okunan geometriyle Blender’da tekrar kurulan 40° eğilme ve ±60° dönüş stres pozları. Eksik yüz eklemi kayıtlarında üst eklemin dönüşümü devralındı. Bunları canlı oyun karelerinden ayrı tuttum. Yüz kaydı kontrollü ifade eğrileri kullanır. Yürüyüş ve dönüş normal oyun yüz grafiğinde. Serbest konuşma, tüm ağız içi temasları ve her LOD’da aynı gölgeleme açık kontrollerdir.

## Yerel açılış

Editör sırası boşken aktif sphirus_UE59 projesinde Saved/AgentHandoff/Anatomy/AV12_A70/Play-A70-F100-H86-T92.cmd açılır. Test GameMode BP_GM_F100_Test_H86, Pawn BP_F100_Test_H86. /Game/Sphirus/Anatomy/AV12_A70 altında SKM_F100_Head, MI_T92_Head, MI_F93_EyeL/R ve EyeShell, SKM_A70_Body ve GB_F100 bağlantıları kullanılır. F91 başlatıcısı geri dönüş noktasıdır.

Aynı yerel klasörde A70_F100_layers.blend, shape92.py, shape93.py, shape95.py, shape97.py, shape100b.py, F81/Maker92.blend, F81/gnm-fit92.json, Pigment92.npz ve face_handoff.json bulunur. Kaynaklar, model ağırlıkları ve lisanslı paketler yayıma dahil edilmedi.

Özel açılış BpGeneratorUltimate’ı devre dışı bırakıyor. Varsayılan açılış için kabul verilmedi. Ortak FromSlide/ToSlide derleme kaydındaki Break Simulation Tick Params düğümünde Moving Comps pini Claude’un hareket çalışmasına devredildi. Üretim Pawn’ı, ortak iskelet ve hareket klipleri değiştirilmedi.
