# Ev kamerası ve saha deneyi

| Düşüşün başında 19 örnek | İlk kare eğim değişikliği | En yüksek eğim adımı | En yüksek konum adımı |
|---|---:|---:|---:|
| [Eski takip](Home12/frames.mp4) | 19,98° | 19,98° | 33,74 cm |
| [Düzeltilmiş takip](Home13/frames.mp4) | 1,80° | 3,50° | 7,22 cm |

Eski yaklaşım, tek bir uzun oyun adımında hedef eğime doğrudan varıyordu. Yeni sürümde pivot yüksekliği ile eğim birlikte değişiyor. Sönümlü eğim hesabının zaman adımı en çok 45 ms. Engel yaklaşınca kamera çekilmesi hâlâ hemen uygulanıyor.

[Ölçümler](camera-Home12-Home13.json) gerçek oyun çıktısı. R tuşuyla kontrollü düşüş kullanıldı. İlk düşüş adımında oyun zamanı önceki kayıtta 224,8 ms, yenisinde 45,3 ms ilerledi. [Aynı zamanlar üzerinden sayısal karşılaştırma](same_dt.json) eski zaman dizisiyle 20,00° → 3,53°, yeni diziyle 8,16° → 3,53° verdi. Bu ikinci ölçüm yalnız eğim hesaplamasıdır.

Home13 kaydının [oyuncu kamerası](Home13/frames.mp4) 1024 × 620, 640 kare. [Tanık kamerası](Home13/witness.mp4) 512 × 640, 641 kare. İki dosyanın da kareleri gerçek zaman aralıklarıyla sıkıştırıldı. En uzun aralık 106,65 ms. Kare tekrarı veya yapay ara kare eklenmedi. 2,5–5,5 saniye arasında ML etkisini ayırmak için karakter pozu özellikle sabitlendi. Kapalı ve açık kontrolleri sırasıyla [84. karede](Home13/witness-0084.jpg) ve [62. karede](Home13/witness-0062.jpg). Bu kısım doğal hareket testi dışındadır. Dış kamera farklı pozlama kullanıyor. Dönüşü ve görüşü bitki örtüsünden etkilenebiliyor.

Yakın kapı rotasında kamera ile kapı arasındaki başka bir nesne görünürlük sınamasını engelledi. Kapı arkasından etkileşimi zorlamadım. Engel varken yürüme başlangıcının tekrar seçilmesi ve dar alanda el desteği açık. [Önceki engelsiz veranda yaklaşımı](Porch1/frames.mp4) bağımsız kontrol.
