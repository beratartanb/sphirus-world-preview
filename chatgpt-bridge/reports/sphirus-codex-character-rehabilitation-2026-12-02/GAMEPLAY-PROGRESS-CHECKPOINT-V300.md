# SPHIRUS — Gameplay checkpoint V300

2026-12-03 · UE 5.9.0-60738873 · active project `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`.

**Ara kontrol noktasıdır; all six phases are OPEN.** V133 ve önceki doğrulanmış üretim düzeltmeleri korunuyor. Bu aralıktaki yeni davranışlar izole adaylardadır; tamamı ana karaktere geçirilmiş değildir. Önceki genel durum: [V252](GAMEPLAY-PROGRESS-CHECKPOINT-V252.md). Hazırlık raporu yeniden üretilmedi.

## Somut kazanımlar

### Merdivende kontrol iadesi ve kesintiden temiz çıkış

İzole `BP_RehabLadderZone`, mevcut merdiven sahibini miras alır. Önceki destek penceresinde durma, iki yönde fazı koruyarak geçiş ve CMC öncesi değerlendirme korunmuştur.

- Eski Q bırakması önce 0,2 saniyelik hizalama kaydırması, sonra `ZFinish` içinde ek 10 cm yükseltme yapıyordu. V255/V256 aynı derleme karşılaştırmasında yeni çıkış **2 kare / 0,067 saniye**, eski çıkış **8 kare / 0,267 saniye**. İlk 400 ms'deki açıklanamayan yukarı hareket **21,3 cm'den sıfıra** indi. Yeni bir dünya konumu yazıcısı eklenmedi; CMC küçük başlangıç çakışmasını çözüp düşüşü devralıyor.
- Montajı anında durdurmak eli 75,7 cm sıçratıyordu; bu aday reddedildi. UE kaynak doğrulaması, `Montage_Stop` sırasında root-motion sahipliğinin görsel karışım bitmeden bırakıldığını gösterdi. 0,15 saniyelik görsel karışım kontrol iadesini geciktirmeden ilk el sıçramasını 9,4 cm'ye düşürdü. Bu değer tek başına görsel kabul değildir; sonraki karelerdeki poz sorunları açıktır.
- Sahip olunan montaj dışarıdan kesildiğinde eski `ZGrid`, boş montaj üzerinde `GetPlayLength` değerlendiriyor, Idle'ı yeniden başlatıyor ve kilidi tutuyordu. V264/V265'te yeni koruma bir örnek içinde kendi kilidini ve hareket sırası bağımlılığını bıraktı. Başka sistemin başlattığı montaj durdurulmadı.
- V266'da bağımsız bir hareket kilidi korunurken yalnızca merdivenin kendi kilidi bırakıldı. Gerçek çalışma hızı 48,98 FPS'di; 60 sınırı kullanılması 60 FPS elde edildiği anlamına gelmez. Çıkış 2 kare / 0,042 saniye; son durum Walking, kendi kilidi temiz.

**Açık:** giriş hizalaması, tırmanış boyunca çarpışma kapatma, gerçek basamak/avuç desteği ve tepeye çıkış. Merdiven hareketinin bütünü görsel PASS değildir.

Kanıt: `zone-control-v255/256/259/260-ladder-release.json`, V264–266 kayıtları, `ladder-release-window-review-v266.json`; `clean_ladder_release_v254.py`, `blend_ladder_release_v258.py`, `guard_ladder_owner_v263.py`.

### Aksiyonu gösteren kamera ve gerçek değerlendirme gecikmesi

Tek nihai kamera sahibi korunuyor: `AC_RehabCamera`, mevcut `AC_Sph_Camera` sınıfından türemiştir; SpringArm ve `BP_Sph_CameraManager` kullanılmaya devam eder. Yeni bir Black Eye Camera Manager devralması yapılmadı.

- Aynı merdiven zincirinde V268 eski çerçeveleme ile bedenin altı izlenen noktası 240 hareket örneğinin yalnızca 37'sinde birlikte kadrajdaydı. V269 kompozisyon/dar alan adayında **240/240**; duraklamada **0/36 → 36/36**. Bunlar ekran noktası ölçümleridir; el görünürlüğünü ve anatomiyi tek başına kanıtlamaz.
- V271 adayında girişte çarpışma, görüş hattı ve görüş açısına göre uygun üç çeyrek taraf seçiliyor. V274'te oyuncu bakışı başladığında otomatik yan dönüş durdu; 33 kontrol girdisi sonraki örnekte işlendi, karakter yönü değişmedi. Bu, enjekte edilen kontrol girdisi testidir; fiziksel fare gecikmesi ölçümü değildir.
- V275'te sonradan yaklaşan yan duvar mesafeyi kısalttı. V276'da daha yakın duvar ilk tarafı reddettirdi ve karşı taraf seçildi. Bu senaryolarda kamera merkezinde ve doğal çarpışma probunda engel kesişmesi kaydedilmedi. Hareket ortasında yeniden taraf seçimi henüz yok.
- **Yeni kök neden:** kamera hesabı görünür MetaHuman'ın bir önceki karedeki pozunu okuyordu. V279'da bırakma sırasında kompozisyon merkezinin güncel bedene göre farkı 20,15 cm'ye ulaştı; önceki kareye farkı sıfırdı. V278'de görünür beden → kamera → SpringArm sırası aynı kareyi kullandı. Manny'nin korunan fizik/animasyon sırası değiştirilmedi.
- Bu sıra V281'de izole kamera Blueprint'inin `RehabUseVisiblePoseOrder` işlevine kaydedildi. V282 temiz paket yeniden yüklemesinden sonra işlevi gerçekten çalıştırdı: 345 örnek, gerçek 30,015 FPS, aynı kare merkez farkı sıfır, hareket boyunca 240/240 beden kadrajı. Bırakmanın 30 örneğinden birinde ayak yine alt sınırdan çıktı.

**Görsel durum: PARTIAL.** Yakın ardışık oyun kamerası karelerinde aksiyon daha okunur; bırakmada ayak kesilmesi, el/merdiven ilişkisi, dar tavanlar, dinamik taraf seçimi ve gerçek ev/orman rotası açıktır. Native kareler incelendi; tam hızda oynatma izlenmiş gibi raporlanmıyor.

Kanıt: `ladder-camera-results-v268/269/272/274/275/276/278/279/282.json`, `camera-pose-order-reviewed-v280.json`, `camera-visible-pose-order-v281.dsl`; V282 `8p4-01` görüntüsü. Gövde içi örtülme için kemik/ışın ölçümü yeterli değildir.

### EnviroSense: kemik hedefi başarıyken gerçek deri penetrasyonu

Mevcut tek EnviroSense denetleyicisi, görünür Manny bağlantısı ve doğru sorgu kanalıyla izole `BP_RehabEnviro` üzerinde kullanıldı. Yeni algılama/IK sistemi yazılmadı.

- V284 duvar yürüyüşü → zıplama → iniş testinde paket havaya çıkıştan sonraki örnekte teması kapattı; mevcut görsel etki 0,20 saniyede söndü ve inişte yeniden algıladı. İlk havadaki örnekte temas hâlâ açık olduğu kaydedildi.
- V285 ağacın yanında durma/yeniden yürüme: 86 temas örneği, 80 yerleşmiş örnek ve 60 hareketsiz temas örneği; temas bitince etki yaklaşık 0,233 saniyede doğal animasyona döndü. Tek zamanlanmış duruşun tekrarlanabilirliği dar algılama aralığında yeterli değildi. V286 temas dışı deri ölçümü ve V289 başarısız yerleşme testi temas kabulünden çıkarıldı.
- V290 duvar ve V292 açıkça statik başlangıçlı ağaç testleri, **bilek yüzeyden 3,5 cm uzakta ve hedef hatası sıfırken gerçek değerlendirilmiş derinin yaklaşık 4,2–4,4 cm yüzeye girdiğini** gösterdi. Geometri ölçümü test nesnesinin gerçek üçgenlerinden oluşturulan ve dışbükeyliği doğrulanmış düzlemlerle yapıldı; varsayılan silindir yarıçapı veya kemik kapsülü kullanılmadı.
- V295 yakın görüntü ve parmak kaydı aynı sorunu gösterdi. `HandOpenW/WR=1`, `HandGripW/WR=0` olmasına rağmen açık el katmanı `MH_U_AS_RelaxedFlatHands` kullanıyordu. Bu pozun parmakları temas yüzeyine doğru kıvrılıyordu. Bütün satın alınmış paketin hatalı olduğu sonucu çıkarılmadı.
- Elimizdeki `MH_HP_Flat` ve `MH_HP_Push` karşılaştırıldı. V297'de **gerçek alt AnimBlueprint** `ABP_RehabEnviroFlat` oluşturuldu; ana beden grafiği ve üst sınıfa yapılan cast'ler korunarak yalnızca mevcut iki açık el pozunun kaynağı `MH_HP_Flat` ile değiştirildi.
- Aynı derlemede V298 aday / V299 eski poz: aynı bilek hedefinde eski poz **4,4605 cm penetrasyon ve 1 mm'den fazla içeride 2031 deri köşesi**, düz el adayı **sıfır içeride köşe**, en yakın dışbükey düzleme en az **0,368 cm** uzaklık. V295/V298 yakın ardışık görüntülerinde parmakların kıvrılıp nesneye girmesi düzelmiştir. Bu pozun bütün avuç ve parmaklarının fiziksel temas kurduğu henüz kanıtlanmış değildir.

**Üretime geçmedi.** Alt aday şu anda test Pawn'ında iki açık el pozunu bütün bağlamlar için değiştiriyor. Üretimde serbest elin doğal pozu korunmalı; düz temas, tutuş ve düşüş için bağlama ve ele göre sahiplik gerekir. Mevcut `HandOpenW/WR` ifadelerinin ikisinin de `max(ES_AL, ES_AR)` kullanması ayrıca incelenecek. Sağ el, hareketli tekrar temas, tutulan nesne, düğme/tırabzan ve gerçek ev/orman henüz kabul edilmedi. Milimetrik boşluk ayarı öncelikli sonraki iş değildir.

Kanıt: `enviro-handover-reviewed-v288.json`, `enviro-skin-results-v290/v292/v295/v298/v299.json`, `body-hand-graph-v293.json`, `hand-source-comparison-v296.json`, `enviro-flat-build-v297.json`; V295/V298 `1p0-01` yakın görüntüleri. CPU render LOD0 deri; morph, kıyafet, WPO ve öz-kesişim kapsam dışıdır. Deri çıkarımı performans ölçümüne dahil edilmez.

## Kaydedilmiş durum ve sınırlar

Bu aralıktaki varlık yazmaları yalnızca izole `BP_RehabLadderZone`, `AC_RehabCamera`, bağlı `BP_RehabCameraPawn` ve yeni `ABP_RehabEnviroFlat` kapsamındadır. Mevcut paketler manifest/yedek ile korundu; yeni paket ayrı listelendi. Ortak dersler, kalıcı görev listesi ve Asset Registry güncellendi. `checkpoint-hashes-v300.json`, korunan üretim dosyalarının önceki kontrol noktasıyla aynı olduğunu doğrular. Karakter görünümü, kaynak mesh, dünya, kayıtlar ve vendor dosyaları değiştirilmedi; proje dosyası aynı kaldı.

V297 kayıt çağrısı, thumbnail için oluşturulan sahipsiz SkeletalMeshActor'da üst sınıfın `TryGetPawnOwner` erişiminden hata bildirdi. Disk yazımı gerçekleşti; hash, temiz paket yeniden yükleme, gerçek alt sınıf ilişkisi ve V298 canlı davranışı ayrıca doğrulandı. Bu işlem “hatasız kayıt çağrısı” olarak sunulmuyor. İlk V298 kurulum denemesi eski testin tam sınıf eşitliği koşuluna takıldı ve otomatik kapandı; bu kayıt sonuçlardan çıkarıldı. Yerine üst sınıf ilişkisini de doğrulayan dar aday kontrolü kullanıldı.

Paket yeniden yükleme aynı editör sürecindedir; tam editör yeniden başlatması değildir. Belirtilen geçerli çalışma zamanı aralıklarında eşleşen Blueprint hatası ve temizlik hatası yoktur. Yerel videolar gerçek sunulan kareleri kaydeder; sayılan kayıtlarda encoder düşürmesi sıfırdır. Dosya kaydedilmiş olması videonun bütünüyle izlenmiş olduğu anlamına gelmez. Kullanıcı kabulü PENDING.

## Devam eden işler

1. Temel animasyon: PBIK ve V133 kazanımlarını koru; görünür kusur kanıtı olmadan küçük açı farklarını takip etme. Temas ve serbest uzuv ayrımını gerçek görüntüyle denetle.
2. Kontrol: durarak sıçrama/yakalama adayı korunuyor; platforma çıkış ve zincirleme gerçek girdiler açık. Sonsuz W sürüklenmesi henüz yeniden üretilmedi; bulunmuş aşırı hız enjeksiyonu bununla eş tutulmuyor.
3. Fizik: poz koruyan toparlanma ve erken kontrol iadesi adayı korunuyor. Sonraki bağımsız uygulama: yön değişimi, kesinti ve tekrarlanan darbe durumlarında sahiplik/temizlik; hafif sendeleme ile tam düşüşün bağlama göre ayrılması.
4. Traversal: merdiven kontrol kazanımlarını koru; gerçek temas, tırmanış çarpışması ve tepe çıkışını tamamla.
5. Kamera: aynı kare hesabı ve oyuncu bakışına saygılı yan kompozisyonu koru; bırakma/iniş, tavan ve gerçek rota doğrulamasını tamamla.
6. Genişletme: doğru el pozunu bağlama göre seç; mevcut algılayıcı ve tek el uygulayıcısını koru. Temel hareketler kabul edilmeden 72 hareketin tümüne yayma.

Bu yayın yalnızca özgün rapordur. Üçüncü taraf kaynak varlıklar ve ham mesh/animasyon verileri GitHub'a eklenmez; Bridge `LATEST.json` değiştirilmez.
