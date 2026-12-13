# SPHIRUS AV12 · A53b beden ve H66 saç

13 Aralık 2026 · UE 5.9 CL 61469031 · H66b kaynak revizyonu

![H66 oyun içi profil](H66-left.png)
![H66 önden](H66-front.png)

**Beden ve saç ayrı ayrı REVIEW_REQUIRED.** Bu bir test piyonudur. Üretim piyonuna geçilmedi. Karakterin yüzü, kemik hiyerarşisi, bağlama pozu, genel oranları ve hareket klipleri korundu.

## Aynı ev haritasında saç

| Görünüm | Önce | Sonra |
|---|---|---|
| Kulak üstü | ![A51 H52](H52-ear.png) | ![A53b H66](H66-ear.png) |
| Ayrım | ![H52 tepe](H52-top.png) | ![H66 tepe](H66-top.png) |
| Tepe yüksekliği | ![H64 ön](H64-front.png) | ![H66 ön](H66-front.png) |

H52 → H66 farklı beden sürümlerini de içerir. H64 → H66 aynı A53b başında, aynı kamera tarifinde ve aynı pozlama ayarındadır. Gerçek oyun girişinin bitiş konumu ve çevre ışığı kareler arasında küçük farklılıklar gösterir. Yakın inceleme kamerası 39° görüş açısı ve +2,3 EV kullanır. İnceleme ışığı eklenmedi.

![H66 arkadan, doğrudan güneş](H66-rear.png)

H57’de iki kulak üstüne eklenen yönlü saç grupları şakak boşluğunu azalttı. Ayrımda öndeki açık deri görünümü örtüldü. H66b’de 5.620 enseden çıkan tel, gevşek bir kıvrımla topuza doğru yükseliyor. Tam önden ense tutamları çok sınırlı görünüyor. Doğrudan güneşte topuz ile şakakta sert bakır yansımalar sürüyor. Ana saç başa bağlı. Yalnız serbest teller simüle ediliyor.

<details><summary>H57 ara aşaması ve tepe yüksekliği için Blender çalışması</summary>

![H57 profil](H57-ear.png)
![H57 tepe](H57-top.png)

Blender’da H64 ve H66 aynı kafa ve kamera ile incelendi. Saç noktalarının yükseklik dağılımında yüzde 99,95 değeri 176,55 cm’den 175,41 cm’ye indi. Bu değer baş yüzeyiyle boşluk ölçmez. Son ense değişikliği tepeye dokunmadı.

| H64 | H66 tepe çalışması |
|---|---|
| ![H64 kaynak](H64-clay.png) | ![H66 kaynak](H66-clay.png) |

![H66 kaynak, son ense inceltmesinden önce](H66-side.png)

</details>

## Beden ve deformasyon

Aşağıdaki Blender karşılaştırmalarında solda A51, sağda A53 düzeltmesi var. Bu bölgeler A53b’de korundu. Renkli kil görünümü LOD0 geometrisini gösterir. Omuz 140° yana kaldırıldı. Boyun 40° eğilip −60° çevrildi.

| A51 | A53 |
|---|---|
| ![Omuz önce](A51-140.png) | ![Omuz sonra](A53-140.png) |
| ![Boyun önce](A51-neck.png) | ![Boyun sonra](A53-neck.png) |

| Sorun | Gözlenen neden | Değişiklik | Görsel fark | Oyun ve LOD | Kalan |
|---|---|---|---|---|---|
| Arka omuz | Poz ve önceki düzeltme sınırı birlikte iz bırakıyor | 120–150° bölgesinde çok pozlu düzeltme | 140° çizgisi yumuşadı | A53b sürücü taraması geri dönüşte eşleşti | Bileşik açılarda gerçek klip teyidi sınırlı |
| Koltukaltı | Önizlemedeki ayrık normal gölgesi ve gerçek yüzey kıvrımı ayrıldı | İleri erişim ve üst kol dönüşleriyle yerel şekil | Öne erişimde gölge sınırı daha yumuşak | UV ve üçgen sırası korundu | Giysi altında canlı kıvrım değerlendirmesi açık |
| Boyun | Baş eğilip dönerken yerel sıkışma | A49 ağırlıklarıyla üç yönlü düzeltme | Çapraz iz hafifledi, hâlâ seçiliyor | Baş ve beden LOD0–3 okundu | Keskin kat ve uzak birleşim |
| Sırt ve göğüs altı | Normal haritası kapalıyken de yüzey izi var | Sınırlı yerel form ve kıvrım geçişi | Yüzey geçişleri yumuşadı | MI_A50_Body korundu | Geniş sırt izi ve U hattı tamamen kapanmadı |
| Avuç ve ayak | Avuç yastığı ve iç kemer az okunuyordu | Yerel yüzey katmanları | Temas noktaları korunarak kontur değişti | Kayıtlı şekil geri okundu | Tüm bedende son cilt ve hareket onayı açık |
| Kulak, ayrım ve ense | Seyrek yan hat, ayrımdaki açıklık ve ensede fazla yoğunluk | Yeni kökler, alçaltılmış tepe ve enseden topuza dönen kılavuzlar | Profilde açıklık azaldı | İki Groom ve iki Binding aynı başta | Güçlü ışık, hareketli temas ve otomatik saç LOD doğrulaması |

## Kayıt ve sınırlar

A53b / H66 evde bağımsız oyun sürecinde yeniden açıldı. Ardından yeni bir editör sürecinde iki Binding’in de aynı A53 başını hedeflediği, anatomik sürücü grafiğinin değişmediği ve test piyonunun kayıttan geldiği doğrulandı. Gövde ve baş elle LOD0–3’e geçti. Otomatik mesafelerde, 9,9 metreye kadar iki parça da 0’da kaldı. Saçın gerçek çizim düzeyi ve mesafeyle geçişi doğrulanamadı. Yakına zorlanan LOD3’te çene ve yüz silueti açıkça değişiyor.

| Ev haritasında 6–17 sn | Kare süresi p50 / p95 | GPU p50 / p95 | Cihaz belleği p50 |
|---|---|---|---|
| A51 / H52 | 36,45 / 45,72 ms | 20,07 / 21,61 ms | 6.398 MiB |
| A53b / H64 | 39,57 / 50,35 ms | 20,69 / 22,27 ms | 7.012,5 MiB |
| A53b / H66 | 38,94 / 47,39 ms | 20,64 / 22,08 ms | 6.334 MiB |

Test çözünürlüğü 1152 × 720. Bunlar aynı giriş zamanlamasıyla tek tek yapılan koşulardır. H52’de sabit kare yakalama, H64 ve H66’da video kaydı etkin. Yalnız H64 ve H66 aynı beden ve kayıt yöntemini kullanıyor. GPU ve tüm cihaz bellek farkı doğrudan saça yüklenemez. H64 dönüş kaydında 19,35 sn duraklama olduğu için hareket kıyasına alınmadı.

H66’da yürüme ve hızlanma sırasında 143 farklı kare, ortalama 24,04 kare/sn kaydedildi. Dönüşteki 170 farklı kare ortalama 23,25 kare/sn verdi. Ev haritasında 30 kare/sn oyun kabulü açık. Işın izleme belleği uyarısı ve bir karede 24,93 MiB doku havuzu aşımı görüldü. Bütçeler değiştirilmedi.

A53b gövdesinde H57 ile 4 sentetik yön dizisi, her birinde 0–170–0° olmak üzere 1.364 giriş işlendi. Aynı açıda çıkış ve dönüş ağırlıkları eşleşti. Bu tarama canlı klip kaydı sayılmadı. U4_Clav incelenen girdilerde sıfır kaldı. LOD0’daki şekil alt seviyelerde bulunmuyor.

H66b’nin düzenlenebilir on kılavuz grubu ve iki Alembic çıktısı geri okundu. 93.743 ana tel ile 1.736 serbest telin nokta ve kökleri kaynakla eşleşti. Kökteki 0,01 mm tolerans dışında sabit başta kesişim bulunmadı. Yaka ile nihai temas kıyafet entegrasyonunda ayrıca incelenmeli.

Varsayılan proje açılışı BpGeneratorUltimate içindeki UECPCore nedeniyle engellendi. Bağımsız oyun çalıştırması bu eklenti kapatılarak yapıldı. FromSlide ve ToSlide düğümlerindeki Moving Comps bağlantıları ortak hareket katmanına bırakıldı. Bu rapor için dünya, üretim varlıkları ve Bridge latest değiştirilmedi.

