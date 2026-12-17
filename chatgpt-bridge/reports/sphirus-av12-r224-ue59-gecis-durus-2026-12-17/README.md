# SPHIRUS R224 · UE 5.9 geçişi ve hareket incelemesi

17 Aralık 2026 · UE 5.9.0 Win64 · CL 61469031 · **Kısmi sonuç**  
Üretimdeki ev haritası ve varsayılan oyuncusu korundu. Estetik onay ve üretime aktarım açık.

## Yürüyüş

İzole inceleme adayı **R224 M · 66708627**. Sol ve sağ dirseklerin üst kol başlangıcına göre ortanca yanal açıklığı ilk geçişte 8,58 ve 8,49 cm'den 5,01 ve 4,80 cm'ye indi. İkinci geçişte 4,99 ve 4,79 cm ölçtüm. Bilekler ilkinde 12,59 ve 12,13 cm'den 10,77 ve 10,49 cm'ye geldi. İleri geri salınım 36,18 ve 36,13 cm'den 37,18 ve 36,05 cm'ye geçti.

Öne gelen kol omuzdan daha rahat iniyor. Arkada bilek hâlâ bir miktar yana çıkıyor. [L karşılaştırmasında](El.png) kol daha yakın görünse de solda ve sağda 13'er örnekte el şortla kesişti. M'de başparmağı kumaş hesabından önce gevşettim. El kalçadan geçerken elin içeri hareketini kumaş kontrolüne bıraktım. [İkinci geçiş](MRepeat.mp4) dahil iki denemede 580 ve 577 poz örneğinde bu kesişim görülmedi. [Ön ve arka adımlar](Yol.png) · [Ölçüm](Yol.csv)

![Aynı adım evresinde başlangıç ve son yürüyüş](Adim.png)

[Başlangıç kaydı](WalkBase.mp4) · [Adayın kaydı](WalkM.mp4) · [Eşleşen kareler](Adim_faz.csv) · [Tüm seçenekler](Yuruyus.png) · [Kol ölçümleri](Yuruyus.csv) · [Oyun ve video zamanları](Yuruyus_faz.csv)

İleri yürüyüş rotası 21. Kayıtlar ayrı çalıştırıldı. Giriş pozunda iki el, iki üst kol, iki ayak ve iki alt bacağın pelvise göre konumlarıyla yakın zamanlı kareler eşlendi. Kumaş, Motion Matching seçimi ve kamera küçük farklar gösterebilir. Görüntülerdeki süre oyun zamanıdır. Tablodaki video zamanı ayrı ölçüldü.

Kol ölçümleri, duvar ağırlıklarının ikisi de 0,01 altında ve hız 145 üstü ile 191 cm/sn dahil aralığındayken alındı. Dirsek ve bilek değerleri üst kol başlangıcına göre yanal uzaklık. Bunlar tenle giysi arasındaki hava boşluğunu ölçmez. İleri geri salınım, bileğin kalçaya göre ön eksendeki yüzde 95 ve yüzde 5 konumları arasındaki farktır. Kesişim sayıları klibin tamamındaki örneklerdir. Görüntü örnekleri arasında kaçan temas olabilir.

Başlangıçta, hareket düzeltme katmanından önce dirseklerin yana açıklığı ortanca 6,45 ve 6,49 cm iken son pozda 8,58 ve 8,49 cm oldu. G seçeneğinde köprücük ile üst kolu gevşettim. H seçeneğinde bileği koruyarak dirsek düzlemini çevirdim. J ikisini birleştirdi. J'de bilekler özellikle 3,10 sn civarında açık kaldı. K'da elin gelecekteki konumuna göre ayrılan ek kumaş paylarını sınırladım. K'daki küçük iyileşme, kalçadan geçen elin yayını düzeltmeye yetmedi. Sonraki denemede kumaş kenarını bilek, avuç ve parmakların son konumuna göre tekrar sınadım. Bu işlemler serbest yürüyüşle sınırlandı. Gövde oranları, iskelet ve hareket klipleri korundu.

## Tekrar açma ve Play

UE 5.9 projesinde **Content → Sphirus → Review224 → L_R224_Durus** haritasını açıp Play seçin. Aday haritası BP_GM_F219_Test_R219 ve BP_F219_Test_R219 kullanıyor. Ev haritası L_GR_SphirusHouse kendi BP_SphirusRehabCandidate oyuncusuyla açılıyor. Adayın A215 bedeni, F219 başı, H215 saçı ve Wear48 kıyafeti korundu. Ayrı harita için çalışan modül, üretim oyuncusunu değiştirmiyor.

M ayarı 2 ayrı editör açılışında Play içinde kayıttan yüklendi. İleri giriş tutularak ve bırakılarak [oyuncu hızı](Piyes.csv) kaydedildi. İkisinde de 150 cm/sn görüldü, sonra hız sıfıra döndü. Modül kaydında 66708627, 342 dönüşüm ve 3.918 giysi noktası görüldü. Sağ bilekte dışa kırılma sürüyor. İki açılışta da ekran kartı bellek bütçesi kısa süre aşıldı. Nedeni ayrıştırılmadı. · [İkinci açılış](PIE_Gait2.png)

[Editör testleri](Acilis.csv) · [F ayarında Play](PIE_Native2.png) · [Yürüyüş ayarında Play](PIE_Gait1.png)

Açılış sırasında proje eklentilerini kapatmadan, editörün otomasyon arayüzüyle harita ve Play işlemleri yapıldı. Editör açılışının kendisi ve oyun içindeki hareketler ayrı kontrollerdir. Diğer hareket videoları izole -game çalıştırmalarına ait. Bu denemelerde BpGeneratorUltimate devre dışı, test modülleri dışarıdan yüklü. Canlı oyuncu kararı, elle arayüz kontrolü veya paketli dağıtım kabulü verilmedi.

## 5.8 verisi ve 5.9 bağımsızlığı

[Güvenli geçiş ölçümleri](Gecis.csv)

- Her iki proje aynı proje kimliğini taşıyor. Farklı konum ve motor eşleşmeleri doğrulandı. 5.8'de okunabilen 164.314 dosya toplam 21.126.449.734 bayt. 11 alt dizine erişilemediği için bu bir alt sınır.
- Eski Content içinde 1.174 dosya aynıydı. 689 farklı dosya özetleri kontrol edilerek aktarıldı. 640 ToyWorkshop ve 38 TensionFX dosyası eklendi. AssetZoo, Workshop_Level ve L_Examples buna dahil. Ana seviyeleri her iki projede de bulunamayan 11 dış aktörü ayrı tuttum. Varlık kayıt defterinde katalogdaki boş kapı paketi yalnız üst veri içeriyor. Meshes altındaki SM_Door, StaticMesh olarak görünüyor. Kayıt defteri denetimi tüm haritaların oynandığını göstermez.
- 680 SourceAssets dosyası aynı. Ek kaynaklardan 8.711 dosya daha korundu, 1.142 eş içerik tekrar kopyalanmadı. Beş yapılandırmanın satırları karşılaştırıldı. Aynı çalışma davranışı tüm ayarlar için kanıtlanmadı. Tam proje kopyası oluşturulmadı.
- Epic Launcher ve 5.9 editörü için proje arama konumu eklendi. İki listede kullanıcıya görünen sonuç arayüzden teyit edilemedi. Eski konumu anan 195 araç veya kaynak kaydı ve 113 paket veya içe aktarma izi var. Her izin çalışma zamanı bağımlılığı olduğu söylenemez. Eski klasöre erişim kesilerek iki temiz açılış yapılmadı. Eski proje kaldırılmadı, bu işlemden kazanılan alan **0 bayt**. UE 5.8 motoru yerinde.
- Başlangıçta 18.061.963.264 bayt boştu. Ölçüm sonunda 4.657.340.416 bayt boş kaldı. Net değişim -13.404.622.848 bayt. R224 yürüyüş derlemesinden kalan 2.492.399.576 baytlık geçici ön derleme dosyasını sildim. Hemen önce ve sonra boş alan farkı +2.492.383.232 bayt. Anlık disk ölçümleri başka işlemlerden de etkilenir.

### Eklenti ve derleme

Yerel 2.6.5 modülünün derleme kimliği 60738873 idi. Eski eklentinin 840 dosyası ayrı korundu. Yerel 1.7.4 kaynaklarından 42 modül ve 2.6.5 Steam çalışma modülü 61469031 için derlendi. UECPCore ve UECPSteamRuntime yüklendi. Tam 2.6.5 içindeki 19 ek editör modülü bu yerel çözümde yok. Steam çevrimiçi oturumu sınanmadı. SphRehabSkeletonTools içinde çakışan yerel değişken adı düzeltildi.

FromSlide ve ToSlide içindeki Moving Comps eski bağlantısına karşı SimulationTickParams.SimContext üzerinden GetMovingComponentSet kullanan iki bağımsız kopya derlendi. Bu kopyalarda derleme hatası ve uyarısı görülmedi. Ortak grafikte eskiler hâlâ etkin. AV12_OnVals dizisinde 62 elemanla 63 ve 64 indislerine yazma uyarıları, LakeSpline, sanal doku ve yerel dinleme bağlantısı sorunları ayrıca açık. Önceki dört deneme girdisi doğrulanamadı.

## Duruş, zor hareketler ve deformasyon

Aşağıdaki incelemelerden yalnız açıkça belirtilenler son ayarda tekrarlandı. [25 satırlı kontrol tablosu](R224_Kabul.csv) her denemenin sınırlarını gösterir. [Kayıt ve örnekleme tablosunda](Olcum.csv) son beş saniyenin ortancaları verilmiştir. Giriş boyunca koşu, temas veya çömelme varsa son beş saniye nötr duruş sayılamaz.

- **Bekleme.** R223 S kontrolüne göre F son beş saniyede diz bükümünü solda 5,11°'den 4,11°'ye, sağda 9,15°'den 7,61°'ye düşürdü. B–E'de şort temasları arttı. F'de 562 örnekte el ve şort kesişmedi. Bilekler beklemede biraz daha dışarıda kaldı. [Kollar](Kollar.png) · [Denge](Denge.png) · [F duruş kaydı](InspectF.mp4)
- **Omuz.** F'de kontrollü kaldırmada yaklaşık 167° ve 159° yükselme görüldü. 7,84 sn civarında sol kol ağzı ve sırtta açıklık var. ML_R216 katsayılarıyla çevrimdışı yüzey incelemesinde 24212 üçgeni 20,392 sn'de 11,703 → 0,374 → 0,095 mm² oldu. En kötü alanın oluştuğu anda kol aşağıda. Bu üç sayı canlı ML kapalı, açık ve sanatsal hedef karşılaştırması değildir. Yeniden eğitim veya gerçek tutunma teyidi yok. [Kaldırma](Yuksek.png) · [Video](FLift.mp4) · [Yerel üçgenler](FLift_tri.csv) · [Poz](FLift_iz.csv) · [Yük deneyi](YukDeneyi.png)
- **Fren ve duvar.** Aynı rotada geri çekilme girdisi 21,68 yerine 20,86 sn'de verildi. İki elden herhangi birinde 0,01 eşiği üzerindeki son duvar etkisi 23,070 ve 21,913 sn. Bu değer fiziksel temas süresi değildir. Erken iptalde iki kameranın 904 ortak örneği var. [Duvar](PairWall.png) · [İptal](PairCancel.png) · [Duvar izi](PairWall_iz.csv) · [İptal izi](PairCancel_iz.csv) · [Eş zamanlar](PairCancel_same.csv) · [Geniş](PairCancel.mp4) · [Yakın](PairCancelNear.mp4)
- **Zemin.** F'de 4,887 oyun saniyesinde sağ el ile şortun 13 üçgen çifti kesişti. Oyun ve video zamanı yaklaşık 0,053 sn farklı. K'da bu rotada aynı olay yakalanmadı. [Kontrol karesi](Temas.png) · [Video](FFloor.mp4) · [İz](FFloor_iz.csv) · [Basamak](Basamak.png)
- **Değişken koşullar.** 30, 40 ve 60 sınırlı denemelerde kayıt sırasıyla 24,61, 35,71 ve 51,69 Hz. 40 denemesinde 38 örnekte bacak kesişimi var. Aynı girdiler farklı bitişler verdi. Kamera engeli olan karelerde ölçümden estetik değerlendirme çıkarılmadı. [Karşılaştırma](RateABC.png) · [Oyuncu kamerası](Kamera.png)
- **Jolt ve Kimodo.** Jolt ile önceki iki izden 1.074'er çevrimdışı sorgu karşılaştırıldı. [Sayısal farklar](Jolt.csv) hareket kalitesini kanıtlamaz. Canlı fizik entegrasyonu ve iki bağımsız tam beden Kimodo stili bu adayda doğrulanmadı.

## M üzerinde gerileme kontrolleri

- En belirgin kalan sorun [koşudan çömelme](MFloor.mp4) sırasında. Oyun 4,89088 sn, video 4,81682 sn. Hız 341,75 cm/sn. Uzak sağ el ile şortta dokuz üçgen çifti bir örnekte kesişiyor. İki ayak havadayken beden kapanıyor. Kesişimi yüzey verisi işaretliyor, kamera açısı sağ elin bir kısmını örtüyor. [F, K ve M görüntüsü](Risk.png) · [Olay zamanları](Risk.csv)
- [Beklemede](MIdle.mp4) son beş saniyenin sol ve sağ diz ortancaları 4,25° ve 7,10°. [F ve M](Sakin.png) arasındaki fark küçük. [Geri çekilme kaydında](MWall.mp4) sol el yüksek kalıyor. MWall'da 942 ve MCorner'da 460 örnekte el ile şort kesişmedi. [Temas](Dar.png), [dönüş](Yon.png), [J ve K teması](DuvarK.png) ve [J ve K dönüşü](DonusK.png) farklı koşular. 16,52 sn'de MCorner kamerasını duvar kapatıyor. Aynı girdi tam aynı konumu sağlamadı.
- R223'ün 23 örneğini kayıtlı matris ve katsayılardan yeniden hesapladım. 13'ünde alan ML sonrası küçüldü. [Dokuz omuz üçgenindeki inceleme](Omuz224.csv) yalnız 90° üzeri normal farkı veya 0,25 mm² altı alanların dökümü. WalkM ve MRepeat içinde bu dokuz üçgende sırasıyla bir ve iki örnekte 90° aşıldı. Açı farkı tek başına terslenmeyi kanıtlamaz.
- [Ağırlık denemesi](OmuzYerel.csv) dokuz üçgen çevresindeki 345 üçgeni kapsıyor. Sabit ML çıktısıyla çevrimdışı komşu ağırlık karışımı 0,24 ve 0,58 denendi. FLift'te çevre bölgesindeki 90° üstü örnek sayısı 40'tan 30 ve 22'ye düştü. Ancak odaktaki en küçük alan oranı 0,0079'dan 0,0050 ve 0,0014'e geriledi. Bu yüzden iki seçeneği de eledim. Çevrimdışı eski C1–C4 denetiminin gerekli hareket izleri eksik, 0/4 tekrarlandı. Hesaplar tanı amaçlı.
- Kimodo kaynaklı kol verilerini GASP yürüyüşünde iki ayrı ayarda sınadım. [Sakin seçenek](MSlow.mp4) sol ve sağ bilek salınımını 30,75 ve 30,12 cm'ye düşürdü. [Hızlı seçenek](MBrisk.mp4) aynı değerleri 41,50 ve 39,08 cm'ye çıkardı. İlkinde adım sonundaki kol daha kısıtlı görünüyor, ikincisinde ileri gelen el gereğinden fazla yükseliyor. Fren sonunda sağ bilek her iki ayarda da dışarıda. Bu iki seçeneği M'ye eklemedim. [Adım karşılaştırması](KollarStil.png) · [Fren](Fren.png) · [Ölçümler](Kimo.csv) · [Faz eşlemesi](Kimo_faz.csv)
- [Yüksek kol kontrolünde](MLift.mp4) sol ve sağ yükselme yaklaşık 166,5° ve 159,9°. [Arkadan karşılaştırmada](SonOmuz.png) M'de 7,85 sn'de sırt ile kol ağzı arasında hâlâ açıklık var. M yürüyüş düzeltmesinin yüksekteki kol sorununa faydası görülmedi. [Çömelme girdisini erkene alınca](MShift.mp4) sağ el ile şort teması yine bir örnekte görüldü. [İki zamanlamanın karşılaştırması](Esik.png) ayrı koşulara ait.
- [Günlük sayımları](RuntimeLog.csv) test oyuncusu ve LakeSpline adının geçtiği oturumları, derleme satırlarını, dizi erişimlerini ve bellek uyarılarını gösteriyor. Bir adın günlükte bulunması tek başına hata kanıtı sayılmaz.

 
## M ile eşzamanlı kameralar

Her çift aynı koşudaki iki UE görüntüsünü içeriyor. Oyun saatlerinin kesişimini aldım. İkinci kamera ayrı bir SceneCapture kullanıyor. Görüntüsü daha açık, elin ve ayakların tamamı kadraja her zaman girmiyor. Farklı rotalar ayrı koşular. Görsel yargı listelenen örneklerden, sayılar tüm kayıt izlerinden geliyor.

| Deneme | Ortak zaman | Kayıt ve ölçüm |
|---|---:|---|
| [Yürüyüş](PairMGait.png) | 678 | [Geniş](PairMGait.mp4) · [Yakın](PairMGaitNear.mp4) · [Zaman](PairMGait_same.csv) · [Poz](PairMGait_olcum.csv) |
| [Koşudan çömelme](PairMCrouch.png) | 714 | [Geniş](PairMCrouch.mp4) · [Yakın](PairMCrouchNear.mp4) · [Zaman](PairMCrouch_same.csv) · [Poz](PairMCrouch_olcum.csv) |
| [Kol kaldırma](PairMRaise.png) | 804 | [Geniş](PairMRaise.mp4) · [Yakın](PairMRaiseNear.mp4) · [Zaman](PairMRaise_same.csv) · [Poz](PairMRaise_olcum.csv) |

- Yürüyüşte 1,79 / 3,10 / 3,90 / 12,42 sn. 684 poz örneğinde el ve şort kesişmedi. Serbest yürüyüşte sol ve sağ dirsek açıklığı 4,99 ve 4,79 cm. El kalçayı geçerken önkol dışa yay çiziyor. İlk frende 3,70–4,40 sn aralığında sağ bilek 11,65 cm, 4,65–5,40 sn aralığında 7,56 cm. Gövde hızı sıfıra indiğinde kol henüz yerleşmemişti.
- Çömelmede 4,57 / 4,87 / 5,14 sn. 715 örnekte MFloor'daki sağ el kesişimi tekrarlanmadı. Burada 4,869 sn'de hız 328,34 cm/sn ve iki taban vekili 7,69 ve 12,86 cm yüksekte. Uçuş fazı tekrarlandı. Çarpışma ve çömelme kararı ayrı araştırılmalı. Bu hız, 229–231 cm/sn eşik testi için uygun değil.
- Kol kaldırmada 7,26 / 7,83 / 12,09 sn. Sol ve sağ yükselme en çok 166,00° ve 159,64°. Sol kol ağzında ve sırtta tişörtün arasından ten görünüyor. Yalnız görüntüden kumaş, temel beden ve deformasyonun ayrı paylarını ölçemedim. İki kol kalkınca açıklık sürüyor.

[Proje yolu kontrolünde](Bagimlilik.csv) dört editör açılışının her birinde güncel proje hem son açılanlardan hem proje dizininden bulundu. Eski yola ait on günlük satırının tümü proje listesi taramasına ait. Bu bulgu dosya erişiminin engellendiği bir testi karşılamıyor. Eski adres bulunan 195 aracın 43'ü SourceAssets, 152'si Tools altında. Bunların 62'sinde iki konum da yazılı. Bunlar dosya sayıları.
## Uzanma ve yük

Önceki Load kaydında yük dalı kapalıydı. M üzerine yalnız deneme için 2048 bitini ekleyerek 2 kg yaylı fizik çubuğunu etkinleştirdim. [Yüksüz](MReach.mp4), [2 kg](PairMLoad.mp4), [yakın](PairMLoadNear.mp4), [eşzamanlar](PairMLoad_same.csv) ve [aktarım denemesi](MCurve.mp4) kayıtlarını ayrı tuttum.

[İki kameralı yük deneyi](PairMLoad.png) · [Yüksüz ve yüklü hareket](YukKiyas.png) · [Fizik ölçümü](Yuk_iz.csv)

25,44–26,57 sn aralığındaki 35 fizik örneğinin tamamında simülasyon etkindi. Tepki en az 0,99 iken çubukla iki orta parmak kökünün orta noktası arasındaki mesafenin ortancası 0,71 cm. Bu, tek tek parmakların temasına karşılık gelmiyor. Kollar aşağı inerken mesafe 25,841 sn'de 7,81 cm'ye, 25,974 sn'de 37,60 cm'ye yükseldi. İlk anda tepki hâlâ 1,0 ve ikincide 0,249. Yayın bırakma saati ile ellerin inişi uyuşmuyor. 25,55–25,90 sn aralığında üst kol yükselme ortancaları yüksüz yaklaşık 150° ve 149°, yüklü yaklaşık 135° ve 133°. Koşuların giriş pozları birebir aynı değil. Çubuk dışarıdan kuvvetle tutuluyor ve oyuncu çarpışması yok. Serbest ağırlık kaldırma, elle kilit, asılı kalma ve çekiş doğrulanmadı. Deneme yükü oyundaki adaya eklenmedi.

## Omuz eğrisi ve gerçek bileşen ağırlığı

[U4 görsel kontrolü](U4Kiyas.png) · [Tepe yakınında örnekler](U4_faz.png) · [Giriş pozları](U4_faz.csv) · [Eğri ve etkin ağırlıklar](OmuzEgrileri.csv) · [Üretim](MDrive.mp4) · [Üretim ve uygulama](MApply.mp4)

Aynı 32 numaralı rotada MReach temel ayarı ve MCurve yalnız aktarım seçeneğinde U4 sıfır kaldı. MDrive ile pozdan eğri ürettim. Animasyon ve son işlem eğrileri 0,40'a çıktı, bileşenin etkin U4 ağırlığı sıfırda kaldı. MApply'da hem üretim hem uygulama etkin. LOD0'da ağırlık 96 ölçümde 0,001 üzerindeydi. Tepe 12,3004 sn'de 0,394803. Aynı anda A51 High sol ve sağ 0,011937 ve 0,680363. Sonda U4 sıfırlandı. Tablodaki negatif zamanlar kayıt öncesi hazırlık.

Tepe anının ±0,42 sn çevresinde, iki el, iki önkol, iki üst kol ve başın girişte pelvise göre konumlarını eşleştirdim. En yakın örneklerde MApply'a göre yedi noktanın ortalama uzaklığı 3,81 ve 16,85 cm. Pozlar tam eşleşmedi. Kol ağzı ve sırt açıklığı sürüyor. A51 etkisi de değiştiği için U4'ün tek başına hacmi iyileştirdiği sonucunu çıkaramadım. Tanı seçenekleri kaydedilmiş M ayarında kapalı.

Tek bir aralıksız raf, kapı, yük, temas ve merdiven akışı tamamlanmadı. Hareketleri ayrı senaryolarda, betikli giriş ve kamera kontrolüyle sınadım. Yüz, saç ve kıyafet tasarımı değişmedi. C1–C4 için eksik kayıtlar, gerçek el kilidi, destek ayağı, uzak LOD ve üretim akışındaki derleme sorunları açık.


Teknik ve görsel kabul ayrı tutuldu. Tüm satırlar açık. Oyun görüntülerinde yapay ara kare kullanılmadı. Kayıt hızları motor performansı olarak yorumlanmamalı. Kaynak proje, lisanslı dosyalar ve özel referanslar bu paylaşımda bulunmuyor. [Dosya özetleri](SHA256.txt)
