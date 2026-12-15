# SPHIRUS · R195 sonrası karakter incelemesi

**15 Aralık 2026 · Unreal Engine 5.9 CL61469031 · REVIEW_REQUIRED**

**F196 baş ve A196 beden** görsel inceleme için korunan aday. R201 son hareket deneyi. Kayıtlı ML modeli yeniden açıldı ve izole oyuncuda çalıştı. Normal proje açılışı hâlâ engelli. Üretim karakteri değiştirilmedi, estetik kabul bekliyor.

[Ev haritasında oyun kamerası](R201Home.mp4) · [Koşu, duruş ve yürüyüş](R201Search.mp4) · [Teknik devam kaydı](devam.md) · [Önceki R195 raporu](../sphirus-av12-r195-2026-12-15/README.md)

![Özgün portre, F195, F196 ve elenen F197](decision.jpg)

Soldan sağa özgün portre, F195, F196 ve elenen F197. Blender modellerinde kamera aynı. Portrede perspektif ve ışık farklı.

## Yüz, cilt ve saç

F196’da alt kapak desteği, yanak, burun kanadı ve ağız çevresi ayrı katmanlarda değişti. Daha güçlü F197 denemesi ağız ve alt yüz ilişkisi nedeniyle elendi. Sabit görünen bakış, kaşın dış ucu ve ağız içi aydınlatması açık kaldı.

![Unreal test oyuncusunda F195 ve F196](uefront.png)

İki Unreal görüntüsünde bekleme animasyonunun evresi farklı. [Kontrollü bakış, göz kapama ve çene hareketi](mimic.jpg) konuşma kabulü için yeterli değil.

Baş ve bedende mikro normal çarpanı 1,20’den 1,07’ye, speküler çarpan 1,00’dan 0,955’e indirildi. H181 kılavuzları ve H182 saç grupları korundu. H196 materyalinde pürüzlülük 0,849 ve saçılma 0,329 oldu. Gölgede ense tutamları hâlâ birleşiyor. Tepe parlaması ve hareketli yaka teması açık.

![H196 saç malzemesiyle tepe, topuz ve kulak önü](groom.jpg)

<details>
<summary>Blender yüz açıları ve Unreal yakın çekimleri</summary>

| Açı | F195 kil | F196 kil | F195 cilt | F196 cilt |
|---|---|---|---|---|
| Portre | [F195](F195Clay_master.png) | [F196](F196Clay_master.png) | [F195](F195Plain_master.png) | [F196](F196Plain_master.png) |
| Ön | [F195](F195Clay_front.png) | [F196](F196Clay_front.png) | [F195](F195Plain_front.png) | [F196](F196Plain_front.png) |
| Sol ¾ | [F195](F195Clay_left.png) | [F196](F196Clay_left.png) | [F195](F195Plain_left.png) | [F196](F196Plain_left.png) |
| Sağ ¾ | [F195](F195Clay_right.png) | [F196](F196Clay_right.png) | [F195](F195Plain_right.png) | [F196](F196Plain_right.png) |
| Profil | [F195](F195Clay_profile.png) | [F196](F196Clay_profile.png) | [F195](F195Plain_profile.png) | [F196](F196Plain_profile.png) |
| Karşı profil | [F195](F195Clay_reverse.png) | [F196](F196Clay_reverse.png) | [F195](F195Plain_reverse.png) | [F196](F196Plain_reverse.png) |
| Yukarı | [F195](F195Clay_up.png) | [F196](F196Clay_up.png) | [F195](F195Plain_up.png) | [F196](F196Plain_up.png) |
| Aşağı | [F195](F195Clay_down.png) | [F196](F196Clay_down.png) | [F195](F195Plain_down.png) | [F196](F196Plain_down.png) |

Unreal · [Ön](front.png) · [Üç çeyrek](three.png) · [Karşı açı](reverse.png) · [Yan](side.png) · [Tepe](top.png) · [Arka](rear.png) · [Topuz](bun.png) · [Ense](nape.png) · [Ortam](ambient.png) · [Oyuncu](player.png)

</details>

## Beden ve ML Deformer

A195’in oranları ve ağırlıkları korundu. İlk Kimodo çömelmesinde [tek diz yana kaçtı](0041.jpg). İkinci denemede ayaklar sabitlendi ve bacak zincirleri yeniden çözüldü. [Dört açıdan çömelme](0645.jpg) ile [kol kaldırma](0060.jpg) görüntüleri Blender kaynak kontrolleri. Yüksek açıda koltukaltı hâlâ düzleşiyor.

![Solda nötr yardımcı kemikler, sağda oyuncudan örneklenen açıya bağlı diz tepkisi](kneeAB.png)

Diz arkasındaki sıkışma sağda azaldı. Bu kontrol oyuncudan örneklenen yardımcı kemiklerle çevrimdışı yapıldı. Oyuna ikinci bir diz sürücüsü eklenmedi.

ML_R196, 636 taban poz ve 108 ek pozla çalışılan Neural Morph adayı. Oyuncunun Manny bileşeninde tek model, 15 kemik girişi ve ortalama dahil 53 ağırlık var. Tabloda kaynak yüzeyin hedefe **bölgesel en büyük uzaklığı** milimetre cinsinden veriliyor. Daha düşük değer hedefe daha yakın.

| Poz | ML kapalı | R195 | R196 |
|---|---:|---:|---:|
| [140° yana](probe28.jpg) | 8,017 | 2,989 | 2,432 |
| [160° yana](probe32.jpg) | 8,685 | 1,633 | 1,498 |
| [120° öne](probe126.jpg) | 6,918 | 1,871 | 1,625 |
| [Kol salınımı](probe452.jpg) | 9,656 | 1,908 | 1,977 |
| İki kol 150° | 9,473 | 2,060 | 2,468 |
| [Dönüş 38972, kare 188](at188.json) | 4,819 | 5,018 | 5,020 |

![Unreal 140 derece sabit pozda ML kapalı, R195, R196 ve hedef](probe28.jpg)

Unreal sabit poz karşılaştırmasında sol üstte ML kapalı, sağ üstte R195, sol altta R196 ve sağ altta hedef var. Tek kol testleri iyileşti. İki kol 150° pozunda R195, dönüş örneğinde ise ML kapalı yüzey daha yakın kaldı. Test örnekleri model seçimini etkilediği için bağımsız doğrulama açık.

[Ölçümler](heldout.json) · [Girdiler](check.json) · [Veri ayrımı](split.json)

## Hareket ve gerçek oyun görüntüleri

![R201Search koşu, duruş ve yürüyüş](r201-motion.jpg)

R198’de fren sınırı ilk denemedeki ani hız düşüşünü azalttı. Durma mesafesi aynı karşılaştırmada yaklaşık 37 cm uzadı. İkinci koşuda fark daha küçüktü. [Duruş karşılaştırması](stopAB.png) farklı adım evrelerini içeriyor.

| Koşu ve zaman çizelgesi | Durma mesafesi | Kısa komut mesafesi |
|---|---:|---:|
| [R196Run1](R196Run1.csv) | 201,39 cm | 43,6 cm |
| [R196Run2](R196Run2.csv) | 251,31 cm | 44,8 cm |
| [R198Brake](R198Brake.csv) | 238,30 cm | 43,6 cm |
| [R198Repeat](R198Repeat.csv) | 240,71 cm | 44,4 cm |
| [R200Search](R200Search.csv) | 241,82 cm | 5,4 cm |
| [R201Search](R201Search.csv) | 237,77 cm | 6,0 cm |

Kimodo B klipleri doğrudan oynatıldığında [elin şorta girdiği örnek](Kimb.png) ve [üst kol açısı düzeltildikten sonraki sonuç](KimbFix.png) karşılaştırıldı. R201’de arama tablosu sınıf hatası giderildi. Üç B klibi otomatik seçimde görülmedi. Kısa komutun mesafesi 6 cm’de kaldığı için bu dal üretime taşınmadı.

![R201Home ev haritasında gerçek kamera ve oyun pozlaması](home201.jpg)

[Önceki R200Home çekimi](home200.jpg) ve R201Home, ev haritasında izole GameMode ile alındı. Gölgede saç, kadrajı kapatan bitkiler ve giysi teması açık kaldı. Normal açılışta BpGeneratorUltimate içindeki UECPSteamRuntime yüklenemedi. Paketli oyun denenmedi.

## Video arşivi

Unreal kayıtları 1152 × 720 çözünürlükte. H.264 kopyalarının [kare sayıları ve zaman damgaları](verified.json) yerel MOV kayıtlarıyla karşılaştırıldı. R201Home 511 kare ve 12,793 sn, R201Search 701 kare ve 17,544 sn. [Örnekleme süreleri](timing.json) ile [motor ölçümleri](drivers.json) ayrı kaydedildi. GitHub oynatıcı açılmazsa video sayfasından **Download raw file** seçilebilir.

| Ortam | Kayıtlar |
|---|---|
| Unreal · Oyun kamerası | [R200Home](R200Home.mp4) · [R201Home](R201Home.mp4) |
| Unreal · Koşu ve fren | [R196Run1](R196Run1.mp4) · [R196Run2](R196Run2.mp4) · [R198Brake](R198Brake.mp4) · [R198Repeat](R198Repeat.mp4) |
| Unreal · Kontrollü testler | [R196Study](R196Study.mp4) · [R196B](R196B.mp4) · [R198B](R198B.mp4) |
| Unreal · Hareket arama | [R199Search, elendi](R199Search.mp4) · [R200Search](R200Search.mp4) · [R201Search](R201Search.mp4) |
| Blender · 30 kare/sn kaynak hareketi | [İki ayak desteği](Blender_A196_TwoFeet.mp4) · [Diz yardımcıları](Blender_A196_KneeHelpers.mp4) · [Kol kaldırma](Blender_A196_ArmSweep.mp4) |

## Teknik kayıtlar ve geri dönüş

R195’in 439 dosyası için özet değerleri eşleşti. Görsel inceleme adayı R196, son arama deneyi R201. Yerel proje ve çalışma dizinleri yayın kopyasında kısaltıldı. Düzenlenebilir kaynaklar ve oyun paketleri yerel projede korundu.

- [Durum](durum.json) · [Açılış günlükleri](launch-logs.json) · [Varlık yolları ve SHA-256](assets.json) · [Çevrimdışı HTML](index.html)
- [Baş](face_handoff.json) · [Beden](body_handoff.json) · [Saç](hair_handoff.json) · [Hareket](movement_handoff.json)
- [Ayak temasları](contact.json) · [Arama havuzları ve seçilen klipler](selection.json) · [Yerel açılış ve kalan kontroller](devam.md)

