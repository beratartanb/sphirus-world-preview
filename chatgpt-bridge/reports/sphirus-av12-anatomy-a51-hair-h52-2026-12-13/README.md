# SPHIRUS · AV12 A51 beden ve H52 saç raporu

13 Aralık 2026 · Unreal Engine 5.9 · İnceleme adayı

| İstenen | Yapılan | Oyun içinde kanıt | Kalan |
|---|---|---|---|
| Beden kimliğini koruyarak anatomiyi düzeltmek | A51'de omuz, boyun, gövde, önkol, kalça ve bacak geçişleri düzenlendi. | Yeniden açılan test karakterinde A51 beden, baş ve anatomik grafik birlikte çalıştı. | Omuzun arka geçişi, koltukaltı, çene altı, sırt izi ve göğüs altı kıvrımı kısmen açık. |
| Cilt ve LOD sürekliliği | A50 cilt ataması korundu. Yeni omuz ve boyun şekilleri dört LOD'a aktarıldı. | Oyun kaydında A50 cilt ataması sürdü. Beden ve başta dört seviye ayrı ayrı sınandı. | Doğal mesafe geçişleri ve yakın planda alt LOD silueti onaylanmadı. |
| Referanstaki alçak topuz | H52 için yeniden düzenlenebilir kılavuzlar, iki saç grubu, materyaller ve baş bağları kaydedildi. | Yürüyüş ve yön değiştirmede yeni saç grupları A51 başıyla yüklendi. Kulak arkasındaki keskin kapak görünümü giderildi. | Güçlü ışıkta parlama, ense çizgisinin düzenliliği, hızlı dönüşte temas ve yaka uyumu açık. |

**Beden ve saç için ayrı ayrı REVIEW_REQUIRED.** Kullanıcı adına görsel onay verilmedi. A50 geri dönüş noktası korundu. Üretim karakteri değiştirilmedi.

## Anatomi

- **Omuz ve koltukaltı.** 120–150° aralığında birden fazla profilden yüksek açı düzeltmesi çıkarıldı. 140° arka görünümde kırılma azaldı, çizgi sürüyor. Tek bir kemiğin kaynak olduğu doğrulanmadı. Blender'da görünen yuvarlak gölgenin bir bölümü ayrık köşe normallerinden kaynaklandı. LOD0'da incelenen 200 köşede iki pozda konum ayrılması görülmedi. UV ve morph eşlemeleri korundu.
- **Boyun.** A49 ağırlıkları korunarak eğilme ve sağ-sol dönüş için üç yönlü düzeltme eklendi. 40° eğilme ile 60° dönüşün birleşiminde keskinlik azaldı. Çapraz kat hâlâ görünüyor. Yüz kimliği değiştirilmedi.
- **Sırt ve gövde.** Normal haritası kapalıyken geniş iz görünmeye devam etti. Sırt, alt kıvrım ve karın için ayrı yüzey katmanları işlendi. Göğüs hacmini küçültme yoluna gidilmedi. Bu turda yeni cilt haritası üretilmedi.
- **Kalça ve uzuvlar.** Yüksek dizde ikinci konturun bir kısmının diğer bacaktan geldiği renkli ayrım kontrolünde görüldü. Yalnız aynı taraftaki sıkışma düzeltildi. Önkol, dirsek, diz ve baldır çevresi işlendi. Avuç ve ayak tabanında önceki form korundu. Taban görüntüsü ve dizdeki mikro ayrıntı ek inceleme gerektiriyor.

Kaydedilmiş grafiğin dört yön dizisinde 341'er sentetik giriş sınandı. İlk üç dizide gidiş ve dönüş aynı ağırlıkları verdi. Bu ölçüm bağımsız canlı animasyon karelerini temsil etmiyor. U4_Clav testlerde sıfır kaldı. Alt LOD'larda bulunmadığı için etkinleştirilmeden önce yeniden değerlendirilmeli.

## Saç

Yeni referansa göre alçak, gevşek bir topuz ve yüz çevresinde serbest tutamlar kullanıldı. H51e'deki parlak şerit ve kulak arkasında açığa çıkan koyu yüzey incelendi. H52'de ense akışı değiştirildi, eski saç derisi kapağı yalnız test kopyasında gizlendi ve önceki oyun saçının materyalinden bağımsız kopyalar oluşturuldu.

Ana grupta 78.503, serbest grupta 2.128 tel var. Blender kaynağı ve Alembic dosyaları yeniden açıldığında kökler ve nokta dizileri eşleşti. Ana grup başa bağlı, yalnız serbest grup simülasyon kullanıyor. Yaklaşık 6 kare/sn hızında örneklenen 7,84 saniyelik yön değiştirme kaydı hızlı titremeyi elemek için yetersiz.

## Oyun ölçümü

Aynı ev haritasında 1152 × 720 çözünürlükte otomatik klavye girdisiyle 5–18 saniye aralığı karşılaştırıldı. Süreler milisaniyedir.

| Sürüm | Örnek | Kare p50 / p95 | GPU p50 / p95 | Cihaz VRAM tepe değeri |
|---|---:|---:|---:|---:|
| A50 ve H1 | 575 | 20,78 / 22,85 | 19,91 / 21,13 | 7214 MiB |
| A51 ve H52 | 554 | 21,59 / 24,01 | 20,56 / 22,35 | 7302 MiB |

Ortanca GPU süresi 0,65 ms arttı. Ölçüm tüm sahneyi ve her iki modülü kapsıyor. Saçın tek başına maliyeti ayrıştırılmadı. VRAM değeri süreç boyunca tüm cihaz için örneklendi.

19. saniyeden sonraki yakın incelemede ek ışık ve ayrı kamera kullanıldı. Mesafe örneklerinde beden ve baş LOD0'da kaldı. Zorlanmış 0 → 1 → 2 → 3 → otomatik testinde seviyeler değişti. Yakına zorlanan LOD3'te çene silueti bozuldu.

## Açılış ve devir

Varsayılan açılışta BpGeneratorUltimate eklentisinin UECPSteamRuntime modülü yüklenemedi. Başarılı oyun testlerinde bu eklenti süreç bazında dışlandı. FromSlide ve ToSlide bağlantı hataları ayrıca kaydedildi. Ortak eklenti ve hareket paketleri değiştirilmedi.

Son kıyafet uyarlaması henüz bu sürüme kilitlenmemeli. Başın referans pozu, saç derisi, UV, topoloji, LOD veya iskelet koşulları değişirse iki saç bağı yeniden doğrulanmalı.

Bu yayın metin raporudur. Karşılaştırma görüntüleri, ham test kayıtları, düzenlenebilir kaynaklar ve iki modülün ayrıntılı devir dosyaları yerel projede saklanıyor.

[Önceki A50 raporu](https://github.com/beratartanb/sphirus-world-preview/blob/06939e302fc7475f646e26dbeeabd16bd6d6b83d/chatgpt-bridge/reports/sphirus-av12-anatomy-a50-2026-12-13/README.md)
