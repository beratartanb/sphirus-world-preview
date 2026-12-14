# SPHIRUS · F146 / T146 · Son yüz modeli

**14 Aralık 2026 · FINAL_SELECTED** — Kullanıcı F146’yı son yüz modeli olarak seçti. F146 başı ve T146 yüz malzemesi, A104 beden ve H104 saçla kaydedildi. Geri dönüş noktası F119.

Editör boşken proje kökünden `Tools/Play-Final-Face.cmd` çalıştırıldığında ev sahnesi `BP_F146_Test_H104` ile açılır. Seçim kaydı `Saved/AgentHandoff/Anatomy/AV12_A70/FINAL_FACE.json` ve `face_handoff.json` içinde. Üretim GameMode’u, ortak hareket paketleri ve kıyafet çalışması değişmedi.

![İşaretli açıya göre Blender yakın planı, solda F144 ve sağda F146](Inspect146.png)

![F146, ev sahnesi, Unreal yakın inceleme açısı](F146_quarter.png)

[Önden oyun görüntüsü](F146_front.png) · Üst dudak tepeleri oyun ışığında daha keskin. Alt dudak altında koyu bir gölge var. Gözler ana portreye göre daha açık, saç çizgisi ve şakaklarda parlaklık değişiyor.

![Unreal nötr yüz, solda F142 ve sağda F146](Delta146_expression00.png)

![Orijinal ana portre, Blender F144 ve F146](CompareStep146_master.png)

![Ön görünüş, Blender F144 ve F146](Contour146_front.png)

**Teknik doğrulama · REVIEW_REQUIRED** — Yüz seçimi kesinleşti. Varsayılan proje açılışı ve birleşik karakterin hareket kontrolleri için aşağıdaki sınırlamalar sürüyor. Blender’da F144 ile F146, Unreal’da son kayıtlı F142 ile F146 karşılaştırıldı. F144 ve F145 için oyun paketi üretilmedi.

| Bölge | Kaynakta ne değişti? | Karşılaştırma |
|---|---|---|
| Burun ucu | F144'te iki yan nokta orta yüzeyden yaklaşık 3 mm daha öndeydi. F145’te aradaki çöküşü azalttım. F146’da merkezden kanatlara doğru daha yuvarlak bir geçiş verdim. | [F145 ara kontrolü](Close145_nasal.png) · [F144 ve F146](Close146_nasal.png) · [Sağ profil](FinalSide146.png) · [Sol profil](Reverse146.png) |
| Üst dudak | İki yandaki kabarıklığı azalttım. Bu bölgede 46 örneğin ortanca hareketi yaklaşık 0,69 mm geriye ve 0,41 mm aşağı. F144’te yukarı dönen temas çizgisini ve iki tepeyi korudum. | [Sol](Contour146_left.png) · [Sağ](Contour146_right.png) · [F142 → F144 dudak çizgisi](Contour144_front.png) |
| Alt dudak | Pembe alanın alt sınırını merkezde yaklaşık 1 mm yukarı taşıdım. Renk geçişini cilde yedirdim. Alt dudağın geometrisini korudum. | [Ön](Contour146_front.png) |
| Çene | Ucun iki yanında yaklaşık 0,8’er mm daraltma uyguladım. Öne uzanımı ve yüksekliği korudum. | [Ön](FinalBrow146_front.png) · [Sol](FinalBrow146_left.png) · [Sağ](FinalBrow146_right.png) · [Kil](JawClay146.png) |
| Şakak | F144’teki kaş köklerini korudum. Mavi çizgi kullanıcının önceki profil işareti. F142’den F144’e dokuz ortak kesitte ortanca düşey fark 14,03 pikselden 1,88 piksele indi. | [Kaş kıvrımı](Marked144_Brow.png) · [Profil](Close146_arc.png) |

## Referans ve sınırlar

[01 ana portre bindirmesi](OverlayStep146_master.png) · [01 cephe](CompareStep146_front.png) · [Cephe bindirmesi](OverlayStep146_front.png)

[01 ana açı](Dense146_P.png) · [01 küçük cephe](Dense146_F.png) · [02 yardımcı cephe](Dense146_G.png) · [03 sol](Dense146_QL.png) · [03 sağ](Dense146_QR.png) · [03 sol profil](Dense146_SL.png) · [03 sağ profil](Dense146_SR.png)

01 orijinal ana portre öncelikli. 02 ve 03 yapay yardımcı görseller, gerçek profil bilinmiyor. Gri gözler Blender biçim kontrolüne ait. Son işaretli görüntü F144 ana kamerasıyla 134 uyumlu nokta üzerinden eşlendi. Ana açıda 600 piksel kontrolünde F144 → F146 ortanca nokta sapması yanakta 3,12 → 2,92 px, burun ucunda 3,93 → 4,26 px, dudakta 9,33 → 9,57 px ve çenede 12,99 → 13,34 px. Otomatik tespit değişmeyen kaşta da oynuyor. Ana portrede ağız kenarları daha geniş ve çene alt sınırı daha yukarıda kalıyor. Tüm yüzde benzerlik artışı doğrulanmadı.

## Kayıt ve yeniden açılış

Blender 5.3’te `Saved/AgentHandoff/Anatomy/AV12_A70/Inspect146.blend` dosyasını açıp F12 ile yakın plan alınabilir. F146 görünür, F144 gizli. İki nesnenin görünüm ve render durumları birlikte değiştirilir. Dokular paketlendi. Düzenlenebilir şekiller aynı klasörde `A104_F146_layers.blend` içinde. İki dosya da yeniden açıldı. Yeni katmanlar Tip dome, Chin taper ve Upper lip blend. Kaynak doku ve üretim dosyaları T146_BaseColor.png, Pigment146.npz, Lip146.npz, planes146.py ve bake146.py.

Dört geometri seviyesinde F142'den okunan üçgen eşlemesiyle F144 → F146 karşılaştırmasında ters dönen üçgen, eş konumlu köşelerde ayrışma veya boyun sınırında kayma saptanmadı. Gerçek oyun kontrolleri aşağıda.

## Gerçek oyun kontrolleri · F146

![Üç çeyrek görünümü, Unreal F142 ve F146](Delta146_quarter.png)

[Sol](Delta146_left.png) · [Sağ](Delta146_right.png) · [Cephe](ComparePair146_front.png) · [Cephe işaretleri](OverlayPair146_front.png)

[Nötr](Delta146_expression00.png) · [Kapanış](Delta146_expression01.png) · [Bakışlar](Gaze146.png) · [Çene açık](Delta146_expression06.png) · [Karşı açı](reverse.png) · [Ev](idle.png) · [Tam boy](whole.png) · [Yakın](auto120.png) · [Uzak](auto990.png) · [Kayıtlardan kareler](filmreview146.png)

1152 × 720 piksel, normal oynatma hızı, kaydedilmiş kare zamanları. Kontrollü yüz dizisi ARKit klibine uygulanan test eğrileriyle kırpma, bakış, hafif gülümseme, dudak ve çene hareketini sınar. Doğal konuşma ve diş temasının tüm ifadelerde doğrulanması açık.

| Kayıt | Kare | Süre (sn) | Ort. kare/sn | En uzun aralık (ms) | Aynı içerikli kare sayısı |
|---|---:|---:|---:|---:|---:|
| [Yürüme](walk.mp4) | 163 | 9.92 | 16.3 | 5192.6 | 0 |
| [Dönüş](turn.mp4) | 149 | 4.98 | 29.7 | 67.0 | 0 |
| [Mesafe](lod.mp4) | 198 | 6.99 | 28.2 | 331.6 | 0 |
| [Mimik](face.mp4) | 171 | 5.44 | 31.3 | 36.2 | 0 |

Mesafeyle gözlenen LOD değerleri — Body 0/1, Head 0/1, HairMain2LOD 0/1/2/3, HairLoose2LOD 0/1/2/3, Eyebrows2LOD 0, Eyelashes2LOD 0/2.

Elle seçilen LOD değerleri — Body 1/2/3, Head 1/2/3, HairMain2LOD 0, HairLoose2LOD 0, Eyebrows2LOD 0, Eyelashes2LOD 0.

Yürüme kaydında 5,19 saniyelik bir boşluk var. 30 kare/sn altında kalan bölümler ve uzun aralıklar kısa süreli titreme ya da temas sorunlarını dışlamak için yetersiz. Yapay ara kare veya hızlandırma uygulanmadı.

## Yeniden açılış

UE 5.9 CL61469031 · sphirus_UE59/sphirus.uproject. Editör boşken `Saved/AgentHandoff/Anatomy/AV12_A70/Play-A104-F146-H104-T146.cmd` çalıştırılır. Aynı klasörde A104_F146_layers.blend, planes146.py, bake146.py, Hair/Brow146.blend ve devir kayıtları bulunur. MetaHumanMaker kamera kodu ve kayıtlı Google GNM çözümü kamera çalışmasında kullanıldı. Kaynak Blender 5.3'te yeniden açıldı.

`/Game/Sphirus/Anatomy/AV12_A70/` altında BP_GM_F146_Test_H104, BP_F146_Test_H104, SKM_F146_Head ve MI_T146_Head. A70Read ile baş dört seviyeye aktarıldı. F142 ile doğrudan karşılaştırmada dört LOD'un üçgen eşlemeleri, kemik yapısı ve ağırlık imzaları aynı kaldı. Kaynak ile motor yüzeyinin eşlenen köşeleri arasındaki en büyük aktarım farkı 0,00003 mm'nin altında. Bu değer fotoğraf eşleşmesini ölçmüyor. H104 saç köklerinin yakınında örneklenen yüzeyler ayrıca karşılaştırıldı. Hareketli tutam teması ayrı bir kontrol. SKM_AV11d_Head_DNA ve ABP_AV12_Face korundu. İki saç, kaş ve kirpik bağı F146 için kaydedildi. Yeniden açılıştan sonra kontrol edilen 458 paketin özeti değişmedi.

L_GR_SphirusHouse içinde iki ayrı oturumda inceleme kameraları kullanıldı. Küçük poz farkları var. Hareket girişi klavye otomasyonu. BpGeneratorUltimate testte kapalı. Kayıt aracı oyuncu başlatıcısında yok. Varsayılan açılış doğrulanmadı. FromSlide ve ToSlide içinde Break Simulation Tick Params düğümünün artık bulunmayan Moving Comps pinine bağlı olduğu yönünde derleyici hatası sürüyor. Ortak hareket paketlerini değiştirmedim. Omuz ve koltukaltı yüksek açıları, alt LOD U4_Clav ve hareketli saç teması hâlâ açık. Kıyafet, locomotion ve genel fizik paketleri değiştirilmedi.

## Önceki sürüm arşivi

F142’nin [mimik](F142_face.mp4), [dönüş](F142_turn.mp4), [yürüme](F142_walk.mp4) ve [mesafe](F142_lod.mp4) kayıtları ile [örnek kareleri](filmreview142.png) karşılaştırma içindir. Önceki mesafe kaydında 1,52 saniye boşluk bulunuyor.
