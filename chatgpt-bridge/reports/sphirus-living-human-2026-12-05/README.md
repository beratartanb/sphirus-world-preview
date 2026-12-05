# SPHIRUS — Yaşayan İnsan, Anatomik Deformasyon ve Karakter Gerçekçiliği (2026-12-05)

Bütün Unreal işleri ayrı bir deneme projesinde yapıldı: `C:/Users/berat/SphirusBuild/RealismLab` (UE 5.9). Bu proje, karakterin 395 paketlik bir kopyasından oluşuyor.

- Oyun projesine, ana karaktere ve locomotion sistemine **hiçbir şey yazılmadı**.
- Kimlik, yüz, vücut oranları ve sanat yönü değiştirilmedi.
- Lisanslı üçüncü taraf içerikler (Fab paketleri, MetaHuman varlıkları) bu depoya konmadı.
- Çıplak laboratuvar gövdesi nedeniyle görsellerin çoğu yalnızca yerel kopyada (`sphirus_UE59/Saved/RealismLab/*_sheets`). Burada nötr kırpımlar ve grafikler var.

## 2. tur (aynı gün, "Sırada" listesinin uygulanması)

![ML sürümleri](media/ml_versions_ratio.png)

| Katman | 1. tur | 2. tur |
|---|---|---|
| ML Deformer | 12 klip. Yürüme 0.54×; dönüş 1.08× (genelleşmiyor) | 26 yeni klip daha (dönüşler, pivotlar, yan/geri yürüyüş, ağır iniş) → 38 klip. Ayaklar da LBS'ye alındı (tırmanmada ayak simülasyonu kararsızdı). **K4: yürüme holdout 0.247×, dönüş holdout 0.640×**: artık dönüşlere de genelleşiyor. Tırmanmada tek bir 32 cm'lik aykırı değer kaldı |
| Softbody | RED: dalgalı yumrular, buruşuk materyal | Asıl sebep: SPHIRUS derisi **Material Attributes** kullanıyor; ayrı WPO girişi yok sayılıyordu. Kernel attribute zincirine eklendi, bake parametreleri deri MI'ına kopyalandı, baldır ve önkol `PhysicsDrivenBones` yapıldı. **Bacak altındaki yumrular gitti.** **Aday InertiaAmount 0.5**: kalça ve uylukta ince, sönümlü oturma. 1.0 ve üstünde dizin üstünde uyluk şişkinliği var (RED) |
| ML + TensionFX | genel graph renk kaydırıyor | MetaHuman graph + ML: 0.3 / 0.45 / 0.6 neredeyse aynı görünüyor. Aday 0.45/0.5: gerilen deri biraz daha pürüzsüz ve parlak |
| Yaşayan İnsan | durum bileşeni 9/9 | **Nefes morph'u** (göğüs kafesi 0.6 cm, karın 0.9 cm) bileşenle sürülüyor; göğüs pikselleri nefes hızıyla döngüsel değişiyor, artefakt yok. Deriye **ıslaklık, ter ve kızarma** girdileri eklendi; ıslaklık ve ter parlamayı görünür biçimde değiştiriyor |
| Performans | sonuçsuz | Kamera ve kendi kare ölçümümüzle tek karakterde LBS / ML / ML+TFX / Softbody hepsi **10.2–11.5 ms** (p50, editör PIE). Katman farkları gürültünün (~1 ms) altında. GPU geçiş dökümü için hâlâ Insights gerekiyor |

![Softbody 0.5 / 1.0 / 2.5, diz](media/softbody_knee_strengths.jpg)

Görseldeki sıra: kapalı / 0.5 / 1.0 / 2.5. 0.5 temiz; 2.5 dizi bozuyor.

![ML + TFX, diz (K4)](media/ml_tfx_knee_k4.jpg)

Görseldeki sıra: LBS / ML / ML+TFX 0.45 / ML+TFX+Yaşayan İnsan.

Oyun durumu değişmedi: **ana karaktere hiçbir şey alınmadı**. Artık senin görsel onayın için hazır adaylar var:
- **ML K4** (MetaHuman graph ile TensionFX 0.45);
- **Softbody 0.5** (SPHIRUS derisi içinde);
- **nefes morph'u.**

Terfi için: senin onayın, ardından tek anahtarlı ve geri alınabilir entegrasyon, gated runner ve checkpoint.

## Durum (1. tur, her katman için ayrı karar)

| Katman | Kurulum | Teknik | Çalışma zamanı | Görsel | Kullanıcı onayı |
|---|---|---|---|---|---|
| **Chaos Flesh → ML Deformer** (vücuda özel, `MLD_CRL_B127_FleshK2`) | EVET (5.9 eklentileri + `SphFleshGen` çatalı) | **KISMİ**: yürüme holdout hatası LBS'nin 0.54 katı (iyi); 90° dönüş holdout 1.08 kat (genelleşmiyor) | CPU 8.7 µs ort / 27 µs p99, GPU 14.7 MB; kare maliyeti ölçülemedi | KISMİ: kasık çentiği düzeltildi; etkisi ince | BEKLİYOR |
| **TensionFX** (dinamik deri) | EVET (Fab V4, 5.9) | EVET: piksel farkı diz %29, omuz %25 | ölçülemedi | aday `s60neutral` (0.6/0.7); varsayılan değerler plastik görünüyor (RED) | BEKLİYOR |
| ML + TensionFX tek graph | EVET | `DG_TensionFX_Morph_and_MLDeformers` MetaHuman derisinde **renk kayması** yapıyor (RED). `DG_TensionFX_MetaHuman_Body` + ML bileşeni çalışıyor | ölçülemedi | kasık ve karında fazla koyu kıvrım çıkıyor; güç düşürülmeli | BEKLİYOR |
| **MallangPhysics Softbody** (yumuşak doku) | EVET (MIT, 5.9 portu) | çalışıyor (ValidateSetup True, sönümlü oturma) | ölçülemedi | **RED**: hareket sırasında bacak ve ayakta dalgalı yumrular; örnek host materyali deriyi buruşuk gösteriyor | — |
| **Yaşayan İnsan durumu** (`SphLivingHuman`) | EVET (kendi C++ eklentimiz) | **EVET**: deterministik test 9/9; PIE'de efor, zıplama ve inişi izliyor | önemsiz (skaler) | test edilmedi (deride ter/ıslaklık parametresi yok, nefes morph'u yok) | BEKLİYOR |
| **Kas aktivasyonu** (efor kestirimi) | EVET (araç) | EVET, ama **TAHMİN**: kinematik sezgisel, EMG ya da MyoSuite değil | — | — | — |
| Anatomi düzeltme (Conform Topology / Mesh Data Transfer) | indirildi | **BAŞLANMADI** | — | — | — |
| Audio2Face, MyoSuite | değerlendirildi | entegre **EDİLMEDİ** (gerekçeler aşağıda) | — | — | — |
| Saç / kıyafet uyumu | kurallar yazıldı | katmanlarla birlikte **TEST EDİLMEDİ** | — | — | — |

Oyunda seçilebilir bir aday **yok**. ML katmanı turn'lerde genelleşmiyor, Softbody görsel olarak reddedildi, TensionFX ve ML'nin görsel onayı da yok. Kural gereği başarısız prototipler ana karaktere girmez.

## 1. Chaos Flesh → ML Deformer (asıl iş)

Akış:
1. FBX ile yeniden alınmış B127 gövdesi.
2. Rijit çekirdek mesh: gövde, ışın kalınlığıyla medial eksene çekildi; skin ağırlıkları korundu.
3. 3 cm şişirilmiş kafes.
4. 72 hücreli IsoStuffing tet.
5. Çekirdeğe kinematik bağlama.
6. 14 klipin flesh simülasyonu.
7. ML Deformer (Neural Morph, yerel mod) eğitimi.
8. Holdout klipler üzerinde değerlendirme.

![ML ve LBS hata karşılaştırması](media/ml_vs_lbs_error.png)

Bulunan ve düzeltilen hatalar (hepsi gerçekten yaşandı, sırayla):
1. **Bağlama yarıçapı 0** (düğümün varsayılanı): flesh iskeleti hiç izlemedi, 72–87 cm boyuna çöktü. İlk model çöp öğrendi.
2. **Çatal v3**: poz Skeleton asset'in referansından kuruluyordu, mesh'in referansından değil. Bu yüzden GT, oyun mesh'inden 15 cm kısaydı. Düzeltmeden sonra GT ile LBS farkı ortalama 0.3 cm, p99 2 cm, dönüş 0.0°.
3. **Parmak ve ayak parmakları**: şişirilmiş kafes onları birleştiriyor. Bu köşeler LBS'ye düşürüldü (delta 0).
4. **Çatal v4, birleşme bölgeleri**: iç uyluklar kasık yakınında 2.5–4.4 cm, koltuk altı 2.2 cm aralıklı. Kafes bunları birleştirdiği için ML kasıkta görünür bir çentik üretti. Bu bölgeler 5–9 cm aralığında yumuşak geçişle LBS'ye karıştırıldı; çentik görüntüde kayboldu.

Sonuç (`data/ml_deformer_eval.json`):
- 151 morph, eğitim 3 dakika (RTX 4060 Laptop).
- Yürüme holdout: 0.146 / 0.273 cm.
- Dönüş holdout: 0.296 / 0.275 cm. 1,250 karelik eğitim verisi dönüşleri kapsamıyor; daha fazla ve daha çeşitli hareket gerekiyor.
- Açık: tırmanma GT'sinde 59 cm'lik aykırı bir köşe; GPU kare maliyeti.

## 2. TensionFX

5.9'da graph'ın mesh asset'inin `TargetMeshDeformers` koleksiyonunda olması gerekiyor; yoksa sessizce hiçbir şey yapmıyor.

![TensionFX diz](media/tensionfx_crouch_knee.jpg)

Görseldeki varyantlar: temel / s35 / s35neutral / s60neutral. Paketin varsayılan değerleri parlak ve plastik görünüyor. Aday s60neutral: kıvrım detayı var, parlama yok.

## 3. Yaşayan İnsan durumu ve efor

![Yaşayan İnsan durumu](media/living_human_state.png)

- Bileşenin hesapladıkları: efor, yorgunluk, nefes, nabız, ter, ıslaklık, kızarma ve üşüme.
- Göz çıktıları: göz kırpma (dakikada 15.9) ve sakkadlar; yüz AnimBP'si bunları henüz okumuyor.
- Değerler bağlamalarla materyal parametrelerine, morph'lara ve katman ağırlıklarına gidiyor.
- Hepsi hareketten **tahmin**; ölçüm değil.

![Efor kestirimi](media/activation_estimate.png)

## 4. Değerlendirilen ama entegre edilmeyenler

- **Audio2Face-3D**: SDK MIT, modeller NVIDIA Open Model License altında. UE eklentisi en fazla 5.6'yı destekliyor ve oyunda henüz ses içeriği yok.
- **MyoSuite**: kod Apache-2.0, ama AMASS gibi veriler ticari olmayan lisanslı. Hareketi kas modeline aktarıp her hareket için optimizasyon gerekiyor. Bu bir çalışma zamanı sistemi değil; yalnızca kestirim ölçeklerini kalibre etmek için kullanılabilir.
- **Kaynaklar**: FlexForge (GPL-3, yalnızca yöntem), Mesh Data Transfer (GPL-3, DCC aracı) ve Z-Anatomy (CC BY-SA, bazı parçaları ticari olmayan; yalnızca referans).

Lisans tablosu: `Docs/LivingHuman/licence-inventory.md` (proje deposunda).

## 5. Performans

Editör PIE'de CSV profiler ile ölçüm denendi ama **sonuçsuz kaldı**: kamera yerleşmedi ve kaydedilen kare sayısı tutarsız (`data/perf_editor_inconclusive.json`). Güvenilir tek ölçüm, ML bileşeninin CPU tick süresi. Katman başına GPU maliyeti için doğru kamerayla yeni bir ölçüm gerekiyor, ideal olarak Development build'de.

## 6. Bilgi ve skill'ler

Yeni ortak skill'ler (Claude ve Codex keşfi, eksik 0):
- `sphirus-anatomical-deformation` (katman yığını ve terfi kapısı)
- `sphirus-ml-deformer`
- `sphirus-soft-tissue-physics`
- `sphirus-dynamic-skin`
- `sphirus-muscle-activation`
- `sphirus-living-human`
- `sphirus-groom-cloth-integration`

Yeniden yazmak yerine mevcut skill'leri kullanılanlar: `sphirus-character-lookdev` yerine mevcut `character-lookdev-costume-groom-art-direction`; anatomi ve kimlik için mevcut `sphirus-metahuman-deformation`.

Diğer güncellemeler: registry'ye 6 kayıt, capability-map, CHANGELOG ve `lessons-inbox` (4 doğrulanmış ders).

## Sonraki adımlar (öncelik sırasıyla)

1. ML: dönüş ve ROM içeren daha çok klip, tırmanma aykırı değerinin izlenmesi, yeniden eğitim ve dönüş holdout'u.
2. ML + TensionFX: MetaHuman graph ile güç ayarı; sende görsel onay.
3. Doğru kameralı GPU maliyeti ölçümü.
4. Softbody: MF_SoftbodyKernel'i SPHIRUS deri materyaline taşıyıp UV ve texel kanalını doğrulamak. Ancak bundan sonra yeniden değerlendirilir.
5. Yaşayan İnsan: deriye ter, ıslaklık ve kızarma girdileri (lookdev); nefes morph'u; yüz AnimBP'sine göz kırpma ve bakış bağlantısı.
