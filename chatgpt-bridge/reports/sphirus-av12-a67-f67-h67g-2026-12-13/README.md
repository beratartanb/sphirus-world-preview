# SPHIRUS · A67 beden, F67 baş ve H67g saç

![UE 5.9 ev sahnesi, F67 ve H67g](quarter.png)
![H67g R3 sol profil](left.png)

[Yürüyüş başlangıcı · 2,37 sn](baslangic.mp4) · [Yürüyüş · duraklama dahil](yuruyus.mp4) · [Yakın dönüş](donus.mp4)

İlk klip yürüyüşün kesintisiz ilk 98 karesini içeriyor. Yürüyüşte ekranın üst %65’i, dönüşte tam kare gösteriliyor. Oyun içi bellek uyarısı kayıtlarda korunuyor.

**Beden, yüz ve saç ayrı ayrı REVIEW_REQUIRED.** Ev sahnesinde yeniden başlatılan test piyonudur. Üretim karakteri değişmedi. [Önceki A53b / H66 incelemesi](../sphirus-av12-a53b-h66-2026-12-13/README.md)

| Bölge | Teşhis | Kaynak değişikliği | Görüntüde fark | Oyunda kontrol | Kalan |
|---|---|---|---|---|---|
| Omuz ve koltukaltı | Yüksek açıda yüzey eğimi dar bölgede yoğunlaşıyor | Çok pozlu omuz ve öne erişim düzeltmeleri | 140° arka çizgide küçük yumuşama | Grafikte sentetik açı taraması | Birleşik dönüşte çizgi ve canlı poz kabulü |
| Boyun | Eğilme ile dönüş birlikte katı keskinleştiriyor | A49 ağırlıkları korundu, üç düzeltme işlendi | Çapraz kat hafifledi | Dört LOD için sınır örnekleri | Derin dönüşte kat sürüyor |
| Gövde | Sırt ve alt kıvrım normal kapalıyken de okunuyor | Hacim dengeli form katmanları | Sırt bandı azaldı, alt kıvrım farkı sınırlı | MI_A50_Body kalıcı | Sırt ve U izleri, giyinik kayıtta örtülen alanların kontrolü |
| Yüz | Alt yüz ve burun profili referanstan ayrılıyordu | Altı form katmanı, cilt rengi, göz küresi ve ağız içi koruması | Çene köşesi doldu, orta dudak aralığı azaldı | F67, eski DNA ile kontrollü göz ve ağız girdilerine yanıt verdi | Kaş açısı, göz çevresi, ağız teması ve benzerlik |
| Saç | Tepede yüksek hacim ve boyna dönen uçlar | Tepe indirildi, 14 telin uç yayı değişti. R3 renk ve yansıma ayarı | Güneşte kızıllık azaldı | İki Binding F67 üzerinde, simülasyon serbest grupta | Şakak yoğunluğu, güneş şeritleri, dinamik temas ve yaka |

### Oyun · yakın görünüşler

UE 5.9 CL61469031, L_GR_SphirusHouse, BP_A67_Test_H67, SKM_A67_Body ve SKM_A67_Head. Ana ve serbest saç GR_H67_Main ve GR_H67_Loose. Kamera tarifleri aynı, oyun konumu ve ortam pozlaması değişebiliyor.

| Önce H66 / A53b | Son H67g R3 / F67 |
|---|---|
| ![Önce](../sphirus-av12-a53b-h66-2026-12-13/H66-front.png) | ![Önden](front.png) |
| ![Önce](../sphirus-av12-a53b-h66-2026-12-13/H66-rear.png) | ![Arkadan](rear.png) |
| ![R2 doğrudan güneş](r2-rear.png) | ![R3 doğrudan güneş](rear.png) |

![Tepe görünüşü](top.png)

### Blender · aynı kamera, ışık ve F67 başı, kil LOD0

| A53b beden ve önceki boyun katmanları | A67 beden ve yeni boyun katmanları |
|---|---|
| ![140 derece başlangıç](refabd140_rear.png) | ![140 derece son](revabd140_rear.png) |
| ![Boyun başlangıç](ref40_rotm60_close.png) | ![Boyun son](rev40_rotm60_close.png) |

### Mimik kontrolü

Geçici eğri girdileri ile göz kapama ve çene açma. Konuşma veya doğal oyunculuk kabulü kapsamı açık.

![Göz kapama](blink.png)
![Çene açma](jaw.png)

### Kayıt ve sınırlar

- 1152 × 720, yeniden açılan R3. Yürüyüşte 197 farklı kare, 20,34 kare/sn ve 4,00 sn duraklama. Dönüşte 229 farklı kare, 30,68 kare/sn ve 0,52 sn en uzun aralık. Normal hızda kesintisiz 30 kare/sn kabulü açık.
- Yürüyüş p50/p95 kare süresi 24,48 / 34,05 ms. GPU 23,62 / 26,34 ms. Motorun kare ölçüsü yakalama saatindeki uzun takılmayı tam yansıtmıyor. Işın izleme belleği uyarısı sürüyor.
- Zorlama kapalıyken baş ve beden 9,9 m’de 0, 32–45 m’de 1, 6,6 m’ye dönüşte 0. Saç göstergeleri 45 m’de 3. Uzakta ağaçlar karakteri örtüyor. Tüm geçişlerin görünüşü doğrulanmadı.
- Varsayılan başlangıçta BpGeneratorUltimate / UECPCore engeli var. Test bu eklenti dışlanarak yapıldı. FromSlide ve ToSlide içindeki Moving Comps hatası hareket sahibine bırakıldı. Kaynak görseller, özel çalışma dosyaları ve ham kayıtlar bu rapora dahil edilmedi.
