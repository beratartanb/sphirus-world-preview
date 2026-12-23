# SPHIRUS UE 5.9 | Pencere geçişi, el kaldırma, saç ve yokuş (2026-12-23)

Hepsi canlı oyuncu karakterinde açıktır. Yalnızca hareket eklentisinin kodu değişti. Harita, vücut, yüz, kıyafet ve animasyon dosyaları değişmedi. Görsel son karar proje sahibinindir.

## Sonuç

| İş | Durum |
|---|---|
| Pencereden çıkışta kamera ve kol | Düzeldi |
| Dal veya duvar değmeden el kaldırma | Çalışıyor. Dalda fark gözle seçilmiyor |
| Saç rengi | Verandada kızıllık döndü. Güneşte hafif parlaklık var, gözle belirgin değil. Oda içi eskisi gibi |
| Bacakların darbeyi alması | Küçük darbede ölçülüyor, oyun kamerasında görülmüyor. Büyük darbe değişmedi |
| Uzun yokuştaki düşmeler | Kısmen. Taş kenarındakiler gitti, çok dik toprakta sürüyor |

## Ne değişti

- **Pencere:** Karakter dışarı inerken kamera pencere açıklığının hizasına kayıyor. Boştaki kol alçak dirsekle öne uzanıyor.
- **El kaldırma:** Karakter 0,42 saniye ilerisine bakıyor. Önüne yaprak veya katı yüzey çıkacaksa elini önceden kaldırıyor.
- **Saç:** Çatı altındaki koyulaştırma, odanın içi ile veranda için ayrıldı. Renk pencere eşiğinde değil, odadan uzaklaştıkça açılıyor.
- **Bacaklar:** Küçük darbede kalça iki yaylı bacak üstündeymiş gibi çöküp geri geliyor. Tabanlar yerinde kalıyor.
- **Yokuş:** Bir taşın dik yanı, ardında basılacak yer varsa artık düşme başlatmıyor.

## Ölçümler

| Ölçüm | Kapalı veya önceki | Şimdi |
|---|---|---|
| Pencereden indikten sonra kamera ile baş arası, en az (sabit 60 kare) | 40 cm | 99 cm |
| Aynı ölçüm, gerçek hız | 48 cm | 98–112 cm |
| Küçük darbede kalçanın ek hareketi | yok | 3,6 cm (ayaklar 0,2 cm) |
| Beş yokuş rotasında toplam düşme | 7 | 5 |

Yürüme, koşma, depar, dönüş ve üç darbe bir önceki doğrulanmış sürümle aynı rotalarda karşılaştırıldı: hız, yol ve düşme sayısı aynı, basan ayağın ortanca kayması en fazla 0,2 cm/s farklı (sabit hız). Gerçek hızda ortanca kare süresi en fazla 1 ms farklı; yokuşta kayıttan kayda oynuyor (önce 34 ms, şimdi 35, 43 ve 35 ms). Çökme yok, oyun kayıtları değişmedi.

Bu tam karşılaştırma son derlemeden bir öncekinde yapıldı. Son derlemede yalnızca saç değişti; yürüme, depar, bir darbe ve pencere yeniden denendi.

## Bağımsız kör inceleme

İnceleyen hangi karenin yeni olduğunu bilmiyordu. Pencerede yeni sürümü belirgin (%95), duvarda iyi (%85), verandadaki saçta biraz daha iyi (%60) buldu. Dal, küçük darbe ve güneşteki saçta fark görmedi. Pencereden geçerken saçın yarım saniye sarardığını yakaladı. Bu son derlemede düzeltildi, düzeltme ikinci kez bağımsız incelenmedi.

## Açık kalanlar

- Pencereden tırmanırken eller ve ayaklar inandırıcı biçimde bir yere dayanmıyor.
- Küçük darbe zayıf okunuyor.
- Yaklaşık 57° dik toprakta karakter hâlâ kısa düşüyor.
- Yokuşta koşarken arkadan bir engel geçerse kamera tek karede 58 cm öne gelebiliyor.
- Pencereden çıkınca ilk 1–2,5 metrede saç hâlâ siyaha yakın, sonra açılıyor.
- İçeride saçın tepesi koyu ve telsiz bir kütle gibi, ense lambada turuncu.
- Dalda kalkan elin avucu yukarı bakıyor ve doğal durmuyor.
- El kaldırma evin duvarlarında ve ağaç gövdelerinde denenmedi. Gece, yağmur, diğer odalar, HDR çıkışı ve paketlenmiş oyun da denenmedi.

## İlk dakikada denenecekler

1. Evde pencerenin perdesini aç, pencereden çık ve kameraya bak.
2. Bir duvara doğru düz yürü.
3. Verandada dur, saçına bak, sonra güneşe çık.

Ayarlar (0 = eski davranış): `sph.SillLens`, `sph.SillArm`, `sph.Guard`, `sph.LegGive`, `sph.GroundCrest`. Saç: `sph.HairRoof` (1 = eski koyuluk), `sph.HairRough` ve `sph.HairShine` (-1 = malzemenin kendi değeri).

![Pencere, önce ve şimdi](pencere.jpg)
![Duvara yaklaşırken el, kapalı ve açık](duvar.jpg)
![Saç: oda, veranda, güneş](sac.jpg)
