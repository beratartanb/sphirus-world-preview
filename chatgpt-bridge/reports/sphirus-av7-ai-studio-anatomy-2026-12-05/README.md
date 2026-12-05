# SPHIRUS AV7 — AI Production Studio ve İnsan Anatomisi Yeniden Yapılandırma (2026-12-05)

> **Güncel durum (2026-12-06):** AV7 çizgisi kapandı. Gövde artık CC0 heykeli, iskelet oranları da ondan; ayrıntılar `sphirus-av10-cc0-body-2026-12-06` raporunda.

**Durum: KISMEN (sürüm 3).** Studio altyapısı kuruldu ve doğrudan gerçek karakter üzerinde kullanıldı. AV6'nın neden başarısız olduğu aşama aşama ölçülerek bulundu. AV7 için **yedi üretim geçişi ve dört bağımsız inceleme turu** yapıldı; son üç geçiş senin AV7 görüntülerine verdiğin eleştirilere cevap veriyor (sert bel yanı geçişi; bozuk, ayrık, sarkık, sönük, uçsuz göğüs; ardından "göğüs üstünde garip yüzeyler, yandan ezik form"). Şu anki aday **AV7_D6**. Bağımsız incelemenin dürüst tanımı değişmedi: *"gövde dış hattı düzeltilmiş B127"*, artık yeniden biçimlendirilmiş göğüslerle. Yandan gövde, üst sırt, omuz, köprücük kemikleri ve kollar hâlâ B127. **AV7'nin görsel hedefi tam karşılanmadı; bu aday onaylanmış bir temel değildir.** AV7_D6 bağımsız incelemeden ve Unreal doğrulamasından henüz geçmedi (inceleme en son D3'ü, Unreal çekimleri D4'ü gördü).

- Oyun projesine ve ana üretim karakterine **hiçbir şey yazılmadı**. Bütün adaylar laboratuvarda ve `Saved/` altında.
- Çıplak laboratuvar gövdesinin kil render'ları, referans görselleri ve lisanslı dosyalar bu depoda yok. Buradaki görseller yalnızca çizgi/kontur grafikleri ve ölçümlerdir.
- Ücretli hiçbir API çağrısı yapılmadı; hiçbir özel görsel veya mesh harici servise yüklenmedi.

## 1. AV6 neden başarısız oldu (ölçülmüş)

AV6-M2: CC0 lisanslı, sanatçı elinden çıkma bir kadın gövdesi karakterin boyuna ölçeklendi, MetaHuman topolojisine sarıldı, A-poza geri alındı ve yumuşatıldı. Aynı ölçümler her aşamada tekrarlandı (kaynak kendi pozunda → sarma → A-poza alma → bitirme) ve ilk bozulan aşama bulundu.

![AV6 aşama analizi](media/av6_stage_attribution.png)

| Senin gözlemin | İlk bozulan aşama | Ölçüm |
|---|---|---|
| Omuz yuvarlaklığı kaybolmuş; boyun–omuz–kol düz ve eğimli; koltuk altı kaynaşmış; üst sırt geniş, V | **A-poza geri alma.** Kolu 17° kaldırmak için kemik ağırlıklı ters dönüşüm (ters LBS) kullandım. Kaynak ve kaynak pozundaki sarma düzgündü. | Koltuk altında gövde genişliği 27,7 → 30,0 cm (B127: 26,7) |
| Gövde ve pelvis uzamış, bacaklar kısa | **Kaynak seçimi + tek tip ölçekleme.** Kaynağın dikey ritmi karakterinkinden farklıydı ve aynen taşındı. | Omuz üstü–kasık 57 → 63 cm; kasık boyun 0,496'sından 0,465'ine indi |
| Göğüs aşağıda | Kaynak | Göğüs ucu 3 cm daha aşağıda |
| Kalça yan profili dengesiz | Kaynak (belirgin bel çukuru) | Kalça çıkıntısı 6 → 9 cm |
| Yüzey fazla yumuşak, göbek deliği kaybolmuş | **Bitirme** (genel yumuşatma, karın yumuşatma) | Göbek deliği derinliği 0,48 → 0,23 cm |

Bir hata da referans okumamdaydı: referansta kasık yüksekliğini şortun ağ dikişinden okumuştum. Kıyafet gerçek kasığın altında sarktığı için referansı olduğundan kısa bacaklı sandım; AV6'nın hedefi buna göre yanlış kuruldu. Sarma işleminin kendisi sorun değildi (ortalama yüzey sapması 0,05 cm).

## 2. AI Production Studio: ne kuruldu

Studio yeni bir program değil; mevcut Claude + Codex ortak skill mimarisine eklenen dört skill, küçük araç betikleri ve bir çalışma döngüsü.

| Rol | Sahibi |
|---|---|
| Giriş, döngü, araç kaydı, model/ajan yönlendirme, erişim ve maliyet kuralları | `sphirus-ai-production-studio` (yeni) |
| Görü ölçümü (silüet, parça ayrımı, iskelet noktaları, derinlik, normal) | `sphirus-computer-vision` (yeni) + `Tools/Studio/` |
| Anatomik master üretimi, aşama analizi, başarısızlık nedenleri | `sphirus-human-reconstruction` (yeni) + `Tools/Anatomy_V7/` |
| Üretimden bağımsız görsel inceleme | `sphirus-character-visual-qa` (yeni) |
| Referans yetkisi, sanat yönü, bilgi kaydı | mevcut skill'ler (`sphirus-reference-review`, `character-*-art-direction`, `sphirus-knowledge-memory`) |

İstenen dokuz addan beşi ayrı skill yapılmadı, çünkü sahipleri zaten vardı; eşleme `sphirus-ai-production-studio/references/role-map.md` içinde. Ortak skill sayısı 102 → 106; Claude sarmalayıcıları üretildi ve doğrulandı (hata yok). Codex tarafında keşif testi çalıştırılmadı (Codex uygulamasını başlatıyor); kanonik dosyalar Codex'in okuduğu `.agents/skills` altında.

### Araçların gerçek durumu (bugün denetlendi)

| Araç | Durum |
|---|---|
| Blender 5.3 (başsız) + sarma/üretim/render betikleri | Çalışıyor, bu çalışmada kullanıldı |
| Blender Studio Human Base Meshes 1.4.1 (CC0) | İndirildi, anatomik kaynak olarak kullanıldı |
| RealismLab (UE 5.9 laboratuvarı) | Çalışıyor; AV7 kurulumu ve çekimleri sürüyor (bkz. 6) |
| Yerel görü yığını: MediaPipe 1.3 (iskelet noktaları + parça ayrımı), SAM 2.1, Depth Anything 3 Metric-Large, MoGe-2 normal | **Çalışıyor**, 18 görüntüde kullanıldı (6 referans figürü, 12 aday görüntüsü). En yüksek VRAM 3,3 GB; disk 8 GB. Hepsi Apache-2.0 / MIT, erişim kapısı yok |
| ComfyUI 0.43 + StableGen (RealVisXL, ControlNet, IP-Adapter) | Kurulu, sunucu kapalı; bu çalışmada kullanılmadı |
| SAM 3 / SAM 3.1, SAM 3D Body | **Erişim gerekli:** Hugging Face'te kapılı, senin hesabınla kabul + token |
| GPT Image, fal.ai | **Anahtar + bütçe gerekli;** çağrılmadı |
| TRELLIS.2, Hunyuan3D 2.1, SAM 3D Objects | Bu makinede çalışmaz (21–32 GB VRAM; makinede 8 GB) ve insan anatomisi için güvenilir temel değil |
| Sapiens v1, DA3 Large/Giant, SMPL tabanlı gövde kestiriciler, DUSt3R/MASt3R | Ticari kullanıma kapalı: reddedildi |
| Unreal MCP, CoPilot, Nwiro, Blender MCP | Kurulu, editörler kapalı olduğu için bugün doğrulanmadı; iki `.mcp.json` birbirini tutmuyor |
| Mesh Data Transfer, FlexForge | Yalnızca kaynak kodu var, kurulu değil; FlexForge sarma aracı değil |
| "TERZI" | Yerelde bulunamadı |

### The Last Lantern'dan alınanlar
Asıl yöntem `PROMPT.md` içinde değil, deponun `tools/` betiklerinde: her üretim adımı küçük bir betik + JSON iş tanımı, tek bir ana konsept sayfası bütün görsellerin kaynağı, ortak stil eki, var olan çıktı yeniden üretilmiyor. Bunlar Studio kuralı oldu (her AV7 adayı bir yapılandırma dosyasından yeniden üretilebiliyor). O projede maliyet takibi ve bağımsız inceleme yoktu; ikisini biz ekledik.

## 3. Yeni üretim yöntemi (AV7)

Kök nedenlerden çıkan kurallar:
1. Karakterin kendi çerçevesi korunur: iskelet, boy, uzuv uzunlukları, A-poz omuzları.
2. Büyük form (primary) tek ve kesintisiz bir alan olarak verilir: yer işareti seviyelerinde açık tasarım hedefleri (yükseklik, yarı genişlik, ön/arka hat), güvenilir bölge + sıfır çapaları + aradaki harmonik geçiş. Maske geçişi yok.
3. İkincil formlar (sırt, böğür, karın, pelvis, kalça) anatomik kaynaktan, poza bağlı olmayan yerel bir ayrıntı katmanı olarak taşınır. Genel yumuşatma yok.
4. Doku işaretleri geometrinin parçasıdır: cilt dokusundaki areola, gövde köşe noktaları 22869 / 26672'dedir; göğüs tepe noktası buraya oturtulur.
5. Boyun halkası çevresi birebir B127 kalır (yaka başın mesh'ine ait).

## 4. AV7 adayları ve bağımsız inceleme

Üretimi yapan ile görseli değerlendiren ayrıldı: inceleme, üretimi görmemiş ayrı bir ajana, yalnızca referanslar, senin bütün eleştiri listelerin ve görüntülerle yaptırıldı.

| Geçiş | Aday | Bağımsız incelemenin hükmü |
|---|---|---|
| 1 | AV7_B5 | "B127 silüeti + yeniden oturtulmuş göğüsler + gürültülü ayrıntı katmanı." Karın düzelmiş; ama üst göğüste yatay basamak, maske dikişleri, göğüs oturuşu yanlış, göğüs kafesi–bel–pelvis değişmemiş. **Gösterilmez.** |
| 2 | AV7_D1 | Basamak gitti, kalça açılımı düzeldi; göğüsler bozuldu (benim hatam: eski çıkıntıyı yanlış yerde temizleyip ikinci bir uç ekledim). **Gösterilmez.** |
| 3 | AV7_D2 | "Şimdiye kadarki en iyi aday temel; gövde dış hattı düzeltilmiş B127." Göğüs kafesi daralması ve yüksek bel **başarıldı**, aşırıya kaçmadı; karın ve bel **iyi**. Göğüsler B127'nin kendi şekliydi. |
| 4 | AV7_D3 | **Senin eleştirilerinden sonra.** Bel yanı geçişi: **iyileşti, çözüme yakın** (daha fazla yuvarlatılmamalı). "Sarkık, sönük, uç yok": **şekil olarak çözüldü**; yandan profil şimdiye kadarki en doğal hâl. Ama önden yeni yüzey kusurları (üst göğüste V oluklar, uç çevresinde çizgiler) ve araları hâlâ açık. **Göstermeden önce düzelt.** |
| 5 | AV7_D4 | D3'ün düzeltmesi (geniş geçiş, yüzey temizliği, yakın göğüsler). **Sen eledin:** "göğüs üstünde garip yüzeyler var, yandan da formu ezik duruyor." Neden: kaynak göğsünü bu bölgedeki seyrek ağa taşımak köşe noktalarını gerdi (kenar oranı 0,44–2,0), temizleme de formu bastırdı. |
| 6–7 | **AV7_D6** | Yöntem değişti: üretim gövdesinin kendi temiz ağı korundu; form yalnızca geniş ve yumuşak alanlarla verildi (alt kıvrımı yumuşatma, kütleyi yukarı alma, üst kutbu doldurma, uç). Kendi kontrolümde üst göğüs temiz, yandan profil dolu ve kesintisiz. **Bağımsız incelemeden geçmedi.** |

Göğüs için iki ara deneme de elendi: kaynak göğsünü zar (membran) tabanı üzerinde "yama" olarak taşımak önce kutu biçimli dikiş, sonra "göğse yapıştırılmış top" görüntüsü verdi. Çalışan yöntem, göğsü ikincil formlarla aynı mekanizmayla, yalnızca bir ölçek büyüğünde taşımak oldu: düzgün bir göğüs duvarı üzerinde "göğüs ölçeğinde ayrıntı".

![Gövde konturu](media/outline_front_torso.png)

![Gövde dış hattı ve yan profil](media/torso_contour_overlay.png)

| Ölçüm | B127 | AV5_D | AV6_M2 | AV7_D4 | AV7_D6 |
|---|---|---|---|---|---|
| Koltuk altında gövde genişliği (cm) | 26,7 | 24,8 | 30,0 | 25,7 | 25,7 |
| Bel genişliği (cm) | 23,7 | 22,3 | 22,9 | 22,7 | 22,7 |
| En dar bel seviyesi (cm) | 113,0 | 114,5 | 112,0 | 117,0 | 117,0 |
| Kalça genişliği (cm) | 36,5 | 36,4 | 34,5 | 36,5 | 36,5 |
| Koltuk altı / bel oranı | 1,13 | 1,11 | 1,31 | 1,13 | 1,13 |
| Kasık yüksekliği (cm; boy 174,3) | 86,5 | 85,0 | 81,5 | 86,5 | 86,5 |
| Göğüs ucu yüksekliği (cm) | 128,8 | 129,4 | 125,2 | 128,8 | 129,2 |
| Göğüs ucunun orta hatta uzaklığı (cm) | 6,30 | 6,90 | 7,60 | 5,70 | 6,50 |
| Göğüs çıkıntısı (cm) | 2,20 | 4,50 | 2,60 | 3,10 | 3,70 |
| Arkadan görünen yan göğüs taşması (cm) | 0,04 | -0,04 | -0,16 | 0,58 | 0,00 |
| Kalçanın bel çukuruna göre çıkıntısı (cm) | 6,10 | 6,50 | 9,00 | 6,50 | 6,50 |
| Göbek deliği derinliği (cm) | 0,48 | 0,61 | 0,23 | 0,39 | 0,39 |

![Ölçümler](media/key_metrics.png)

### AV7 görüntülerine verdiğin eleştiriler ve son durum (AV7_D6)
| Eleştirin | Yapılan | Durum |
|---|---|---|
| Kalça üstünden bel yanına geçiş sert | 99–119 cm bandında büyük form her yönden yumuşatıldı, kaynak heykelin iliak hattı ayrıntısı azaltıldı, dış hat yuvarlatıldı | Bağımsız inceleme (D3): iyileşti, çözüme yakın |
| Göğüslerin önden ve yandan formu bozuk, birbirinden ayrık; sonra: üstünde garip yüzeyler, yandan ezik | Kaynak heykelin göğsünü taşıma denemeleri (D3, D4) elendi. D6: gövdenin kendi ağı, geniş yumuşak alanlarla biçimlendirme; uçlar orta hatta 6,5 cm, arada doğal bir vadi | D6 incelenmedi; kendi kontrolümde yüzey temiz, yan profil kesintisiz |
| Sarkık ve sönük, uç çıkıntısı yok | D6: tepe 128,8 → 129,2 cm; çıkıntı 2,2 → 3,7 cm; uç çıkıntısı 0,5 cm, cilt dokusundaki areola noktasının (gövde köşeleri 22869 / 26672) tam üstünde | Yöntem D3'te incelemeden geçti ("şekil olarak çözüldü"); D6'nın ölçüleri daha dolgun, incelenmedi |

### Önceki eleştiri listelerinin durumu (bağımsız inceleme)
- **AV6 listesi:** omuz yuvarlaklığı, boyun–omuz eğimi, sırt genişliği, V sırt, kalça dengesi, bacak uzunluğu, göbek deliği: **giderildi** (B127 çerçevesine dönüldüğü için). Koltuk altı kaynaşması, bel ilişkisi, uzamış gövde/pelvis, manken yumuşaklığı: **iyileşti**.
- **B127 listesi:** karın çıkıntısı **giderildi**; önden kolların yanında görünen sırt, dış kontur, bel–kalça geçişi **iyileşti**; omuz formu, kollar, düz ve uzun üst sırt **değişmedi**.

### AV7_D6'da bilinen kusurlar ve doğrulanmayanlar
- Göğüs bölgesinde köşe noktaları göğüs duvarı boyunca kaydırıldı; B127'ye göre kenar uzunluğu oranı 0,38–2,16. Aynı türden kaydırma D4'te Unreal'da gerçek ciltle kontrol edildi: areola iki yanda da tepe noktasında, bu çözünürlükte gözle görülür bulaşma yok. **D6 için aynı kontrol henüz yapılmadı.**
- Çıkıntı 3,7 cm ile B127'nin 2,2 cm'sinden belirgin biçimde fazla; "genel hacmi gereksiz değiştirme" sınırına yakın. Tek ayarla (`inflate_cm`) azaltılabilir.
- Kürek kemikleri okunmuyor, üst sırt düz ve uzun; köprücük kemikleri ve deltoid ayrımı zayıf; kollar B127 ile aynı.
- Boyun tabanı halkası ve omuz–göğüs gölge dikişleri ortak tabandan (B127) geliyor.
- Yandan görünümde gövde B127 ile pratikte aynı (göğüs dışında).
- Kasıkta 4 küçük üçgen B127 normaline göre ters; onarılamadı.

**Bağımsız incelemenin yöntem hükmü:** Dış hat şekillendirme ve ayrıntı aktarma kemik işaretleri ve kas yapısı üretmiyor. Kürek kemikleri, üst sırt, köprücük, deltoid ve kol formu için bir insan heykeltıraş ya da elle oturtulmuş, heykel kalitesinde bir anatomik kaynak gerekiyor. Bu yöntemle daha fazla tur atmak bu bölgeleri çözmeyecek.

## 5. Referans analizi (görü araçları, gerçek kullanım)

Aynı araçlar hem onaylı referans figürlerinde hem aday görüntülerinde çalıştırıldı; karşılaştırma dedektörden dedektöre yapıldı. Uzunluk oranlarında dedektör gürültüsü %2–4; daha küçük farklar anlamlı değil. Referans görselleri bu depoya konmadı.

| Ölçü (iskelet noktalarından, boya oranla) | Referans | B127 | AV6 | AV7 (ilk aday) |
|---|---|---|---|---|
| Bacak (kalça–ayak bileği) | 0,463 | 0,463 | 0,457 | 0,464 |
| Gövde (omuz–kalça) | 0,275 ± 0,01 | 0,287 | 0,285 | 0,278 |
| Gövde / bacak | 0,593 | 0,620 | 0,624 | 0,599 |
| Omuz / kalça nokta genişliği (ön) | 1,57 | 1,61 | 1,76 | 1,57 |

- **"AV6'da gövde uzun, bacak kısa" algın ölçümle örtüşüyor:** AV6'da gövde/bacak referanstan %5 fazla; omuz/kalça oranı %10–12 fazla (geniş omuz, dar kalça).
- Referansın bacak oranı B127 ile aynı; yani B127'nin çerçevesini korumak doğruydu. B127'nin gövdesi referanstan yaklaşık %4 uzun okunuyor; bu, gürültü sınırında.
- Referans sayfasının dört görünümü birbiriyle tutarlı değil: omuz yüksekliği, bacak oranı ve kalça yüksekliği uyuşuyor; gövde uzunluğu (%7,7), omuz/kalça oranı (%8,9) ve baş sayısı (%16,5) uyuşmuyor. Bu ölçüler nokta değil aralık olarak kullanılmalı.
- Adayların kolları referansa göre yaklaşık %12 kısa okunuyor (ön kol %20). Bunun bir kısmı kil görüntüde el bileği noktasının yanlış yerleşmesi olabilir; 3B'de doğrulanmadı.
- Sınırlar: SAM 2.1 arka plana taşıyor ve yüz/boyunda delik bırakıyor (iskelet noktası zarfıyla düzeltildi); kıyafetli yan görünümde derinlik ve normal haritaları kumaşı gösteriyor, bel çukuru gibi anatomiyi vermiyor.

## 6. Unreal aktarımı ve tam karakter görüntüleri

Laboratuvarda (RealismLab, UE 5.9) yapılanlar; oyun projesine hiçbir şey yazılmadı:
- **Kurulum:** AV7 adayları iskelet mesh'i olarak kuruldu (B1, A1, D2, D3, D4). Geri okuma: 30.455 köşe aynı sırada, üçgenler ve UV aynı, örneklenen ağırlıklar 3046/3046 eşit, 342 kemik aynı. Her adayda B127 normaline göre 4 ters üçgen var (aday dosyasından geliyor).
- **Düzeltici kemikler:** gövdenin post-process animasyonu yalnızca mesh DNA verisini taşıyorsa çalışıyor. Bu yüzden adaylar oyun gövdesinden türetilen ikiz mesh'lerle kuruldu; 28–29 düzeltici kemik hareket ediyor (ör. üst kol dış kemiği 2,4 cm / 10°). AV7'de eklemler B127 ile aynı olduğu için bu geçerli.
- **Rahat nötr duruş:** yeni bir animasyon varlığı (342 kemiğin hepsi anahtarlı). Üst kol dikeyden 11,5°, dirsek 12°, ayak bilekleri arası 15,8 cm, diz 2°, baş düz. Laboratuvar idle'ındaki geniş, dizleri bükük, öne eğik duruşun yerine bu kullanıldı.
- **Sade inceleme kıyafeti:** gövdenin kendi yüzeyinden kesilen kısa üst ve şort. Kusurları: yüzeyi kaydırılan adaylarda yaka çentikli ve arka etek dalgalı; materyal varlığa kaydedilemedi, çekimde bileşen üzerinden veriliyor.
- **Gerçek ciltle göğüs kontrolü (D4, yalnızca yerelde):** areola iki yanda da tepe noktasında; bu çözünürlükte bulaşma görünmüyor.
- **Oyun kıyafeti (D2 üzerinde):** yeniden oturtulan üstte yaka altında yarık ve delikler var; pantolondaki küçük arka delikler B127'de de var.

![Unreal, rahat duruş, inceleme kıyafeti: B127 | AV7_D4](media/ue_relaxed_review_b127_vs_av7_d4.jpg)

Görüntü AV7_D4'e ait (D6'dan farkı yalnızca göğüs yüzeyi). Koyu pozlanmış; üstün yakasındaki çentik inceleme kıyafetinin kusuru, gövdenin değil. Saç rengi yaklaşık (oyundaki saç materyali laboratuvarda yok).

**Yapılmadı:** gerçek oyun kamerası, ev ve orman sahnesi; AV7_D6'nın Unreal kurulumu. LOD1–3 hâlâ B127 şeklinde; fizik varlığı yeniden oturtulmadı; kıyafetler yeni yüzeye göre temiz biçimde üretilmedi.

## 7. Elenen yöntemler
- Ters LBS ile bir heykeli rig pozuna taşımak (AV6): omuzları ve koltuk altını bozuyor.
- Anatomik kaynağı tek tip ölçekleyip bütün olarak kullanmak (AV6): oranları kaynağınkine çeviriyor.
- İki farklı büyük şekli maskelerle karıştırmak (AV7 geçiş 1): basamak ve dikiş bırakıyor.
- Görüntüden 3B üreten genel modeller: bu donanımda çalışmıyor, anatomik temel olarak güvenilir değil.
- Genel yüzey yumuşatma: anatomik işaretleri siliyor.
- Dokuzlu paralel ajan kullanımı: 5 saatlik kullanım limitini bitirdi, yedi ajan yarıda düştü. Kural: aynı anda en çok üç ajan, mekanik iş daha ucuz modele.

## 8. Çözülmeyenler
1. Üst gövde anatomisi (kürek kemikleri, üst sırt, köprücük, deltoid) ve kol formu.
2. Yandan görünümde iyileşme yok.
3. Göğüs ucu–doku uyumunun gerçek materyalle doğrulanması; göğüs altı kıvrımındaki kırışıklıklar.
4. Baş–boyun–omuz bütünleşmesi: yaka başın mesh'ine ait; bu çalışmada dokunulmadı.
5. Gerçek oyun kamerası, ev/orman görüntüleri; LOD, fizik, morph ve kıyafetlerin yeniden üretimi.
6. Düzenlenebilir Blender master'ı hazır (`Saved/AnatomyV7/master/AV7_master.blend`, yalnızca yerelde): B127 = Basis, AV7_D6'nın büyük formu ve son hâli ayrı shape key; ama içinde elle yapılmış bir heykel çalışması yok.

## 9. Senden gerekenler
| İhtiyaç | Ne yapman gerekiyor |
|---|---|
| SAM 3 / SAM 3.1 | Hugging Face hesabıyla `facebook/sam3` kapısını kabul et, okuma token'ı oluştur, `hf auth login` çalıştır (ücretsiz) |
| SAM 3D Body | `facebook/sam-3d-body-dinov3` kapısını kabul et (ücretsiz; şekil kestirimi zayıf, oran için) |
| GPT Image / fal.ai | Anahtar + ön ödemeli kredi + parti başına bütçe sınırı. Yaklaşık 0,05–0,21 USD / 1024 px görsel. Referanslarını yüklememe ayrıca izin vermen gerekir |
| Üst gövde anatomisi | Karar: bir karakter sanatçısının Blender master'ı üzerinde elle sculpt yapması, ya da daha uygun bir heykel kaynağının elle oturtulması |

## 10. Studio kullanım ve bakım
- Giriş: `sphirus-ai-production-studio`. Döngü: referans → önceki adayın aşama analizi → yöntem → üretim → standart inceleme seti → bağımsız inceleme → düzelt ya da yöntemi değiştir (aynı yöntemde üç tur ilerleme yoksa dur) → Unreal → oyun kamerası → kayıt.
- Aday üretimi: `Tools/Anatomy_V7/av7_build2.py <yapılandırma.json>`; ölçüm `av7_measure.py`; grafik `av7_figures.py`, `av7_silhouettes.py`; aşama analizi `av7_rootcause.py`.
- Model eklemeden önce: kodun **ve** ağırlıkların lisansı ticari kullanıma uygun olmalı; `Tools/Studio/models.json` tek doğruluk kaynağı.
- Blender betikleri `read_factory_settings` çağırmamalı (kullanıcının eklenti paketlerini siliyor; normal açılışta geri geliyor).
- Öğrenilenler `Docs/AgentKnowledge/lessons-inbox.md` içine 10 kayıt olarak yazıldı; varlık kaydı ve değişiklik günlüğü güncellendi.
