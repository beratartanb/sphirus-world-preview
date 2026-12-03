# SPHIRUS — Gameplay Progress Checkpoint V329

2026-12-03. **Ara kontrol noktası; all six phases are OPEN.** Aktif proje `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`, UE `5.9.0-60738873`. Önceki [V300 kontrol noktası](GAMEPLAY-PROGRESS-CHECKPOINT-V300.md) korunuyor. Bu çalışma hazırlık raporunu tekrar üretmez; gerçek girdi, çarpışma, hareket sahipliği ve görünen geçiş hatalarını ele alır.

Üretime geçirilmiş tam bir yüksek kenar tırmanışı veya tamamlanmış fizik sistemi iddia edilmiyor. Yeni adaylar izole laboratuvarda. Teknik davranış doğrulaması, görsel kabul ve kullanıcı kabulü ayrı tutuldu.

## Somut sonuçlar

| İş | Doğrulanan değişim | Sınır |
|---|---|---|
| Yeni çarpışma sırasında yerden kalkış | Ağır gerçek fizik çarpışması artık izole adayda yeni fiziksel düşüşe geçebiliyor; aynı çarpışma eski yolda yok sayılıyor | Hafif tepkiler, el koruması ve erken poz geçişi açık |
| Asılıyken ikinci Space | Eski `GR_TravTry` artık izole, etkinleştirilmiş giriş yönlendirmesinde başka montajla hareketi ele geçirmiyor | Bayrak varsayılan kapalı; üretime taşınmadı |
| Durarak sıçra → yakala → tekrar Space → platform | Mevcut CMC ve tek MotionWarpingComponent ile tam kapsül çarpışması açıkken tamamlanıyor | El temasları ve yük aktarımı görsel olarak başarısız; tam hareket kabul edilmedi |
| Kaynak anatomisi | Önceden doğrulanan düzeltilmiş ilk retarget klibi tekrar kullanıldı; yeni kök hareketi adaptörü mevcut pozu koruyor | Aynı klibin dünyaya yerleştirilmesi ayrıca çözülmeli |
| Destek sonrası yön kontrolü | Montaj sonunu bekleyen adayda 7 kare; destekli Walking çıkışında 1 kare | Düz test platformu ve enjekte edilmiş yön girdisi; genel dünya kabulü değil |
| Çıkışta yanlış çömelme/iniş | Yapay bir karelik Falling kaldırılınca zıplama/iniş klibi yerine yön değiştirerek yürüyüş seçiliyor | Tam hızlı görüntü izleme ve geniş regresyon açık |

## 1. Yerden kalkarken yeni fiziksel çarpışma

`BP_HybridA_Player.ReceiveHit` içindeki `FL_State < .5` koşulu, karakter kalkış durumundayken yeni çarpışmanın tepki yoluna ulaşmasını engelliyordu. Çarpışma gerçekten oluşuyor, fakat `RC_N` artmıyor ve yeni pelvis simülasyonu başlamıyordu.

Test aracı: fizik simülasyonu açık, 30 kg, 40×40×80 cm EngineCube; yatay 600 veya 1200 cm/s başlangıç hızı. Gerçek `OnComponentHit`, diğer bileşen ve `NormalImpulse` kaydedildi. Test, FL veya IMP durumunu yapay olarak tetiklemedi.

V304 yalnızca `/Game/Sphirus/Test/CodexRehab_20261201/Physics/BP_RehabRecovery` üzerinde `RehabRecoveryReimpact` ekledi; varsayılan kapalı. Parent ReceiveHit bir kez çağrılır. Geçerli sahipli kalkış montajı, fiziksel yatay temas, mevcut cooldown ve mevcut ağır darbe eşiği gerekir. Yalnızca kendi kalkış montajını durdurur; mevcut FL fizik sahibine geçer. Yeni bir karakter taşıyıcısı eklenmedi.

| Aynı yapı | V305 açık | V306 kapalı |
|---|---:|---:|
| Gerçek kapsül NormalImpulse büyüklüğü | 42320.81 | 42172.50 |
| Mevcut RC_VN ölçümü | 705.35 | 702.88 |
| Yeni pelvis simülasyonu | Darbeden 1 kare sonra | Yok |
| Yeni fizik bölümündeki örnek | 24 | 0 |
| Yeni fiziksel pozdan kalkış | 4.840 s | Yeni darbe yok sayıldı |

V305 ve V306: 479 örnek, yaklaşık 30 FPS, temiz log/cleanup, son durumda Walking ve giriş açık. İki test de mevcut fizik/animasyon sahiplerini kullanır. V307 daha hafif 600 cm/s darbe tam düşüş başlatmadı; bu **hafif tepki başarısı değildir**, hafif bağlamsal sendeleme hâlâ açık. Mevcut 700 eşiği doğrulanmış insan denge modeli değildir. Yeni fiziksel poz yine F kalkış klibine en yakın bulundu; bu test yönlere göre farklı kalkış kapsamını kanıtlamaz.

V301/V308 kalkış sırasında yeni D girdisinin destek sonrası aynı örnekte yön hızına dönüştüğünü de doğruladı. V308 60 sınırında gerçek 45.24 FPS sağladı; 60 FPS testi diye sunulmadı.

Yerel kanıtlar: `recovery-scenario-analysis-v305.json`, `-v306.json`, `-v307.json`, `reimpact-transition-review-v309.json`, `player-pose-isolated-v30*-pose-recovery.json`, `video-v305.mp4`. V305 ardışık karelerinde yeni fiziksel düşüş görüldü; tüm hareketin yüzey, el koruması ve tam hızlı görsel kabulü verilmedi.

## 2. Asılma sırasında iki ayrı giriş sahibinin çakışması

V312'de ikinci Space ile test çıkış montajı başladı, iki kare sonra üretimin `AM_Sph_Climb_170` montajı tarafından değiştirildi. Gerçek neden, mevcut asılma sahiplenilmişken parent Enhanced Input yolunun yine `GR_TravTry` çalıştırmasıydı. `DoingTraversalAction` tek başına eski yolu korumuyordu.

V314, mevcut izole `Traversal/BP_RehabLedge` üzerinde varsayılan kapalı `RehabRouteHangInput` ekledi. Sahiplenilmiş asılma durumunda `self.GR_TravTry` isteği bir kez `RehabHangClimbRequested` üzerinden doğru sahibine gider; `TR_Pend` temizlenir, fallback jump çalıştırılmaz. Diğer durumlar parent davranışına döner. Test kamera pawn'ı derleme bağımlılığı manifestte kapsandı; hash'i değişmedi.

V315'te gerçek ikinci Space → native istek → pilot tüketimi 2 kare sürdü; yabancı montaj yoktu. Pilot, mevcut asılma sahibinden açık devir alır; CMC Flying + mevcut tek MotionWarpingComponent kök hareketini uygular. Pilot içinde konum/dönüş setter'ı yoktur. Asılma sahibinin daha önce var olan sınırlı, sweep kullanan yük aktarımı ayrı fazdadır.

**Tam çıkış hâlâ PIE Python pilotudur.** Kalıcı, oyuncunun kullanabildiği tamamlanmış Blueprint kabiliyeti olarak gösterilmez. Kalıcı olan giriş yönlendirmesi ve aşağıdaki izole animasyon adaptörüdür.

## 3. Kapsül ve görsel temas birbirinin yerine geçmez

V311'in basit eksen ölçekli kök yolunu kapsülle taraması bütün kaynakları engellenmiş gösterdi. Bu, native SkewWarp ve CMC çarpışma tepkisinin eşdeğeri değildi. V315 gerçek çalışma zamanında tam `QueryAndPhysics` çarpışması açıkken platforma ulaştı; destek aktörü yok sayılmadı. Son kapsül konum hatası 0.094 cm idi. Bu nedenle gereksiz çarpışma-ignore alternatifi V316 çalıştırılmadı.

Buna rağmen V315 görüntülerinde eller kenardan ayrılıyor ve beden inandırıcı destek olmadan yükseliyordu. Sıfır kemik-içeride taraması veya düşük son konum hatası görsel başarı sayılmadı. V312'nin sonsuz duvar yarı-uzayı testi, nesnenin yanından geçen kemikleri de içeride sayıyordu; V315 gerçek sonlu nesne sınırı kullanır. Bu da yalnızca kemik taramasıdır, gerçek deri penetrasyonu testi değildir.

İncelenen ardışık görüntüler: `v315-reaction-3p1-01.png`, `-03.png`, `v315-reaction-4p5-02.png`. **Tam tırmanış: görsel FAIL.**

## 4. Eski dönüştürülmüş klibi daha fazla IK ile zorlamak yerine doğrulanmış kaynağı kullanmak

V317 özgün Parkour klibini kendi Manny mesh'inde, proje kopyasını gerçek UEFN mesh'inde karşılaştırdı. İlk kaynak: `/Game/ParkourAnimationSet_Vol2/Animations/Ledge/Anim_PAS2_Freehang_Struggle_Mantle`. Eski kopya: `/Game/Sphirus/Player/Anim/Parkour/SphP_Freehang_Struggle_Mantle`.

El yolu hatası MetaHuman'dan önce oluşuyordu. Bu, önceki ilk-retarget bulgusunun bu oynanış örneğindeki karşılığıdır; satın alınan kaynak animasyonu suçlamak için gerekçe değildir. Daha önce doğrulanan `/Game/Sphirus/Test/CodexRehab_20261201/Architecture/L_driver/struggle` yeniden kullanıldı.

V321 yeni `/Game/Sphirus/Test/CodexRehab_20261201/Traversal/A_RehabCorrectedMantle` oluşturdu. Pelvisin dünya hareketini köke aktarıp bütün doğrudan kök çocuklarını yeni köke göre yeniden ifade eder. Gerçek hiyerarşiden bulunan çocuklar `attach`, `pelvis`, `ik_foot_root`, `ik_hand_root`, `props_root`, `poi`; sabit, eksik çocuk listesi kullanılmadı. Bütün poz tek bir sabit başlangıç ofseti dışında korunur.

91 native karede maksimum konum korunumu hatası ham pozda 0.0000654 cm, gerçek mesh retarget değerlendirmesinde 0.0000616 cm. Bunlar yalnızca adaptörün poz bozmadığının kontrolüdür; anatomik mükemmellik veya temas kabulü değildir. Asıl kazanım, doğrulanmış önceki anatominin CMC kök hareketiyle kullanılabilmesidir. Özgün kaynak ve önceki düzeltilmiş klip değiştirilmedi.

V322 `3p6-01` kareleri incelendi: yeni kaynakla da başlangıç yük aktarımı ve el/yüzey yerleşimi tamamlanmış değil. Mevcut Unarmed asılma pozu ile PAS2 çıkışının temas çerçeveleri farklı. Sıradaki değişiklik daha çok IK kuvveti eklemek değil, aynı düzeltilmiş aileden uyumlu asılma/çıkış pozlarını mevcut sahip içinde karşılaştırmaktır.

Kanıt: `mantle-original-v317.json`, `mantle-corrected-v318.json`, `corrected-mantle-adapter-v321.json`.

## 5. Destekli çıkış ve yanlış inişin kaldırılması

Destek pilotu mevcut gerçek ayak sweep sonuçlarını, sonlu platformu, kapsülün tam taban açıklığını, ayak bileği yüksekliğini, dik gövdeyi, pelvisin genişletilmiş ayak segmentine yakınlığını ve 0.1 s sürekliliği kontrol eder. Bu düz platforma özel yaklaşık destek denetimidir; gerçek CoM veya deri temas modeli değildir.

V319 eski kaynak aynı koşulu hiç karşılamadı. Eşik düşürülmedi; V320 çalıştırılmadı. Düzeltilmiş kaynak V322'de aynı denetimi karşıladı.

| Test | Çıkış | Destek → gerçek +Y yürüyüş hızı | İlk 0.5 s animasyonu |
|---|---|---|---|
| V322 | Montaj sonunu bekle | 7 kare / 233 ms | Yapay iniş yolu |
| V323 | Destekte erken çık, Falling | 2 kare / 66.7 ms | Jump Start → Light Land |
| V326 | Destekte erken çık, Walking | 1 kare / 33.3 ms | Walk Reface Start |
| V327 | Aynı, gerçek 44.20 FPS | 1 kare / 23.6 ms | Walk Reface Start |

Girdi D, çıkıştan önce basılır ve tutulur. Başarı ölçüsü yalnızca acceleration veya istek biti değil, yürürken ölçülen gerçek pozitif Y hızıdır. Destek oluşma zamanları her testte ayrı kaydedildi; mutlak zamanların birebir aynı olduğu iddia edilmez. V327 60 FPS sınırında çalıştı fakat 60'a ulaşmadı.

V323'ün çıkış görüntüsündeki çömelmenin kaynağı bulundu: destekli durumda cleanup bir kare Falling istiyordu. Driver `IN_AIR` olunca Jump Start, tekrar Walking olunca Light Land seçiliyordu. İlk yarım saniyede pelvis platformdan 68.97 cm yüksekliğe düşüyordu.

V326 yalnızca doğrulanmış, kararlı ve kapsülü açık destekli başarı çıkışında Walking ister. Başarısızlık/desteksiz çıkış yolları bu istisnayı kullanmaz. Native CMC zemini yönetir; konum setter'ı yoktur. İlk yarım saniye yalnızca Walking ve Walk Reface görülür, minimum pelvis yüksekliği 90.22 cm'dir. V323/V326 `5p7-01` ardışık karelerinde yapay çömelmenin kalktığı görüldü. Bu, oyuncu kontrolü ve görünen davranışta somut değişimdir.

Kanıt: `mantle-support-comparison-v324.json`, `grounded-exit-v326.json`, `grounded-exit-v327.json`, eşleşen `player-pose-isolated-vNNN-mantle-runtime.json` ve videolar.

## 6. Koruma ve kabul kapsamı

- V309 → V329 korunan üretim Blueprint hash'leri ve proje dosyası aynı. `BP_HybridA_Player`, `AC_Sph_Motion`, `BP_Sph_GASPCharacter`, `AC_Sph_Camera` korunuyor. Önceki kamera, merdiven ve el adayları korunuyor. Dünya, karakter görünümü, görevler ve kullanıcı kayıtlarında yeni değişiklik yok.
- Yeni kaydedilen varlıklar: V304 izole fizik pawn'ı, V314 izole asılma giriş yönlendirmesi, V321 izole animasyon adaptörü. Manifestler: `recovery_reimpact_v304`, `hang_input_v314`, `corrected_mantle_v321`.
- V304 reload uzun süre takıldı, sonra aynı editör PID'sinde tamamlandı. Yeniden başlatma koruması eylemden önce reddetti; editör kapatılmadı. Soğuk açılış doğrulaması iddia edilmiyor.
- V319/322/323/326/327 log ve cleanup temiz. Videolar sırasıyla 594/594/595/594/842 kare, encoder düşen kare sayısı sıfır. Sıfır drop gerçek 60 FPS veya tam görsel kabul demek değildir.
- Yerel kare çıkarımı native ardışık karelerdir; zaman hizalaması yaklaşık ±2 kare. Seçili geçiş kareleri incelendi; videoların tamamının gerçek hızda izlendiği iddia edilmiyor. Tam hızlı kaynak/driver/MetaHuman/oyun kamerası kabulü açık.
- V329 sonunda PIE kapalı, kirli içerik ve harita paketi yok. `checkpoint-hashes-v329.json` 45 dosyayı izler. Ortak karar günlüğü, görevler ve capability/open-issues belgeleri yedeklenerek güncellendi.
- GitHub'a yalnızca bu özgün Markdown raporu gönderilir. Üçüncü taraf varlık, ham animasyon, kaynak mesh veya video gönderilmez; Bridge LATEST değiştirilmez.

## Açık iş ve kesin sonraki adım

Öncelik, düzeltilmiş PAS2 asılma/çıkış çiftinin temas çerçevesini mevcut izole asılma sahibine uyarlamak; sınırlı yük aktarımı, gerçek yüzey ve faz teması doğrulanmadan yeni IK katmanı eklememek. Ardından pilotun doğrulanmış sahiplik/çıkış sözleşmesini mevcut Blueprint sahibine taşımak ve iptal, bırakma, ikinci hareket, gerçek oyun kamerası ve farklı geometri testlerini yapmak.

Bağımsız açık işler: küçük darbe/sendeleme ve denge kurtarma, erken fizik-pozu geçişinde yeniden darbe, fiziksel el koruması, sonsuz W sürüklenmesinin gerçek tetikleyicisi, merdiven giriş/üst çıkış temasları, gerçek dünya aksiyon kamerası, bağlama göre tek el sahibi ve EnviroSense. Sonsuz W sorunu henüz yeniden üretilemedi; düzeltilmiş diye gösterilmez. V300'ün kamera/deri penetrasyonu kazanımları korunuyor, ilgili tamamlanmamış kabul testleri açık kalıyor.

**Tam hareket görsel kabulü yok; yeni kullanıcı kabulü yok. Çalışan parçalar korunuyor, başarısız tam hareket üretime taşınmıyor.**
