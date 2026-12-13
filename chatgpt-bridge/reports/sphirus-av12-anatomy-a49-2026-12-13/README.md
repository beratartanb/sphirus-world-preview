# SPHIRUS · AV12 A49 · 13 Aralık 2026

| Çözülen anatomik kusur | Aynı pozda görsel kanıt | Kaynak düzeltme | Kalan sınırlama |
|---|---|---|---|
| Alt LOD’larda boyun sınırı ve gölgesi | [LOD3 önce](collarBefore3_neck.png) · [sonra](collarAfter3_neck.png) | 92 kenarı eşledim. Birleşim normallerini LOD0’dan taşıdım. | Beklemede en büyük kenar farkı 0,37 mm. Uzak çene silueti hâlâ köşeli. |
| D3 çene altı katı hafifledi | [Önce](nkd_flex40_rotp60base_under.png) · [sonra](nkd_flex40_rotp60saved_under.png) | Boyunda 487 noktanın ağırlıklarını yeniden dağıttım. | Kontrollü 40° eğilme ve 60° dönüş. Çene yanında dar bir kıvrım kalıyor. |
| N1 ve N2 kısmen azaldı | [120° yana önce](shd_abd120old_rear.png) · [sonra](shd_abd120fair_rear.png) | Omuzun yönüne ve açısına bağlı iki taraflı düzeltme | Arka dış konturda hafif basamak sürüyor. |
| D1 kısmen azaldı | [120° öne önce](shd_flex120old_rear.png) · [sonra](shd_flex120fair_rear.png) | Yana kaldırma ve öne uzanma için ayrı yüzeyler | Koltukaltında dolgun bir çıkıntı kalıyor. |
| Başın geride taşınması | [Bekleme](neutral_L.png) · [nötr referans](balanced_L.png) | Kayıtlı pozdan ayrı statik toraks ve boyun kalibrasyonu | Hareket sürücüsüne bağlanmadı. |

**İnceleme adayı · REVIEW_REQUIRED.** A49’u üretime taşımadım. Görsel seçim yapılmadı. [p48 başlangıcı](https://github.com/beratartanb/sphirus-world-preview/blob/adcd2c18a78d7b637769e866ca80840e83e46847/chatgpt-bridge/reports/sphirus-av12-p48-2026-12-13/README.md) ve paylaşılan dosyalar korundu.

## Görüntüler nasıl okunmalı?

Blender 5.3 Workbench, sabit ortografik kamera ve aynı stüdyo ışığıyla oluşturulan kil görüntüleridir. Yüz ve saç tasarımını değerlendirmek için kullanılmamalı. Kayıtlı A49’dan okunan Unreal verilerini, eski hareket kayıtlarını ve kontrollü eklem pozlarını kullandım. Yeni bir oyun oturumu kaydetmedim. Omuz karşılaştırması çok pozlu düzeltmenin kaynak denemesini, boyun karşılaştırması UE çizim normallerini gösteriyor. Boyun gölge çiftinin iki tarafında da 92 kenar var.

| LOD3 aktarım öncesi | LOD3 aktarım sonrası |
|---|---|
| ![Önce](collarBefore3_neck.png) | ![Sonra](collarAfter3_neck.png) |

Önceki ağırlık düzeltmesi tek başına yeterli olmadı. Alt baş seviyelerinde 46, 22 ve 16 kenarın karşısında gövdede 92 kenar vardı. Sadece boyun şeridini bölerek başa 46, 70 ve 76 nokta ekledim. LOD3 beklemede iki yönlü örneklenen sınırın en büyük mesafesi 7,21 mm’den 0,37 mm’ye indi. Sınırdaki en büyük bind normal farkı 31,73°’den 0,23°’ye indi. Bu sayılar oyun sırasında kesintisiz LOD geçişini kanıtlamıyor.

## Nötr referans ve zorlanma

| Ön | Arka | 3/4 |
|---|---|---|
| ![Ön](balanced_front.png) | ![Arka](balanced_back.png) | ![3/4](balanced_Q.png) |

| Sol | Sağ | Yüksek diz | Baş üstü |
|---|---|---|---|
| ![Sol](balanced_L.png) | ![Sağ](balanced_R.png) | ![Diz](knee49_total.png) | ![Uzanma](fit_cb_arms_overhead_view.png) |

Bekleme referansı c48saved kare 40. Kalibrasyonda başın pelvisin gerisindeki uzaklığı 3,36 cm’den 1,43 cm’ye indi. LOD0 göğüs, bel, kalça, kol ve bacak oranları korundu. Diz için kare 657 kullanıldı. Kalça altı sıkışma ve göğüs U hattı tekrar incelenmeli. İki laboratuvar pozunda diz ters yönde katlandığı için onları anatomik hedeflerden çıkardım. Kayıtlı yürüyüş, koşu ve çömelme geçişi sırasıyla 155, 280 ve 577. karelerde sınandı. Tutunma örneği eski q46 kaydından geldi ve ölçek verisi içermiyordu.

120° yanda üst konturun 4 cm aralıklı profil farkı 2,015 → 1,605 cm, arka profilin 2 cm aralıklı farkı 1,518 → 1,409 cm oldu. Öne uzanmada referansı 5 mm’den fazla aşan yerel alan 23,44 → 19,86 cm² oldu. Bunlar aynı laboratuvar ölçümünün iki sonucu. D3’te yerel yüz açı artışının yüzde 99 değeri 29,90° → 17,94° oldu.

Kil, normal haritası kapalı cilt ve P45 renk ile P42 normal kullanan Blender karşılaştırmasında geniş sırt izi normal haritası kapalıyken de görüldü. Normal dokusu ince kontrastı artırıyor. Ortak cilt malzemelerini değiştirmedim. Unreal cilt gölgelendiricisi ve U çizgisinin son görünümü açık.

## Teknik devir

Üç yeni paket `/Game/Sphirus/Anatomy/AV12_A49/` altında. Aşağıdaki kimlikler SHA-256’nın ilk 12 hanesi.

- `SKM_A49_Body` · 84a434aa2e46
- `SKM_A49_Head` · 7a0cbd784eda
- `ABP_A49_Anatomy` · f8f5d9530798

LOD0 bind ve üçgen sırası korundu. Gövde üçgen sayıları 60.816 / 31.624 / 17.636 / 8.514. Dört yeni şekil ve ChestGuard dört seviyede de var. Alt seviyelerde eksik AV12_U4_Clav, örnek beklemede sıfır. Başta LOD0’da 48, diğerlerinde 24 şekil var. Bu değişimin çalışma maliyeti ölçülmedi.

Üst kolun ana eklem konumu aynı kalırken 120° öne uzanmada correctiveRoot farkı 56,32° ve upperarm_out ölçeği yaklaşık 1,024 / 0,972 / 0,773 çıktı. Düzeltme alanını ölçek içeren dönüşümlerle hesapladım. Gövde grafiğinin A49 kopyası dört düzeltmeyi poz sonrasında bir kez yazar veya sıfırlar. Yükselme 58°–95° arasında devreye girer ve 129°–166° arasında söner. Tek tarafta toplam ağırlık en çok 1. Paylaşılan ShoulderWidth ve yüz son işlemleri yerinde kaldı. Gövde grafikleri üst üste bağlanmamalı.

UE 5.9 CL61469031’de yeni süreçte yükleme, FBX dışa aktarımı, grafik eşliği ve dört çizim seviyesi denetlendi. CL60738873 için derlenmiş ortak eklentiler nedeniyle haricî uyumluluk derlemesi ve yalnız inceleme için bir editör modülü kullandım. Varsayılan proje açılışı, canlı sürücü sırası, yüz DNA’sı ve oyun materyali henüz onaylanmadı. Ortak FromSlide ve ToSlide grafiklerinde Moving Comps bağlantı hatası var. Bu dosyaları değiştirmedim.

A49 yerel inceleme sürümü olarak sabit tutuluyor. Geri dönüş için eski p48 bağları korunuyor. Son kıyafet ve retarget uyarlamasını bu sürüme kilitlemeyin.
