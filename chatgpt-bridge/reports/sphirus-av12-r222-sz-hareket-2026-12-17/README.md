# SPHIRUS R222 SZ · Karakter anatomisi ve hareket

17 Aralık 2026 · Unreal Engine 5.9 · **REVIEW_REQUIRED**

[20 oyun kaydı ve teknik devir](DEVIR.md) · [24 görsel karşılaştırma](GORSELLER.md) · [23 kabul maddesi](SZ_Kabul.csv) · [Çalışma günlüğü](CALISMA.md) · [R221 Z3](../sphirus-av12-r221-z3-durus-2026-12-16/README.md)

**En belirgin kazanım, koşudan çömelmeye geçişte yanlış kayma seçiminin önlenmesi oldu.** SZ’de dönüş sırasında sol dirseğin gereksiz yükselişi de azaldı. Sağ kolun açılması, bazı temaslar, yüksek kol pozundaki giysi uyumu ve hareket çeşitliliği hâlâ inceleme gerektiriyor. Üretim oyuncusu korunuyor. Estetik onay ve ana karaktere aktarım kararı açık.

| Test | Görüntüde ve ölçümde kalan sonuç |
|---|---|
| Omuz ve ML | Kol yükselirken omuz da yükseliyor. Yüklü kavrama, U4 katkısı ve bütün yüzeyin davranışı açık. |
| Bekleme ve fren | Dört açılışta sekiz fren görüldü. Kısa beklemelerde eller birbirine yakın pozlara dönüyor. |
| Koşu ve yön değişimi | Sol dirsek daha aşağıdan dönüyor. Sağ kol takip hareketinde fazla açılıyor. |
| Çömelme ve temas | Sabit zaman aralığında taban yüksekliği azaldı. Köşede önkol ve parmak temasları kaldı. |
| Oyun ve yeniden açılış | İzole oyuncu yeniden çalıştı. Standart açılış, iki Blueprint ve kesintisiz kayıt kabulü açık. |

## 1. Omuz kuşağı, sırt ve ML

[İlk kaldırma](NZSZLift.mp4) · [Tekrar](NZSZLiftB.mp4) · [Doğrudan disk yazımı](NZSZLiftC.mp4) · [Açılar ve eğriler](sz_lift_angles.csv)

İlk kayıtta üst kolun gövdeye göre en yüksek açısı solda 158,93°, sağda 160,83° oldu. 7,89 saniyede sol omuz kolla birlikte yükseliyor. 5,69 saniyede yakayla kol ağzı arasında ten görünüyor. İki A51 High eğrisi 1’e ulaştı. AV12_U4_Clav sıfırda kaldı. Bu tek başına köprücük kemiğinin hareket etmediğini göstermez.

![Unreal kontrollü kol yükselişi. Üst sıra CArm, alt sıra SZ. Kolların yönleri farklı.](SZOmuz.png)

Aynı kemik pozlarında [sol koltuk altı hesabı](sz_layers.csv) 54 koşu, 52 kaldırma ve 48 giriş örneğini kapsıyor. Koşuda sabit formdaki sorunlu poz sayısı ML kapalıyken 22, açıkken 21 oldu. Poza bağlı düzeltmelerle her iki durumda da sıfırdı. Bu bölgede güvenilir yeni hedef yüzey oluşmadığından ML_R216 yeniden eğitilmedi. Sonuç tüm omuzun anatomik kabulünü sağlamıyor.

![Blender yüzey incelemesi. Aynı oyun pozunda solda ML kapalı, sağda açık. Kırmızı alanlar kesişimleri gösterir.](SZKatman.png)

## 2. Duruş, eller ve ağırlık aktarımı

[Önden bekleme](NZSZIdle.mp4) · [Profil](NZSZProfile.mp4) · [Sekiz frenin ölçümü](sz_brake_steps.csv)

Eller 4,4 saniyede uylukların yanına yakın. 15,72 saniyede sol avuç fazla dışa dönüyor. Kıyafetin kapattığı bölgelerde bel ve omurga biçimine kalıcı müdahale yapılmadı.

![Üst sıra R221 Z3, orta sıra SZ, alt sıra SZ profili. İki SZ çekimi ayrı açılışlardan.](SZDurus.png)

Fren öncesi tepe hız 180 cm/sn. Dört açılışta iki ayrı komut zamanlaması tekrarlandı. Son temas dört kez sol, dört kez sağ ayakta kaldı. Son temastan sonra 5,13–9,00 saniye bekleme kaydedildi. Bu dört videodaki en uzun görüntü aralığı 41,25 ms.

[Kayıt A](VerifySZA.mp4) · [Kayıt B](VerifySZB.mp4) · [A tekrarı](VerifySZC.mp4) · [B tekrarı](VerifySZD.mp4)

![Üst sırada son küçük düzeltme solda, alt sırada son basış sağda.](SZFrenAB.png)

Uzun beklemenin son saniyesinde A’da sol ve sağ diz bükülmesi 17,9° ve 10,1°, B’de 8,9° ve 13,7°. Duruş farkı görülse de kısa beklemede eller ve dizler benzer konuma dönüyor. Basış verisi ve pelvisin konumu, ayaktaki kuvveti doğrudan ölçmez.

## 3. Yürüyüş, koşu ve dönüş

[R221 kontrolü](../sphirus-av12-r221-z3-durus-2026-12-16/ZTurn4.mp4) · [SZ koşu kaydı](NZSZRun.mp4) · [Aynı karede animasyon aşamaları](sz_turn_stages.csv)

17,916 saniyede sol dirsek Arc düzeltmesinin girişinde omuzdan 2,46 cm yukarıda, çıkışında 8,22 cm aşağıda. 18,216 saniyede sağ dirseğin omuz ekseninde yana izdüşümü retarget çıkışında 8,36 cm, Arc girişinde 11,47 cm ve çıkışında 11,11 cm. Kalan açılma önceki katmanda büyüyor. Kimodo katkısı seçilmiş üst kol yönleriyle sınırlı.

![Üst sıra ZTurn4, alt sıra SZ. Sağ kolun takip hareketi son sütunda.](SZViraj.png)

## 4. Çömelme, duvar, arazi ve giysi

[Kontrol](NZControl.mp4) · [SZ ile aynı girdi](NZSZFloor.mp4) · [Zaman aralıkları](choice_windows.csv) · [GASP kararları](intent.csv)

Kontrolde yavaşlayan oyuncu 11,5737 saniyede kayma klibine geçti. SZ’de 11,5855 saniyede önceki hız 208,33 cm/sn iken normal çömelme korundu. Kayma klibi kontrolün 100 pozunda iki kez, SZ’nin 99 pozunda sıfır kez seçildi.

| En alçaktaki tabanın en yüksek mesafesi | Kontrol | SZ |
|---|---:|---:|
| İlk uçuş dahil geçiş | 13,28 cm | 6,02 cm |
| 11,594–14,653 sn, her kayıtta 92 poz | 1,20 cm | 0,17 cm |

![Üstte kontrol, altta SZ. Koşudan çömelmeye geçiş.](SZEsik.png)

[Yan duvar](NZSZWall.mp4) çekiminde 597 pozda önkol–gövde kesişimi hesaplanmadı. [Önden yaklaşmada](NZSZEntry.mp4) 12,766 saniyede sağ önkol gövdeyle kesişti. [40 sınırındaki kayıtta](NZSZ40.mp4) 14,842 saniyede sol parmaklar şortla kesişiyor. Bileği 4° döndüren çevrimdışı çözüm o pozda 118 üçgen çiftini sıfırladı. Duvar temasıyla birlikte gerçek zamanda doğrulanmadı.

[Basamak testi](NZSZSteps.mp4) farklı tekrarlarda aynı iniş klibini seçmedi. Jolt çevrimdışı geometri karşılaştırmasında kullanıldı. Oyuncuda denge denetimi ve yüklü tutunma doğrulanmadı.

## 5. İzole oyuncu ve kabul durumu

[Oyuncu kamerası](NZSZLive.mp4) · [15 ana kaydın ölçümü](sz_runs_stats.csv) · [Kayıt aralıkları](sz_gaps.csv) · [Tüm denemelerin kabul tablosu](R222_Kabul.csv)

15 ana kayıtta 10.491 görüntü ve 10.483 kemik pozu değerlendirildi. İncelenen yüzey hesabında el–uyluk ve iki uyluk arasında kesişim çıkmadı. El–şort için solda ve sağda birer, önkol–gövde için solda beş, sağda bir sorunlu poz kaldı. Bunlar son GPU yüzeyinin tam denetimi değildir.

Ana kayıtlarda 100 ms üzeri 32 aralık var. Kaldırma tekrarında 6,174 saniye, oyuncu kamerasında 5,324 saniye boşluk görüldü. Kare tekrarıyla kapatılmadı. Canlı yön değişiklikleri test girdileriyle yapıldı. Fiziksel klavye kontrolü ile normal proje açılışı açık.

**Yayın kapsamı** · 221 yerel kayıt arasından 15 ana SZ çekimi, dört ek fren kaydı ve bir çömelme kontrolü yayımlandı. Özel görseller, düzenlenebilir kaynaklar ve yerel başlatıcılar yayına dahil edilmedi. Görsel denetim zaman kodlu kareleri kapsıyor. Bütün kayıtların kesintisiz normal hız incelemesi açık.

[İncelenen anlar](visual_review.csv) · [Dosya doğrulama listesi](SHA256.txt)
