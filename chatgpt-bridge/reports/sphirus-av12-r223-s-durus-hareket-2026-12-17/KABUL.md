# R223 · 25 kontrol

[Rapor](README.md) · [CSV](R223_Kabul.csv) · [Videolar](VIDEO.md) · [Kareler ve pozlar](qa.csv)

Teknik durum ve görsel kabul ayrı tutuldu. Tüm görsel maddeler incelemeye açık. Önceki denemeler kendi sürümlerine aittir. Zamanlar her satırdaki aday kaydına aittir. Kaydı yerelde kalan denemeler için ölçüm ve görüntü bağlantıları bulunur.

## D1 · Diz ve pelvisin dinlenmeye geçişi

**KISMİ** · KBase → OFront · Oyun 18.4979 sn · poz 554 · Video 18.4357 sn · kare 553

Sakin klipteki bükülme RTG aşamasında artıyor. Arc destekli uzamayı sınırlıyor. A0 özgün çalıştırma. IA–ID ayırma. İki ayağın erişimine göre pelvis eğimi ve yükselişi. OSide yalnız topuk kalkışını sınırlar.

687 aday pozu. Son 5 sn medyan sol/sağ diz 10,37°/11,45° → 5,26°/8,50°. KSide → OSide en yüksek sol topuk 3,39 → 0,47 cm. Profilden diz daha az önde. İki taraf kilitlenmedi. NSide 32 iç uyluk örneği, OSide 0. Doğal idle başlangıcı her çekimde aynı değil.

**Kalan iş**　Yük tahmini taban ve hareketten. Gerçek kuvvet yok. Yeniden adım ve duvar geçişi açık.

[Kilit.png](Kilit.png) · [stages.csv](stages.csv) · [eklem.png](eklem.png) · [ABCD.png](ABCD.png) · [OSide.mp4](OSide.mp4) · [KBase.mp4](KBase.mp4) · [OFront.mp4](OFront.mp4) · [Durus.png](Durus.png) · [SIdle.mp4](SIdle.mp4) · [distance.csv](distance.csv) · [qa.csv](qa.csv) · [results.csv](results.csv)

## D2 · Kolun sabit mesafe bırakması

**KISMİ** · KBase → OFront · Oyun 3.3977 sn · poz 101 · Video 3.3342 sn · kare 100

Omuz ayrımı ve giysi payı birlikte etkili. Sakin durumda duvar etkisi aranıyor. IB pelvis, IC kol, ID ikisi. Gevşemeye göre dirsek ve bilek yönü, kontrollü kumaş payı. JPlain ve JNopad ters kontrol.

687 aday pozu. Son 5 sn dirsek yanal cm 5,23/4,42 → 3,76/2,88. 18 sn sonrası altı pozda bir el–şort en yakın yüzey medyanı 0,82/0,81 → 0,62/0,55 cm. Üst kol daha dik. El çevresinde hâlâ düzenli bir boşluk var. Koruma kapatıldığında her iki el 687 pozda şorta girdi. Seçilmedi.

**Kalan iş**　D2b ve son çizilen kumaşın piksel bazlı yüzeyi ayrıca gerekli.

[Eller.png](Eller.png) · [KBase.mp4](KBase.mp4) · [OFront.mp4](OFront.mp4) · [Durus.png](Durus.png) · [SIdle.mp4](SIdle.mp4) · [distance.csv](distance.csv) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 1.1 · Kol kaldırma

**KISMİ** · ILift → KLift · Oyun 7.8992 sn · poz 236 · Video 7.8368 sn · kare 235

Kaynak yüksek açı son kola aynen geçmiyor. Yöne göre köprücük yükselişini ve kürek katkısını ayrı sür. KBack arkadan inceleme.

807 aday pozu. Açı ekseni üst kol ile ters gövde. Her aşama anatomy.csv içinde. OLoad en yüksek sol/sağ 159°/162°. Yüksek açıda omuz yukarı taşınıyor, tişört deliniyor. Sırt ve tişört açığı, kol indirmede hacim kontrolü sürüyor.

**Kalan iş**　Gerçek raf hedefi, boyun ve farklı yüklerde yüzey onayı açık.

[Haut.png](Haut.png) · [kaldirma.png](kaldirma.png) · [ILift.mp4](ILift.mp4) · [KLift.mp4](KLift.mp4) · [anatomy.csv](anatomy.csv) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 1.2 · Yüksek uzanma ve tutunma

**AÇIK** · NLoad → OLoad · Oyun 25.5991 sn · poz 767 · Video 25.5334 sn · kare 766

İlk çubuk bileğin merkezindeydi. 2 kg Chaos gövdesi, yay ve sönüm. Hedef orta parmak köklerine alındı, dört parmağa kıvrım eklendi.

807 aday pozu. 25,43–26,01 sn. Kayıt merkez hatası 25,6 s civarı 1 cm altında, ayrılmada 12 cm üzerine çıkıyor. Çubuk ele geldi. Parmaklar kapanmıyor, bırakma erken. Bilek ile parmak ölçüm merkezleri ve kameralar farklı. Çubuk oyuncuyla doğrudan çarpışmıyor.

**Kalan iş**　Gerçek kavrama, vücut ağırlığını taşıma ve çekilme yok.

[Temas.png](Temas.png) · [load.csv](load.csv) · [NLoad.mp4](NLoad.mp4) · [OLoad.mp4](OLoad.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 1.3 · Düzeltme eğrileri

**AÇIK** · KBoth → OLoad · Oyun 25.4991 sn · poz 764 · Video 25.4342 sn · kare 763

Düğümden çıkan U4 son bileşende korunmadı. Sadece deneyde son açıya bağlı U4 ve bileşen aktarımı denendi. Mevcut A51 zorlanmadı.

807 aday pozu. U4 tepe 0 → 0,40. OLoad A51 sol 1,00. Son kemikler anatomy.csv içinde. Yüzey faydası ayrıştırılamadı. Değer üreten deney ana oyuncu ayarından çıkarıldı.

**Kalan iş**　Özgün U4 tetik şartı ve eş pozda tekil katkısı açık.

[Haut.png](Haut.png) · [NLoad.mp4](NLoad.mp4) · [OLoad.mp4](OLoad.mp4) · [anatomy.csv](anatomy.csv) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 1.4 · ML ve yüzey

**AÇIK** · ILift → IRun · Oyun 18.2834 sn · poz 548 · Video 18.2373 sn · kare 547

24212 yüzünde ML öncesinde alan çöküyor. Aynı iskelette ML farkını çıkar. İki yüzey yaklaşımını karşılaştır, yerel yön terslenmesini sınırlayıp yeniden aç.

747 aday pozu. ILift 7,184 sn 11,703 → 0,200 → 0,288 mm². İlk yüzeylerde 3 bölgesel terslenme kaydı, sınırlı sürümde 0. 7 poz × 4 katman. Küçük üçgende sorun sürüyor. Omuz silueti için sayısal kazanç yetersiz. Genel yumuşatma daha fazla küçük üçgen üretti, elendi. Hedeflerde mevcut ML hataları olabilir.

**Kalan iş**　Onaylı hedef ve bağımsız eğitim seti yok. Yeni ML eğitilmedi.

[normal_detail.csv](normal_detail.csv) · [ring.csv](ring.csv) · [unguarded.csv](unguarded.csv) · [targets.csv](targets.csv) · [ILift.mp4](ILift.mp4) · [IRun.mp4](IRun.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 2.1 · Nötr bekleme

**KISMİ** · KBase → OSide · Oyun 15.6419 sn · poz 469 · Video 15.6038 sn · kare 468

İki dizi birlikte tutma ve serbest topuk yükselmesi. Ön, yan, arka ve çapraz kamera taraması. Sabit profil ile ayrı 22,9 sn çekim.

687 aday pozu. Profil son 5 sn diz 5,14°/9,02°. Her iki O duruşunda 687 poz. Omuz daha rahat, kalça altından dizlere geçiş daha sakin. Yan siluette el hâlâ hafif önde. Başlangıç klip fazı değişiyor.

**Kalan iş**　Kaynak ve karşı çekim farklı doğal idle evrelerinde.

[Kilit.png](Kilit.png) · [OFront.mp4](OFront.mp4) · [KBase.mp4](KBase.mp4) · [OSide.mp4](OSide.mp4) · [Durus.png](Durus.png) · [SIdle.mp4](SIdle.mp4) · [distance.csv](distance.csv) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 2.2 · Ağırlık aktarımı

**KISMİ** · KSide → LInterrupt · Oyun 6.7371 sn · poz 202 · Video 6.7002 sn · kare 201

Sakin durumun sonlanması ile yeni komutun çakışması. Desteğe göre pelvis ve gövde payı, harekette hızlı sönüm. İki yönde kesilen bekleme.

687 aday pozu. Komutlar 6 ve 10 s. FIN ve supportProxy örnekleri qa.csv içinde. İlk çıkış okunuyor. Dönüşte kol açısı değişiyor. Çömelme komutu gerçekleşmiş poz kabul edilmedi.

**Kalan iş**　Nefes ile efor ve kamera sallantısı ayrı doğrulanmalı.

[Fren.png](Fren.png) · [braking.csv](braking.csv) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 2.3 · Fren ve gevşeme

**KISMİ** · LLeft → LRight · Oyun 13.0719 sn · poz 392 · Video 13.0349 sn · kare 391

Son teması fren yükü sanma riski. İki farklı giriş fazıyla üçer fren. Hız 4 altı, önceki 0,16 sn taban yakınlığı ve yatay harekete göre destek tahmini.

927 aday pozu. Altı duruşta 3 sol, 3 sağ tahmini. En kısa bekleme 6,10 s. 1,4 s sonra altısında da çift destek. Fren basışı değişiyor, birkaç bitiş yeniden benziyor. MReverse hızlı ters girdide sol önkol sorunu var.

**Kalan iş**　Kuvvet ve altı bağımsız tam klip ailesi doğrulanmadı.

[braking.csv](braking.csv) · [Brakes.png](Brakes.png) · [ikifren.png](ikifren.png) · [MReverse.mp4](MReverse.mp4) · [LLeft.mp4](LLeft.mp4) · [LRight.mp4](LRight.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 2.4 · Parmak ve bilek

**AÇIK** · MFast → OFast · Oyun 4.9173 sn · poz 147 · Video 4.8681 sn · kare 146

Bilek yaklaşmasında şortla temas. Yerel yakınlığa göre bilek ve dirsek düzlemini düzelt. Duvar ve asılma sırasında azalt.

717 aday pozu. MFast 956 örnekte sağ el 1, OFast 717 örnekte 0. Zaman örneklemesi farklı. Hızlı harekette parmak ayrımı zor. 40 FPS tekrarda başka bir karede sağ el şort teması sürüyor.

**Kalan iş**　Çizilen kumaşla iki elde parmak uçlarının teması açık.

[Hiz.png](Hiz.png) · [Bilekler.png](Bilekler.png) · [risks.csv](risks.csv) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 3.1 · Hız geçişleri

**KISMİ** · IRun → QWalk · Oyun 25.5065 sn · poz 765 · Video 25.4640 sn · kare 764

Dönüşün ve frenin farklı kamerada kaybolması. Önce oyuncu, sonra dış kamerayla aynı komutlar. Koridor, erişme, geri çekilme, yeniden hareket.

1107 aday pozu. IRun tepe 359, QWalk 236 cm/sn. OFast tepe 545 cm/sn. Aynı hızda eş klip değiller. Geri komutuyla duvardan ayrılıyor. Hızlanınca dirsek açılıyor. QView beş örnekte iç uyluk kesişmesi. NWalk duvar önünde kalıyor.

**Kalan iş**　Ev içi, tüm hızlarda iki kamera ve doğal manuel oynanış açık.

[GeriTam.png](GeriTam.png) · [Geri.png](Geri.png) · [kosu.png](kosu.png) · [IRun.mp4](IRun.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 3.2 · Dönüşler

**KISMİ** · IRun → OTurn · Oyun 17.9106 sn · poz 537 · Video 17.8695 sn · kare 536

Ters girdide kol ve diz farklı evrelerde. 45, 90, 180 yön komutları ve ani tersler. Sağ kol sınırı, el yönü ve aşama izleri.

777 aday pozu. OTurn 777 poz. Üst kol ve el örnek farkları phase_r.csv ve phase_l.csv içinde. Dönüşten çıkarken kol dışarı taşıyor. Rotalar farklı. Komut açısı gerçek gövde açısı sayılmadı.

**Kalan iş**　RTG ve ARCIN arasındaki her iç düğüm ile aynalı tekrarı eksik.

[Kesme.png](Kesme.png) · [events.csv](events.csv) · [IRun.mp4](IRun.mp4) · [OTurn.mp4](OTurn.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 3.3 · Kimodo ve hareket seçimi

**AÇIK** · LControl → LBrisk · Oyun 3.6683 sn · poz 87 · Video 3.6241 sn · kare 86

Eski aktarımda üst kol baskındı. 25 kayıt tarandı. Dört Kimodo duruşa geçişinden gövde, pelvis, bacak ve kol yönleri GASP üzerine karıştırıldı.

557 aday pozu. Aynı rota tepe 180 cm/sn. LEasy 9 aralık 100 ms üzerinde, en kötüsü 618 ms. Yeni derlemedeki SEasy tekrarında 100 ms üzeri 0 aralık. Hareket farkı küçük. LEasy zaman boşluğu yüzünden karar vermeye uygun değil. GASP kök ve teması sürdürdü. İki varyant ana ayara alınmadı.

**Kalan iş**　SEasy 4,22 s daha açık basıyor. S derlemesi ve kare hızı değişti. Bağımsız tam klip ve faz eşleme açık.

[Kimodo.png](Kimodo.png) · [YeniFren.png](YeniFren.png) · [SEasy.mp4](SEasy.mp4) · [LControl.mp4](LControl.mp4) · [LBrisk.mp4](LBrisk.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 4.1 · Çömelme ve taban

**KISMİ** · JFloor → LimitB · Oyun 12.1951 sn · poz 365 · Video 12.1349 sn · kare 364

Düşük hızda kayma seçimi ve zeminden ayrılma ayrı olaylar. SZ seçim koruması. Kapsül ile iki ayak yüksekliğini 11,594–14,653 s içinde karşılaştır.

537 aday pozu. JFloor 92 örnekte alçak tabanın en yüksek aralığı 0,17 cm. İlk uçuş bu hesaba katılmadı. Çömelme süresinde ayaklar zemine yakın. Teşhis hız girdisi ayrı. Hızlı çıkış farklı evrede.

**Kalan iş**　Farklı zemin ve gerçek girişte kapsül davranışı tekrar edilmeli.

[JFloor.mp4](JFloor.mp4) · [LimitB.mp4](LimitB.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 4.2 · Koşudan çömelme

**AÇIK** · MFast → LimitC · Oyun 11.4462 sn · poz 343 · Video 11.4018 sn · kare 342

230 cm/sn üzeri ile eşit hız aynı karar değil. Geçiş işlevinin yerel hız değişkenine 229, 230, 231 verildi. Fizik hızı ayrıca kaydedildi. MFast, MMirror doğal giriş ve ters bağlantı.

537 aday pozu. Karar denemeleri limit.txt içinde. OFast 545 cm/sn tepe hız. İki ölçü karıştırılmadı. Giriş 208,33 cm/sn. 229 ve 230 teşhisinde normal çömelme bayrağı açık, 231’de kapalı. Duvar görüntüyü örtüyor. Kemik çizimi ekli. MMirror sağ el 1 pozda şortla ve uylukla kesişti.

**Kalan iş**　Gerçek üç eşik hızında iki basışla karşılaştırma tamamlanmadı.

[LimitB.mp4](LimitB.mp4) · [Hiz.png](Hiz.png) · [Rig.png](Rig.png) · [Sinir.png](Sinir.png) · [threshold.csv](threshold.csv) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 4.3 · Duvarı bırakma

**KISMİ** · JWall → MWall · Oyun 12.3538 sn · poz 494 · Video 12.3298 sn · kare 493

Duvar bırakmada hedef ağırlığı ve bilek inişi çakışıyor. Açısal sınır ve bırakma değişimi. İki taraf ve açık alan. Önden bloke olan girişte geri komutunu ayrı dene.

796 aday pozu. 12,2–12,5 s JWall sağ el tepe 164 cm/sn, MWall 6,3 fakat sağ IK sıfır. Bu kazanım ölçüsü değil. Bırakma tarafları eşleşmiyor. Geri girişte karakter uzaklaşabiliyor. QWall basışı düzeliyor ama kalça kıvrımı sürüyor. SWall yeni yüzey testi. QWall 404/1106, SWall 28/1100. SWallB 0/2188.

**Kalan iş**　İki eş temas fazı ve kesintisiz manuel kontrol açık.

[Duvar.png](Duvar.png) · [Capraz.png](Capraz.png) · [GeriTam.png](GeriTam.png) · [SWall.mp4](SWall.mp4) · [SonDar.png](SonDar.png) · [Sduvar.png](Sduvar.png) · [SWallB.mp4](SWallB.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 4.4 · Pivot ve destek

**AÇIK** · MReverse → MPivot · Oyun 15.0124 sn · poz 600 · Video 14.9747 sn · kare 599

Dönerken hareketli kamera destek değişimini gizliyor. 14,12 s sonrasında sabit görüş. Tarak ve topuk hareketlerini ayrı ölç.

716 aday pozu. MPivot 716 örnek. Pencere sonrası sol tarak en yüksek kare farkı 5,35 cm. Basış dışını içerir. Ayak yönü değişirken topuk kalkıyor. Farklı seyirler. Hareketli ayak farkı doğrudan kayma değil.

**Kalan iş**　Dünya koordinatında basılı süre boyunca kayma sınırı ve iki yön açık.

[Pivot.png](Pivot.png) · [events.csv](events.csv) · [MReverse.mp4](MReverse.mp4) · [MPivot.mp4](MPivot.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 4.5 · Eğim ve merdiven

**AÇIK** · NZSZSteps → JSteps · Oyun 9.1389 sn · poz 274 · Video 9.1307 sn · kare 274

Merdiven fotoğrafları farklı hareket modlarına denk geliyor. Basamak ve eğim ile iki yönlü hareket. Ham taban, çömelme durumu ve destek düzlemi kaydı.

537 aday pozu. 537 poz. 408 çömelme örneği. 9,14 s sol diz yaklaşık 136°. 9,14 ve 10,51 s kamera eşliği yetersiz. Yükseklik geçişi kesintisiz görünse bile adım evresi değişiyor. Yüksek diz ve iniş ayrı tutuldu.

**Kalan iş**　Aynı çıkış ve inişin olay tabanlı tekrarını doğrula.

[Steps.png](Steps.png) · [JSteps_JoltChecked.csv](JSteps_JoltChecked.csv) · [JSteps.mp4](JSteps.mp4) · [../sphirus-av12-r222-sz-hareket-2026-12-17/NZSZSteps.mp4](../sphirus-av12-r222-sz-hareket-2026-12-17/NZSZSteps.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 4.6 · Düşüş ve tutunma

**AÇIK** · JSteps → OLoad · Oyun 25.8991 sn · poz 776 · Video 25.8331 sn · kare 775

İniş hareketi ile kontrollü çubuk farklı yükler. Basamak ve baş üstü ek yük ayrı test edildi.

807 aday pozu. JSteps hava modu 0. OLoad 2 kg yayın devreden çıkışında el ayrılıyor. Kavrama korunmuyor. Gerçek askı kanıtı yok. Hedefe dış kuvvet verildi. Kök ağırlığı oyuncuda kalıyor.

**Kalan iş**　Küçük düşüş, tutunma ve çekiş zinciri doğrulanamadı.

[Temas.png](Temas.png) · [load.csv](load.csv) · [JSteps.mp4](JSteps.mp4) · [OLoad.mp4](OLoad.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 4.7 · Jolt

**SORGULAR EŞLEŞTİ** · JFloor → JSteps · Oyun 10.5056 sn · poz 315 · Video 10.4970 sn · kare 315

Düzlem tahmini ile aynı üçgene ışın farklı sonuçlar veriyor. JoltLab çevrimdışı, aynı kesişim UE tarafında tekrarlandı. Aynı konum ve zaman.

537 aday pozu. Her klip 1074 sorgu. Basamakta 62 eski düzlem farkı 1 cm üzerinde. Aynı üçgen farkı 0,000018 cm altında. Önceki kıyas geometriden etkileniyor. Oyun davranışı değişmedi. 1 cm altı eşiğinde 25 destek kararı ayrıştı.

**Kalan iş**　Jolt yalnız çevrimdışı. Canlı fayda kanıtlanmadı.

[JSteps_UE_recast_7880.csv](JSteps_UE_recast_7880.csv) · [JSteps_JoltChecked.csv](JSteps_JoltChecked.csv) · [JFloor_JoltChecked.csv](JFloor_JoltChecked.csv) · [JFloor.mp4](JFloor.mp4) · [JSteps.mp4](JSteps.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 4.8 · Kumaş

**AÇIK** · JPlain → OLoad · Oyun 25.5991 sn · poz 767 · Video 25.5334 sn · kare 766

Yüksek kolda omuz ve yaka açılıyor. Karın siluetinde tişört kabarıyor. Temaslı, temassız ve sade üst giysi karşılaştırması. Sorunlu omuz karesini giysi sahibine ayır.

807 aday pozu. JPlain 687, OLoad 807 örnek. Şort taraması tişörtü içermiyor. Omuzda cilt tişörtün içinden görünüyor. Tasarım değiştirilmedi. Nötr ile yük farklı. D2b bu testte yok.

**Kalan iş**　Kumaş sahibinin yüksek açı uyarlaması gerekir.

[Temas.png](Temas.png) · [Eller.png](Eller.png) · [Giysi.md](Giysi.md) · [OLoad.mp4](OLoad.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 5.1 · Sabit son aday

**AÇIK** · ST30 → ST60 · Oyun 14.8467 sn · poz 890 · Video 14.8268 sn · kare 889

Aynı komutlar farklı hızlarda farklı adım evreleri seçiyor. Q derlemesinde tekrarlar, S derlemesinde yeni süreç, duvar ve sakin tekrar. Kaynak ve DLL özetleri.

1073 aday pozu. Q derlemesindeki Rate30/40/60 serisi 537/716/1074 poz. El–şort kesişme örneği 0/1/0. S çekimlerinde el–şort 1/0/0. İlk Rate30 duvara ulaştı. Son ST çekimlerinde adım evresi farklı. S derlemesinde de aynı rota komutlarını tekrarladım. Yeni sonuçlar results.csv içinde.

**Kalan iş**　Zaman adımları farklı hareket evrelerine gidiyor. Eşlenmiş temas doğrulaması açık.

[Bilekler.png](Bilekler.png) · [SonHiz.png](SonHiz.png) · [ST30El.png](ST30El.png) · [ST40.mp4](ST40.mp4) · [ST30.mp4](ST30.mp4) · [ST60.mp4](ST60.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 5.2 · Oynanış

**AÇIK** · NWalk → QWalk · Oyun 23.0065 sn · poz 690 · Video 22.9974 sn · kare 690

Normal oyun başlangıcı UECPSteamRuntime ile durdu. Bağımsız motor derlemesi ve izole karakter açılışı. Üretim eklentisi değiştirilmedi.

1107 aday pozu. QWalk 1107 poz. Geri komutu 21,68 sn. 36,90 sn kayıt. İki Slide derleme hatası sürüyor. Son çekim SLive. Gerçek oyuncu kamerasında geri çıkış görünüyor. Dosyadan canlı giriş veya klavye testi sayılmadı.

**Kalan iş**　Varsayılan proje, iki Moving Comps ve elle oynama açık.

[Geri.png](Geri.png) · [SonRota.png](SonRota.png) · [SLive.mp4](SLive.mp4) · [qa.csv](qa.csv) · [results.csv](results.csv)

## 5.3 · Gerileme ve maliyet

**KISMİ** · Rate30 → Rate40 · Oyun 17.4234 sn · poz 696 · Video 17.3759 sn · kare 695

Daha yüksek hedef FPS temas sırasını değiştiriyor. Kare saatleri, düğüm süreleri ve üçgen kesişmesini birlikte hesapla.

716 aday pozu. Arc ortanca/P95/en yüksek süreleri µs cinsinden results.csv içinde. Rate40 sağ el 10, ST30 sol el 61 üçgen çifti. ST30 sol eli 12,765 s anında duvar örtüyor. Her biri tek örnekte. Görsel derinlik doğrulanmadı. Önkol testi bu üç klipte temiz. İzler tüm oyun maliyeti değil.

**Kalan iş**　Tekrar kaydında evre kayması ve yerel temas açık.

[risks.csv](risks.csv) · [events.csv](events.csv) · [results.csv](results.csv) · [qa.csv](qa.csv)

## 5.4 · Görsel değerlendirme

**AÇIK** · KBase → SIdle · Oyun 3.3888 sn · poz 101 · Video 3.3350 sn · kare 100

Düzgün tek kare son kabul için yetersiz. Gerçek kareleri giriş ve kötü anlara göre ayır. Kare zamanlarını çıkart. Özel referansları yerelde tut.

687 aday pozu. R222 20 kayıt çözüldü. R223 zamanları klip bazında results.csv içinde. SIdle diz 5,27°/8,50°. Sağ el–şort ortancası 1,00 cm. Sakin duruşta iyileşme var. Eller, tişört ve köşe teması açık. LEasy araları korunuyor. SEasy ayrı çekim. Seçili kareler incelendi.

**Kalan iş**　Tam hızda insan gözüyle kesintisiz ve kör değerlendirme yapılmadı.

[decoded.csv](decoded.csv) · [results.csv](results.csv) · [Arka.png](Arka.png) · [KBase.mp4](KBase.mp4) · [SIdle.mp4](SIdle.mp4) · [Durus.png](Durus.png) · [distance.csv](distance.csv) · [qa.csv](qa.csv)
