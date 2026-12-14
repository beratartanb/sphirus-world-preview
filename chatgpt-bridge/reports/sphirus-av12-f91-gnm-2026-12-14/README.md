# SPHIRUS · F91 / T91 / H86 · 14 Aralık 2026

![Unreal 5.9 sağ çapraz F88 ve F91](oyun-acisi.png)
![UE 5.9 ev sahnesi, F88 solda ve F91 sağda](oyun-yanak.png)
![Ana portre, gözlere hizalı bindirme ve F91](oyun-bindirme.png)
![F88 ve F91 cephe](oyun-kas.png)

**REVIEW_REQUIRED** · F91’de dudak hizasındaki dış çıkıntı geriledi. Yanakta yatay oyuk yerine elmacıktan aşağı inen daha geniş bir geçiş var. Burun yanı yumuşadı. Burun ucunun şekli, üst dudak yayı ve göz çevresi hâlâ ana portreden farklı. Üretim karakteri değişmedi. Geri dönüş noktaları F88 ve F80.

[Mimik](face.mp4) · [Baş ve boyun dönüşü](turn.mp4) · [Omuz kamerasında yürüyüş](walk.mp4) · [Mesafe kontrolü](lod.mp4)

## İşaretli bölgeler

![İşaretli açı F89 ve F91](ters-yanak.png)
[UE diğer açı](oyun-ters.png)

![İşaretli açının kil kontrolü](yanak-kil.png)
![Orijinal ana portre, F89 ve F91](ucgen.png)

F89 ve F90 Blender denemeleriydi. Son oyun karşılaştırması F88 ile yapıldı. Üçlülerin solunda 01 ana portresi var. Ters açıda ve cephede yalnız iki modelin kamerası eşittir.

| Bölge | Neden | F91 kaynak düzenlemesi | Aynı açıdaki fark | Unreal | Sınır |
|---|---|---|---|---|---|
| Dudak yanındaki çıkıntı | F89’da yanak ortasındaki çukurun altında yüz tekrar dışarı dönüyordu | Ağız yanındaki genişletmeyi azalttım ve dış hattı geriye aldım | [Kil görünümünde](yanak-kil.png) daha sürekli siluet | [Sol](left.png) ve [sağ](right.png) | F89 oyun paketi yok |
| Yanağın yatay oluğu | Dar bir alanda üst üste binen içeri çekme ve alttan dolgu | Derin oluğu çıkarıp geniş, eğimli tek geçiş oluşturdum | [Önden](on-yanak.png) ve [kil](ucgen-kil.png) görünümünde gölge hafifledi | [Cephe](front.png) ve [çapraz](quarter.png) | Işık yönüne göre doğal gölge sürer |
| Burun yanı | Burun yan duvarı ile iç yanak arasındaki seviye farkı | İç göz köşesinin altından yanağa yayılan hacim | [Dolgu ışığında](dolgu.png) daha yumuşak geçiş | [Ters açı](reverse.png) ve [profil](profile.png) | Profil çıkarımsal |
| Elmacık ve alt yanak | F89 çapraz oyuk elmacığı sıkıştırdı | Üstü geniş ve aşağıda daralan yumuşak hacim, çene köşesine yakın dolgunluk | [F90 ve F91](gecis.png) | [Gülümseme](expression04.png) ve [açılma](oyun-expression06.png) | Kontrollü mimik |
| Göz altı ve ağız | Kısa ve derin katlar | Daha geniş ve sığ geçiş, dudak altı kavisi | Göz ve ağız altı yumuşadı | [Kapanma](kas-kapali.png), [bakış](expression02.png) ve [ifade](oyun-expression01.png) | Bütün konuşma sesleri doğrulanmadı |

![Ana portre, Blender F88 ve F91](kas-yanak.png)
![Kil F88 ve F91](f88-f91.png)
![Küçük orijinal cephe ve UE F88 ile F91](asamalar.png)

Blender LOD0, aynı sağ çapraz ortografik kamera. Yatay kesitlerde üçgen kenarlarının en dış noktasını 0,5 mm aralıklarla ölçtüm. Dudak hizasında (model Z 155,5 cm) F91 silueti F89’a göre 3,17 mm geride. 158,2 cm’den 155,25 cm’ye inerken dış hattın bir önceki en dar seviyeden tekrar dışarı taşması F89’da 2,01 mm, F90’da 0,79 mm, F91’de 0 mm. Bu ölçüm yalnız o kameradaki siluete aittir. T91 ve T88 temel renk dosyalarının SHA-256 değerleri aynı. F88’in kaşlarının iç uçları korundu.

[Normal kapalı](normal-kapali.png) · [Blender cephe](cephe.png) · [Göz aralığına göre ölçek](oran.png) · [Hece örneği](expression10.png)

## Kaynak ve referans

01 orijinalinin sağ üstünden kayıpsız 430 × 692 panel kullanıldı. Küçük cephe yalnız kontrol içindir. Üretilmiş 02 ve 03 başlangıç çözümüne katılmadı. Blender 5.3.0, LOD0 ve sabit kamera kullanıldı. Gözler gri vekil. Oyun çekimlerinde aynı ev sahnesi ve kamera rotası kullanıldı. Bekleme anı ve mimiklerdeki ışık farklı olabilir.

[Ham GNM81](ilk.png) · [Kil F80 ve F91](kil.png) · [Cilt F80 ve F91](f80-f91.png) · [İşaretler](noktalar.png) · [Blender bindirmesi](bindirme.png)

Blender cilt görüntüsünde göz merkezleri arası uzaklığa bölünmüş nokta hatası F88 → F91 için çenede 0,0662 → 0,0728 ve ağızda 0,0352 → 0,0307. Çenenin nokta hatası arttı. Bu ölçüm kaş, burun ve gözlerde şekil aynıyken de değişebiliyor. UE çapraz açısında F88 → F91 çene hatası 0,1327 → 0,1351 ve ağız 0,0994 → 0,1086. Otomatik noktalar dudak yanındaki dış konturu doğrudan ölçmüyor. Oyun kamerasında poz ve perspektif orijinalle tam eşleşmiyor. Ters açıdaki F91 karesi göz kırpmaya denk geldi. Kontrollü kapama örneğinde eski iki koyu noktayı görmedim. Gülümseme ve çene açılmasında kontur kopmadı. Otomatik baş LOD geçişinde 0 ve 1 gözlendi. Mesafe kesitinde 866 ms, yürüyüşte 2,51 sn kayıt boşluğu ve sahnede bellek bütçesi uyarısı var. Yürüyüş 30 kare/sn koşulunu karşılamıyor.

[UE F80 → F91 önden](oyun-front.png) · [çapraz](oyun-quarter.png) · [sol](oyun-left.png) · [sağ](oyun-right.png)

Önceki karşılaştırmalar ayrı tutuldu. [F80](UE80on01.png), [F82](ara.png), [F84](ara84.png), [F86](asama86.png), [ilk oran kontrolü](f82-oran.png) ve [üst baş](ust-bas.png). H86 ana ve serbest saç grupları korundu, kaş, kirpik ve iki saç grubu F91’e yeniden bağlandı. H86 saç tasarımı değiştirilmedi. Güneşte tutamlardaki sarı yansıma sürüyor. [İlk saç](ilk-sac.png), [ara renk](ara-sac.png), [şakak öncesi](sakak-once.png) ve [sonrası](sakak-sonra.png) eski sürümlere aittir.

## Gerçek oyun ve yeniden açılış

UE 5.9 CL61469031 • L_GR_SphirusHouse • 1152 × 720 • ayrı -game süreci • sessiz. Mimik kontrolünde ARKit eşleme klibine kontrollü eğriler verildi. Normal yüz AnimBP’sindeki doğal davranışın tamamı bu şekilde sınanamaz. Yürüyüşte üst %65 kadraj. MP4 dosyalarında kaynak zamanları korundu. 

| Kayıt | Kaynak kare | Süre (sn) | Ortalama kare/sn | 33,3 ms üstü aralık | Birebir tekrar |
|---|---:|---:|---:|---:|---:|
| Mimik | 178 | 5,42 | 32,66 | 9 | 0 |
| Dönüş | 160 | 4,97 | 31,99 | 34 | 0 |
| Yürüyüş | 155 | 7,02 | 21,95 | 9 | 0 |
| Mesafe | 241 | 7,63 | 31,43 | 10 | 0 |

Mesafe kesiti hızlı titreşimi dışlamaz. Oyun uyarıları ham kayıtta bırakıldı.

[120](auto120.png) · [660](auto660.png) · [990](auto990.png) · [1450](auto1450.png) cm mesafe örnekleri. Otomatik mesafe örneklerinde baş düzeyleri sırasıyla 0, 0, 0, 1, 1, 0, 0. Elle seçilen düzeyler ayrı sınandı. 6–11,7 saniye yürüyüş penceresinde kare p50 / p95 ve GPU p50 / p95 değerleri milisaniye cinsinden aşağıda. Baş, göz ve saç birlikte değiştiği için fark tek başına saç maliyeti olarak yorumlanamaz.

* F80Game kare 25,58 / 30,31, GPU 24,83 / 25,79
* F91Game kare 27,65 / 31,38, GPU 26,31 / 28,38


Test başlatıcısı proje altında `Saved/AgentHandoff/Anatomy/AV12_A70/Play-A70-F91-H86-T91.cmd`. Editör boşken çalıştırın. Test GameMode `BP_GM_F91_Test_H86`, Pawn `BP_F91_Test_H86`, baş `SKM_F91_Head`, gövde `SKM_A70_Body`, cilt `MI_T91_Head`. Aday paketleri `/Game/Sphirus/Anatomy/AV12_A70/` altında. Özel test açılışında BpGeneratorUltimate kapalı. Ortak FromSlide ve ToSlide üzerinde Break Simulation Tick Params düğümündeki Moving Comps hatası Claude’a ait. Varsayılan başlangıcın düzeldiği iddia edilmiyor.

## Kaynak ve aktarım

MetaHumanMaker v0.347.0 preview, dfd4c40106af565da249275ff9425d5879c4e997, yayımlanmış eklenti ZIP’i. Blender Python ile cm.fit_photo, durum takibi, cm.apply_photo_fit ve dosyayı yeniden açma. Ayrı Python 3.12.16 worker. Google GNM v3, google/gnm-v3 afc26f4d4708f14e66ab9dcb22f6a2ad9678ff3a, gnm_head.npz SHA-256 61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb. Maker özgün kodu MIT, GNM Apache 2.0, diğer bağımlılık ve MetaHuman hakları kendi koşullarında kalır.

Bridge 0.30.0 kaynak koddan UE 5.9 için derlendi. inspect_geometry_bounds ile okuma yapıldı. Seçili yüzey aktarımı projedeki A70Read üzerinden mevcut MetaHuman ağına uygulandı. GNM ve MetaHuman indeksleri birbirine eşit varsayılmadı. Yalnız cilt bileşeninde yerel düzlem hedefi, yumuşak ağırlıklı yüzey düzeltmesi ve türevle normal/tanjant aktarımı kullanıldı. F80 göz küresi, diş, iskelet, UV ve SKM_AV11d_Head_DNA korundu. Yeni DNA üretilmedi. Yeniden açılışta 179 aday klasörü paketinin özeti değişmedi. LOD0–3 için yönlü üçgen ve konum bazlı ağırlık farkı sıfır. LOD0 kaynak UV ve indeks dizileri aynı. Boyun sınırında 98 yerel hareket örneğinde açılma çıkmadı. Bu tekrar oynatım, canlı göz ve ağız kabulü sağlamaz. Saçın kaynak denetiminde köke yakın ilk iki parça hariç serbest tellerde kesişme bulunmadı.

Düzenlenebilir yerel dosyalar başlatıcı ile aynı klasörde. `F81/Maker81.blend`, `F81/gnm-fit.json`, `A70_F91_layers.blend`, `shape91.py`, `brows91.py`, `bake91.py`, `Hair/Brow91.blend`, `T91_BaseColor.png`, `Hair/Both86_editable.blend` (iki grubun kılavuzları), `Hair/Both86_export.blend` (ana), `Hair/H86_export.blend` (serbest), `Hair/hair86_main.abc`, `Hair/hair86_loose.abc` ve sürümlü devir kayıtları. Özel proje ve lisanslı kaynaklar bu yayına dahil edilmedi.