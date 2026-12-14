# SPHIRUS • F87 / H86 • 14 Aralık 2026

![Orijinalin sağ üst portresi, gözlere hizalanan yarı saydam karşılaştırma ve oyun görüntüsü](oyun-bindirme.png)

![UE 5.9 ev sahnesi, F80 ve F87](oyun-quarter.png)

**İnceleme adayı · REVIEW_REQUIRED**. Üretim karakteri değişmedi. F80 geri dönüş noktasıdır. F87’de F86’nın elmacık altındaki dolgunluğu azaldı. Kaş aralığı açıldı, kavis yükseldi ve uçlar şakağa doğru uzadı. Oyun ışığında kaşlar yer yer açık, göz çevresi koyu kalıyor. Referanstaki burun ucu ve bakış hâlâ farklı. Kullanıcı onayı yok.

[Normal hızda mimik](face.mp4) · [Baş ve boyun dönüşü](turn.mp4) · [Omuz bölgesinde yürüyüş](walk.mp4) · [Mesafe ve LOD kaydı](lod.mp4)

![Küçük orijinal cephe ile F86 ve F87 oyunda](asamalar.png)

## F87 kaş ve yanak

![Unreal F86 ve F87 aynı yakın kadraj](oyun-kas.png)

![Orijinal ve Blender F86 ile F87](kas-yanak.png)

F86’daki genişliği elmacık kemiği ve çene köşesinde korudum. Aralarındaki kabarık yüzeyi, ağız köşesinden uzakta ve çene köşesine doğru inen yumuşak bir geçişle içeri aldım. LOD0–3 için tepe noktalarındaki en büyük yerel değişim sırasıyla 3,86 / 3,78 / 3,45 / 1,23 mm. Bunlar taramadan alınan ölçüler değil, iki kaynak arasındaki farklar. Mevcut yüz rig’i korunuyor.

İlk alçak kaş denemesini ayırdım. Son kaş daha yukarıda, ayrık ve şakağa doğru uzuyor. F86’ya göre tellerin ortalama yüksekliği 2,6 mm arttı. Merkeze uzaklığın %1 ve %99 dilimleri 13,5 ve 50,3 mm’den 15,3 ve 53,7 mm’ye geldi. T79’daki kaş izi kaldırıldı. Yeni kıl yönleri T87 renk haritasına aktarıldı. Normal haritası T79 olarak kaldı. Yeni kaş GR_F87_Brow, materyal MI_H70_Brow, bağlantı GB_F87_Brow. [Göz kapanışı](kas-kapali.png) kontrollü ifade örneğidir.

## F84’ten F86’ya yüz oranı

[Önceki genişlik düzeltmesi](asama86.png)

Elmacık altı erken daralıyordu. F85’te değişiklik önde kaldı. F86’da hacmi kulak önüne yaydım, çene altını yaklaşık 1,6 mm yukarı taşıdım. Gözleri, kafatasını ve saçın tepesini F84’teki gibi tuttum. LOD0 kaynakta Z=157 cm civarında ön yanak kesitinde genişlik F84 / F85 / F86 için 122,80 / 124,33 / 129,09 mm. Bunlar model ölçüleri. Referans fotoğrafın gerçek boyutu bilinmiyor.

[Blender T79 ve T87 cephe](cephe.png) · [F86 ve F87 üç çeyrek oyun karşılaştırması](oyun-yanak.png)

![F86 ve F87 aynı açıda](f86-f87.png)

Aynı 98 kayıtlı pozda F86 ile H84 serbest grubunda tek örnekte en çok 46 tel yanağı kesti. Kökleri sabit tutarak tutamların yanağa yaklaşan bölümlerini dışarı aldım. Yeni GR_H86_Loose ile sayı sıfıra indi. Baş tarafında köke komşu ilk iki parça dışarıda. Canlı simülasyonun tüm karelerinde temas garantisi yok. Şakakta kökler geride kaldığından GR_H86_Main grubuna 6.440 tel eklendi. Ana grupta 99.604, serbest grupta 6.191 tel var. M_H86_Auburn materyalinde yansıma ve saçılma azaltıldı. İki bileşen de H86 kullanıyor. Kaş, kirpik ve iki saç grubunun bağları F87 için yeniden oluşturuldu.

[Şakak öncesi](sakak-once.png) ve [sonrası](sakak-sonra.png) aynı ortografik Blender Workbench kontrolü. Bu iki panelde ana tellerin %22’si daha kalın bir vekille gösteriliyor. Siluet teşhisi için kullanıldı.

## Baş ve saç oranı

[Göz aralığına göre ölçekli Blender ve Unreal kontrolü](oran.png)

Küçük orijinal cephe ve [ilk oyun kontrolünde](f82-oran.png) göz aralığı eşitlendi. Göz hattından çeneye uzaklık orijinalde yaklaşık 1,71, F82’de 1,63 göz aralığı. Küçük panelde gözler arası yalnızca 36,5 piksel. Perspektif, duruş ve tespit farkları nedeniyle bunlar yaklaşık değerler. Toplu küçültme uygulamadım. F84’te kaş hizasının üstünde kademeli olarak en fazla %2,7 daraltma ve tepede 5,9 mm alçaltma uyguladım. H84’te yan tellerin inişini korudum ve toplanan saçın arka bölümünü yukarı aldım. Her iki grubun köklerini yeni başa yeniden oturttum. Orta panelin kafa üstü kadraj dışında kalıyor, tepe kontrolü için iki dış paneli kullanın.

## Aynı kamerada kaynak karşılaştırması

![Orijinal, Blender F80 ve ilk ham GNM çözümü](ilk.png)

Orijinal 01’in sağ üstünden kayıpsız 430 × 692 piksel panel kullanıldı. Küçük ön görünüş yalnız kontrolde kullanıldı. Üretilmiş 02 ve 03 çözümün dışında kaldı. Tek fotoğrafta görünmeyen derinlik belirsiz. İlk GNM81 kabuğu 12.466 tepe ve 24.820 üçgen içeriyor. Kapak açıklığı dar ve dudak yayı silik olduğu için doğrudan seçilmedi.

[F84 oyun bindirmesi](ara84.png)

![Kil F80 ve F87](kil.png)
![F80 T79 ve F87 T87, sabit kamera ve aynı ışık](f80-f87.png)
![Sarı hedefler ve turkuaz tespitler](noktalar.png)
![Yarı saydam referans karşılaştırması](bindirme.png)

Kaynak panellerinde Blender 5.3.0 Cycles, LOD0, aynı ortografik yaklaşık kamera ve nötr poz kullanıldı. Saç gizli, gözler gri vekil. Bindirmeler inceleme içindir. Model görüntüsüne rötuş uygulanmadı. Orijinal ışık ve gerçek odak uzaklığı bilinmiyor. Oyun çekimlerinde aynı kamera rotası ve sahne kullanıldı, canlı bekleme zamanlaması birebir aynı değil. [F80](UE80on01.png) ve [F82](ara.png) için göz merkezlerine göre ayrı hizalanan oyun bindirmeleri.

| Bölge | Gözlem | Kaynak değişikliği | Aynı koşulda fark | Oyun kontrolü | Kalan |
|---|---|---|---|---|---|
| Kapak ve göz | Normal kapalıyken koyuluk sürüyor, dolguya duyarlı | F80 kapanış tabanı korunarak kapak aralığı ve iris ölçeği azaltıldı | Gözlerin dış açıklığı küçüldü | [Kırpma](oyun-expression01.png), [bakış](expression02.png) | Doğal konuşma grafiği ve her bakış yönü açık |
| Burun | F80 kanat yüzeyi daha dar | GNM’ye sınırlı normal izdüşümü ve yerel uç biçimi | Uç yukarı döndü ve alt çıkıntı azaldı | [Cephe](oyun-front.png) | Otomatik uç işareti görünen tepenin altında |
| Dudak ve çene | GNM kabuğu dudak yayını yitiriyor | Dudak genişliği ve kalınlığı F83’e göre azaldı, çene yanları desteklendi | Ağız çizgisi ve çene yanları değişti | [Açılma](oyun-expression06.png), [ifade](expression04.png), [hece](expression10.png) | Tam fonem ve ağız içi teması doğrulanmadı |
| Yanak | Elmacık altı fazla dolu | F86 dış hattında sınırlı içe geçiş | Elmacık altından çene köşesine inen eğim | [Sol](oyun-left.png), [sağ](oyun-right.png) | Profil çıkarımsal |
| Saç | F82 yan tutamları Unreal’da zayıf | Ana kütle ve topuz yüksekliği, iki kök aktarımı, ayrı Hair materyali ve dört Binding | Şakaktaki açıklık azaldı. Önde belirgin altın sarısı ve tepeye yakın pembe yansıma sürüyor. | [Ön](front.png), [çapraz](quarter.png), [ters açı](reverse.png) | Yaka testi Claude’da |

[Normal haritası kapalı](normal-kapali.png) · [Dolgu ışığıyla ayrı tanı](dolgu.png) · [Profil](profile.png) · [İki yan](left.png) ve [karşı yan](right.png)

GNM çözümünde aynı fotoğrafta projeksiyon hatası 7,16 → 4,79 piksel. Blender T79 ve T87 görüntülerinde iris aralığına göre normalize bölgesel RMS sonuçları F80 → F87 için göz 0,0224 → 0,0190, burun 0,0363 → 0,0296, ağız 0,0404 → 0,0368, çene 0,1047 → 0,0755, kaş 0,0552 → 0,0474. Kilde burun, göz ve ağız ölçüleri ters yönde değişti. F86’ya göre kaş ölçüsü 0,0574’ten 0,0474’e indi. Ağız 0,0222’den 0,0368’e çıktı. F87’de dudaklara ayrı bir şekil değişikliği uygulamadım, dolayısıyla tespitteki bu değişim bir dudak düzenlemesi göstermiyor. F84’ün aynı T79 görüntüsünde çene hatası 0,0810 idi. F86’da 0,0907’ye çıktı, F87’de 0,0755’e indi. Gri gözler, kaş dokusu ve gölge tespiti etkiliyor. Bunlar benzerlik yüzdesi değildir. UE üç çeyrek kayıtlarında F80 → F87 için çene 0,1505 → 0,1381 ve ağız 0,1037 → 0,1024. Kaş 0,0900 → 0,0994, göz 0,0612 → 0,0641, burun 0,0427 → 0,0504. Bu üç ölçü oyunda geriledi. Kaş yerleşimi son sanat yönüyle değişti. Poz ve perspektif farkı ile göz çevresindeki sert gölge ölçümü de etkileyebilir. Tüm bölgelerde F80’in geçildiği doğrulanmadı. Kapanışta eski iki koyu noktayı görmedim. Mimik örneklerinde ışık ve baş açısı değiştiği için o kareler renk karşılaştırması sayılmamalı. Mesafe kaydında 20,54 saniyelik bir örnekleme boşluğu var. Geniş açıda ağaçlar karakteri örtüyor. Otomatik kayıtta baş için yalnız 0 ve 1 düzeyleri seçilebildi. Tüm LOD geçişleri açık. Oyunda video belleği uyarısı da var. Kesintinin tek nedeni belirlenmedi.

[İlk H83 materyal denemesi](ilk-sac.png) sarı şeritler nedeniyle elendi. H84’te iki grubun da rengi kökten uca ve tele göre değişiyor. [Ara materyal](ara-sac.png) ve [üst baş karşılaştırması](ust-bas.png).

## Gerçek oyun ve yeniden açılış

UE 5.9 CL61469031 • L_GR_SphirusHouse • 1152 × 720 • ayrı -game süreci • sessiz. Mimik kontrolünde ARKit eşleme klibine kontrollü eğriler verildi. Normal yüz AnimBP’sindeki doğal davranışın tamamı bu şekilde sınanamaz. Yürüyüşte üst %65 kadraj. MP4 dosyalarında kaynak zamanları korundu. 

| Kayıt | Kaynak kare | Süre (sn) | Ortalama kare/sn | 33,3 ms üstü aralık | Birebir tekrar |
|---|---:|---:|---:|---:|---:|
| Mimik | 184 | 5,37 | 34,05 | 0 | 0 |
| Dönüş | 151 | 4,98 | 30,1 | 53 | 0 |
| Yürüyüş | 165 | 4,86 | 33,71 | 4 | 0 |
| Mesafe | 181 | 29,32 | 6,14 | 20 | 0 |

Düşük örneklemli mesafe kesiti hızlı titreşimi dışlamaz. Oyun uyarıları ham kayıtta bırakıldı.

[120](auto120.png) · [660](auto660.png) · [990](auto990.png) · [1450](auto1450.png) cm mesafe örnekleri. Otomatik mesafe örneklerinde baş düzeyleri sırasıyla 0, 0, 0, 1, 1, 0, 0. Elle seçilen düzeyler ayrı sınandı. 6–11,7 saniye yürüyüş penceresinde kare p50 / p95 ve GPU p50 / p95 değerleri milisaniye cinsinden aşağıda. Baş, göz ve saç birlikte değiştiği için fark tek başına saç maliyeti olarak yorumlanamaz.

* F80Game kare 25,58 / 30,31, GPU 24,83 / 25,79
* F87Game kare 26,64 / 30,59, GPU 25,89 / 27,12


Test başlatıcısı proje altında `Saved/AgentHandoff/Anatomy/AV12_A70/Play-A70-F87-H86-T87.cmd`. Editör boşken çalıştırın. Test GameMode `BP_GM_F87_Test_H86`, Pawn `BP_F87_Test_H86`, baş `SKM_F87_Head`, gövde `SKM_A70_Body`, cilt `MI_T87_Head`. Aday paketleri `/Game/Sphirus/Anatomy/AV12_A70/` altında. Özel test açılışında BpGeneratorUltimate kapalı. Ortak FromSlide ve ToSlide üzerinde Break Simulation Tick Params düğümündeki Moving Comps hatası Claude’a ait. Varsayılan başlangıcın düzeldiği iddia edilmiyor.

## Kaynak ve aktarım

MetaHumanMaker v0.347.0 preview, dfd4c40106af565da249275ff9425d5879c4e997, yayımlanmış eklenti ZIP’i. Blender Python ile cm.fit_photo, durum takibi, cm.apply_photo_fit ve dosyayı yeniden açma. Ayrı Python 3.12.16 worker. Google GNM v3, google/gnm-v3 afc26f4d4708f14e66ab9dcb22f6a2ad9678ff3a, gnm_head.npz SHA-256 61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb. Maker özgün kodu MIT, GNM Apache 2.0, diğer bağımlılık ve MetaHuman hakları kendi koşullarında kalır.

Bridge 0.30.0 kaynak koddan UE 5.9 için derlendi. inspect_geometry_bounds ile okuma yapıldı. Seçili yüzey aktarımı projedeki A70Read üzerinden mevcut MetaHuman ağına uygulandı. GNM ve MetaHuman indeksleri birbirine eşit varsayılmadı. Yalnız cilt bileşeninde yerel düzlem hedefi, yumuşak ağırlıklı yüzey düzeltmesi ve türevle normal/tanjant aktarımı kullanıldı. F80 göz küresi, diş, iskelet, UV ve SKM_AV11d_Head_DNA korundu. Yeni DNA üretilmedi. Yeniden açılışta 159 aday klasörü paketinin özeti değişmedi. LOD0–3 için yönlü üçgen ve konum bazlı ağırlık farkı sıfır. LOD0 kaynak UV ve indeks dizileri aynı. Boyun sınırında 98 yerel hareket örneğinde açılma çıkmadı. Bu tekrar oynatım, canlı göz ve ağız kabulü sağlamaz. Saçın kaynak denetiminde köke yakın ilk iki parça hariç serbest tellerde kesişme bulunmadı.

Düzenlenebilir yerel dosyalar başlatıcı ile aynı klasörde. `F81/Maker81.blend`, `F81/gnm-fit.json`, `A70_F87_layers.blend`, `shape87.py`, `brows87.py`, `bake87.py`, `Hair/Brow87.blend`, `T87_BaseColor.png`, `Hair/Both86_editable.blend` (iki grubun kılavuzları), `Hair/Both86_export.blend` (ana), `Hair/H86_export.blend` (serbest), `Hair/hair86_main.abc`, `Hair/hair86_loose.abc` ve sürümlü devir kayıtları. Özel proje ve lisanslı kaynaklar bu yayına dahil edilmedi.