# SPHIRUS R221 · Duruş ve hareket

16 Aralık 2026 · Unreal Engine 5.9 · **REVIEW_REQUIRED**

[Önceki R220 A6 raporu](../sphirus-av12-r220-a6-durus-2026-12-16/README.md) · [Video dizini ve teknik devir](DEVIR.md) · [Dosya doğrulama](SHA256.txt)

## Son kontrol ve sürüm seçimi

**Z3 inceleme adayı** · Özel test oyuncusunda UE 5.9, A215, F219, H215, ML_R216 ve Chaos ile Wear48. [Z3 iki fren](ZB4.mp4) · [Dönüşler](ZTurn4.mp4) · [Oyuncu kamerası](ZC3.mp4) · [Duvar](ZW6.mp4) · [Z2 iki profil](ZSide.mp4) · [Teknik devir](DEVIR.md)

![Unreal oyun kayıtları, R219 kontrolü, ara deneme IB ve son Z3 koşusu ZB4](UE_Stance.png)

Soldan sağa R219 kontrolü, IB ara denemesi ve son Z3 oyuncusu. Üç ayrı bekleme anı. Kişisel referans fotoğrafları ve düzenlenebilir kaynaklar yerelde korundu. GitHub MP4 önizlemesi açılmazsa dosya sayfasındaki **Download raw file** seçeneğini kullanın.

### Kalça, omurga ve denge

Kalça boyutunu korudum. Omuzla birlikte ileri taşınan göğüs kafesi kalçanın daha çıkık okunmasına katkı veriyordu. Üst sırtın doğal yuvarlağını ve bel kavisini koruyup gövdenin pelvis üzerindeki dağılımını değiştirdim. Z2'de iki profil, Z3'te yakın kamera ve iki fren sonrası yüzey ölçüleri var. Yeni dönüş düzeltmesi sakin duruşta etkin değil.

![Üstteki karşılaştırmanın devamı, Z3 oyun kamerasında dönüş ve profil](PlayerLast.png)

Z3'te ilk fren sonrası pelvis–boyun ekseninin düşeyden ileri eğimi 0,20°, ikincisinde 0,34°. Kalçanın arka sınırı üst sırtın 4,42 ve 4,52 cm, belin 5,76 ve 5,76 cm gerisinde. Bunlar duruş başladıktan 0,85 saniye sonrasından alınan medyanlar. [Gövde ölçüleri](profile_at_rest.csv) ve [yüzey örnekleri](profile_samples.csv) A215 ile kaydedilmiş ML katkısını kullanır. Giysinin dış çizgisi ölçümden ayrı tutuldu. Bu açı tüm omurganın düz olduğu anlamına gelmez. Omurganın alt ve üst bölümlerinin eğimleri farklı.

**Eleştirim.** Yandan bakınca şortun uzun ve düz paçası ile bükülü serbest diz, karakteri referansa göre hâlâ az da olsa harekete hazır gösteriyor. Özellikle ikinci bakışın sonundaki gövde hareketinde bu fark okunuyor. Sırtı daha da dikleştirirsem baş geriye, göğüs öne taşınmaya başlıyor. Şu aşamada kalça hacmini azaltmayı, beli inceltmeyi veya dizleri kilitlemeyi önermiyorum.

![Z2 bekleme sırasında önden ve ikinci bakıştan görünüş](Park.png)

### Kolun gevşemesi ve frenler

Z3'te [ZB4](ZB4.mp4) koşusu 732 ölçülmüş poz ve 733 video karesi içeriyor. İlk duruş 4,16 sn'de başlıyor ve 5,88 sn sürüyor. İkincisi 13,53 sn'de başlıyor ve 9,35 sn sürüyor. Son basışlar sağ ve sol olarak tahmin edildi. İlk destek yaklaşık 3,44 sn'de, ikinci frenin ilk desteği 12,84 sn'de başladı. Kayıt üzerinde son basış, dengeleme ve beşinci saniye ayrı okunuyor.

![İki frenin sonu ve yerleşme. Üst sıra sağ, alt sıra sol basış](BrakesZ3.png)

| Z3 ölçümü | İlk fren | İkinci fren |
|---|---:|---:|
| Beşinci saniyede karakter eksenindeki ayak bileği açıklığı, cm | 17,79 | 19,40 |
| Beşinci saniyede pelvis eksenindeki ayak bileği açıklığı, cm | 18,98 | 20,91 |
| Durulma boyunca pelvis eksenindeki ayak bileklerinin medyan açıklığı, cm | 18,95 | 21,08 |
| Dizlerin medyan açıklığı, cm | 17,55 | 18,60 |
| Sol / sağ dirseğin omuzdan dışa uzaklığı, cm | 5,86 / 4,87 | 5,85 / 4,96 |
| Sol / sağ bileğin uyluk eksenine göre ileri farkı, cm | −3,42 / +4,52 | −4,21 / +5,14 |
| Sol / sağ bileğin pelvisin 10 cm önünde kaldığı geç süre, sn | 0 / 0 | 0 / 0 |

[Önkol ölçümünde](forearm_motion.csv) IB'den ZB4'e dirsekten bileğe dışa açılma solda 6,32'den 5,43 cm'ye, sağda 5,45'ten 3,96 cm'ye indi. Geçişte bilekten orta parmağa çizginin düşeyden sapması 14,31° ve 14,93° iken 6,40° ve 6,28° oldu. Önkol içeri gelirken sol üst kolun dinlenme açısı 0,68° arttı ve sağdaki 1,94° azaldı. Sol tarafın az miktarda daha açık kalması ve sağ elin hafif ileri durması hâlâ okunuyor. Şorta en yakın örneklenen el noktaları medyan olarak yaklaşık 0,7–1,05 cm uzakta. [Şort mesafeleri](hand_gap.csv) birer nokta örneğidir. Üçgen kesişim testi ayrıca çalıştırıldı.

### Dönüşteki tek kare

Z2'de [ZTurn](ZTurn.mp4) 16,682 sn, poz 500'de sol elde 55 üçgen çifti şortla kesişti. Bu tek pozda altı kumaş köşesinin bir pozdan sonrakine ortalama yer değiştirmesi 6,91 cm. [İzole hassasiyet denemesinde](fabric_margin.csv) eli yerel X yönünde 0,3 cm ötelemek kesişimi kaldırdı. Bu değer tek başına kumaşa giriş derinliğini ölçmez. Oyunda ele sürekli bir mesafe eklemedim.

![Üstte öne kalkan tişört eteği, altta Z2 sol elin şort kenarını yakalaması](LastWeak.png)

Z2 ilerleme hızına bakarak hızlı koşuda diz yükselmesini hesaba katıyordu. Burada hız yaklaşık 126 cm/sn iken diz aynı anda yana ve öne açıldı. Z3 son tamamlanan kumaş yüzeyini, uyluğun pelvise göre yönünü ve bir önceki pozunu kullanarak o kenarın yerini öngörüyor. O an elin zaten sahip olduğu açıklığı hesaptan düşüyor. Ek pay en çok 1,18 cm. Girdi önceki karelerden ve geçerli pozdan geliyor. Gelecek kare, sabit rota veya zaman koduna bağlı düzeltme yok.

![Önceki dönüş ve Z3'ün iki hızda karşılığı](TurnGuard.png)

[30 sınırındaki tekrarda](ZTurn3.mp4) sol el katkısı iki, [40 sınırındaki tekrarda](ZTurn4.mp4) üç pozda sıfırın üstüne çıktı. [Oyun kamerasında](ZC3.mp4) sağda bir kez etkinleşti. [İki fren](ZB4.mp4) ile [duvar](ZW6.mp4) koşularında etkinleşmedi. [Poz bazında kayıt](sweep_ticks.csv) · [Koşu özeti](sweep_summary.csv)

**Z3'ün beş koşusunda 3.911 ölçülmüş pozda** el–şort, el–uyluk ve iki uyluk arasında üçgen kesişimi tespit edilmedi. Gerçek kumaş simülasyon ağı ve kaydedilen pozlardan hesaplanan beden kullanıldı. Render edilen kumaşın her pikseli ölçülmedi. İki oyun koşusunda hareket seçimi ve zamanlama değişebildiğinden yararı yalnızca bu kayıtlardan tüm olası hareketlere genellemiyorum.

### Ayak ve hareket sınırları

Önceki iki sağ ayak penceresinde [ZR](ZR.mp4) ve [ZF2](ZF2.mp4) sonuçları aşağıda. Z3 yalnız kolu değiştiriyor. Bu iki klip Z2 ile çekildi.

[Zemin denetimi](ground_review.csv) ilk aşamada ön tabanın zemine yakın olduğu sabit ilerleme yönlü aralıkları inceliyor. İleri basışları ayrıca değerlendirmek için ayağın hareket yönünden en çok 40° ayrıldığı ve 12°'den az döndüğü pencereler ayrıldı. İki ardışık uygun basış arasındaki genişlik bu koşulda hesaplandı. Bu açı sınırları tanı filtresi. Gerçek kuvvet ölçümü yok. İşaretli ham genişlikler yana veya geriye hareket sırasında negatif olabiliyor. Bu tek başına bacakların birbirini kestiğini göstermez.

ZB4'te hem topuk hem ön taban zemine yakınken uygun 4 sol ve 6 sağ aralıkta en büyük yanal aralık solda 0,057 cm ve sağda 0,146 cm. Birbirini izleyen dörder ileri basış çifti en dar solda 12,81 cm ve sağda 14,25 cm. Bütün hareket için aynı sayı geçerli değil. ZC3 sağ 7,35 sn'de tarak aralığı 4,94 cm, ayak yönü ile hareket yönü farkı yaklaşık 75°. ZW6 sol 14,58 sn'de 3,23 cm ve ayak dönüşü 14,68°. Burada iki uç yere yakınken de 1,49 cm hareket var. Dönüş ve yeniden kalkışta görülen bu hareketin ne kadarının kontrolsüz kayma olduğu açık. ZTurn4'te 1,34 sn'de iki taban da bir örnekte 1,37 cm veya daha yüksekte. Ani yön değişimlerinde ayak izleri kısa süreli üst üste geliyor. Dururken iki ayağı içe sürükleyen sürekli bir kilit kullanmadım.

![Üstte geçitten yeniden çıkış, altta yön değiştirirken kısa taban boşlukları](PivotLast.png)

### ML, maliyet ve kanıt

ML_R216, oyuncunun yeni pozlarından 81 katsayıyı yeniden üretti. Z3'te ağırlık 1. Z2'nin ZO koşusunda 0. [Eğriler](active_curves.csv) ve [aynı pozdaki yüzey farkı](ml_pose.csv) ayrıdır. ZB4'te 114 seçilmiş pozda omuz, koltukaltı, sırt, karın, kalça, diz ve el kontrol edildi. Tepe farkı koltukaltında 5,65 mm, omuzda 1,52 mm, dizde 3,35 mm. Bu değerler ML'nin geometrik etkisi, estetik puan değil. Z2'nin ZW duvar koşusunda 12,28 sn çevresinde 41654 numaralı çok küçük üçgende iki yön uyarısı kaldı. Z3'te yeniden kaydedilen beş koşunun tam omuz taramasında ters yön uyarısı yok. ZW6'da ilave el düzeltmesi etkinleşmediği için önceki uyarıyı bu değişikliğin çözdüğünü iddia etmiyorum.

![Üstte ML kapalı ZO, altta açık ZR. Ayrı oyun açılışları ve benzer zamanlar](LiveML.png)

İki frende ek kemik çözümünün medyanı 0,446 ms, P95 değeri 0,917 ms. Z3'ün beş koşusu içinde en yüksek P95 0,969 ms, tek örnekte en yüksek maliyet 1,392 ms. Bu değerler tam kare, ekran kartı veya bütün fizik hesaplarının maliyeti değildir.

Z3'te 3.913 video karesinde ardışık birebir tekrar saptanmadı. **Kesintisiz inceleme için** ZTurn4, ZB4 ve ZC3'ü kullanın. En uzun aralıklar 35,2 / 42,0 / 35,9 ms. ZTurn3 kaydında 23,72 sn dolayında 2,71 sn boşluk ve 678 okuma isteğinin 676 karşılığı var. ZW6'da 18,98 sn'de 151 ms aralık var. Z2'de ZStep2 ve ZStep3 kayıtları 4,19 ve 2,25 sn, ZO ve ZW sırasıyla 1,36 ve 2,66 sn boşluk içeriyor. ZH30b tekrarında en uzun aralık 61,9 ms'ye indi. Hiçbir boşluğu yapay ara kare veya hız değişikliğiyle kapatmadım.

![Z2 ayrılmış girdi dizisi, 30 ve 40 sınırları](RatesOK.png)

**Kapsam.** Bu sürüm otomatik girişle izole gerçek oyunda çalıştı. Ayrı elle kullanım başlatıcısında komut üretimini kontrol ettim. Tuşların tümünü etkileşimli oyun oturumunda tek tek sınamadım. Paylaşılan animasyon, üretim karakteri ve kıyafet paketlerinde değişiklik yok. Wear48 tişört eteğinin öne taşmasını ve dar dönüşte taban temasını yeniden kontrol etmek gerekiyor. Projenin olağan açılışı ile paylaşılan kıyafet akışı ayrıca doğrulanmalı. Estetik kabul kullanıcıda kalıyor.



## Z2 ve önceki denemeler

Z3 için korunmuş duruş tabanı Z2. 16 Aralık 2026. UE 5.9 içinde ayrı çalıştırılan A215, F219, H215, ML_R216 ve Wear48. Üretim karakterinde ve ortak animasyon dosyalarında değişiklik yok. Estetik onay açık.

![Her iki yönde S ve Z2 profil karşılaştırması](UE_Profiles.png)

[Kontrol](C0.mp4) · [Profiller](ZSide.mp4) · [İki fren](ZB3.mp4) · [R219 komutlarını yeniden oynatma](ZR.mp4) · [Sabit kamera](ZF2.mp4) · [Teknik devir](DEVIR.md)

## Kalça ve sırt

Sürüm S'de başla birlikte üst beden öne geldiğinde kalça sırta göre geride kalıyordu. Giyinik yan referansta kalça yuvarlak, önkol yumuşak bir eğriyle uyluğa iniyor. Z2'de omuz ve baş pelvisin üstünde biraz daha dengeli. Omurga eğrisi korunuyor. İki görüntü arasındaki fark küçük. Şort paçası daha uzun, dinlenmedeki diz de daha bükülü. Bu iki unsur kalçayı hâlâ biraz daha belirgin gösterebiliyor. Kalçayı küçültmeyi veya beli daraltmayı haklı gösterecek bir orantısızlık görmedim.

| Dinlenme profili | Gövde öne eğimi | Kalça ile üst sırtın arka yüzey farkı | Kalça ile bel farkı |
|---|---:|---:|---:|
| SSide | 2,17° | 5,32 cm | 5,67 cm |
| ZSide | 0,70° | 4,18 cm | 5,65 cm |

![Üstte S, altta Z2. Aynı profil zamanları](SideZ.png)

Karşı yöndeki ışık ve tişört kıvrımı sırt hattını değiştiriyor. ZSide'da 3,19 sn civarında tişörtün ön eteği öne taşıyor. Bu karede karın görünümü S'den daha zayıf. Kumaş dış çizgisi ile iskelet ve yumuşak doku ölçüsünü ayırdım. Kıyafet ekibi için Wear48 tişörtün bel çarpışma kontrolü açık. Karın veya kalça şekline ters yönde bir oyuk eklemedim. Salt okunur bağımsız görsel inceleme de Y'de diz, giysi ve parmak farklarına işaret etti.

## Kol ve el

Önceki IB'de önkol dışa gidiyor, elden parmaklara doğru kıvrım artıyor. Y'de önkol gövdeye yaklaştı. Duruşta parmaklar çok düz kalınca Z ve Z2'de parmakların uç eklemlerine hafifçe kıvrım verdim. Bileği en fazla 0,42 cm öne yönlendirdim. Etki duruşta belirgin, salınımda elin doğal yönünü korudum.

![IB ve Z2, yürüyüşten dinlenmeye](ForearmFinal.png)

![Y ve Z2, iki frenden sonra el yönü](HandsZ.png)

ZB3'te ilk frenin desteği sağ, ikincinin sol olarak tahmin edildi. İlk duruş 4,16 sn'de başlıyor, 5,84 sn sürüyor. İkincisi 13,50 sn'de başlıyor, 9,38 sn sürüyor. İki tarafta da kol denge ararken bir miktar açılıyor, sonra eller şortun iki yanında duruluyor. Arkadan ve önden görülen bu farkı tek bir kareyle değerlendirmedim.

![Sağ ve sol fren, yerleşme ve beşinci saniye](StopFinal.png)

## Ayak ve diz

Kontrolün sağ ön ayaktaki yaklaşık 5,66 cm yanal farkının çoğu retarget sonrasında eklenen pelvis dönüşünden geliyordu. Aynı anda taban yerden yüksekti. Z2'nin ZR koşusunda önceki iki sağ aralıkta yere yakın tabanın yanal hareket aralığı **0,113 ve 0,022 cm**. ZF2 tekrarı **0,113 ve 0,056 cm**. Solda ZR için 0,016 ve 0,013 cm. Yalnız bu pencereler için geçerlidir. Gerçek yük ölçülmedi. Dönüşler, ilk çıkış ve diğer adımlar ayrıca değerlendirildi.

![Aynı komut dizisi, üstte C0, altta Z2](RouteFinal.png)

![Sabit zemin kamerasında ardışık basışlar](FloorZ.png)

Y'de ilk hızlanmada iki tabanın da yerden ayrıldığı 0,25 sn'lik bir aralık kaldı. En yakın taban 4,16 cm'ye çıkıyordu. Z ile bu süre kısaldı ancak ikinci çıkışta arka ayağı bırakırken sol diz tek aralıkta 30,64° büküldü. Z2'de aynı çıkış penceresinin tepe değeri 15,29°. Z2'nin iki kalkışındaki en yüksek taban boşluğu 0,70 ve 0,78 cm. Bunlar 32 kare/sn koşularında, hareket hızı 6–192 cm/sn arasındayken ölçülen değerler. Zaman farkı ve hareket seçimi bire bir aynı olmayabilir.

![Y, ilk Z ve Z2 sırasında arka ayağın desteği bırakması](StepFinal.png)

ZR'de ayak bileği açıklığı ilk ve son duruşta yaklaşık 17,5 cm. Dönüşten önce kısa süreli geniş bir taban hâlâ görülüyor. Bu sırada diz ve pelvis yönünü bozmamak için iki ayağı sürekli dar bir çizgide tutmadım.

![Normal oyun kamerasında yürüyüş, dönüş ve yerleşme](RealCamera.png)



### Sağ ön ayak ve bacak çizgisi

A6'nın 506 pozda yaptığı işlem komşu gelecek pozlardan da yararlanıyordu. Onu canlıya kopyalamadım. Önceki R219'un 318–333 ve 362–375 aralıklarının yeni karşılıklarında dünya Y eksenindeki sağ ayak tarağı aralığını ölçtüm.

| Deneme | Sürücü | Retarget çıkışı | A164 giriş öncesi | Son kemik | Ön taban yüksekliği |
|---|---|---|---|---|---|
| C0 ilk pencere | 0,003 | 0,089 | 5,680 | 5,680 | 1,95–2,27 |
| C0 ikinci | 0,004 | 0,019 | 5,668 | 5,668 | 1,95–2,24 |
| Hip ilk | 0,003 | 0,089 | 0,090 | 0,090 | 1,95–2,27 |
| Hip ikinci | 0,004 | 0,014 | 0,014 | 0,014 | 1,95–2,22 |

Tüm değerler cm. C0'da taban yaklaşık iki santimetre havada olduğu için 5,66 cm'yi yük altındaki gerçek kayma olarak yorumlamıyorum. Fark ABP_A51_Anatomy içinde retarget sonrasında doğdu. Pelvis ek dönüşünün yaklaşık −7,10° bileşeni ayağı gövde çevresinde dolaştırdı. Yalnız pelvis ek dönüşünü test örneğinde devreden çıkarmak yanal hareketi ayırdı. Bununla ayrı bir zemine yaklaşma sorunu kaldı. Sabit ayak kilidi kullanmadım. Topuk kalkışını ve serbest adımı koruyan ikinci çözümle OF çekiminde iki sağ pencerenin yere yakın ön taban hareket aralıkları 0,11 ve 0,05 cm. Aynı sıralarda topuk 3,73 ve 2,94 cm'ye kadar kalktı. Taban ölçümü kayıtlı iskelet ve yüzeyden geometrik bir tahmindir. Temas kuvveti ölçülmedi.

![O katmanı, sabit yer kamerası](FinalFloor.png)

Düz hareketi ardışık yere yakın basışlarla değerlendirdim. Yalnız ayak bileklerinin tek karede yandan görünür ayrımını kullanmadım. 358 çevresindeki derinlik farkı bunun nedenini gösteriyor. O0 çekiminde ilk bekleme 17,4 cm ve ilk durulma 19,9 cm. Dönüşten hemen önce yaklaşık yarım saniye 31 cm'lik geçici taban var. Son durulma 17,5 cm. Bu değerler duruş sonundaki örneklerden, kalça yerleşimiyle birlikte okunmalı. İkinci freni dönüşten ayırmak için ayrıca 23 saniyelik iki fren testi var.

### Seçim ve araçlar

- A, son serbest adımın yerini değiştirdi. B, Kimodo kaynaklı farklı bir kapanış biçimini sınadı. B'nin daha geniş ve önde kalan kollarını seçmedim. Birleşik katmanda ayağı toparlarken gövde ve eli birlikte izledim. İlk örneklerdeki yüzey kesişmeleri nedeniyle C'yi de teslim olarak seçmedim.
- Kimodo-SOMA-RP-v1.2 modelini ayrı CPU işinde çalıştırdım. 117–121 tohumlarından beş hareket türü için 25 örnek aldım ve aynı iskelete aktarılan karşılıklarını karşılaştırdım. İlk bekleme örneğinde bilekler 39,34 cm açıktı. Kısa adım ve fren uçlarında da eller öndeydi. Bu klipleri son oyuncunun hareket kaynağına yazmadım. Hareket seçimi mevcut GASP'ta kaldı.
- Eller için önce gövde ve üst kolun ileri taşınmasını ayırdım. Ardından dirsek, bilek, avuç ve farklı parmak boğumlarının yönlerini düzelttim. J'de omuzda küçük yüzey katları oluştu. M'de sol başparmak 5,545. saniyede şortla kesişti. N'de bunu giderdim. O'da yürüyüşten durmaya geçerken de eldeki gereksiz kapanmayı azalttım. Kesinti olan OB çekimini arşivde açık bıraktım.
- Q30'un hızlı dönüşünde 11 bacak kesişimi ve bir el–şort kesişimi vardı. Q55'te bacaklar 18 pozda kesişti. Sorun GASP kaynak pozunda başlamıştı. Ortak klibi koruyarak hareketli bacağa yer açtım. İlk N30 çözümü dizleri fazla ayırdı. O30'da 8,87 saniye civarında dizler arası yanal açıklık 37,8 cm'den 24,5 cm'ye indi. O30 ve O55'te yüzey kesişmesi saptanmadı. Ani ters dönüşte ayak izlerinin kısa süreli çakışması hâlâ görülebiliyor. İki hızda aynı klip her zaman aynı anda seçilmedi.
- JoltLab ve SphirusJolt geçmiş deneyleri bu oyuncuda canlı uzuv veya denge çıktısı vermiyor. Yalnız bu duruşa ikinci bir fizik sistemi eklemedim. Giysi testi mevcut Wear48 Chaos tişört ve şortla yapıldı. D2b varyantı bu testin dışında. Aynı karakterin farklı materyal, saç veya yüz tasarımını açmadım.
- Test sahnesinde kameranın duvar arkasına girdiği NW ve OW görüntülerinde eksik bölümü değerlendirmedim. IWall'da sağ el karşı duvar hedefiyle bir karede gövdeyi kesiyordu. Aynı ileri komutu sonraki kayıtlarda daha uzağa ulaştı. Bu nedenle yalnızca sıfır temas hatasına bakarak o hatayı çözülmüş saymadım.

![İki farklı diz yönü](PivotO.png)


## Profilde kalça, bel ve omurga

Üç koşulda da A215 gövdesi, F219 başı, H215 saçı, ML_R216 ve Wear48 aynı. S'de omuzlar kalçaya göre biraz öne diziliyor, başın ileri konumu ve bel çevresindeki tişört katı da kalçayı daha çıkık gösteriyor. Dış hat, referanstaki farklı kesim şort ve tişörtten de etkileniyor. Gözlediğim farkı gidermek için bel veya kalçayı yeniden şekillendirmedim.

![İki profil, üstten alta S, U ve V](SpineComparison.png)

| Yan duruş | Gövde öne eğimi | Omuz orta noktası | Baş eklemi | Kalça çıkıntısı ile üst sırt farkı | Kalça ile bel farkı |
|---|---:|---:|---:|---:|---:|
| S | 2,17° | +1,17 | +3,74 | 5,32 | 5,67 |
| U | 0,57° | +0,82 | +2,92 | 4,15 | 5,66 |
| V | 0,22° | −0,53 | +1,41 | 3,78 | 5,57 |

Öne eğim, pelvis ve boyun tabanını bağlayan doğrunun düşeyle açısı. Omuz ve baş sütunları bileklerin orta noktasına göre cm, ileri yön pozitif. Ölçümler bileşen uzayında, durduktan 0,85 saniye sonraki dönemlerin medyanı. Üst sırt, bel ve kalça değerleri A215'in merkez şeridindeki yumuşak doku yüzeyinden, kemikler, form ve 81 canlı ağırlıkla her sekizinci pozda yaklaşık hesaplandı. Kumaş ve saç dışarıda. Bu bir tasarım karşılaştırması. Kuvvet merkezi veya tıbbi duruş ölçümü yapılmadı.

- U, dengelenen duruşta pelvisi son iki adımın merkezine göre en fazla 1,05 cm ileri alıyor. Bel ve üst sırtın açıları ayrı, baş yönü kısmen telafi ediliyor. Ayak hedeflerinden sonra ve bacak çözümünden önce uygulanıyor. Alçak duruşta kapalı. Kol yukarı çıktığında etkisi azalıyor.
- V, pelvis ötelemesi olmadan belden daha fazla dikleşiyor. İki frenden sonra eğim −0,26° ve −0,11°. U'da 0,17° ve 0,33°. V'de omuzların ayağın gerisine kayması ve göğsün daha dik tutulması yüzünden U'yu tercih ettim. Hedef omurgayı düz bir çubuğa çevirmeden gövdeyi ayaklar üzerinde toparlamaktı.
- S, U ve V'nin üçünde de ayak bileği salınırken sol ön ayak gereğinden erken serbest kaldı. SSide 117. pozda kaynak tarak hareketi 0,01 cm altında, görünür iskelette yaklaşık 0,90 cm. USide'da yaklaşık 0,92 ve VSide'da 0,93 cm. Eski kontrol, taban ve tarak sakin olsa bile bilek yatayda 1,1 cm'yi geçtiğinde desteği bırakıyordu. W denemesinde tarak, yükseklik, yön ve kaynak bilek birlikte değerlendiriliyor. Dönüş, kalkış ve hareket için serbest kalabiliyor.
- W, U'nun gövde dağılımını kullanıyor. Avuç zaten dışarı doğru açı yapıyorsa sakin duruşta kumaş düzeltmesinin bileğe ve üst kola verdiği ek açıyı azalttım. Koşu ve uzanmayı bu duruşa zorlamadım. Kaynak, profil ve duruş verileri [profile_at_rest.csv](profile_at_rest.csv), [late_support.csv](late_support.csv) ve [relaxation.csv](relaxation.csv) içinde.

![İki ayrı fren, U ve V](ArmsUV.png)



## El yönü ve komşu yüzeyler

İlk birleşik aday I'nin iki fren kaydında avuçlar ve parmaklar şorttan daha ayrı duruyor. Dirsekten bileğe giden çizgideki açılmayı rahat bir kavisle azaltmak için önkol, avuç ve parmakları ayrı ele aldım. Ağırlık aktarımı tamamlanırken avucu yere doğru döndürdüm. Parmakları tek bir düz çizgiye sabitlemedim. Koşu ve duvar hedeflerinde kaynak animasyonun işlevini korudum.

![Fren karşılaştırması, I ve U](ArmsU.png)

1. Şort için tüm kolu sürekli dışarı itmek yerine gövdeye göre hareket eden parmak uçlarını, aynı anda uyluğu ve son tamamlanmış Chaos yüzeyini kullandım. Şort mesafesi ve başparmak yönü, elin aşağıya dönebilmesini sınırlıyordu. Üst kolun fazladan açılıp açılmadığını ayrıca ölçtüm.
2. Eski PW3 ve RW denemelerinde duvar hedefi ve avuç dönüşü birbirinden kopabiliyordu. S'de hedefin gövdeyi geçtiği durumlarda avuç açısıyla el hedefinin ağırlığını birlikte azalttım. Dirsek kıvrımında ve koltukaltında küçük yüzey hataları kalınca bütün omuz postürünü büyütmeden yardımcı kemiklere baktım.
3. SW3'teki sağ dirsek örneğini tutan yardımcı kemik ötelemelerini yerel bükülme düzleminde sınadım. U/V/W bunun düzeltilmiş karşılığını içeriyor. SH30 ve SH48'de aynı küçük sol koltukaltı üçgeninde 1 ve 4 ters yön uyarısı vardı. 589 örnekte 2204 üçgeni karşılaştırdım. Tek eksende 1,9 mm'ye kadar ilerleyen düzeltme, üç yönü değiştiren denemeye göre komşu normalleri daha az çevirdi. Yalnız ilgili üst kol yönünde etkili. T her alt katmanın ayrı bir oyun geçişini temsil etmiyor.
4. SStep'te 11,91 saniyede sağ el ile şort bir pozda kesişti. En yakın bölge orta parmağın son boğumuydu. Yüksek hızdaki geri salınımda öngörü mesafesini sınırlı artırdım. Duran elin mesafesini bunun için artırmadım. U/V/W bu değişikliği içeriyor.
5. Beklemede sol elin yana fazla yönelmesi için W'de şorttan kaçınma katkısının dağıtımını değiştirdim. Avuç dışarı baktığında hareketin daha azı bilek ve üst kola gider. Desteği ve el çözümünü ayrı izlemek için önkol ve geç destek tabloları ayrı tutuluyor.

![Bilek ve duvar, R ve S](PalmAfter.png)

![S denemesinde sağ orta parmak yakın geçişi](StepWeak.png)

## Açık riskler ve kapsam

- Klinik bir hareket analizi yapılmadı. Beden oranlarını yeniden şekillendirmedim. Değişiklikler ayrı çalıştırılan animasyon katmanında. Fotoğrafla farklı kamera ve kıyafet nedeniyle mutlak hizalama iddiası yok.
- Bazı yan açılarda tişörtün bel kenarı kısa süreli öne çıkıyor. SLook'ta 15,8 saniyeye ve profilin ilk anına bakın. Kalça veya karın geometrisine bu kıvrımın tersini işlemedim. Kıyafet sahibinin kontrol edeceği yer Wear48 üst giysinin etek ucu ve bel çevresindeki çarpışma. Şort temas tablosu bu bölgeyi ölçmüyor.
- Tam süreli videolar, kayıtlı tekil kareleri kendi zamanlarında oynatıyor. Boşluklar kesilmedi. SC'de 498 istekten 497 görüntü okunabildi. S0, SStep, STurn, UW3, VW3, U0 ve V0 gibi uzun aralıklı koşullar akıcılık kabulünde kullanılmamalı. UW3 sırasında kullanılabilir sistem belleği 483 MiB'ye indi. Tek başına takılmanın nedenini kanıtlamıyor. Ham izde zaman, kaynak kare ve kadraj ayrı. Saniyede kaydedilen görüntü sayısı oyun performansı değildir.
- Kayıtların belirli olaylarından ve zaman örneklerinden görüntüleri açıp inceledim. Video dosyalarının tamamı için süre, zaman damgası ve kare sayısı otomatik kontrol edildi. Her kaydın tamamını kesintisiz izlediğim anlamına gelmiyor. Ulaşılamayan veya aralık içindeki davranış için kabul vermiyorum.

![Bekleme ve tişörtün öne doğru hareketi, S](ProfileHold.png)



## Kayıtlar ve kontrol sınırları

Bağlantılı satırlar yayımlanmış tam süreli Unreal videolarını açar. Diğer denemelerin ölçümleri de tabloda yer alıyor. Süre gerçek kayıt saatinden, en uzun aralık ardışık iki kaynak görüntüden ölçüldü. Son üç sütun el ile aynı taraftaki uyluk veya şort ve iki uyluk arasındaki kesişimli poz sayılarıdır. Sol ve sağ ayrı, son sütun ortaktır. Sonuçlar fizik ağı ve çevrimdışı yeniden kurulan beden içindir. Çizilen kumaşın piksel düzeyinde kontrolü ayrı.

| Klip | Koşul | Kare | sn | kare/sn | Maks. ms | Poz | Sol | Sağ | Uyluk |
|---|---|---|---|---|---|---|---|---|---|
| [ZB3](ZB3.mp4) | İki fren ve uzun dinlenme | 734 | 22,91 | 32,0 | 43,3 | 733 | 0 / 0 | 0 / 0 | 0 |
| [ZB4](ZB4.mp4) | Z3 iki fren | 733 | 22,88 | 32,0 | 42,0 | 732 | 0 / 0 | 0 / 0 | 0 |
| ZC | Omuz kamerası | 716 | 17,88 | 40,0 | 44,7 | 715 | 0 / 0 | 0 / 0 | 0 |
| [ZC3](ZC3.mp4) | Z3 omuz kamerası | 716 | 17,89 | 40,0 | 35,9 | 715 | 0 / 0 | 0 / 0 | 0 |
| [ZF2](ZF2.mp4) | Zemin kamerası | 717 | 17,90 | 40,0 | 33,3 | 716 | 0 / 0 | 0 / 0 | 0 |
| ZH30 | Karışık dizi, 30 sınırı | 532 | 17,90 | 29,7 | 158,0 | 531 | 0 / 0 | 0 / 0 | 0 |
| ZH30b | 30 sınırı tekrarı | 525 | 17,52 | 29,9 | 61,9 | 525 | 0 / 0 | 0 / 0 | 0 |
| ZH40 | Karışık dizi, 40 sınırı | 716 | 17,91 | 39,9 | 33,9 | 715 | 0 / 0 | 0 / 0 | 0 |
| ZIdle | Bekleme | 609 | 17,88 | 34,0 | 38,6 | 609 | 0 / 0 | 0 / 0 | 0 |
| ZLook | İkinci bakış | 609 | 17,91 | 33,9 | 79,2 | 608 | 0 / 0 | 0 / 0 | 0 |
| [ZO](ZO.mp4) | ML kapalı | 636 | 20,83 | 30,5 | 1362,9 | 635 | 0 / 0 | 0 / 0 | 0 |
| [ZR](ZR.mp4) | R219 komut dizisi | 717 | 17,92 | 39,9 | 36,1 | 716 | 0 / 0 | 0 / 0 | 0 |
| ZS | Tempo ve çömelme | 610 | 17,91 | 34,0 | 39,2 | 609 | 0 / 0 | 0 / 0 | 0 |
| [ZSide](ZSide.mp4) | İki profil | 718 | 17,93 | 40,0 | 33,1 | 716 | 0 / 0 | 0 / 0 | 0 |
| ZStep2 | Adım, fren, tekrar çıkış | 582 | 25,73 | 22,6 | 4192,4 | 580 | 0 / 0 | 0 / 0 | 0 |
| ZStep3 | Kısa adım tekrarı | 558 | 23,95 | 23,2 | 2248,1 | 559 | 0 / 0 | 0 / 0 | 0 |
| [ZTurn](ZTurn.mp4) | İki yöne dönüşler | 748 | 24,91 | 30,0 | 42,4 | 747 | 0 / 1 | 0 / 0 | 0 |
| [ZTurn3](ZTurn3.mp4) | Z3 dönüş 30 | 676 | 30,93 | 21,8 | 2711,1 | 678 | 0 / 0 | 0 / 0 | 0 |
| [ZTurn4](ZTurn4.mp4) | Z3 dönüş 40 | 996 | 24,89 | 40,0 | 35,2 | 995 | 0 / 0 | 0 / 0 | 0 |
| ZW | Duvar | 640 | 22,29 | 28,7 | 2663,3 | 641 | 0 / 0 | 0 / 0 | 0 |
| ZW3 | Dar geçiş | 677 | 19,88 | 34,0 | 39,7 | 676 | 0 / 0 | 0 / 0 | 0 |
| [ZW6](ZW6.mp4) | Z3 duvar tekrarı | 792 | 19,90 | 39,7 | 151,0 | 791 | 0 / 0 | 0 / 0 | 0 |
| ZX | Çaprazlar | 717 | 17,93 | 39,9 | 35,6 | 715 | 0 / 0 | 0 / 0 | 0 |

## Önkol ve parmakların yönü

IB ilk birleşik kol çözümü. UB aynı duruşun gövdesi dengelenmiş denemesi. Duruş sütunları hareket bittikten en az 0,84 sn sonraki medyanları gösterir. Son sütun, 45–185 cm/sn hızda elin pelvisin ön–arka ekseninde 12 cm yakınından geçtiği anları gösterir. Yön, bilekten orta parmağın son boğumuna doğru ölçüldü. El kıvrımı avuç ile orta parmak eksenleri arasındadır.

| Klip | Taraf | Duruş n | Önkol dışa cm | El kıvrımı ° | Üst kol ° | El düşeyden ° | Geçiş n | Geçişte düşeyden ° |
|---|---|---|---|---|---|---|---|---|
| IB | Sol | 557 | 6,32 | 21,63 | 12,95 | 4,33 | 130 | 14,31 |
| IB | Sağ | 557 | 5,45 | 17,34 | 11,75 | 2,59 | 121 | 14,93 |
| UB | Sol | 558 | 5,32 | 7,84 | 14,04 | 6,76 | 136 | 6,34 |
| UB | Sağ | 558 | 3,90 | 7,42 | 9,94 | 3,46 | 130 | 6,40 |
| WB | Sol | 463 | 5,46 | 7,94 | 13,67 | 4,90 | 136 | 6,42 |
| WB | Sağ | 463 | 3,99 | 7,45 | 9,80 | 2,43 | 128 | 6,39 |
| YB2 | Sol | 450 | 5,49 | 7,85 | 13,69 | 5,10 | 103 | 6,62 |
| YB2 | Sağ | 450 | 3,96 | 7,43 | 9,80 | 2,37 | 97 | 6,62 |
| [ZB3](ZB3.mp4) | Sol | 446 | 5,43 | 7,85 | 13,63 | 4,96 | 105 | 6,33 |
| [ZB3](ZB3.mp4) | Sağ | 446 | 3,96 | 7,43 | 9,80 | 2,37 | 102 | 6,36 |
| [ZB4](ZB4.mp4) | Sol | 445 | 5,43 | 7,84 | 13,63 | 4,96 | 105 | 6,40 |
| [ZB4](ZB4.mp4) | Sağ | 445 | 3,96 | 7,43 | 9,81 | 2,38 | 101 | 6,28 |

## İki frenin yerleşmesi

Bilek ileri farkı, uyluk ekseninin kalçadan dize ilk %35 noktasına göre cm. Omuzdan dışa dirsek ve ayak açıklıkları da pelvis doğrultusunda cm. Bileklerin ortasına göre gövde kaymasını bir basınç ölçümü olarak değerlendirmedim.

| Klip | Başlangıç sn | Bitiş sn | Taraf | Bilek ileri | Dirsek dışa | Diz | Ayak bileği | 10 cm üstü sn |
|---|---|---|---|---|---|---|---|---|
| IB | 4,00 | 10,00 | l | -3,40 | 5,46 | 18,06 | 19,24 | 0,00 |
| IB | 4,00 | 10,00 | r | 4,89 | 5,82 | 18,06 | 19,24 | 0,00 |
| IB | 13,58 | 22,88 | l | -4,13 | 5,43 | 19,00 | 21,09 | 0,00 |
| IB | 13,58 | 22,88 | r | 5,46 | 5,94 | 19,00 | 21,09 | 0,00 |
| YB2 | 4,01 | 10,01 | l | -3,44 | 5,87 | 18,02 | 19,11 | 0,00 |
| YB2 | 4,01 | 10,01 | r | 4,49 | 4,86 | 18,02 | 19,11 | 0,00 |
| YB2 | 13,51 | 22,88 | l | -4,31 | 5,90 | 19,18 | 21,41 | 0,00 |
| YB2 | 13,51 | 22,88 | r | 5,19 | 4,96 | 19,18 | 21,41 | 0,00 |
| ZB3 | 4,16 | 10,00 | l | -3,40 | 5,85 | 17,55 | 18,95 | 0,00 |
| ZB3 | 4,16 | 10,00 | r | 4,51 | 4,87 | 17,55 | 18,95 | 0,00 |
| ZB3 | 13,50 | 22,88 | l | -4,20 | 5,86 | 18,62 | 21,10 | 0,00 |
| ZB3 | 13,50 | 22,88 | r | 5,09 | 4,96 | 18,62 | 21,10 | 0,00 |
| ZB4 | 4,16 | 10,03 | l | -3,42 | 5,86 | 17,55 | 18,95 | 0,00 |
| ZB4 | 4,16 | 10,03 | r | 4,52 | 4,87 | 17,55 | 18,95 | 0,00 |
| ZB4 | 13,53 | 22,88 | l | -4,21 | 5,85 | 18,60 | 21,08 | 0,00 |
| ZB4 | 13,53 | 22,88 | r | 5,14 | 4,96 | 18,60 | 21,08 | 0,00 |

## Basış ve çözüm süresi

Yanal aralık sütunu tüm sabit ilerleme yönlü ön taban pencerelerini içeriyor. Adım eni için ayrıca ayağın yönü ile dönüşü kontrol edilen ardışık ileri basış çiftlerini kullandım. Sayılar, ayağın yerden yüksekliğine ve örnek aralığına bağlıdır. En büyük yanal aralık başlangıç ile bitiş farkından farklı olabilir. Bir koşulda pencere bulunmaması sıfır kayma demek değildir.

| Klip | Taraf | Pencere | En çok cm | Poz | Başlangıç sn | Çift | Adım eni cm |
|---|---|---|---|---|---|---|---|
| ZB3 | l | 6 | 0,34 | 322–336 | 10,07 | 4 | 12,81 … 17,23 |
| ZB3 | r | 8 | 0,18 | 126–130 | 3,94 | 4 | 14,25 … 24,57 |
| ZB4 | l | 6 | 1,00 | 38–51 | 1,22 | 4 | 12,81 … 17,23 |
| ZB4 | r | 8 | 0,18 | 125–129 | 3,94 | 4 | 14,25 … 24,57 |
| ZC | l | 10 | 0,82 | 389–400 | 9,75 | 4 | 10,64 … 19,87 |
| ZC | r | 10 | 1,64 | 355–358 | 8,90 | 4 | 11,72 … 38,30 |
| ZC3 | l | 11 | 2,57 | 347–358 | 8,70 | 4 | 10,82 … 19,88 |
| ZC3 | r | 10 | 4,94 | 293–299 | 7,35 | 4 | 11,53 … 37,83 |
| ZF2 | l | 7 | 0,70 | 71–87 | 1,78 | 4 | 12,94 … 17,20 |
| ZF2 | r | 11 | 0,72 | 193–204 | 4,83 | 4 | 10,16 … 23,72 |
| ZH30 | l | 11 | 0,59 | 156–160 | 5,22 | 3 | 3,17 … 31,40 |
| ZH30 | r | 10 | 2,78 | 332–343 | 11,08 | 3 | 4,47 … 25,78 |
| ZH30b | l | 11 | 1,53 | 251–260 | 8,76 | 2 | 5,00 … 17,12 |
| ZH30b | r | 12 | 2,28 | 323–332 | 11,16 | 3 | 4,53 … 25,78 |
| ZH40 | l | 9 | 0,57 | 244–249 | 6,11 | 1 | 17,16 … 17,16 |
| ZH40 | r | 11 | 0,60 | 551–560 | 13,79 | 2 | 3,01 … 25,46 |
| ZO | l | 6 | 0,30 | 301–318 | 7,54 | 5 | 9,00 … 17,21 |
| ZO | r | 10 | 0,32 | 476–483 | 11,91 | 4 | 10,16 … 23,72 |
| ZR | l | 7 | 1,04 | 71–87 | 1,78 | 4 | 13,00 … 17,19 |
| ZR | r | 11 | 0,72 | 193–204 | 4,83 | 4 | 10,16 … 23,64 |
| ZS | l | 10 | 0,61 | 172–187 | 5,06 | 6 | 9,85 … 17,13 |
| ZS | r | 10 | 0,38 | 84–102 | 2,47 | 5 | 10,53 … 22,00 |
| ZStep2 | l | 6 | 0,26 | 496–501 | 15,58 | 3 | 9,77 … 21,79 |
| ZStep2 | r | 8 | 0,28 | 477–491 | 15,05 | 2 | 10,52 … 10,98 |
| ZStep3 | l | 6 | 0,61 | 242–260 | 6,75 | 4 | 9,76 … 14,48 |
| ZStep3 | r | 9 | 0,63 | 40–47 | 1,14 | 3 | 10,45 … 13,54 |
| ZTurn | l | 16 | 0,75 | 562–564 | 18,75 | 2 | 14,11 … 18,07 |
| ZTurn | r | 12 | 1,19 | 276–279 | 9,22 | 3 | 25,47 … 34,75 |
| ZTurn3 | l | 14 | 0,71 | 562–564 | 18,75 | 2 | 14,09 … 18,07 |
| ZTurn3 | r | 11 | 1,19 | 276–279 | 9,22 | 3 | 25,47 … 34,76 |
| ZTurn4 | l | 15 | 1,04 | 35–51 | 0,89 | 1 | 17,59 … 17,59 |
| ZTurn4 | r | 13 | 1,28 | 367–371 | 9,20 | 4 | 23,86 … 34,70 |
| ZW | l | 13 | 3,13 | 495–510 | 14,57 | 10 | 12,65 … 19,60 |
| ZW | r | 14 | 0,58 | 495–499 | 14,57 | 9 | 14,20 … 18,69 |
| ZW3 | l | 8 | 1,14 | 36–50 | 1,08 | 3 | 12,75 … 16,93 |
| ZW3 | r | 7 | 0,39 | 414–428 | 12,20 | 2 | 13,91 … 14,21 |
| ZW6 | l | 14 | 3,23 | 583–600 | 14,58 | 10 | 12,73 … 19,52 |
| ZW6 | r | 15 | 0,90 | 583–588 | 14,58 | 9 | 14,13 … 18,67 |

Kayıt hızı ve ek çözümün işlemci maliyeti ayrı ölçüldü. [results.csv](results.csv) içinde maliyetin medyanı, P95, en kötü örnek ve el–ayak hızları için poz numaraları bulunuyor. [recordings.csv](recordings.csv) gerçek video zamanlarını, [signals.csv](signals.csv) oyun adımlarını içeriyor.
