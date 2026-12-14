# SPHIRUS · F146 / T146 · Yüz karşılaştırması

![İşaretli açıya göre Blender yakın planı, solda F144 ve sağda F146](Inspect146.png)

![Orijinal ana portre, Blender F144 ve F146](CompareStep146_master.png)

![Ön görünüş, Blender F144 ve F146](Contour146_front.png)

**REVIEW_REQUIRED** · F146, A104 üzerinde kaydedilmiş Blender adayı. Üretim değişmedi. Oyun görüntüleri aşağıda sürümü ayrı belirtilen F142’ye ait. F146 için oyun onayı ve estetik onay açık.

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

Dört geometri seviyesinde F142'den okunan üçgen eşlemesiyle F144 → F146 karşılaştırmasında ters dönen üçgen, eş konumlu köşelerde ayrışma veya boyun sınırında kayma saptanmadı. Oyun içindeki otomatik LOD, saç ve kaş bağları, mimik, göz ve dudak teması bu kaynak ölçümünün dışında.

## Önceki oyun kontrolü · F142 / T142

![F142, Unreal oyunundan kayıt kareleri](filmreview142.png)

UE 5.9 CL61469031 · L_GR_SphirusHouse · BP_F142_Test_H104 · A104 · SKM_F142_Head · T142 · H104. 1152 × 720, özgün kare zamanları. Kontrollü yüz eğrileri ve klavye otomasyonu kullanıldı. Motorun görüntüdeki bütçe uyarısı korundu.

| F142 videosu | Kare | Süre | Ortalama kare/sn | En uzun aralık |
|---|---:|---:|---:|---:|
| [Mimik](F142_face.mp4) | 163 | 5,18 sn | 31,3 | 35,6 ms |
| [Dönüş](F142_turn.mp4) | 157 | 5,01 sn | 31,2 | 47,6 ms |
| [Yürüme](F142_walk.mp4) | 212 | 5,25 sn | 40,2 | 60,1 ms |
| [Mesafe](F142_lod.mp4) | 200 | 8,55 sn | 23,3 | 1518,5 ms |

Mesafe kaydında uzun boşluk var. Özel test başlangıcında BpGeneratorUltimate kapalıydı. F146 hazırlanırken ortak editör başka bir işin kilidinde kaldı. F146 Unreal aktarımı, bağların yenilenmesi, oyun kaydı ve normal proje açılışı henüz doğrulanmadı.
