# SPHIRUS · AV12 A50 · beden ve cilt

**REVIEW_REQUIRED** · 13 Aralık 2026 · UE 5.9.0 CL61469031 · [A49 başlangıcı](../sphirus-av12-anatomy-a49-2026-12-13/README.md)

| Bölge | Kök neden ve bulgu | Kaynak değişikliği | Aynı pozda görsel kanıt | Oyun kontrolü | Kalan |
|---|---|---|---|---|---|
| Omuz N1/N2 | Tepe sabit birleşimin hemen dışında. Tek kemik nedeni kanıtlanmadı. | Dört mevcut omuz şeklini çoklu pozda yeniden çözdüm. Boyun sınırı sabit kaldı. | [A49](a49abd120_rear.png) · [A50](crest120_rear.png) | Sol omuz sürücüleri etkinleşti. | [140°](crest140_rear.png) kırılması ve canlı yüksek kol kontrolü açık. |
| D1 | Ayrık çizim köşelerinin gölgesi ön kıvrımla çakışıyor. | Öne uzanma şekli değişti. Blender’da aynı konum için normal etkisi ayrıldı. | [Ayrık](native0shd_flex120_side.png) · [Ortak](native0shd_flex120_shared_side.png) | Kısa koşu, üst kol görünüyor. | Normal deneyi teşhis amaçlı. Perde bütün açılarda kapanmadı. |
| D3 | Birleşik eğim ve dönüşte boyun tabanı katlanıyor. | Yayılmış ağırlıklar bazı açılarda kötüleşti. A49 başı ve ağırlıkları korundu. | [Korunan başlangıç](a49nkd_flex40_rotm60_close.png) | Baş ve boyun kemiklerinin konum farkı kayıtta 0,000 cm. | Deri kıvrımı ve tam DNA kontrolü açık. |
| Sırt ve toraks | Geniş gölge normalsiz ciltte de var. | Kürek kemiği ve toraks geçişi, göğüs altı ve ayrı normal bandı ayarı. | [Kil](a50_confirm_soft_A_back.png) · [Normalsiz](a50_confirm_soft_B_back.png) · [Normal açık](a50_confirm_soft_C_back.png) | Gövde giyinik. | Geniş gölge ve göğüs altı U hattı hâlâ seçiliyor. Koyu yan bölgeler Blender inceleme maskesi. |
| Kalça, karın ve bacak | Derin bükülmedeki çift konturun bir bölümü diğer bacak. | İç kıvrım için en çok 3 mm düzeltme ve bölgesel yüzey katmanları. | [Nötr](native0_Q.png) · [Diz](a50_detail_C_knee.png) | Sol kalça ağırlığı en çok 0,945, sağ 1,0. | Derin kıvrım keskin. Bu iki görüntü derin bükülme kanıtı sağlamıyor. |
| El ve ayak | Küçük yüzeylerde ilk deneme üçgenleri fazla sıkıştırdı. | Üçgen değişimini sınırlayan yerel avuç ve ayak üstü katmanı. | [Avuç](a50_detail_C_palmFinal.png) · [Ayak](a50_detail_C_toeFinal.png) | Yakın kamera ayakları göstermedi. | Ayrıntı farkı küçük. |
| Cilt | GR_OutfitBody dokuz yuvada P45’i geri yazıyordu. | A50 test kopyasının tüm beden cildi yuvalarına MI_A50_Body kaydedildi. | Aşağıda yeniden açılan oyun yer alıyor. | İlk oyun 100/100 P45, son oyun 154/154 A50. | Hareketli mip ve parlaklık değerlendirmesi açık. |
| LOD | Alt baş geometrisi seyrek. | Gövde LOD’ları yeniden üretildi. Yedi şekil dört seviyede de veri taşıyor. | Yerel devirde dört Blender seviyesi | Yakın oyun yalnız LOD0. | Alt seviyelerde en çok 0,375 mm sınır farkı. U4_Clav yalnız LOD0, son çene silueti köşeli. |

## Oyun kamerası

Gerçek ev haritası, kayıtlı BP_A50_Test ve BP_GM_A50_Test, bağımsız -game. A50_Form ile ChestGuard 1,0 kaldı. Görüntüler aynı 18 saniyelik koşudan. Giysi, saç, hareket ve kamera mevcut projeye ait.

![Bekleme](runtime_idle.png)
![Hareket](runtime_run.png)

## Aynı 120° omuz pozu

Blender kil incelemesi, A49 ve A50. İlk tepe yumuşadı. Tümsek ve arka basamak için kabul verilmedi.

![A49](a49abd120_rear.png)
![A50](crest120_rear.png)

Açı taraması 10° aralıklı kayıtlar arasından 1° adımlarla hesaplandı. Her eksende ters sıra dahil 341 örnek ve ayrıca 17 birleşik poz var. Canlı gidiş dönüş taraması yapılmadı. Kaydedilmiş LOD0 iskelete bağlama matrisleri, üçgen sırası ve ağırlıklar A49 ile eşleşti. Eklem ve topoloji değişimi yok.

Gerçek proje açılışında altı eklentinin derlenmiş dosyaları yedeklenip güncellendi. UECPCore uyumsuzluğu sürdüğünden BpGeneratorUltimate dışlandı. Son koşuda otomatik Python bağımlılık kurulumu kapalıydı. Harici gözlemci klavye girişi gönderdi ve kayıt aldı. Adayın materyali veya anatomisi çalışma sırasında dışarıdan değiştirilmedi. Varsayılan başlangıç, FromSlide ve ToSlide üzerindeki Moving Comps hataları, canlı LOD geçişi ve kritik görünüm kontrolleri açık. Kullanıcı onayı veya üretime terfi yok.

