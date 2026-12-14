# SPHIRUS · F122 / T122 · A104 / H104

![Orijinal ana portre ile Blender F120 ve F122](CompareStep122_master.png)
![Soldan sağa yapay yardımcı profil, F120 ve F122 Blender](Reverse122.png)
![UE 5.9, önceki ve yeni baş](Delta122_quarter.png)
![UE 5.9, profil](Delta122_left.png)

**İnceleme adayı · REVIEW_REQUIRED**  
Son başın kaynağı ve Unreal paketi F122. Önceki Blender F120 oyunda daha önce ayrılan F119 paketine aktarılmıştı. Üretim karakteri değişmedi. Estetik karar kullanıcıda.

![F122 oyun içinde, karşı üç çeyrek](reverse.png)

Açık havada alt dudak altındaki gölge, Blender incelemesine göre daha koyu görünüyor. Şakaktaki serbest tutam profilde yanağı kısmen örtüyor. Bu yüzden yanak sınırı için saçsız kaynak görünüşlerini de ekledim.

## İşaretli bölgeler

| Bölge ve neden | Kaynak değişikliği | Görsel karşılaştırma | Oyunda kontrol ve kalan fark |
|---|---|---|---|
| Yanak · Elmacık altındaki yatay gölge kilde de görüldü. | Üst bölümü dışa yaydım. Hacmi burun yanından ağız köşesine doğru daralttım. İlk denemedeki sert alt sınırı yumuşattım. | [Kil](JawClay122.png) · [Sol](Detail122_left.png) · [Sağ](Detail122_right.png) | [UE karşı açı](Delta122_right.png). Alt sınır ışık yönüne göre hâlâ geniş bir gölge veriyor. |
| Çene · Üç çeyrekte uç ve yan hat daralıyordu. | Uca komşu yan bölgeyi her iki tarafta 2,13 mm dışa ve 2,17 mm aşağı taşıdım. Uç bölgesini yuvarlattım. Alt boyunda hareket yok. | [Ön](Detail122_front.png) · [Profil](Detail122_profile.png) · [Yakın](Chin122.png) | [UE nötr](Delta122_expression00.png) · [Çene açık](Delta122_expression06.png). Çene ucunun izdüşümü yardımcı profildekinden biraz ileride. |
| Kaş · Dış uç erken bitiyordu. | Telleri yeni yüzeye yeniden yerleştirdim ve renk haritasında kaş izini güncelledim. [F121 denemesinde](Reverse121.png) kuyruk çok inceldiğinden son bölümü kısaltıp kalınlaştırdım. | [Küçük orijinal cephe ile Blender](CompareStep122_front.png) | [UE kontrollü cephe](ComparePair122_front.png). Kaş ucunun açıklığı ve yoğunluğu referanstan farklı. |
| Burun · Profilde köprüden uca doğru çıkıntı fazlaydı. | Köprü geçişini yumuşattım. Uç bölgesini 2,13 mm geriye ve 1,90 mm aşağı taşıdım. | [Diğer profil](Side122.png) · [Dikeyler](Path122.png) | [UE ham cephe](straight122.png). Ana portrede burun delikleri daha görünür. |
| Üst dudak · İki tepe düz kalıyordu. | Tepe bölgelerini 0,63 mm yukarı ve 0,38 mm öne aldım. Alt dudak merkezi yaklaşık 0,02 mm öne geldi. | [Dudak ve çene dış çizgileri](Lip122.png) | [Mimik](face.mp4). Kontrollü örnek doğal konuşmadaki tüm dudak ve diş temaslarını kapsamaz. |
| Gözler | Önceki göz küresi yerleşimi ve nötr bakış korundu. | [Kapanış](Delta122_expression01.png) | [Bakış ve kırpma](Gaze122.png). Üst kapak ile göz çukurunda benzerlik eksikleri var. |

Tablodaki mm değerleri F120’den F122’ye, LOD0’da seçili yüzey noktalarının ortanca değişimleridir. Gerçek kişinin ölçüleri olarak yorumlanamaz.

## Referans kontrolü

![Ana portrede kaş, dudak ve alt çene konturları](OverlayStep122_master.png)
![Küçük orijinal cephe](OverlayStep122_front.png)
![Oyun cepheleri](OverlayPair122_front.png)

Orijinal büyük portre ana hedef. Küçük cephe büyütüldü. 03 numaralı iki profil yapay yardımcı görüntülerdir. İki yönü ayrı render ettim. Burun kökü, dış göz köşesi, kulak önü ve burun tabanına göre yaklaşık hizalama kullandım. Gerçek kamera ve profil bilinmiyor.

Kayıtlı MetaHumanMaker ve Google GNM çözümünden gelen kamera tahmini sabit tutuldu. Blender’da gözler gri biçim vekilleri. T122’de kaş izi değişti. Işık ve pozlama sabit. Sarı referans, mavi önceki, yeşil son aday. Göz ve burun çevresindeki on MediaPipe işaretiyle kaynaklar için ortak, iki oyun karesi için baş hareketi nedeniyle ayrı hizalama uygulandı.

Dış göz köşeleri 240 piksel aralığa ölçeklendiğinde ana portreye ortalama 2B çene uzaklığı 15,64’ten 12,14 piksele, küçük cephede 8,11’den 7,07’ye indi. Ana portrede dudak sınırı 5,90’dan 6,07’ye, üç burun noktası 3,15’ten 5,32’ye çıktı. Profildeki değişimin tüm açılara aynı ölçüde yansıdığı söylenemez. Nokta algısı ve kamera tahmini de sonucu etkiler.

[Önceki çene çalışması](Side109.png) · [İlk kılavuz](Guide109.png) · [İlk işaretler](Path109.png) · [F101 karşısında kil ve normal kontrolü](Clay122.png) · [Eski UE cepheleri ve yeni aday](CompareUE122_front.png) · [Bindirme](OverlayUE122_front.png)

## Birleşim ve oyun

A104 beden, MI_A101_Body ve H104 saç korundu. A101 üzerine omuz, yan karın, kol, uyluk ve baldırda küçük form değişiklikleri var. Turkuaz alanlar Blender inceleme maskeleri. Yüksek omuz, koltukaltı, derin bükülme ve alt LOD U4_Clav hâlâ inceleme gerektiriyor. Saçta önceki ön sağ daraltma korundu. Şakak örtüsü, güçlü yansıma ve hareketli temas açık.

[Beden](Anatomy122.png) · [Arka](Body122_back.png) · [Sol](Body122_L.png) · [Sağ](Body122_R.png) · [Tam boy oyun](whole.png) · [Ev ve orman](idle.png)

[F101/H103 ile F122/H104](UE122_quarter.png) · [Arka](UE122_rear.png) · [Tepe](UE122_top.png) · [Nötr](UE122_expression00.png) · [Kapanış](UE122_expression01.png) · [Ağız açık](UE122_expression06.png) · [Yakın](auto120.png) · [Uzak](auto990.png) · [Video örnekleri](filmreview122.png)

1152 × 720 piksel, normal oynatma hızı, kaydedilmiş kare zamanları. Kontrollü yüz dizisi ARKit klibine uygulanan test eğrileriyle kırpma, bakış, hafif gülümseme, dudak ve çene hareketini sınar. Doğal konuşma ve diş temasının tüm ifadelerde doğrulanması açık.

| Kayıt | Kare | Süre (sn) | Ort. kare/sn | En uzun aralık (ms) | Aynı içerikli kare sayısı |
|---|---:|---:|---:|---:|---:|
| [Yürüme](walk.mp4) | 223 | 5.24 | 42.3 | 157.5 | 0 |
| [Dönüş](turn.mp4) | 157 | 4.98 | 31.3 | 131.9 | 0 |
| [Mesafe](lod.mp4) | 238 | 6.83 | 34.7 | 310.5 | 0 |
| [Mimik](face.mp4) | 178 | 5.42 | 32.7 | 34.8 | 0 |

Mesafeyle gözlenen LOD değerleri — Body 0/1, Head 0/1, HairMain2LOD 0/1/2/3, HairLoose2LOD 0/1/2/3, Eyebrows2LOD 0, Eyelashes2LOD 0/2.

Elle seçilen LOD değerleri — Body 1/2/3, Head 1/2/3, HairMain2LOD 0, HairLoose2LOD 0, Eyebrows2LOD 0, Eyelashes2LOD 0.

30 kare/sn altında kalan bölümler ve uzun aralıklar kısa süreli titreme ya da temas sorunlarını dışlamak için yetersiz. Yapay ara kare veya hızlandırma uygulanmadı.

## Kaynak ve açılış

Yerel proje `sphirus_UE59/sphirus.uproject`. UE 5.9 CL61469031. Editör boşken `Saved/AgentHandoff/Anatomy/AV12_A70/Play-A104-F122-H104-T122.cmd` çalıştırılır. Kaynaklar aynı klasörde `A104_F122_layers.blend`, `planes122.py`, `Hair/Brow122.blend`, `brows122.py`, `basebrow122.py`, `bake122.py` ve `Hair/H104_guides.blend`. Hash ve yollar yerel face, body ve hair devir dosyalarında.

Unreal paketleri `/Game/Sphirus/Anatomy/AV12_A70/` altında. BP_GM_F122_Test_H104 ile BP_F122_Test_H104 yalnız test için. SKM_F122_Head ve MI_T122_Head, mevcut SKM_AV11d_Head_DNA ve ABP_AV12_Face ile çalışıyor. Yüz A70Read ile dört LOD’a aktarıldı. Kaş, kirpik ve iki saç grubu bu başa yeniden bağlandı. Yeniden açılışta denetlenen 368 paketin SHA-256 değerleri değişmedi.

İki ayrı oyun oturumunda L_GR_SphirusHouse kullanıldı. İnceleme kamerasında küçük baş pozu farkları var. Yürüme ve dönüş klavye otomasyonu. BpGeneratorUltimate test başlatmasında kapalı. Kayıtta A70Read kullanıldı. Oyuncu başlatıcısında kayıt eklentisi yok. Varsayılan açılış doğrulanmadı. FromSlide ve ToSlide grafiklerinde Break Simulation Tick Params üzerindeki Moving Comps pini derleme hatası veriyor. BP_LakeSpline uyarısı da devam ediyor. Kıyafet, locomotion, beden fiziği ve nefes değiştirilmedi.
