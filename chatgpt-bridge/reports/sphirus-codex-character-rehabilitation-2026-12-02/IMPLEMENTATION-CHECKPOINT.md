# SPHIRUS — Independent Architecture Audit & Character Rehabilitation
## Uygulama kontrol noktası · 2 Aralık 2026
**Durum: IN_PROGRESS. Altı fazın tamamı açık. Bu belge özellik kabulü veya nihai rehabilitasyon teslimi değildir.**

Aktif proje `sphirus_UE59`, gerçek editör sürümü `5.9.0-60738873+++UE5+Release-5.9`. Çalışma, eski OneDrive UE5.8 projesine değil bu projeye uygulanmıştır. Ortak 86 skill ve zorunlu beş uzmanlık hazırlık çalışmasından devralınmıştır. Kullanıcının CoPilot güncellemesi için yaptığı kaydetme/kapatma işlemi çökme olarak değerlendirilmemiştir.

İzole Blueprint oluşturma, derleme, kaydetme, temiz açılış ve gerçek PIE çalışması doğrulandı. Üretim değişiklikleri tek yazar kilidi, hash doğrulanmış manifest yedekleri ve mevcut güvenli runner üzerinden uygulandı. Gerçek tuş girdileri enjekte edildi; bu testler insan tarafından oynanmış kullanıcı kabulü değildir.

## Bağımsız teknik karar

Çift iskelet mimarisinin kendisini kök neden ilan edecek kanıt yok. Kaynak iskelet eşleşmesi, FK zincir aktarımı, pole-vector hizalaması ve fizik sonrası değerlendirme sırası somut hata kaynaklarıdır. Düzeltilmiş çift iskelet adayı korunuyor; doğrudan MetaHuman aktarımı otomatik üstün kabul edilmedi. MetaHuman görünümü/oranları değiştirilmedi. Dört karşılaştırma katmanında veriler toplandı; uyarlanmış sürücü ve bütün çekirdek ailelerin tam oynanış kabulü tamamlanmadı.

EK11'in serbest uzuvları sürücü temasına zorlayan telafilerini yeni temel pozun üzerine taşımak doğru bulunmadı. Düzeltilmiş temel poz adayı eski EK11 yolunu atlıyor; üretimde `RehabBasePoseEnabled=False`. Gerçek yüzey ve erişilebilirlik denetimli zemin adayı yalnızca deneysel yolun içinde bulunuyor. Çoklu el/ayak teması, hareketli destek, dikey traversal ve tam görsel doğrulama eksik olduğu için bu aday genel üretim geçişi olarak etkinleştirilmedi.

## Uygulanan değişiklikler

| Değişiklik | Gerçek uygulama ve doğrulama |
|---|---|
| Yanlış kaynak iskelet kabulü | `rt_pack.py` / `rt_batch.py` kaynak/rig eşleşmesini ve BranchIn güvenliğini kontrol ediyor. UT UE4 kaynağını UE5 Quinn sanan aktarım yolu teşhis edildi. Üç proje sahipli retargeter ve izole karşılaştırma varlıkları üretildi. Mevcut vendor asılları değiştirilmedi. |
| Görünür bedenin eski fizik pozunu okuması | `BP_HybridA_Player` BeginPlay: Manny → PostPhysics ve driver tick prerequisite. Kaydedilip temiz açılışta, harness override olmadan doğrulandı. FL fizik→animasyon ilk kare pelvis-Z farkı yaklaşık 100,139 cm'den 2,204 cm'ye indi. Kalan fark poz/oran farklarını da içerir; sıfır anatomik hata iddiası değildir. |
| Null montage erişimi | `BP_Sph_TravZone.ZChain` içinde yürütme dalı, null montage üzerinde GetPlayLength çağrısını engelliyor. Pure OR güvenli null kontrolü değildi. |
| Başka sistemin girdi kilidinin silinmesi | ZFinish içindeki ResetIgnoreMoveInput kaldırıldı. Bölge kilit sahipliği ve kilidi aldığı Controller'ı saklıyor; yalnızca kendi eklediği bir sayacı bırakıyor. Temiz açılış normal/kesilme testleri dış kilidi korudu; dış kilit ayrıca bırakıldığında fazladan sayaç kalmadı. |
| Kesilmenin başarılı bitiş sayılması | Skip, gerçek son-kare bitişi ve kaybolan montage ayrıldı. Kesilmiş hareket artık sıradaki klibe veya 45 cm'ye kadar authored-end konum düzeltmesine ilerlemiyor; mevcut ZFinish temizliğine gidiyor. Normal iki klipli zincir çalıştı; ilk klip kesilince ikinci klip başlamadı. |
| Traversal sonrası yapay coasting girdisi | CS uygunluğu `!IsFalling` yerine `IsMovingOnGround`. ZFinish, CS_Latch=1, CS_T=0, CS_Clear=false, GL_T=0 temizliği yapıyor. CS global olarak açık kaldı; yeni hız sıfırlama/kelepçeleme uygulanmadı. Temiz açılışta traversal sonrası yapay girdi yok; normal koşudan duruşta CS 19 kare yeniden çalıştı. |
| Landing seçimi/temas deneyleri | İleri hafif iniş için mevcut resolver içinde bağlamsal ve default-OFF seçim; özel landing plant bağlamı. Yön/profil karşı testleri ve görsel kabul eksik. Bu deneyler tamamlanmış iniş özelliği değildir. |

Temel başlangıç manifestinde değişen dört üretim paketi:
- `/Game/Sphirus/CharacterLab/Hazel_20261106/Playable/BP_HybridA_Player`
- `/Game/Sphirus/Player/GASP/ABP_Sph_Body_GASP`
- `/Game/Sphirus/Player/GASP/ABP_Sph_GASP`
- `/Game/Sphirus/Player/Traversal/Zones/BP_Sph_TravZone`

Ayrıca ayrı manifestle proje sahipli forward landing veritabanına bağlam etiketi eklendi; yeni deneysel retarget/rig/test varlıkları ayrı izlendi. Aktif kamera bileşeni, kaynak karakter meshleri, beden oranları, kıyafet/groom, ev/orman tasarımı, görev/envanter ve kullanıcı kayıtları için rehabilitasyon yazımı yapılmadı. Daha önce açık bulunan kirli ev paketi kullanıcı çalışmasını koruyan yedekle kaydedildi; bu, ortam tasarımı yapıldığı anlamına gelmez.

## Ölçülmüş sonuçlar ve sınırlar

- FL fizik tepkisi: W basılı, bırakılmış, ters yön ve girdisiz dört düz-zemin koşusu. Simülasyon durdu; bu yolda sonsuz sürüklenme yeniden üretilemedi. FL2 hâlâ bağlamdan bağımsız uzun InjuredBelly get-up kullanıyor. Doğal çarpışma algısının yerine testte kontrollü FL isteği verildi; gerçek küçük-taş sendelemesi kabul edilmedi.
- FloorSlide dört girdi koşusu yaklaşık aynı 12,4 m authored yolu izledi. Bu, fiziksel enerjiyle yönetilen oyuncu kontrollü kayma değildir. Normal bitişte altı kare ek Ending/Flying kilidi açık sorun olarak duruyor.
- Kesilme öncesi sistem: ortada kesilen clip sonuna doğru yaklaşık 45 cm düzeltme ve yaklaşık 0,2 s Flying beklemesi. Kaydedilmiş iptal ayrımı: bir sonraki simülasyon karesinde temizleme. Cap60 koşusunda ölçülen süre yaklaşık 23 ms, gerçek çalışma yaklaşık 49,7 FPS; 60 FPS PASS değildir.
- Eşlenmiş 30 FPS CS deneyi: aynı yaklaşık 659 cm/s çıkış hızında, kontrol döndükten sonraki yol CS açıkken 571,84 cm; geçici CS kapalıyken 171,62 cm. Eski CS 33 kare yapay hareket girdisi ekledi. Dar cleanup adayı aynı kısa sonucu verdi.
- Kaydedilmiş cleanup, temiz açılış: 357 kare, yaklaşık 29,90 FPS, hata yok; çıkış sonrası yol 171,94 cm, sıfır raw-inputsuz yapay girdi. Duruş iptalden yaklaşık 0,633 s sonra. Farklı başlangıç/çıkış kareleri nedeniyle bu son koşu tam bit-eşlenmiş A/B değildir.
- Normal koşu-duruş karşı testi: 240 kare, FL/CT=0; CS 19 kare/0,633 s çalıştı, final hız sıfır ve input açık. Bu yalnızca hedeflenen CS davranışının korunduğunu gösterir.
- Kalibre taban noktaları zemin altında hâlâ ölçülebiliyor; bunlar dinamik skin penetrasyonunun kesin ölçümü değildir. Görünür kayma ve ani poz geçişleri açık. Kamera birçok aksiyonda ayakları kadraj dışında bırakıyor.
- Native video ve her kareli sekanslar kaydedildi; oyun kamerası ve yan açı parçaları incelendi. Bütün çekirdek hareketlerin kaynak/ön/yan/oyun kamerası ve gerçek zamanlı görsel kabul matrisi tamamlanmadı. Sabit zaman adımlı FPS kullanılmadı.

## Kullanıcının 12 sorusuna mevcut cevap

1. **Çift iskelet doğru mu?** Koşullu olarak uygulanabilir; düzeltilmiş FK karşılaştırmaları bunu destekliyor. Genel üretim kabulü henüz yok.
2. **EK11 yeterli mi?** Hayır. Temel aktarım ve sahiplik hataları düzeltilmeden telafi eklemek sürdürülebilir kabul edilmedi. Yeni yol deneysel ve kapalı.
3. **Satın alınan animasyonlarda hangi sorunlar var?** Bazı hareketlerin karakter kimliğine/oynanışa uygunluğu ve kaynak temasları ayrı incelenmeli. Toplu vendor kalite kusuru kanıtlanmadı; yanlış kaynak iskelet kullanımı bize ait bir intake hatasıydı.
4. **Bizim sistemlerimizin hataları?** Yanlış ilk-hop rig eşleşmesi, ikinci-hop FK/pole ayarları, fizik öncesi görünür retarget okuması, null montage kontrolü, kilit sıfırlaması, kesilmeyi tamamlanma sayma, traversal sonrası CS yeniden tetiklenmesi kanıtlandı.
5. **Ne kapatıldı/değiştirildi?** ResetIgnoreMoveInput ve kayıp montage'ın başarıya ilerlemesi kaldırıldı; CS çalışma koşulu ve çıkış temizliği değişti; görünür beden tick sırası düzeltildi. Global CS ve mevcut üretim EK11 yolu tamamen kapatılmadı. Alternatif temel poz ve forward resolver kapalı kaldı.
6. **Kontrol gecikmesinin nedeni?** Tek neden yok: mevcut zone sahipliği/Ending beklemesi, kesilmeyi normal bitiş sayması ve uzun FL get-up sahipliği. İptal yolu düzeltildi; her hareketin fiziksel olarak güvenli en erken iade anı henüz doğrulanmadı.
7. **Durarak zıplayıp kenara tutunma?** Henüz uygulanıp kabul edilmedi.
8. **Sonsuz sürüklenme nedeni?** Kullanıcının tarif ettiği tam hata henüz yeniden üretilemedi. FL ve FloorSlide dört-girdi koşuları sonlu. CS kaynaklı ek mesafe ayrıca bulundu ve traversal çıkışında düzeltildi; bu bulgu sonsuz sürüklenmenin çözüldüğü anlamına gelmez.
9. **Fiziksel sendeleme/düşme artık olaya göre değişiyor mu?** Hedeflenen kapsamda hayır. Mevcut fizik simülasyonu var; kısa olay-bağımlı denge kurtarma ve gerçek pozdan uygun get-up tamamlanmadı.
10. **Aksiyon kamerası doğru mu?** Hayır; temas kadrajı başarısız örnekleri var. Üretim kamera değişikliği henüz yapılmadı.
11. **Hangi hareketler gerçek zamanlı/görsel doğrulandı?** Yürüme/koşu/zıplama/iniş, ladder/struggle karşılaştırmaları ve FL/slide/zincir senaryoları için kayıtlar var. Dar teknik düzeltmeler doğrulandı. Hiçbir çekirdek hareket için bütün kabul kriterlerini kapsayan tam görsel PASS verilmedi.
12. **Açık işler?** Aşağıdaki bütün fazlar; kullanıcı kabulü de PENDING.

## Kalıcı açık işler ve sonraki uygulama

- Faz 1: tam A/B/C/E çekirdek aile matrisi; görünür ayakların dünya/yüzey üzerinde destek sahipliği, kalan XY kayması, serbest uzuv ve gerçek skin/garment penetrasyonu; eller/çoklu destek. Düzeltilmiş temel pozun etkinleştirilmesi ancak bu kapılardan sonra.
- Faz 2: gerçek geometriyle durarak yüksek kenar erişimi, input buffering/erken güvenli iade, sonsuz sürüklenmenin gerçek tetikleyicisi; ZGrid, non-null montage preemption, destroy/unpossess/support-loss temizliği.
- Faz 3: küçük olayda kurtarma adımı, fiziksel denge kaybı, gerçek yatar poza göre toparlanma; GASP Physics Control örneklerini CMC sahipliğine uygun kullanma.
- Faz 4: ladder dur/geri/çık, hang/struggle, dar alan ve ardışık eylem; 72 klibe genelleme öncesi çekirdek kabul.
- Faz 5: tek kamera otoritesi, Black Eye çatışmasının izole kanıtı, temas/hedef/beden kadrajı ve çarpışma.
- Faz 6: diğer uygun hareketler, EnviroSense/el sahipliği ve gelişmiş organik kamera.

**Sonraki kesin teknik adım:** corrected-FK temel poz adayında destek ayağının gerçek yüzeye göre XY sabitliğini kaynak/driver/görünen beden eşlemesiyle çözmek; serbest ayak ve pelvis erişilebilirliği karşı testlerini birlikte yürütmek. Yeni katman üretmeden önce kaymanın hangi mevcut ayak sahibi tarafından üretildiği ayrılmalı. Son CS değişikliğinden sonra geniş traversal/FL/camera regresyonu da açık.

## Yerel kanıt dizini ve geri dönüş

Tüm ham test kayıtları aktif projede `Saved/CodexRehab_20261201/`; betikler `Tools/CodexRehab_20261201/`; kalıcı liste `Docs/CharacterRehab_20261201/TASKS.md`; ortak kararlar `Docs/AgentKnowledge/lessons-inbox.md`.

Örnek doğrulama dosyaları:
- `first-hop-comparison.json`, `full-pose-direction-comparison.json`, `intake-correction-validation.json`
- `body-physics-tick-build.json`, `fall-control-saved-postphysics-held.json`
- `zone-input-ownership-build.json`, `zone-control-floor-external-lock-before.json`, `zone-control-floor-external-lock-after.json`
- `zone-missing-montage-cancel-build.json`, `zone-control-door-chain-normal-saved.json`, `zone-control-door-chain-interrupt-saved.json`
- `traversal-coast-cleanup-build.json`, `zone-control-floor-cancel-cs-on.json`, `zone-control-floor-cancel-cs-off.json`, `zone-control-floor-cancel-cleanup-saved.json`
- `player-pose-coast-ground-counter.json`; native videolar `video/` altında.

Manifestler `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/` altında: `rehab_body_physics_tick`, `rehab_zone_montage_guard`, `rehab_zone_input_ownership`, `rehab_zone_missing_montage_cancel`, `rehab_traversal_coast_cleanup`. Geri dönüş editör kapalıyken, hedef manifestin hash doğrulanmış paketleriyle ve arada yapılmış kullanıcı çalışması denetlenerek yapılmalı; tüm projeyi eski kopyaya döndürmek uygun değil.

Bu GitHub kontrol noktası yalnızca özgün raporu içerir. Satın alınmış ham assetler, animasyon/mesh/Blueprint paketleri, gizli anahtarlar veya lisans kısıtlı kaynaklar yayımlanmadı. ChatGPTBridge latest dünya export'u değiştirilmedi.
