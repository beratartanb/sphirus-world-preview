# SPHIRUS · R220 A6 | Duruş, fren ve el teması

**16 Aralık 2026 · REVIEW_REQUIRED · Çevrimdışı aday**

R219'un sol elle şort arasındaki kesişimi, A6'da aynı poz üzerinden giderildi. Sağ ayaktaki yanal hareketin başladığı işlem hâlâ araştırılıyor. Üretim oyuncusu, beden oranları, R205 ve ML_R216 korundu. A6 henüz Unreal'da çalıştırılmadı.

![Blender 5.3 · 240. karede aynı kamera ve ışık. Solda R219 kaydından yeniden oluşturulan poz, sağda R220 A6.](A6_look240_45_joint.png)

### Hareket kayıtları

| Video | İçerik | Boyut | Kare |
|---|---|---|---:|
| [R220 A6 · Yan yana karşılaştırma](R220_A6_Blender.mp4) | Blender 5.3 · R219 ve A6 · Ön görünüş, giysi vekilleri, 12,64 sn | 1120 × 830 | 506 |
| [R219Play · Özgün oyun kaydı](R219Play.mp4) | Unreal Engine 5.9 · BP_F219_Test_R219 · Mevcut izole test, 17,54 sn | 1152 × 720 | 702 |

GitHub oynatıcı göstermiyorsa video sayfasındaki **Download raw file** ile MP4'ü indirin. Blender karşılaştırması yalnızca kemik kaydı bulunan 0–505. kareleri özgün zaman aralıklarıyla gösterir. Kamera karakteri merkezde tutar. Görüntü tekrarı ve yapay ara kare kullanılmadı.

### El, uyluk ve koltukaltı

| 506 pozda ölçülen sonuç | R219 kaydından | A6 |
|---|---:|---:|
| El ve uyluk yüzeylerinin kesiştiği kare | 251 | 0 |
| El ve şort vekilinin kesiştiği kare | 299 | 0 |
| 28. karede sol elin üst kol başlangıcına göre ileriliği | 1,60 cm | 1,60 cm |
| 260. karede aynı ölçüm | 14,34 cm | 9,28 cm |
| 433. karede aynı ölçüm | 14,30 cm | 14,30 cm |

![Fren sonunda 260. kare · Sol el yan görünüşü](A6_look260_90_joint.png)

A6'da üst kolun dönüşü temas ihtiyacına göre değişiyor. Gövde dönerken elin öne taşınmasını azaltmak için düşük hızda karakterin yanal ekseni kullanıldı. Koltukaltındaki etki komşu noktalara dağıtıldı. 259. karede, R219'a göre yönü 90°'den fazla değişen yedi üçgen bu düzeltmeyle sıfıra indi.

[Öncesi ve sonrası · 41–43](A6_neighbours42.png) · [474–476](A6_neighbours475.png) · [Arkadan görünüş](A6_look240_180_joint.png) · [Koltukaltı ölçümü](underarm.png) · [433. karede açık kalan el pozu](A6_look433_-44_joint.png)

**Sınır** — A6 hesaplaması komşu gelecek kareleri de kullanıyor. ML katsayıları eski kayıttan alındı. Oyunda anlık uygulanabilirlik, gerçek kumaş ve yeni pozlarla ML davranışı henüz doğrulanmadı. 192. karedeki kol açılması ve sağ fren sonunda önde kalan sol el ayrıca incelenmeli.

### Yürüyüş ve aktarım

![R219Play Unreal · 344, 358 ve 366. kareler](step.png)

358. karede yanal bilek açıklığı sürücüde 12,50 cm, görünür karakterde 3,40 cm. Aynı anda ayaklar ileri eksende 85,91 cm ayrı. Bu tek kare üzerinden bacaklara sabit bir daraltma uygulanmadı.

![R219'un oyun verileri · İki bileşen arasındaki yanal hareket farkı](support.png)

Sağ ayağın alçakta kaldığı iki aralıkta görünür sağ ön ayağın yanal hareket aralığı yaklaşık 5,66 cm. Sürücüde en çok 0,004 cm. Yük ve zemin teması ölçülmedi. Fark son iskelet pozunda görülüyor. Ara pozlar kaydedilmediği için sorumlu düğüm belirlenemedi.

[318–333. kareler](ue_kayma.png) · [362–375. kareler](ue_destek.png) · [Dönüş öncesi](turn.png) · [Son duruş](ue_son.png)

### Teknik kayıtlar ve kalan doğrulama

- [Yöntem, sınırlamalar, test girdileri ve devir notu](DEVIR.md)
- [El mesafeleri ve kesişimler](arm.csv) · [Sol kol](shoulder6_l.csv) · [Sağ kol](shoulder6_r.csv) · [Görsel arşivi](Blender/)
- [702 karede poz ve klipler](stages5.csv) · [Klip süreleri](clips.csv) · [Yönlü ayak ölçümleri](feet.csv) · [Tahmini basış pencereleri](support5.csv)
- [Video zaman denetimi](video6.json) · [Dosya doğrulama listesi](SHA256.txt) · [Önceki R219 raporu](../sphirus-av12-r219-2026-12-16/README.md)

Açık kontroller arasında aynı motor adımında retarget ve post-process ara pozlarını kaydetmek, oyuncu kopyasında gerçek giysiyle eşlenmiş çekim almak, 15 saniyelik bekleme, iki ayakla fren sonrası beşer saniye duruş ve ardışık dönüşleri sınamak var. Estetik kabul ve üretim kararı açık.
