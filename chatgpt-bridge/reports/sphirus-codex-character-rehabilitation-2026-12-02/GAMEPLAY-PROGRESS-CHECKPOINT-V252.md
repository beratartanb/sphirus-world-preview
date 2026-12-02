# SPHIRUS — oynanış ve kontrol kontrol noktası V252

2026-12-03. UE 5.9.0-60738873, aktif proje `C:/Users/berat/Documents/Unreal Projects/sphirus_UE59`.
Bu bir ara uygulama raporudur: **all six phases are OPEN**. Teknik sonuç, görsel kabul ve kullanıcı kabulü ayrıdır. Yeni adaylar üretime geçirilmedi; kullanıcı kabulü PENDING.

V133 ve sonraki doğrulanmış üretim düzeltmeleri korunuyor. Bu bölümün odağı küçük eklem farkları değil; kamera kadrajı, sahiplikten çıkış, merdivende durma ve yön değiştirme. Önceki yayımlanmış temel: [V220](GAMEPLAY-PROGRESS-CHECKPOINT-V220.md).

## Somut oynanış kazanımı: merdivende durmak ve yön değiştirmek

Mevcut `BP_Sph_TravZone.ZGrid` yalnız adım montajı bitince yeni yön seçiyordu. `Zone_Ladder_Up` ayrıca sabit bir zincir; `Zone_Grid_Ladder` farklı, girdiye bağlı bir varyanttır. Bu iki davranış aynı kabiliyet olarak sayılmadı. V238 mevcut Grid merdiveninde gerçek klavye girdi enjeksiyonuyla çık/dur/in akışını kaydetti: 390 örnek, hata yok.

Yeni `/Game/Sphirus/Test/CodexRehab_20261201/Traversal/BP_RehabLadderZone`, mevcut bölgenin alt sınıfıdır. Ana sınıf, sahne ve kaynak animasyonlar değiştirilmedi. Üç seçenek de diskte kapalıdır:

- `RehabSupportPause`: mevcut yukarı/aşağı kliplerinde ölçülen ara destek fazında montajı bekletir; yeni konum yazıcısı eklemez. CMC root hareketinin sahibi kalır. Yeniden aynı yön istendiğinde aynı fazdan devam eder.
- `RehabBeforeMovement`: karar sırasını yalnız bu adayın aktif sahipliği sırasında Pawn girdisi → merdiven kararı → CMC yapar. Bitişte yalnız eklediği bağımlılığı kaldırır. Aktif Pawn'ın motorun varsayılan CMC → Pawn bağımlılığını zaten kaldırdığı güncel grafikten doğrulandı; körlemesine ters bağımlılık eklenmedi.
- `RehabPhaseReverse`: bekleyen çıkıştan inişe veya inişten çıkışa geçerken eldeki karşı yön klibini eşleşen fazdan başlatır. Kaynak klipler 39 zaman örneği ve 19 kemikte doğrulandı. Root-relative konum farkı en fazla 0,041 cm; bu bir faz eşleşmesi kanıtıdır, anatomi veya temas kabulü değildir. UE 5.9 `UMotionWarpingUtilities::ExtractRootMotionFromAnimation` ile yeni başlangıçtan önceki root hareketi hesaplanır; eski bölgenin kalan yol hesabı buna göre güncellenir. Yeni yardımcı olaylarda SetActorLocation/SetMovementMode yoktur.

| Kontrollü karşılaştırma | Sonuç | Sınır |
|---|---|---|
| V241 açık / V242 kapalı, aynı yapı ve girdi | Dur isteğinden sonra yükselme 19,55 / 53,62 cm; destekli beklemeye geçiş 0,200 / 0,567 s. Beklerken kapsül hareketi 0. | Destek zamanı kaynak hareketinden alınan taramadır; gerçek el/ayak yüzeyi doğrulaması tamamlanmadı. |
| V244 karar önce / V245 karar sonra, aynı yapı | Aynı yöne devamın ilk kapsül tepkisi 2 / 3 simülasyon karesi. 30,007 / 30,008 gerçek FPS. | Enjeksiyon zamanından ölçülür; fiziksel cihaz gecikmesi ölçülmedi. |
| V246, 60 FPS üst sınırı | 440 örnek, gerçek 48,916 FPS; devam 2 kare, durma 0,187 s ve 17,02 cm. | 60 gerçek FPS testi diye sunulmuyor. Bu koşu fazlı yön değişimi eklenmeden önceydi. |
| V250 yön eşleşmesi açık / V251 kapalı, aynı yapı | Kısa S girdisi açıkken 2 karede iniş başlatır; 5,3 s ölçümünde -22,78 cm. Kapalıyken aşağı klibi hiç seçilmez; +33,70 cm daha yukarı gider. | Kapalı koşudaki küçük sonraki idle alçalması iniş tepkisi sayılmadı. |
| V252 çık → dur → in → dur → tekrar çık | 345 örnek, 30,008 gerçek FPS; iki eşleşen faz geçişi, hata yok. Son Busy=false, ignore-input=false, collision=true, ek Tick sahipliği=false. | Tepe platformuna çıkış ve gerçek çevre merdiveni henüz doğrulanmadı. |

V250 ters geçişindeki en büyük kapsül adımı 3,83 cm; ilk görünür pelvis/eller/ayaklar adımları 2,58–3,83 cm aralığındadır. Ardışık native karelerde büyük bir geçiş sıçraması görülmedi. V238, V241, V250 ve V252'nin ilgili yan kamera kareleri incelendi. Ancak ellerin gerçek tutuşu, basamak desteği ve mevcut retarget/prosedürel katmanların son görüntüsü kabul edilmiş değildir. Yan kamera ve geçici teşhis ışığı, oyun kamerası veya son ışık kalitesi kabulü sayılmaz. Kayıt alınması, bütün videonun normal hızda izlendiği iddiası değildir.

**Merdiven adayı genel kabul: PARTIAL / REVIEW_REQUIRED.** Eski üst sınıfın giriş hizalaması, collision kapatma, Q çıkışındaki 0,2 s gecikme/konum düzeltmesi ve montaj kaybı politikası hâlâ sorunludur. Bu kazançlar o sorunları aklamaz. Durma pencerelerinin farklı kare hızları/ani kesintilerde kapsanması, gerçek yüzey desteği, platform çıkışı ve oyuncu kamerası ayrı açık işlerdir. Kısa ters yön testi, ilk dur/devam adayının üretime alınmasını engelleyen gerçek karşı örnek oldu; V249 bunu eldeki karşı yön klibini kullanarak düzeltti.

## Kenarı bırakma: yanlış kaynak seçimi ayrıldı, görsel kusur açık

V228b izole tutunma adayında dışarıdan CMC modu değişince `RehabClaimed` ve `DoingTraversalAction` açık kalıyordu. Temizlik yalnız `MOVE_None` dalından erişilebiliyordu. V229 temizliği koşullu mod değişiminden önceye aldı; V232 dış mod kaybında 1 karede sahipliği bıraktı. Üretimin tüm traversal yolları için genel PASS değildir.

V230/V231 el bırakma karışımı ilk karedeki yaklaşık 48 cm sıçramayı azalttı; sonraki karelerde yaklaşık 38 cm el adımı kaldığı için görsel olarak kabul edilmedi. V233 mevcut sekiz Unarmed/Ledge/UT kaynağını salt okunur inceledi. Adında “fall” bulunan bir klip yalnız 0,033 s sabit poz çıktı; adlar kabiliyet kanıtı sayılmadı.

Canlı MM kaydı daha temel bir seçim hatasını ortaya çıkardı: kenar bırakıldıktan sonra önce düşüş döngüsü, hemen sonraki karede `M_Relaxed_Jump_B_Start_Rfoot` seçiliyordu. V234 yalnız iki test varlığı oluşturdu: `Traversal/Drop/PSD_Rehab_DropOnly` ve `A_Rehab_DropLoop`. Şema ve kaynak klip değişmedi. V235'te yalnız düşüş sırasında gerçek PIE AnimInstance remap'i bu veritabanını kullandı; inişte eski değerleri geri aldı. V236 aynı yapıda kapalı karşılaştırmadır. İkisinde de kontrol iadesi iki kare, tamamlanan ölçümlerde boş DB yok; açık aday kalkış seçimini engelledi.

**Buna rağmen görsel kol geçişi düzelmedi:** V235 tepe el adımı 38,79/38,38 cm. Bu seçim düzeltmesi genel görsel çözüm veya yeni üretim mimarisi olarak sunulmadı. Başka küçük fade ayarları zincirine girilmedi; bağımsız merdiven kontrolüne geçildi. İlk soğuk kullanım V234w, asenkron PoseSearch indekslenirken kayıt korumasıyla durduruldu; ısınma kaydıdır, ölçüm karşılaştırmasına katılmadı.

## Kamera, fizik ve ellerin korunan ilerlemesi

V223 izole kamera adayında, mevcut tek kamera sahibinin içinde çarpışma ve görüş hattı denetimli yükseklik/kadraj alternatifi eklendi. Dar alandan çıkışta bütün beden V224 açıkken 60/76, V225 kapalıyken 9/76 karede kadraja sığdı. Açık adayda hâlâ 16 baş kesilmesi ve dik üst açı var: PARTIAL. Açık alan V226 çıkışında 76/76 beden kadrajda. V227 yaw/pitch girdisinin sonraki karede işlendiğini doğruladı; otomatik yükselişin ortasında fiziksel fareyle müdahale henüz test edilmedi. Bu yardımcılar ControlRotation yazmıyor; eski sınıftaki iki bağlamsal yazıcı hâlâ mevcut. V222'nin çok küçük duvar-probe temasları motor sweep toleransıyla açıklanmıştı; bunlar görünür kamera penetrasyonu diye sunulmadı.

Fizik tarafında önceki V202–204 sahiplik ve erken toparlanma kazanımları korunuyor: eski IMP isteğinin toparlanmada tekrar LaunchCharacter üretmesi ayrılmıştı. Anlık denge, farklı çarpışma yönleri, yeni olayla kesinti ve doğal koruyucu eller açık. W'ye bağlı sonsuz sürüklenme incelenen doğal ragdoll ve FloorSlide yollarında yeniden üretilmedi; genel olarak “düzeldi” denmiyor.

EnviroSense'te önceki görünür Manny mesh'i ve doğru trace-channel bağlama düzeltmesi ile V205b/V206 engelleyici nesne karşılaştırması korunuyor. Gerçek ev/orman, sürekli ağaç teması, tutuş kesintileri ve deri/kıyafet yüzey doğrulaması açık.

## Kanıtlar, kayıt ve sonraki uygulama

Yerel kanıt kökü: `Saved/CodexRehab_20261201/`.

| İddia | Yerel kanıt |
|---|---|
| Düşüş kaynağı seçimi / görsel karşı örnek | `player-pose-isolated-v235-ledge-load.json`, karşı `v236`; `fall-database-v234.json`; `video-v235.mp4` |
| Mevcut merdiven sahibi ve seçenekler | `travzone-audit-v237.dsl`, `ladder-zones-v237.json`, `zone-control-v238-ladder-baseline.json` |
| Destek fazında durma | `ladder-source-support-v239.json`, `ladder-pause-v240.dsl`, `ladder-pause-results-v241.json`, karşı `v242` |
| Değerlendirme sırası / kontrol | `ladder-order-v243.dsl`, `ladder-pause-results-v244.json`, karşı `v245`, yüksek hız `v246` |
| Ters girdi ve fazlı çözüm | `zone-control-v247-ladder-pause.json`, `ladder-phase-correspondence-v248.json`, `ladder-phase-reverse-v249.dsl`, `ladder-reverse-results-v250.json`, `ladder-reverse-reviewed-v251.json` |
| İki yönlü zincir | `zone-control-v252-ladder-reverse.json`, `ladder-chain-results-v252.json`, `video-v252.mp4`, `v252-reaction-6p2-02.png` |
| Kamera / dış mod kaybında temizlik | `camera-tight-results-v224.json`, karşı `v225`, `camera-priority-v227.json`, `ledge-release-results-v232.json` |

İlgili videolar ve MP4 metadata yerelde korundu; tamamlanan kayıtların encoder dropped-frame sayısı 0. Kaydın ortalama FPS'i, senaryo sırasında ölçülen gerçek FPS'ten ayrı raporlanır. İki ilk V241 kurulum denemesi instance property kısıtında durdu; sınıf varsayılanı değiştirilmedi, bu denemeler oynanış kanıtı sayılmadı. V249 DSL yerel ad/native BreakTransform hataları kaydetmeden düzeltildi; son derleme ve diskten paket yeniden yükleme başarılı. Bunlar aynı editor sürecinde paket yeniden yüklemeleridir; tam soğuk motor açılışı değildir.

Yazma manifestleri: `fall_db_v234`, `ladder_pause_v240`, `ladder_order_v243`, `ladder_reverse_v249`, `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/` altında. Bu bölümde üretim Blueprint'i, karakter görünümü, kayıtlar ve dünya dosyaları değiştirilmedi. V188 korunan üretim Content ve uproject hash'leri kontrol noktası yazımında yeniden karşılaştırılır. GitHub'a yalnız bu özgün Markdown raporu yüklenir; üçüncü taraf varlıklar ve Bridge LATEST değiştirilmez.

Sonraki somut iş: merdiven adayının mevcut gerçek basamak/duvar yüzeylerini ve eski Q çıkışı/montaj kaybı yolunu denetlemek; collision kapatma veya yazarlar arası konum düzeltmesini güvenli kabul etmemek. Faz eşleşmeli çift yönlü kontrol kazanımı korunacak. Fiziksel toparlanma, oyun kamerası ve gerçek çevrede EnviroSense testleri bağımsız yürütülecek; tek bir anatomik ayrıntı bütün fazları bekletmeyecek.
