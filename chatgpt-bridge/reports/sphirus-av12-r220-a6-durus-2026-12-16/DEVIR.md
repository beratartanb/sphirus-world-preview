# SPHIRUS · R219 duruş incelemesi ve R220 A6 temas denemesi

16 Aralık 2026 · REVIEW_REQUIRED · Üretim oyuncusu değişmedi. R205 ve ML_R216 korundu. Unreal'a yeni varlık aktarılmadı.

## Nasıl izlenir

1. R219Play.mp4, daha önce çekilmiş UE 5.9.0-61469031 test kaydıdır. 1152 × 720, 702 kare. Son görüntü 17,535 sn. BP_GM_F219_Test_R219 ve BP_F219_Test_R219 kullanıldı. BpGeneratorUltimate kapalı olan izole oyun oturumudur.
2. R220_A6_Blender.mp4, aynı kaydın 0–505 aralığının Blender 5.3 üzerinde karşılaştırmasıdır. Sol taraf A215 bedeninin kayıttan yeniden oluşturulmuş hali, sağ taraf A6'dır. Kökün sahnede ilerlemesi çıkarıldı. İki kamera ve ışık koşulu aynıdır. 1120 × 830, 506 farklı kare, ilk ve son kare arasında 12,636 sn. Kaynak zamanlarından sapma en fazla bir 90 kHz video adımı, en uzun aralık 38,02 ms. Tekrar veya ara kare yok.
3. Düzenlenebilir Blender sahnesi ve MDD dosyaları yerelde korundu. Sahne karesi = kayıt indeksi + 1. 40 kare/sn zaman çizelgesi poz incelemesi içindir. MP4, özgün değişken kare zamanlarını kullanır. Sahne yeniden açıldı. Kayıt indeksleri 0, 186, 240 ve 358'de ilk görüntü ve yeniden açılan sahnenin RGB değerleri eşleşti.
4. ue_ kareleri ve step, swing, begin, walk, turn, start, ue240 görselleri R219 oyun kaydındandır. A6_ önekli karşılaştırmalar Blender'dır. support.png ve underarm.png ölçüm grafikleridir. R220 etiketi yerel çalışmayı belirtir. Yeni bir Unreal sürümüne atanmadı.

## El ve kol

R219'un gerçek A215 kaynak biçimi, 342 kemik dönüşümü, kayıtlı 81 ML katsayısı ve cilt ağırlıklarıyla yüzeyi yeniden hesapladım. 512 kemik örneğinin altısı video öncesinden. Eşleşen 506 pozu kullandım. Yüz F219 nötr vekilidir. A1_tee ve A2_shorts kaynak üçgenlerine yakın beden ağırlıkları aktarıldı. Canlı kumaş, göz, saç ve yüz hareketleri bu denemede yok. Hareket değiştikten sonra ML tekrar çalıştırılmadı.

| Kontrol | Kaynak | A6 |
|---|---:|---:|
| En az bir elde uyluk bölgesiyle üçgen kesişimi, kare | 251 | 0 |
| En az bir elde şort vekiliyle üçgen kesişimi, kare | 299 | 0 |
| 28. kare sol elin üst kol başlangıcına göre ileriliği | 1,60 cm | 1,60 cm |
| 228. kare | 18,93 cm | 18,02 cm |
| 260. kare | 14,34 cm | 9,28 cm |
| 433. kare | 14,30 cm | 14,30 cm |

Kesişim sayıları 506 karede iki elin her biri için 9.444 el üçgeniyle kontrol edildi. Kesişim olmayan ve bütünüyle yüzeyin içinde kalan bir el olasılığı için yakınlık ve farklı açılardaki görüntülere de baktım. A6'da en düşük örneklenmiş el köşesi–uyluk yüzeyi mesafesi 389. karede 1,92 cm. Şort vekili için 471. karede 0,68 cm. Bunlar yaklaşık mesafelerdir. Uzak örneklerde mesafe tablosu boş bırakıldı. En fazla üçgen çifti 42. karede sol uylukta ve 475. karede sağ şort yüzeyinde görüldü. Kesişen çift sayısı derinlik ölçüsü değildir.

Üst kolu temas gerektiren anlarda omuzdan döndürdüm. Bilek ve parmakları sabitlemedim. A4 gövde dönüşünü elin ilerisine ekledi. A5 düşük hızda yönü karakter ekseninden alarak 28. karedeki hatayı giderdi. A5'te 259. karede sol koltukaltında yedi üçgenin yüzey yönü 90°'den fazla değişti. A6'da sıkışan alanda etkiyi komşu noktalara dağıttım. A6'nın el, uyluk, bilek altı ayak, diz ve şort ölçüm yüzeyleri A5 ile aynı kaldı. 506 karede R219'a göre 90° üstü dönüş kalmadı. A6 omuz ve kol testinde en büyük fark solda 22,12°, sağda 14,03°. Bu göreli ölçü başlangıç yüzeyinin tümüyle doğru olduğunu kanıtlamaz.

A6 gelecekteki komşu pozları da kullanan bir çevrimdışı çözüm. Sol üst kolda en yüksek yana açılma 12,01°, sağda 7,55°. Oyun için bu açıları sabit uygulama. 192. karede kol salınımının açılması ve 433. karede sol elin önde kalması gerçek animasyonla yeniden incelenmeli. 28'de el pelvisin 14,4 cm önünde, bunun 12,8 cm'si üst kol başlangıcına kadar oluşuyor. 228'de ise kolun kendi katkısı baskın. Elleri iki pozda aynı hedefe taşımak gövdeyi telafi eder.

## Ayak farkı ve aktarım

702 görüntünün her biri ayrı bir trace satırıyla eşleşti. Simülasyon zamanı farkı en çok 0,05 ms. Görüntü gecikmesi ölçülmedi. İki bileşenin kök konumu kayıt hassasiyetinde aynı. İlk 435 karede dünya konumuna çevrilen görünür ayak kemikleri ile trace farkı 0,0006 cm altında. 435–559 dönüşünde yön bağımlı değerleri kullanmadım. Yerel eksenler ve dünya eksenlerini karıştırmamak için feet.csv ilk yönde Y, son yönde X kullanıyor.

358. karede CharacterMesh0 üzerinde ik_foot açıklığı 12,578 cm, ayak bilekleri 12,499 cm. Manny üzerinde 3,402 cm. Sol ayak +4,58 cm, sağ ayak −4,52 cm yer değiştiriyor. Diz açıklığı 15,39'dan 11,73 cm'ye iniyor. İki bileğin hareket yönündeki farkı 85,91 cm. Yakın ayak yüzeyi köşeleri yaklaşık 73,52 cm ayrı. 186–187'de yanal işaret kısa süre ters dönse de 186'da ayak köşeleri 82,15 cm ayrı. Sabit bacak daraltma yapılmadı.

Aynı düz rotada bilek farkı 349'da 0,29 cm, 351'de 1,87 cm, 357'de 9,30 cm, 358'de 9,10 cm, 359'da 4,77 cm. 358–359 arasında soldaki sürücü–görünür ayak farkı 4,58'den 0,35 cm'ye indi. Daha erken 84. karede iki açıklık arasındaki fark 11,40 cm. İki geçişi aynı düğümde incele.

Öne çıkan risk sağ basışta yanal hareket. Tabanın alçak kısmından aynı 24 köşeyi izlediğim iki sağ pencerede (318–333 ve 362–375) yanal aralık 5,73 ve 5,76 cm. Sağ tarak kemiğinde sürücü 0,003 ve 0,004 cm, görünür beden 5,66 ve 5,66 cm. Sol pencerelerde görünür tarak 0,21 ve 0,23 cm. Ardışık destek tahminlerinin yanal merkez farkları 15,59 / 12,49 / 10,30 cm. Basınç veya gerçek zemin kilidi ölçülmedi. Oyun görüntüsü ile birlikte ayak teması olayına bakılmalı.

Gözlenen ilk fark, CharacterMesh0 son pozu ile Manny son iskelet pozu arasındadır. ML_R216 yüzey katsayılarıyla hesaplanan en yüksek yerel deplasman ayakta 0,144 cm, elde 0,075 cm. Kayıtta ara pozlar yok. Belirli bir retarget, Control Rig, IK veya animasyon düğümünü neden olarak atamadım.

## Hareket ekibine devir ve sonraki doğrulama

- Hareket seçimleri, IK, GASP, Kimodo, Jolt ve giysi dosyaları değiştirilmedi.
- ABP_Sph_GASP → ABP_A51_Anatomy içindeki RTG_AV12d_MH_z09_neck → ABP_A164_Anatomy giriş ve çıkışı → Manny son kemik pozlarını aynı motor adımında karşılaştır. CR_AV12_StanceLegs girişlerini ve ağırlığını, yardımcı kemikleri, ayak temasını ve SphArc durumunu kaydet. Sol koldaki fark için sürücü omuz, dirsek ve elini ekle. Arşivde sürücünün bu üst kol verisi eksik. Aynı düzeltmeyi iki aşamada çalıştırma.
- 0–63'te idle klip zamanı 6,9268 olarak sabit raporlanırken sürücü pelvisinin yanal aralığı 5,84 cm. Klibin donduğu çıkarımını yapmadan karışım ve ek gövde katmanlarını denetle. 204'te hız sıfır. Sol fren 189–300'de karışım listesinde. 282'de idle ve 293'te yürüyüş başlangıcı ekleniyor. Sağ fren 395–454, yön değişimi 435–488, sonraki sağ fren 469–572. clips.csv ve stages5.csv izdeki tüm klip ve ham katsayıları taşır. Liste sırasından nihai katkı hesaplanamaz.
- Önce eski R219Play girdisini koru. T başlangıç için 11 saniye çıkar. W 1,70–4,25 ve 7,45–10,00. Sol Shift 3,10–4,25. A 11,00–11,85. Homojen yük, aynı kamera, kumaş, LOD ve ışık ile neden kanıtlanırsa sadece karakter kopyasındaki ilgili katmanı değiştir. Eski ve yeni oyunu normal hızda kıyasla.
- Önceki çekimde hareketin sonunda 480–701 arasında 5,53 saniyelik sıfır hız var. Kamera uzaklaşıyor. İlk iki duruş 2,22 ve 0,58 saniye. Yeni koşuda iki yöne bakış içeren 15 sn bekleme, tek adım ve duruş, düz yürüyüş, koşu–yürüyüş, iki fren sonrası ayrı ayrı 5 sn, tekrar çıkış ve ardışık dönüşler gerekli. A6'nın çevrimdışı videosu bu kabulü karşılamaz.
- İzole UE test modülünün derlemesi için gerekli izin alınamadı. Yeni oyun testi yapılmadı. Üretim ve estetik kabul açık.

## Dosyalar

- arm.csv ve stages5.csv içindeki A5 sütunları A6'nın da kullandığı el açıları ve mesafelerdir. cache6.log karşılaştırmasını ve shoulder6_l.csv ve shoulder6_r.csv dosyalarını incele.
- support5.csv taban pencerelerini, feet.csv iki bileşenin yönlü değerlerini, video6.json MP4 kontrolünü, checks5.json R219 tesliminde kontrol edilen 46 dosyanın eşleşmesini verir. Bütünlük listesi SHA256.txt dosyasında.
- Özgün dayanak [R219 raporu](https://github.com/beratartanb/sphirus-world-preview/blob/7671c3198000b667996c5af861c61ac18cbfe3eb/chatgpt-bridge/reports/sphirus-av12-r219-2026-12-16/README.md).
