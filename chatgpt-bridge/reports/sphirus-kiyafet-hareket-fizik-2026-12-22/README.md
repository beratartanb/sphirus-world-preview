# SPHIRUS UE 5.9 · Kıyafet, hareket, darbe ve canlılık raporu

**Dönem:** 13–22 Aralık 2026 · **Oyundaki son sürüm:** N17 · **Hazırlayan:** Claude Code

Bu rapor, 13 Aralık tarihli ana görevden bu yana Claude tarafında yapılan işi toplar. Başlangıç noktası [AV12 p48 raporu](../sphirus-av12-p48-2026-12-13/README.md).

## Kısa sonuç

- Ev sahnesindeki oyuncu beş takım arasında geçiş yapabiliyor. Atlet, uzun kollu, şort, kot, kargo, kemer ve bot oyunda çalışıyor.
- 30 kg'lık cisim 6 m/s ile çarptığında karakter artık düşmüyor, tökezleyip toparlanıyor.
- Dururken etrafa bakıyor, ağırlık değiştiriyor ve efor sonrası soluması görülüyor.
- **Ana görev bütünüyle bitmedi.** Keten gömlek ve saha gömleği oyunda değil. Üretilen hareket klipleri oyuna bağlanmadı. NeDO karşılaştırması ile oyun içi Chaos–Jolt karşılaştırması yapılmadı. Paketlenmiş oyunda performans ölçülmedi.
- Kullanıcının son hâliyle onayladığı tek parça uzun kollu (r28). Diğer parçalar ve darbe tepkileri onay bekliyor.

**Durum sözcükleri:** PASS, oyun içi kayıtta görüldü veya ölçüldü. PARTIAL, çalışıyor ama kusuru var. NOT_TESTED, denenmedi. PASS kullanıcı onayı anlamına gelmez.

![N14 genel denemesi: takımlar, hareket, çömelme, tırmanma klibi, darbeler ve kapı. Kargo bu sürümde henüz botsuzdu.](son-genel-deneme.jpg)

*N14 genel denemesi: takımlar, hareket, çömelme, tırmanma klibi, darbeler ve kapı. Kargo bu sürümde henüz botsuzdu.*

Bazı karelerde saç ve arka plan inceleme ışığı yüzünden aşırı parlak. Oyundaki gerçek görünüm "game" etiketli karelerde.

## Görev paylaşımı

Beden anatomisi, baş, saç ve temel oyuncu sistemi Codex'in işi. Kıyafet, darbe tepkisi, duruş canlılığı ve bunların entegrasyonu Claude'un işi. Bugünkü oyuncu Codex'in kurduğu Mover ve GASP Motion Matching karakteri. Temel çarpma, nefes ve yorgunluk sistemleri de onda hazırdı; burada bunlar ölçüldü ve eksikleri düzeltildi. Bedende görülen kusurlar değiştirilmedi, Codex'e yazıldı.

## Ana görevin maddeleri

| İstenen | Bugünkü durum | Sonuç |
|---|---|---|
| A: yumuşak üst ve ev şortu | Atlet r16 ve Shorts4 oyunda | PARTIAL: şortun iç paçasında küçük çentik |
| B: keten gömlek ve kot | Kot (Jeans12t) oyunda. Keten gömlek motorda denendi, oyuna girmedi | PARTIAL |
| C: saha gömleği, kargo, bot | Kargo15 ve bot oyunda. Gömlek bitmedi, 16 Aralık'ta kullanıcı kararıyla geçildi | PARTIAL |
| Katmanlı takım (sonradan eklendi) | Uzun kollu, kot, kemer ve bot oyunda | Uzun kollu kullanıcı onaylı |
| Chaos Cloth | Şort, kot ve kargo canlı kumaş. Dar üstler, bot ve kemer iskelete bağlı ağ | PASS (oyun içi kayıtlar) |
| NeDO ile Chaos karşılaştırması | Yapılmadı | Başlanmadı |
| Kimodo klipleri | 78 klip üretildi, 8'i Unreal'de ölçüldü | Hiçbiri oyuna girecek düzeyde değil |
| Hareket kusurları | Yürüyüşte ayak sürüklenmesi ve diz atlaması azaltıldı | PARTIAL |
| Darbe, tökezleme, denge | Dört yönden 30 kg / 6 m/s | PASS |
| Üç fizik sisteminin karşılaştırması | Mevcut sistem ve bir Chaos adayı aynı 39 denemeyle ölçüldü. Jolt köprüsü derlendi, oyunda koşulmadı | PARTIAL |
| Canlılık | Duruş molaları, ağırlık aktarma, görünür soluma, kıyafetin nefesi izlemesi | PASS; saç fiziğine bu dönemde dokunulmadı |
| LOD | Üstler, bot ve kemerde 4 LOD; uzaktaki yüz rengi düzeltildi | PARTIAL: gerçek uzaklıkta tam görülemedi |
| Performans | Yalnız editör içi göreli ölçüm | Paketlenmiş oyun NOT_TESTED |

## Kıyafetler

### Oyundaki takımlar

| Takım | Üst | Alt | Ayak ve aksesuar |
|---|---|---|---|
| 0 gece, 1 ev | Atlet r16 | Shorts4 | yok |
| 2 yol | Atlet r16 | Cargo15 | Bot r2 |
| 3 ev B | Atlet a215r5 | Shorts4 | yok |
| 4 yol B | Uzun kollu r28 | Jeans12t, bota sokulu | Bot r2, kemer r6g |

![Kargo takımına bot eklenmesi (N17): önce, sonra ve hareket hâlinde.](kargo-bot.jpg)

*Kargo takımına bot eklenmesi (N17): önce, sonra ve hareket hâlinde.*

### Nasıl ilerledi

1. **13 Aralık, p47 bedeni.** A kıyafeti sıfırdan kuruldu. Yürüyüşte önden görünen deri, kıyafet alanının %1,29'undan %0,013'üne indi (3. ve 8. sürüm).
2. **14 Aralık, A70 ve A104.** İş, kullanıcı kararıyla Codex'in güncel bedenine taşındı. Canlı oyunda karında çıkan iki lekenin nedeni nefesti; atlete ve bel bandına nefes biçimleri eklendi.
3. **14–16 Aralık, R189.** Dar üstler kumaş yerine bedenin düzeltici biçimlerini izleyen iskelet ağına geçti. Kullanıcının isteğiyle atlet göbek hizasına, pantolon düşük bele alındı ve kot bota sokuldu.
4. **20–21 Aralık, A215.** Kürek kemiğinde ve üst kolda çıkan derinin nedeni bulundu: Codex'in makine öğrenimi deformörü bedeni poza göre 1,4 cm'ye kadar dışarı itiyordu ve ölçümler bunu göstermiyordu. Pay, kıyafetin kol kaldırma biçimlerine eklendi.
5. **22 Aralık.** Uzun kollu, kumaş benzetimiyle yeniden döküldü. Kot, kargo ve şortun ağı yeniden kalıplandı.

### A215 bedeninde görünen deri noktaları (çevrimdışı ölçüm, önce → sonra)

| Poz | Uzun kollu | Atlet | Ev B atleti |
|---|---|---|---|
| Yürüyüş | 0 → 0 | 138 → 11 | 45 → 0 |
| Asılma | 308 → 0 | 1392 → 0 | 576 → 0 |
| Kollar yukarıda | 3055 → 42 | 3349 → 4 | 2550 → 0 |

Bu tablo r18, r12 ve a215r5 sürümlerine aittir. Sonraki sürümler oyun içi kayıtlarla denetlendi.

### Bulunan nedenler ve düzeltmeler

| Görünen kusur | Neden | Düzeltme |
|---|---|---|
| Uzun kolluda karın kalıbı ve göğüs altında kırık (r23 görsel FAIL) | Kalıp, oyundaki duruştan farklı bir pozda düzeltiliyordu | Canlı poz kaydı üzerinde kumaş benzetimi (r26), sonra kenar düzeltmesi (r28) |
| Koltuk altında siyah tırtıklı lekeler | Delik değil, yanlış yüzey normali | Recompute Tangent |
| Kot ve kargonun ağında yırtık görüntüsü | Kıvrım dinlenme kalıbının kendisindeydi | Yeni ağ kalıbı ve ağırlıklar. Tırmanışta 60° üstü kıvrım kotta 108 → 13, kargoda 93 → 5 |
| Şort ağında sarkan parçalar ve siyah noktalar | Aynı neden | Shorts2: kıvrım tırmanışta 341 → 80, ayakta 180 → 1. Paça Shorts4'te düzeltildi |
| Kargoda koyu yamalar | Doku eski kalıba aitti | Doğru dokular bağlandı |
| Çömelmede kalça altında yumru | Çarpışma kapsülleri derinin 6 cm'ye kadar dışındaydı | 12 kapsül içeri alındı |
| Kot ve bottan deri çıkması | Kıyafet altındaki deri gizlenmiyordu | Takıma göre beden maskesi |
| Şort belinin tenden ayrık durması | Kumaş çarpışma kalınlığı, 0,9–1,2 cm | Çalışma anında oturtma, yaklaşık 0,4 cm |
| Kargo paçasından bot kayışı ve üst bandının çıkması | Kayış paçadan geniş | Yalnız kargoda gizlendi (N16, N17) |

![Önce ve sonra: uzun kollu, atlet, şort ve sağdan darbe. Darbe karelerindeki 109 ve 81 cm yalnız gösterilen karenin ölçüsüdür; kaydın en geniş değerleri 111 ve 87 cm.](once-sonra.jpg)

*Önce ve sonra: uzun kollu, atlet, şort ve sağdan darbe. Darbe karelerindeki 109 ve 81 cm yalnız gösterilen karenin ölçüsüdür; kaydın en geniş değerleri 111 ve 87 cm.*

![Kargo dokusunun düzeltilmesi (ara sürüm). Uyluk arkasındaki kabartı sonraki kalıpta giderildi.](kargo-doku.jpg)

*Kargo dokusunun düzeltilmesi (ara sürüm). Uyluk arkasındaki kabartı sonraki kalıpta giderildi.*

## Hareket klipleri (Kimodo)

- p48'deki ayak çaprazlamasının nedeni bulundu. Kaynak harekette ayaklar arası en az 8,72 cm iken aktarımdan sonra 4,58 cm'e iniyordu. Aktarım kemik yönlerini kopyalıyor, ayak hedefi kullanmıyordu.
- Ayak hedefli yeni aktarımla 8 klip Unreal'e alındı. Çapraz kare ve elin uyluğa girdiği kare kalmadı.
- Klipler yine de oyuna bağlanmadı: kollar gövdeden açık, parmak uçları zemine giriyor, 90° dönüşler başarısız.
- Koşu dönüşleri ve sprintten duruşlar reddedildi. İniş ve denge adımı klipleri üretilemedi.
- Ekran kartında üretim başladıktan 2–3 dakika sonra bilgisayar üç kez kapandı. Donanım nedeni doğrulanmadı. GPU ile klip üretimi durduruldu.

## Oyundaki hareket düzeltmeleri (22 Aralık)

| Kusur | Önce | Sonra |
|---|---|---|
| Yana yürümeye başlarken sağ ayağın sürüklenmesi | 9,0 cm | 1,3 cm |
| İleri yürürken tek karelik diz atlaması | 7,8 cm | 2,5 cm |
| Sola yürürken tek karelik diz atlaması | 8,2 cm | 1,9 cm |
| Engele sürtünürken tuş bırakılınca ileri fırlama, tepe hız | 377 cm/s | 235 cm/s |

**Kalan:** yürüyüşten duruşta sağ ayak yaklaşık 13 cm kayıyor (kaynak klip). Sprint duruşunda bir kez 10 cm kayma görüldü.

## Darbe ve denge

**14 Aralık ölçümü.** Eski oyuncuda 39 çarpma denendi. 5 kg'lık darbeye görünür tepki yoktu, 30 kg / 6 m/s yalnız itiyordu, sistemde denge adımı bulunmuyordu. İlk Chaos adayı 30 kg / 6 m/s'de 12 denemenin 10'unda düştü ve oyuna alınmadı. Kullanıcı kararı: bu darbe düşürmesin, yalpalatsın veya tökezletsin.

**22 Aralık, bugünkü oyuncu:**

- Düşme eşiği yalnız çarpan cismin payına bakıyor. Koşu hızı artık düşmeye neden olmuyor.
- Toparlanma adımını 25 cm'de kesen zemin ölçüm hatası giderildi.
- Elin tek karede 19 cm atlaması giderildi.
- Sağdan darbeye, hazır bir klipten aynalanan yakalama adımı eklendi. En geniş duruş 111 → 87 cm.
- Önden darbede baş artık 8 yerine 17 cm geriye gidiyor. Ardından gelen öne eğilme 20 → 12 cm.

| Deneme | Sonuç |
|---|---|
| 30 kg / 6 m/s, sağ, sol, ön, arka (N14) | PASS: ayakta kaldı; en geniş duruş 87, 89, 92, 50 cm |
| Yürürken ve sprintte aynı darbe (daha eski sürüm) | PASS, son sürümde yinelenmedi |
| 30 kg / 12 m/s | Düşüyor, istenen davranış |
| Koruyucu el, dar geçit, merdivende veya eğimde darbe, hareketli engel | NOT_TESTED |

**Kalan:** sağdan darbeden toparlanırken sol ayak birkaç santimetre kayıyor (son ölçümlerde 6–8 cm).

![Sağdan 30 kg / 6 m/s darbe, yakalama adımından önce ve sonra (ara sürüm). Adım genişliği daha sonra azaltıldı.](sagdan-darbe.jpg)

*Sağdan 30 kg / 6 m/s darbe, yakalama adımından önce ve sonra (ara sürüm). Adım genişliği daha sonra azaltıldı.*

## Canlılık

- Altı sakin duruş molası dakikada yaklaşık dört kez oynuyor. Ayaklar en çok 0,2 cm oynuyor. Moladan yürüyüşe geçişte ek gecikme yok.
- Omuz hareketi sakinken 0,84 cm, 12 saniyelik sprintten sonra 2,15 cm.
- Mola sırasında E ile etkileşim ve darbe alma PASS.
- Bekleme kol açıklığı için yapılan son değişiklik ölçülebilir fark yaratmadı. Uzun beklemede ortalama açı 10–13°.

![Oyuncu kamerasından 56 saniyelik duruş: çevreye bakış ve ağırlık değiştirme. Kareler aydınlatıldı.](durus-canlilik.jpg)

*Oyuncu kamerasından 56 saniyelik duruş: çevreye bakış ve ağırlık değiştirme. Kareler aydınlatıldı.*

## LOD ve performans

- Karakter uzaklaşınca yüzün griye dönmesi giderildi; alt LOD'lar da doğru malzemeyi kullanıyor.
- Üstler, bot ve kemer için 4 LOD üretildi. Kumaş parçalar tek LOD.
- Kargoda kendi kendine çarpma kapatıldı: kumaş beklemesi 7,36 → 1,22 ms, editör içi kare süresi 33,6 → 27,7 ms. Görünüşte fark görülmedi.
- Bu sayılar editör içidir ve yalnız kendi aralarında karşılaştırılabilir. 60 fps iddiası yoktur.

## Son sürümde denenenler

| Deneme | Sonuç |
|---|---|
| Beş takım arasında geçiş | PASS |
| Botlu kargoyla yürüme, çömelme, tırmanma klibi | PASS (N17) |
| Botlu kargoya sağdan darbe | PASS (N16) |
| Kapı açma ve kayıt | PASS (N14) |
| Kayıttan geri yükleme: konum, kargo ve bot | PASS |
| Botla ev merdivenini çıkma, iki kol | PASS |
| Botla merdivenden inme | NOT_TESTED |
| 2 m bloğa tırmanma, takım 0, 2, 4 | PASS, oyun kamerasından. Yalnız test sırasında var olan geçici blokla |
| Paketlenmiş oyun, fiziksel gamepad | NOT_TESTED |

Ev haritasında tırmanma bloğu yok. Kullanıcı eklenmemesine karar verdi.

**Bağımsız inceleme:** kod bilgisi verilmeyen bir incelemeci iki ara sürüme baktı ve ikisine de "hazır değil" dedi. Bulgularının çoğu ardından düzeltildi. Son sürüm (N17) bağımsız incelemeden geçmedi.

![2 m bloğa tırmanma, oyuncu kamerasından: takım 4, 2 ve 0. Blok yalnız test için eklendi.](duvar-tirmanma.jpg)

*2 m bloğa tırmanma, oyuncu kamerasından: takım 4, 2 ve 0. Blok yalnız test için eklendi.*

## Bilinen kusurlar

- Şortun iç paçasında küçük çentik. Tırmanışta iç bacakta ten görünüyor.
- Kotun ağında küçük büzülme, tırmanışta kırışık.
- Uzun kollunun belinde hafif kabartı.
- Omuz ve göğüs üstünde ince dikiş çizgileri. Tende olduğu için Codex'e bildirildi.

## Araçlar ve çalışma yöntemi

- **MotionQA:** canlı oyuncuyu kaydeder; kare tablosu, hayalet bindirme, ayak kayması ve eklem atlaması ölçümü çıkarır. Testten sonra oyunun kayıt dosyalarını eski hâline getirir.
- **Kıyafet araçları:** poz temelli oturtma, kumaş benzetimi, ağ kalıbı düzeltme, deri maskesi üretimi ve motorun çizdiği yüzeyi dışa yazan editör komutu.
- **Kalıcı beceriler:** `sphirus-quality-standard` ve `sphirus-visual-motion-qa`. Proje becerileri ilk standarda bağlandı, üçüncü taraf becerilerin kaynakları değiştirilmedi.
- Kök nedenler ve tuzaklar ortak bilgi defterine yazıldı.

## Disk temizliği

Silmeler kullanıcı onayıyla yapıldı; Claude'un kendi ara dosyaları bunun dışında.

| Tarih | Silinen | Boyut |
|---|---|---|
| 13 Aralık | Ham video ve inceleme kareleri | 28,7 GB |
| 14 Aralık | Motor önbelleği | 24 GB (15 GB'ı aynı gün geri büyüdü) |
| 14 Aralık | Eski Codex denemeleri, derleme çıktıları, geçici dosyalar ve diğerleri | yaklaşık 41 GB |
| 15 Aralık | Eski kıyafet çıktıları, kurulum kopyaları, eski videolar | 7,2 GB |
| 20 Aralık | 2.153 eski kıyafet dosyası, 2.308 hareket kaydı, 325 birebir kopya | 16,7 GB |
| 21 Aralık | Eski bedene ait 76 laboratuvar dosyası | 2,7 GB |
| 22 Aralık | 30 eski kıyafet varlığı, 27 test kaydı | kayıtlar 1,7 GB |

Boyutlar dosya boyutudur. Sıkıştırılmış dosyalarda gerçek kazanç daha az oldu.

## Geri dönüş

Atlet r15, uzun kollu r22, r26 ve r27, Shorts3, önceki kot ve kargo sürümleri ile değiştirilen kaynakların yedekleri yerel projede duruyor.

## Sıradaki adımlar

1. Kullanıcı kabulü: atlet r16, şort, kot, botlu kargo ve darbe tepkileri.
2. Paketlenmiş oyunda performans ölçümü. Önce diskte yer açılmalı, şu an yaklaşık 10 GB boş.
3. Karar gerektirenler: keten ve saha gömleği, hareket kliplerinin yeniden ele alınması, NeDO ve Jolt karşılaştırmaları.

## Bu yayının kapsamı

Metin ve seçilmiş oyun içi görseller yayımlandı. Oyun varlıkları, satın alınmış içerik, model ağırlıkları ve kaynak kod yerel projede kaldı.
