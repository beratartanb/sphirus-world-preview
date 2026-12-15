# SPHIRUS • R195 sonrası adaylar

UE 5.9 CL61469031 • 15 Aralık 2026 • Teknik devam kaydı

Yerel kurulumda $Project Unreal proje klasörünü, $Work inceleme çalışma klasörünü, $HOME kullanıcı dizinini gösterir. Aşağıdaki komutlar yalnızca proje dosyaları ve test araçları mevcutsa kullanılabilir. Bu yayında özel proje kaynakları yer almıyor.

[GitHub raporu](README.md) · [Çevrimdışı dizin](index.html)

## Karar ve erişim

Üretime geçilmedi, estetik onay alınmadı. Birincil görsel ve anatomik kontrol R196. R198 fren ve R199 arama varyantlarını ayrı tut. R200 ve R201, aynı R199 arama kopyasının önceki ve onarılmış durumlarıdır. Eski durumu tekrar görmek için R200Home videosunu kullan. R201 sonrasında aynı R199 dosyası R200 davranışını üretmez. Kullanıcıya önerilen başlangıç orijinal GASP sınıfını kullanan R196’dır.

- Kaynak $Project\Saved\AgentHandoff\Anatomy\AV12_A70\ML160\Review186\R196\Source_A196_R196_F196.blend
- Baş ve saç $Project\Saved\AgentHandoff\Anatomy\AV12_A70\ML160\Review186\R196\Match_F196_H181.blend
- Çalışma betikleri $Work\R196 ve anlık kopyası $Project\Saved\AgentHandoff\Anatomy\AV12_A70\ML160\Review186\R196\Repro196
- Motor $Project\sphirus.uproject
- Ayrı GameMode /Game/Sphirus/Anatomy/AV12_A70/BP_GM_F196_Test_R196
- İkinci GameMode /Game/Sphirus/Anatomy/AV12_A70/Route198/BP_GM_F196_Test_R198
- Son arama deneyi /Game/Sphirus/Anatomy/AV12_A70/Route198/BP_GM_F196_Test_R199
- Paketlerin gerçek yolları ve SHA-256 değerleri assets.json içindedir. Baş, beden, hareket ve saç bilgileri ayrı *_handoff.json kayıtlarında bulunur.

Paylaşılan editör sırasını kontrol et. Boşken PowerShell komutu ile görsel adayı aç.

```powershell
& "$Project\Saved\AgentHandoff\Anatomy\AV12_A70\ML160\Review186\R196\Play-R196.ps1"
```

Sadece fren testi için Play-R198.ps1, düzeltilmiş Chooser deneyi için Play-R199.ps1 ve evde aynı adayı elle açmak için Play-R201Home.ps1 kullanılabilir. Başlatıcılar izole -game yolunda BpGeneratorUltimate eklentisini o işlemde atlar. Ortak ayarlar değişmedi. Geri almak için testi kapat. R195 temel dosyaları 439/439 değişmeden korundu. Eski AnimBP kopyasının kontrol noktaları $Project\Saved\Codex\SHME_V233_20261027\checkpoint\manifests\R200.json ve $Project\Saved\Codex\SHME_V233_20261027\checkpoint\manifests\R201.json.

## Kaynak uygulaması ve yeniden üretim

F195 üzerine F196’da göz altı, kapak desteği, elmacık, burun–ağız geçişi ve alt yüz katmanları kullanıldı. F197 elendi. Beden tabanında A195 ağırlıkları korundu. Mevcut neural morph yüzeyine sekiz omurga ve uzuv etkileşim bileşeni eklendi. Özgün ortalama bir kez uygulandı. ML_R196 tek Manny üzerinde, 15 kemik, 90 giriş değeri ve ortalama dahil 53 ağırlık. İlk birleşik model twistReach21 bölgesinde yaklaşık 8 mm hataya ulaştığı için elendi. Yerel modelde yaklaşık 2,24 mm. Bu bir tarama doğruluğu ölçümü değildir. Anatomik hedef iyileştirmesi ve yeni ayrılmış klipler hâlâ gerekli.

FleshOffline ortamında arşivlenen yerel ölçümleri yeniden hesaplamak için aşağıdaki komutu kullan. Dizinler mevcut kurulumun parçasıdır. Çalışma nüshası önceki sürümün ağırlıklarını ve Review186 kümesinin Python modüllerini kullanır. Taşınabilir kurulum iddiası yoktur.

```powershell
& "$HOME\SphirusBuild\FleshOffline\env\Scripts\python.exe" "$Work\R196\floor196.py" "$Project\Saved\AgentHandoff\Anatomy\AV12_A70\ML160\Review186" "$Work\R194" "$Project\Saved\AgentHandoff\Anatomy\AV12_A70\ML160\Review186\R196" R201Search
```

Kaynak deneyleri pose200.py, helper200.py ve showhelper.py içindedir. İki ayaklı çömelme 91 örnektir. İlk ve son eş, ikinci yarı dönüş hareketidir. Yardımcılar kapalıyken 30. karede dokuz yerel üçgende ML öncesine göre ters yön bulundu. Çalışan oyuncudaki calf_correctiveRoot, calf_kneeBack, calf_knee ve twistCor katkıları açıya göre örneklenince kontrol örneklerinde işaret değişimi kalmadı. Bu bir kaynak tanısıdır. Dizde ikinci düzeltme ekleme. Kimodo squat_4956, land_4956, brake_6154, brake_4813 ve hang_4956 dosyaları Repro196/motion200 altında inceleme içindir. Asılma klibi yük taşımıyor. Düşüş ve çömelmede diz yardımcıları ve el hedefleri tamamlanmadan genel aramaya katma.

## Hareket deneyi

R198’de hedef ana sınıf değişmeden ClipMax 870. R201’de bu alan kayıtlı olsa da 2000 cm/sn² örnekleri ile kısa adım mesafesi değişti. AC_Sph_Motion içinde ABP_Sph_GASP_C sınıfına dönüşüm var. Bu bağımlılık ABP_B_GASP ile sınanmalı. Bir sonraki ayrı kopyada canlı Cast sonucunu ve ClipPrevC, ClipSp, ClipBrakeOn ile CMC frenini aynı karede kaydet. Ana aktördeki ortak sınıfı değiştirme. Tek tip ayak düşey ofseti verme. R201Search sırasında Starts havuzu 16, Loops havuzu 221, Turns havuzu 0 güncellemede gözlendi. Bunlar seçilmiş klip sayıları değildir. AS_B_step_4813, AS_B_walk_8662, AS_B_turn_4961 aktarıldı. Yığında B klibi seçilmedi. Kısa adım ve yürüyüş için eş destek anında Pose Search özellik maliyetlerini çıkart, dönüşü gerçek yön komutuyla tetikle. Önce ayak temasını ve kısa komutu kaybetmeyen dalı koru.

Yerel R201Search.txt ve R201Home.txt yakalama bayraklarını içerir. Aynı adla mevcut kayıtları ezme. Yeni kayıt için ayrı günlük ve PID dizini kullan. SphAnatomyML ve SphPath198 veya SphHome200 test modüllerini aynı motor derlemesiyle eşleştir. Oyun ölçüleri ve kare süreleri drivers.json ve timing.json dosyalarında ayrıdır. Ham okuma tamponları geçicidir. Her MOV dosyasının tüm örnekleri ve zaman damgaları doğrulandı. Bu yayındaki MP4 kopyalarının kare ve zaman bilgileri [verified.json](verified.json) içinde. On iki çekimin toplam 22.398.197.760 baytlık geçici tamponu temizlendi.

## Açık kalanlar

R196Default.log içindeki UECPSteamRuntime yükleme hatası olağan açılışı engelliyor. UECPCore uygulama kaynakları ve eşleşen üretici derlemesi gerekiyor. FromSlide ve ToSlide içindeki Moving Comps bağlantıları, BP_LakeSpline.GetStaticMeshes uyarısı ve Chaos kıyafet AnimDrive bağımlılığı için ayrı, izinli ortak proje düzeltmesi gerekli. Tam boy, oynanabilir seri, giysi ve sarmaşık teması, ayakkabılı eğim ve basamaklar, ev içi ve omuz değişimi, paketli oyun tamamlanmadı. İnceleme durumu REVIEW_REQUIRED.
