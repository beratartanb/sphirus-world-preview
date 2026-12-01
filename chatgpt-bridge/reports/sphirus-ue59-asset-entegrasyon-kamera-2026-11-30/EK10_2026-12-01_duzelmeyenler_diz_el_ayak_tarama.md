# EK10 — EK9'da düzelmeyenler: diz, ayak, basamak, el başına parmak, serbest hareketlerde kollar, 72 bölgenin taranması (2026-12-01)

İstek: "Düzelmeyenler üzerine çalış." Kapsam EK9 bölüm 4'teki açık kalemlerdir. Bu ek, o kalemlerin her biri için ne yapıldığını, ölçümü ve
hâlâ açık kalanı verir. Ölçümler teknik ölçümdür; kare incelemesi yalnızca belirtilen bölgelerde yapıldı. Görsel kabul kullanıcıdadır.

## 1. Kalem kalem sonuç

| EK9'daki açık kalem | Bulunan neden | Yapılan | Ölçüm (önce → sonra) | Durum |
|---|---|---|---|---|
| Diz duvara giriyor (uyluk 5,4 cm uzun) | Görünen bedenin bacağı aynı ayak ve kalça arasında daha uzun; diz öne taşıyor | Diz koruması: kalça → diz doğrultusunda iz; diz bir yüzeye giriyorsa diz yana (dışa) döndürülüyor. Ayak yerinde kalıyor (bacak, ayağın kendi çerçevesinde yeniden çözülüyor) | Duvar tırmanışı sağ diz −2,4 → +4,6 cm; merdivende sürücünün dizi tahtanın 1,8 cm içindeyken görünen diz +4,1 cm | TEKNİK GEÇTİ (duvar, merdiven); kare: `media/v2_duvar_once_sonra.png` |
| Duvar tırmanışında ayaklar duvardan 19-22 cm uzakta | Klip tutamaklı duvar için; düz duvarda ayak ucu boşta | Bölge ayarı `FootWall`: duran ayak, ayak ucu duvara değene kadar ileri alınıyor | Ayak topuğu-parmak eklemi 19-22 → 7,5-8,9 cm (ayak ucu duvarda) | TEKNİK GEÇTİ. Sınır: yalnızca duran ayak; adım atarken ayak klipteki yerinde (duvardan uzak) |
| Merdivende eller basamağın ~4 cm üstünde | Paketin el ve ayak basamak aralıkları tutarsız | Bölge basamak aralığını bildiriyor; duran el en yakın basamağa dikey oturtuluyor (en çok 9 cm) | Parmak kemiği basamak üstünden 3,3-3,7 → 1,3-1,6 cm | TEKNİK GEÇTİ |
| Parmak pozu iki el için ortak | Tek katman iki eli birden sürüyordu | Parmak katmanları el başına ayrıldı; tutuş ağırlığı her elin kendi "duruyor" durumundan | Merdivende tırmanırken tutan el 0,88, uzanan el 0,08 | TEKNİK GEÇTİ. Sınır: açık el ağırlığı hâlâ iki el için aynı |
| Kol-bacak örtüşmesi (giriş kliplerinde 6-9 cm) | Bölgeye girişte kapsül 3 karede 62 cm kaydırılıyor; el ve ayak hedefleri kaydırmadan önce dünya konumunda hesaplanıyordu (el 12 cm geride, uyluğun 9 cm içinde) | Bölge oynatıcısı (v11) yaptığı kaydırmayı el / ayak hedeflerine de ekliyor; el tahmini kapsüle göre | Giriş klibinin ilk karesi 8,9 → 5,9 cm, sonraki iki kare 5,6 / 0 → 3,0 / 2,6 cm | KISMİ: ilk karede 6-7 cm sürüyor (karakter, montajın başladığını bir kare geç görüyor) |
| Hızlı uzanan el 10-20 cm gecikiyor | Karakterin yazdığı dünya hedefi bir poz karesi eski; yalnızca duran temas için doğru | Hızlı elde (150-350 cm/s) sabitleme bırakılıyor; el klibi izliyor, durunca yeniden sabitleniyor | El hatası p95: merdiven 5,8 → 3,9, duvar 5,2 → 1,5, direk 9,2 → 5,1 cm; en kötü 44 → 19 cm | TEKNİK GEÇTİ |
| (Yeni bulgu) Çember, takla, el üstü, kedi atlayışında kollar yanlış yerde | Görünen bedenin iniş / duruş "eğilme sınırlayıcısı" gövdesi dik olmayan her klipte tavanına (−20° + −20°) yapışıyordu: omuzlar 31 cm, eller 60 cm kayıyordu | Sınırlayıcı, bölge klibi oynarken kapalı | El hatası p95: çember 62 → 12, geri el üstü 58 → 12, kedi atlayışı 58 → 10, dalış taklası 51 → 14 cm | TEKNİK GEÇTİ; kare (çember): `media/v2_zincir_bolgeleri_sonra.png` |
| 60'tan fazla zincir bölgesine bakılmadı | — | 72 bölgenin tamamı kemik kaydedicisiyle kaydedildi ve nesnelere göre çevrimdışı ölçüldü (bölüm 2) | bölüm 2 | ÖLÇÜLDÜ; dört bölgenin karesine bakıldı |
| Tam hız koşuda el görünümü | — | Yalnız koşu testi | Tutuş 0, el sabitleme 0, örtüşme en çok 2,1 cm; kare `media/v2_tam_hiz_kosu.png` | TEKNİK GEÇTİ |

Denenip geri alınan: bölge içinde ayağı dünya konumuna sabitlemek. Hareketli ayakta bir karelik gecikme p95 7 cm, en çok 20-43 cm hata
üretti; kaldırıldı, yerine ayağın kendi çerçevesinde çalışan bacak çözücü geldi (ayak hatası p95 1,1-1,7 cm, önceki düzey).

## 2. 72 bölgenin taranması

Yöntem: her bölge çalıştırılıp sürücü ve görünen iskelet kare kare kaydedildi; el, diz, ayak, gövde, baş ve dirseğin nesnelere işaretli
mesafesi (eksi = içinde), el / ayak izleme hatası ve uzuvların kendi içinde örtüşmesi hesaplandı (`tools/anatomy/sweep_zone.txt`,
`a_sweep.py`). Ham tablolar: `data/anatomy/sweep_s1.txt` (bu turdan önce), `sweep_s4.txt` (son durum).

Bulgu: zincir bölgelerinin nesneleri kök yolculuğundan boyutlandırılmış "sahne blokları"; **sürücü iskeletin kendisi** 72 bölgenin 32'sinde
bir nesnenin 6 cm'den fazla içinden geçiyordu (en kötü 89 cm). Bu, karakterin değil laboratuvar nesnesinin hatası.

| Ölçü | Önce | Sonra |
|---|---|---|
| Temiz bölge (sürücü hiçbir yerde 6 cm'den fazla içeride değil) | 29 | 35 |
| Gövde / diz / el bir nesnenin içinden geçiyor | 32 | 25 |
| Yalnız ayak bir nesnenin içinde (7-26 cm) | 11 | 12 |
| El izleme hatası p95 > 12 cm olan bölge | 43 (en kötü 62 cm) | 22 (en kötü 15,5 cm) |
| Görünen bedende sürücüden 5 cm'den fazla fazla örtüşme | 26 | 19 |

Nesne düzeltmesi: `prop_fit.py` her sahne bloğunun yalnızca bir yüzünü gövdenin dışına çekiyor ve tutunan elin altına çıkıntı ekliyor.
16 bölgeye uygulandı; regresyon testi beşinde bitiş durumunun değiştiğini gösterdi (karakter platformun üstü yerine yerde bitiyordu), bu beş
bölgedeki değişiklik **geri alındı** (`prop_revert.py`). Kalıcı olanlar: BarelyMadeIt, BracedHang, CliffClimb (alt blok), DoubleTicTac,
FreehangStruggle, Ladder_Up, LedgeHang, Paired_HelpEachOther, Paired_PullUp, QuickDropBelow, WallClimb.

Karelerine bakılan zincir bölgeleri (`media/v2_zincir_bolgeleri_sonra.png`): destekli asılma (beden bloğun önünde, eller çıkıntıda;
ayaklar boşta), çember (kollar doğru yönde), zor yetişme (bloğun üstünde), duvar tırmanışı (eller ve ayak uçları duvarda).

## 3. Regresyon

- 72 bölge: 72'si başladı, 72'si yürüme modunda ve ayakta bitti. Bitiş konumu bu turdan önceki teste göre 68 bölgede 25 cm içinde aynı.
  Dördünde karakter klipten sonra daha ileride duruyor: FrontFlip +236 cm, FrontRoll +58, WallRun_L +81, WallRun_R +87. Nedeni
  doğrulanmadı (olası: bölge oynatıcısının hareket bileşeninden sonra çalışması).
- Yürüme / koşu / tam hız koşu (laboratuvar): tutuş ve el sabitleme ağırlığı 0, bacak çözücü 0, el-uyluk örtüşmesi en çok 2,1 cm.
- Ev haritası: kısa yürüme / koşu / zıplama çalıştı, yeni katmanların ağırlığı 0. Önceki ev kaydıyla aynı büyüklükte değerler; aynı
  senaryo olmadığı için birebir karşılaştırma değil.
- Paket: bölüm 5.

## 4. Hâlâ açık

- 25 bölgede sürücü beden nesnenin içinden geçiyor: çitler, pencere pervazları, dar geçit duvarı gibi ince engellerde 7-14 cm; büyükler
  Ladder_SlideDown 88, WallClimb_FromRun 84, Paired_BoostUp 50, CliffClimb 45, StepUp100 28, Hole 27. Bunlar nesnenin klibe göre elle
  yeniden tasarlanmasını istiyor (tek yüz kuralı yetmiyor ya da bitişi bozuyor).
- 12 bölgede ayak nesnenin 7-26 cm içinde (LedgeHang 26, FallingLedgeGrab 25).
- Görünen bedende 19 bölgede 6-14 cm örtüşme (toplanma, takla ve atlayışlarda baldır-göğüs, el-karın): beden oranları; çözülmedi.
- Bölgeye girişin ilk karesinde el-uyluk 6-7 cm.
- Diz koruması yalnızca diz bir yüzeye girerken çalışır; önünde yüzey yokken diz sürücüden yine 13-17 cm öndedir (bilerek).
- Tırmanma zincirlerinde eklenen çıkıntılar küçük bloklar olarak görünüyor.
- Beden animasyon grafiği kaydedilirken çalıştırıcı bir betik hatası veriyor (önizleme örneğinde sahip yok); dosya yazılıyor ve kirli
  paket kalmıyor, ama kayıt günlüğünde "bitti" satırı yok.
- 30 / 60 / 120 FPS bu değişikliklerle yeniden denenmedi.
- 72 bölgenin 68'inin karesine bakılmadı; onlar yalnızca ölçüldü.

## 5. Paket

- Yeniden paketlendi (artımlı pişirme: 253 paket pişti, 3673 atlandı, 0 hata, 24 uyarı). Paket GEÇTİ.
- Açılış testi GEÇTİ: oyun modu doğru (`BP_GM_GR_GraceRanger_C`), karakter doğuyor, günlükte 0 hata ve 0 "Accessed None", 1800 kare.
  Kare: `media/v2_paket_acilis.png`. Pakette girdi sürülemediği için bu yalnızca açılış ve boşta durma testidir.
- Kare süresi: oyun iş parçacığı 4,5 → 5,0 ms (önceki paket → bu paket). Toplam kare süresi 10,7 → 20,0 ms çıktı, ama bu ölçüm
  sırasında editör açıktı ve fark tümüyle ekran kartı süresinde (9,9 → 17,7 ms); editör kapalıyken yeniden ölçülmedi, bu yüzden toplam
  kare süresi için sonuç YOK (karşılaştırılabilir değil).

## 6. Kalıcı kayıtlar

`registry/CHANGELOG.md` (4 yeni satır), `registry/motion-intake-standard.md` 10. bölüm (dünya hedefi yalnızca duran temas için; kapsülü
taşıyan bileşen hedefleri de taşır; dik gövde varsayan katmanlar bölge klibinde kapalı; tarama ve nesne uydurma sırası),
`registry/registry.json` (el pozu kütüphanesi: el başına parmak).
Araçlar `tools/anatomy/`: `m_abp08.txt`, `m_abp09.txt`, `m_p08..m_p16_mcp.py`, `m_z05_mcp.py` (v11), `vz.sh`, `sweep_zone.txt`, `sweep.sh`,
`a_sweep.py`, `a_pin.py`, `prop_fit.py`, `prop_fit.json`, `prop_apply.txt`, `prop_revert.py`, `sheet.ps1`.
Kayıtlar kapılı çalıştırıcıyla yapıldı; depoya asset dosyası gitmedi.
