# Sphirus — Gameplay Progress Checkpoint V220

2026-12-03. **IN_PROGRESS — all six phases are OPEN.** Bu kontrol noktası V188 sonrasındaki uygulanmış izole adayları, çalışan kontrolleri ve kalan görsel hataları kaydeder. Üretime geçiş veya kullanıcı kabulü değildir.

Aktif proje `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`, Unreal **5.9.0-60738873**. OneDrive UE5.8 projesi çalışma betiklerinin bulunduğu korunmuş başlangıç projesidir; testlerin çalıştığı oyun değildir.

## Somut kazanımlar

### Fiziksel pozdan toparlanma ve kontrol iadesi

İzole `BP_RehabRecovery`, mevcut CMC/FL sahibini kullanıyor. Fiziksel sürücü pozu snapshot ile korunuyor; mevcut dört GASP get-up klibinden fiziksel poza/yöne uygun başlangıç seçiliyor. Mover aktarılmadı. Kaynak GASP örnekleri yerel olarak incelendi; bu aday henüz powered ragdoll/aktif denge sistemi değildir.

- V194'te test alt sınıfının kopyalanmış Tick'i normal parent çağrısıyla HybridA'yı ikinci kez yürütüyordu. Bu karşılaştırma **INVALID**. v18, tam eski ata `BP_Sph_GASPCharacter.ReceiveTick` fonksiyonunu bir kez çağırıyor. V195/V197c sayacı kare başına 1, FL zamanlayıcı oranı 1.0.
- V195 fizik→animasyon birleşiminde sürücü başı 0,108 cm değişirken görünür baş 32,37 cm, ayaklar 51,69/60,28 cm sıçrıyordu. Yalnız görünür postprocess'i kapatmak sorunu gidermedi. Mevcut düzeltilmiş retarget/support alternatifiyle V197c görünür baş/pelvis sıçraması 1,96 cm oldu. Özgün AnimClass korunuyor.
- Snapshot'ın root telafisini doğrudan çocuklarına aktararak ortak root referansında karıştıran v19, ara karışımdaki sürücü baş yayını yaklaşık 51 cm'den 26 cm'ye düşürdü. Bu, tüm toparlanma pozlarının görsel kabulü değildir.
- V198'de destek koşulları 5,4409 saniyede sağlanmasına rağmen montaj root motion'ı hareketi 7,9743 saniyeye kadar tutuyordu: **2,533 saniye ek bekleme**. CMC ivmesinin sıfır olmaması kontrolün geri geldiğini kanıtlamıyordu.
- Erken montaj çıkışı tek başına yeterli olmadı. V201, düşmeye neden olan eski `IMP_Fire` olayının FL2 boyunca beklediğini, FL0'a geçince `LaunchCharacter` ile yeniden oynadığını gösterdi. İlk yanıt ileri W'ye rağmen −84,21 cm/s ve bir kare Falling idi.
- V202 bu eski olayı başarılı fizik→get-up sahiplik devrinde tüketti: destek hazır olduğu örnekte +24,43 cm/s, Walking. V204 aynı derlemede düzeltme kapalıyken eski ters itme geri geldi. Bu ölçümün çözünürlüğü bir simülasyon karesidir.
- V203 bırakılmış girdiyle 5,5–10,5 saniye arasındaki 214 örnekte yatay hız ve yer değiştirme sıfırdı. Sonraki Space iki simülasyon karesinde Falling üretti. Gerçek hız 43,72 FPS; 60 FPS üst sınırı 60 FPS çalıştığı anlamına gelmiyor.

Destek testi ayak yüzey izleri, pelvis/baş yüksekliği ve süreklilikten oluşan muhafazakâr bir vekil ölçümdür; gerçek kütle merkezi/deri teması ölçümü değildir. Yeni darbe sırasında get-up kesintisi, tekrarlı düşmeler, eğim/tavan, diğer get-up yönleri, koruyucu eller ve tüm hareketin görsel kabulü açık.

Kanıtlar: `recovery-layer-evidence-v197.json`, `gameplay-evidence-v206.json`, `player-pose-isolated-v195/v196/v197c/v198/v199/v200/v201/v202/v203/v204-pose-recovery.json`, karşılık gelen `video-v*.mp4` ve meta verileri. v19 native kaynak: `SphRecoveryPoseAnimInstance.*`; izole Blueprint: `/Game/Sphirus/Test/CodexRehab_20261201/Physics/BP_RehabRecovery` ve `ABP_RehabRecoveryPost`.

### Durarak zıpla → tutun → yük aktar → bırak

V144b verisi, sürücünün asılma pozuna geçtiğini fakat kapsülün ilk temas yüksekliğinde donduğunu gösterdi. Sürücü bileği root'a göre yaklaşık 193 cm yüksekteyken görünür bilek hedefi 160 cm'de kalıyordu. El IK'sı bileği aşağı zorluyor, dirsekleri yukarı kırıyordu.

V207–V214 yalnız izole `AC_RehabLedge` / `BP_RehabLedge` ailesini değiştirdi. CMC zıplamayı yürütüyor; iki görünür el gerçek kenara ulaşınca aynı traversal sahibi MOVE_None içinde gövdeyi taramalı hareketle yerleştiriyor. Gerçek kol uzunlukları kullanılıyor. Kinematik destek kısıtı aşağı/yukarı sınırlı gövde düzeltmesi yapıyor; aktif fizik simülasyonu olarak adlandırılmıyor. Root motion ile ikinci konum sahibi yok.

| Koşu | Doğrulanmış sonuç | Sınır |
|---|---|---|
| V208, yalnız aşağı yerleşme | 28,69 cm gövde inişi; bilek hedef hatası 0 | 2,54 sn'de istemsiz bırakma: FAIL |
| V209, yerleşme kapalı | Eski yüksek gövde/kırık dirsek görünümü yeniden oluştu | Görsel FAIL |
| V211, iki yönlü destek | 124 asılma karesi; bilek kayması 0; S→Falling 2 kare | Gerçek 29,99 FPS; kavrama/çıkış açık |
| V212, 230 cm erişilemez kenar | 0 tutunma, 0 gövde çekme; normal Walking dönüşü | Tek geometri negatif kontrolü |
| V213, 60 FPS sınırı | Tutuş/bırakma korundu; gerçek 42,89 FPS | Ön tanı kamerasını duvar kapatıyor; görsel kanıt sayılmaz |
| V215/V216, eski LG işareti kapalı/açık | `BF_A` ve iki ayak IK ağırlığı 0/1; tutuş ve kontrol korunuyor | Eski durum işareti yeni adayı yanlışlıkla eski ayak pinlerine bağlıyordu |
| V217, görüşü açık el yakın çekimi | 188 asılma karesi; gerçek 45,03 FPS | Yanlış avuç yönü ve yüzey kavrama hatası görünür |

V211/V215'te bilekler başın yaklaşık 16,5 cm üstünde, dirsekler bileklerin 5–6 cm altında. V209'da bilekler başın 6 cm altında, dirsekler bileklerin 11–12 cm üstündeydi. Yan açıdaki ardışık kareler anlamlı poz iyileşmesini gösteriyor. Buna rağmen el yüzey ilişkisi ayrı bir kabul şartı.

Yeni adayın `LG_State=1` yazması bizim izole prototipimizin sahiplik hatasıydı. V214 bunu ayrı deneme seçeneğiyle kaldırdı; mevcut `DoingTraversalAction` ve kendi tutuş durumu yeterli. Serbest ayakları yeniden sabitleyen BF tetikleyicisi kaldırılıyor; bunu gizleyen ek ayak telafisi eklenmedi.

V218, mevcut son avuç dönüşü uygulayıcısını gerçek duvar normali ve doğrulanmış MetaHuman el eksenleriyle besliyor. V219/V220 karşılaştırmasında eski yönlendirmede parmak eklemleri kutunun 4,8–5,6 cm içine, üst yüzeyin yaklaşık 9 cm altına giriyordu; yeni yönlendirmede bu eklem bayrakları sıfır. **Bu deri-temas PASS değildir:** yakın çekimde yeni eller hâlâ gerçek yük taşıyan bir kavrama oluşturmuyor. Avuç yönü düzeltildiğinde basit önkol–parmak eksen açısı arttı; bu açı tek başına kalite ölçütü değildir.

Her iki el-yönü koşusunda bırakmanın sonraki karesinde bilekler yaklaşık **46–48 cm sıçrıyor**. Kontrolün hızlı dönmesi bu görsel hatayı kabul edilebilir yapmaz. Tutuşun genel görsel durumu **FAIL / üretime alınmadı**. Sonraki el işi: mevcut el pozu ailesini gerçek kenar şekline göre değerlendirmek, temas yüzeyini doğrulamak ve bırakmada el pozu geçişini süreklileştirmek. Kenardan platforma çıkış henüz uygulanmadı.

Kanıtlar: `ledge-load-results-v209/v211/v212/v213/v215/v216/v217.json`, `hang-grip-results-v220.json`, `hang-owner-graphs-v210.json`, `hang-hand-owner-graphs-v213.json`, per-frame `player-pose-isolated-*-ledge-load.json`, `video-v208/v209/v211/v212/v213/v215/v216/v217/v219/v220.mp4`. İncelenen yerel kareler: `v208/v209/v211-reaction-1p0-*`, `v217/v219-reaction-1p2-*`. V215 kareleri çıkarıldı ancak henüz incelenmedi.

### EnviroSense'in ulaşılmaz yüzeyi reddetmesi

V188'deki tek mevcut sensör/tek mevcut el uygulayıcısı korunuyor. V205b, karakter ile Sensable duvar arasına etiketsiz gerçek bir BlockAll engel koydu: sensör 69 kare hedefle örtüşse de el izni **0**. Visibility sorgusu önce engeli vurdu. V206 engeli kaldırınca **69 izinli / 63 yerleşmiş kare**, temas bitiminden 0,233 saniye sonra alfa <0,02 ve son alfa 0. İki koşu da gerçek 30 FPS, kayıt kaybı yok, gözlenen çalışma zamanı hatası yok.

Bu yalnız o engelli/engelsiz duvar çiftini doğrular. Bileğin çarpışmadan 3,5 cm uzaklığı iz yarıçapı+ofsettir; avuç derisi açıklığı değildir. Gerçek ev/orman, uzun ağaç teması, parmaklar ve kesintiler açık. Kanıt: `enviro-results-v206.json`, `player-pose-isolated-v205b/v206-enviro-wall.json`, `video-v205b/v206.mp4`.

## Korunan durum ve değişiklik sınırı

- V133 üretim idle/jump sahipliği, fizik sonrası görünür beden sırası ve V165b eski ST/LS düzeltmesi korundu. PBIK ve retarget alternatifleri duruyor.
- V188'den bu kontrol noktasına kadar üretim karakteri, AC_Sph_Motion, AC_Sph_Camera, ana dünya, görünüm, kayıtlar ve vendor orijinalleri değiştirilmedi. `checkpoint-hashes-v188.json` koruma listesi yeniden doğrulanıyor.
- Değişiklikler: varsayılanı kapalı native deneme eklentisi v18/v19; mevcut dört GASP get-up'ın yeni yerel bağımlılık kopyaları; izole Physics/Traversal adayları; test betikleri ve teknik belgeler. Eklenti uproject içinde etkinleştirilmedi, editör komut satırından açıldı.
- v19 Editor/Development/Shipping derlemeleri başarılı; paketli oyun çalıştırması değildir. Her varlık yazımı tam manifest/geri okunmuş yedek ve tek yazıcı kilidiyle yapıldı. V207/V210 tam temiz editör açılışı; V214/V218 aynı editörde yalnız kaydedilmiş izole paketlerin temiz diskten yeniden yüklenmesiyle doğrulandı. İkisi aynı test diye sunulmuyor.
- Sayısal geçiş, görsel geçiş ve kullanıcı kabulü ayrı. Tüm adaylar kullanıcı kabulü **PENDING**. Hiçbir faz tamamlandı işaretlenmedi.

## Fazların sonraki somut işi

1. **Anatomi:** güvenilir PBIK/retarget kazanımlarını koru; yeni klip ailesinde kaynak→sürücü→görünür ayrımıyla görünür hatayı ele al.
2. **Kontrol:** yeni tutuşun görsel bırakma geçişi ve kontrollü platforma çıkışı. Bildirilen sonsuz W kayması tüm yollar için çözülmüş sayılmıyor; doğal düşme testlerinde sınırsız hareket yeniden üretilemedi.
3. **Fizik:** yeni get-up'a gelen darbe, farklı düşüş yönleri, tekrarlı olaylar ve kısa denge kurtarma. Mevcut olay bağımlı ragdoll ile aktif dengeyi birbirine karıştırma.
4. **Traversal:** güvenilir tutuş sonrası merdiven dur/geri git/tepe çıkışı ve fiziksel olarak uygun tırmanma; 72 harekete kör yayılım yok.
5. **Kamera:** iyileşen gövdeyle gerçek oyun kamerası, bakış girdisi, dar arka duvar ve giriş/çıkış kadrajını doğrula. Tek nihai kamera otoritesi korunuyor. V221 sonrası koşular bu kontrol noktasına dahil değil.
6. **Eller/çevre:** kavrama pozu–kenar geometrisi uyumu, gerçek yüzey kanıtı, EnviroSense kesinti sahipliği ve ev/orman testleri.

Tüm kanıt dosyaları aktif projenin `Saved/CodexRehab_20261201/` dizinindedir. Bu GitHub yayını yalnız özgün rapor metnidir; üçüncü taraf kaynak varlıkları, ham mesh/animasyon veya erişim bilgisi içermez. Bridge latest değiştirilmez.
