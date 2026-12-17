# SPHIRUS R223 S · Duruş ve hareket

17 Aralık 2026 · Unreal Engine 5.9 · **REVIEW_REQUIRED** · İzole oyun adayı

[29 tam video](VIDEO.md) · [Görsel karşılaştırmalar](GORSELLER.md) · [25 kontrol](KABUL.md) · [Ölçümler](results.csv) · [R222 SZ](../sphirus-av12-r222-sz-hareket-2026-12-17/README.md)

**Dizler sakin duruşta daha az bükülü. Dirsekler gövdeye yaklaştı.** Sağ el hâlâ şorttan fazla uzaklaşabiliyor. Dar geçişte ayakların çaprazlaşması ve yüksek kolda tişörtün açılması sürüyor. Üretim karakteri değişmedi. Görsel kabul ve aktarım kararı açık.

## Dizler artık yükü nasıl taşıyor?

Solda değişiklikleri kapatılmış KBase, sağda SIdle. İkisi de gerçek oyun kaydı. KBase, R223 derlemesindeki kontrol ayarı. Eski R222 SZ modülünün doğrudan tekrarı ayrıca [A0](A0.mp4) olarak saklandı.

![Ön, profil ve arka görüntülerde KBase ve SIdle](Durus.png)

| Son beş saniyenin ortancası | KBase | SIdle |
|---|---:|---:|
| Sol / sağ diz bükülmesi | 10,37° / 11,45° | 5,27° / 8,50° |
| Sol / sağ dirseğin üst kola göre yanal uzaklığı | 5,23 / 4,42 cm | 3,72 / 2,75 cm |
| Sol / sağ elin şorta en yakın mesafesi¹ | 0,82 / 0,81 cm | 0,49 / 1,00 cm |

Diz ve dirsek için çekim başına 150 poz kullanıldı. Pelvisin yüksekliği ve eğimi iki bacağın erişimine göre değişiyor. Daha dik duruş profilde özellikle diz önünde okunuyor. Destek tarafı taban yakınlığı ve yatay hareketten tahmin edildi. Kuvvet ölçülmedi.

¹ El değerlerinde ayrı bir örnekleme var. 18. saniyeden sonra altı pozda bir, işlemcide hesaplanan yüzeyler kullanıldı. [Mesafeler](distance.csv) · [Kemik aşamaları](stages.csv) · [Duruş videosu](SIdle.mp4)

## Kolların sabit aralıkla durmasını ne azalttı?

Retarget aşaması, omuz pozu ve giysi koruması birlikte ele alındı. Koruma tamamen kapatılınca JNopad testinde her iki el de 687 pozun tamamında şortla kesişti. Sakin durumda dirsek düzlemi, önkol ve bilek birlikte ayarlandı. Sol el yaklaştı. Sağ eldeki mesafe artışı yüzünden bu madde kısmen açık.

![Kontrol ve kol, bacak, birleşik müdahale](ABCD.png)

[IA, IB, IC ve ID karşılaştırması](ABCD.png) sırasıyla kontrol, bacak, kol ve iki değişikliğin birleşimini gösteriyor. Bu ara deneylerden sonraki S derlemesinin sonucu üstteki KBase ve SIdle çiftinde görülüyor.

## Hareketten çıkarken aynı doğallık korunuyor mu?

**Kısmen.** Altı frende yük tarafı üç kez sol, üç kez sağ olarak tahmin edildi. 1,4 saniyede altı örnek de çift desteğe döndü. Bazı bitişler birbirine fazla benziyor. [Sol giriş](LLeft.mp4) · [Sağ giriş](LRight.mp4) · [Fren ölçümleri](braking.csv)

![Duvar önünde aynı komut sürerken iki farklı S kaydı](SonDar.png)

QWall çekiminde 1.106 pozun 404’ünde bacak yüzeyleri kesişti. Serbest ayağın toparlanma adımı ve arka uyluk desteğiyle SWall çekiminde 1.100 pozun 28’inde kesişme görüldü. SWallB tekrarında 2.188 pozda kesişme bulunmadı. Adım evresi ve kayıt zamanları farklı. Ayaklar ikinci çekimde de birbirine fazla yaklaşıyor.

[Oyuncu kamerası](SLive.mp4) · [Sabit kamera](SView.mp4) · [Kesişmeler](risks.csv)

## Diğer bulgular

| Alan | Bulgular ve sınırlar |
|---|---|
| Omuz ve yüzey | Sol üst kolda 24212 numaralı üçgenin alanı ML uygulanmadan önce 11,703 mm²’den 0,200 mm²’ye düştü. ML ile 0,288 mm² oldu. [Yüzey incelemesi](normal_detail.csv) |
| ML Deformer | ML_R216 korundu. Yedi pozda dört yüzey katmanı yeniden açıldı. [İlk denemede](unguarded.csv) görülen üç yerel terslenme [sınırlandırılmış hedeflerde](targets.csv) görülmedi. Hedeflerin anatomi ve eğitim dışı hareket kabulü açık. Yeni eğitim yapılmadı. |
| Kimodo ve GASP | 25 kaynak arasından dört duruşa geçiş klibi seçildi. Kol, gövde, pelvis ve bacak yönleri denendi. Kök ve temas GASP’ta kaldı. İki stil denemesi ana ayarda kapalı. [Fren karşılaştırması](YeniFren.png) |
| Yük ve giysi | 2 kg yaylı Chaos testinde hedef bilekten parmak köklerine taşındı. Kavrama ve asılma sağlanmadı. Kol yukarıdayken tişört açılıyor. [Giysi incelemesi](Giysi.md) |
| Çevre ve Jolt | JoltLab çevrimdışı çalıştı. Düzlem kestirimi ve aynı üçgen sorgusu ayrıldı. İki klipte 1.074’er sorgu var. Aynı üçgende fark 0,000018 cm altında kaldı. Oyuncu üzerinde canlı Jolt faydası doğrulanmadı. [Basamak kontrolü](JSteps_JoltChecked.csv) |
| Hız ve temas | ST30, ST40 ve ST60 için sırasıyla 537, 716 ve 1.073 poz incelendi. Sol el ST30’da bir örnekte şortla kesişti. Duvar o anda eli kapattı. [Hız karşılaştırması](SonHiz.png) |

## Teknik durum ve tekrar

- Sph223Lab, S ayarı 124051. L_Sph_MoveTest haritasında BP_F219_Test_R219 ve BP_GM_F219_Test_R219 çalıştırıldı. A215 beden, F219 baş, H215 saç, Wear48 giysi, MI_A202_Body ve ML_R216 korundu. Kimodo, U4 ve yük denemeleri ayrı ayarlardır.
- İzole başlatıcı BpGeneratorUltimate eklentisini yalnız o süreçte devre dışı bıraktı. Normal açılış UECPSteamRuntime yüklenirken durdu. Ayrı uyumluluk derlemesi Steam desteği kapalıyken açıldı. FromSlide ve ToSlide içindeki Moving Comps bağlantılarıyla AV12_OnVals uyarısı açık. Projenin olağan açılışına veya manuel oynanışa onay verilmedi.
- Yerel R223 çalışmasında `Open-R223.ps1 -CheckOnly` 12 aday dosyası ve 11 korunan dosyayı denetler. `-Mode control`, `-Mode idle`, `-Mode wall` ve `-Mode exit` ayrı tekrarlar içindir. Çıkışta geçici modüller kapanır. R222 SZ’ye dönüş için önceki başlatıcı korunmuştur. Proje ve başlatıcılar özel çalışma alanındadır.
- [61 çekimin ölçümleri](results.csv) 50.176 poz ve 50.220 video karesi içeriyor. 100 ms üzerindeki 12 kayıt aralığı listeye dahil. Video örnekleme hızı ile oyun zaman adımı ayrı tutuldu. Eski doğrulama takımında dört girdi eksik olduğundan çevrimdışı ölçümler geçicidir.
- 25 kontrolden 11’i kısmi, 13’ü açık. Birinde yalnızca çevrimdışı sorgular eşleşti. Görsel kabul tüm satırlarda açık. [Kabul CSV](R223_Kabul.csv) · [Dosya özetleri](SHA256.txt)

Bu yayında oyun görüntüleri, tanı çizimleri ve ölçümler yer alıyor. Özel sanat referansları, düzenlenebilir kaynaklar, ham kayıtlar ve lisanslı varlık dosyaları yerelde tutuldu.
