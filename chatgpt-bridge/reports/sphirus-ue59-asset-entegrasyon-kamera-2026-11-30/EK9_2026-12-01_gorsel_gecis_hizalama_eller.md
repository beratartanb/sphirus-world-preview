# EK9 — Görsel geçiş: hizalama, el duruşu, uzuvların iç içe girmesi; MetaHuman el pozu kütüphanesi (2026-12-01)

Kullanıcı gözlemi: "Denemelerin neredeyse hepsinde hâlâ hizalama sıkıntısı, ellerin biçimsiz duruşu ve kolun bacağın birbirine girmesi var."
İkinci soru: "MetaHuman hand pose library'yi kullanıyor muyuz?"

## 0. Önce dürüst tespit

Gözlem doğruydu. Önceki raporlarda (EK7, EK8) "el hatası 1-4 cm" gibi değerler **görünen elin sürücü iskeletin eline** uzaklığıydı; sürücünün kendisinin
nesneye (direk, kenar, basamak) göre doğru yerde olup olmadığını ölçmüyordu ve kareler gözle incelenmemişti. Bu turda kareler tek tek incelendi; eski
karelerde eller kenarı tutmuyor, direk dizin içinden geçiyor, asılırken ayaklar zemine değiyordu (`media/v_*_once.png`).

Yöntem değişti (kalıcı): her tutunma pozu için oyun durdurulup aynı kare (a) görünen beden, (b) sürücü iskelet, (c) el yakın çekimi olarak yakalanıyor
ve el / parmak / ayak / diz kemiklerinin nesne yüzeyine **işaretli mesafesi** ölçülüyor (eksi değer = nesnenin içinde). Araç: `tools/anatomy/vis_zone.txt`.
Uzuvların birbirine girmesi için kapsül tabanlı ölçüm: `tools/anatomy/a_self.py`.

## 1. Bulunan kök nedenler ve çözümler

| Sorun | Kök neden | Kanıt | Uygulanan çözüm | Sonuç | Açık kalan |
|---|---|---|---|---|---|
| Her klip geçişinde eller 2-3 kare savruluyor | Karakter, sürücü el konumunu, bölge oynatıcısı kapsülü kaydırdıktan **sonra** ama poz güncellenmeden **önce** okuyordu (eski poz + yeni kapsül). Benim EK8'de eklediğim "bir kare ileri taşıma" bu hatayı ikiye katlıyordu | Direk: her yeni klibin ilk iki karesinde el hatası 73 ve 35 cm | Bölge oynatıcısı artık karakterden sonra, karakterin iskeletinden önce çalışıyor (tik sırası) | Aynı karelerde 4,1 ve 0,2 cm | Hızlı uzanan elde 10-20 cm'lik kısa gecikme sürüyor (el havadayken) |
| Tutunan el, tuttuğu yüzeye göre dönük duruyor | El konumu sürücüye sabitleniyor ama **dönüşü** ön kola göre korunuyordu; kol yeniden çözülünce el de dönüyordu | Tırmanışta görünen elin dönüşü sürücüden ort. 31-49°, en çok 148° sapıyor (yürüyüşte 4-8°) | Tırmanışta el dönüşü de sürücü elden alınıyor (var olan avuç dönüşü sahibi üzerinden) | Ort. 2-7° | Geçiş anlarında kısa süreli 45-84° tepe değerleri |
| Geçişlerde tüm beden 20-35 cm oynuyor | Paket kliplerinin kök tabanları farklı (yerde, kenarda, başlangıç noktasında). Oynatıcı 183 geçişi kapsül kaydırarak telafi ediyordu: 70'i 30 cm üstü, 13'ü 120 cm üstü, en büyüğü 764 cm. Kaydırma ile poz harmanı hiç tam eşzamanlı değildi | Geçiş karelerinde sürücü el 27 cm sıçrıyor | Kaynağında düzeltildi: 123 bölge klibinin kökü tek kurala çekildi (kök kalçanın altında). Poz değişmedi (0,0 cm) | Geçiş kaydırmaları artık yalnızca gerçek poz farkı: 109 geçişin 98'i 15 cm altı, en büyüğü 39 cm. Kapsülün kare başı en büyük adımı direk 52 → 26, destekli asılma 39 → 29, merdiven 32 → 26, kenar asılma 61 → 31 cm (duvarda 18 → 26 cm: arttı) | 11 geçişte 15-39 cm gerçek poz farkı var (harmanla geçiliyor) |
| Eller / ayaklar nesneye oturmuyor, direk dizden geçiyor | Laboratuvar nesneleri kök yolculuğuna göre ölçülendirilmişti, klibin temas noktalarına göre değil | Sürücü iskelette bile: direkte eller ve kaval kemiği direğin içinde; destekli asılmada parmak uçları bloğun 9 cm, ayak uçları 8 cm içinde; kenar asılmada ayak uçları zeminin 2-4 cm içinde | Nesneler sürücünün temas kemiklerine göre yeniden kuruldu: direk 20 → 10 cm çap; destekli asılmada paketin klibi yürünen yüzeyin 13 cm altındaki bir çıkıntıyı tutuyor (çıkıntı eklendi); kenar asılmada çıkıntı 31,5 cm aşağıda, platform 228 → 262 cm; duvar 8 cm geri; merdiven basamakları 3,6 cm yukarı | Destekli asılma: parmak ucu kemiği −9 → −0,3..−1,8 cm, ayak ucu −8 → +4 cm. Kenar asılma: parmaklar 0,4-1,3 cm, ayaklar yerden yukarıda. Görüntü: `media/v_*_sonra.png` | Duvar tırmanışı: ayaklar duvardan 19-22 cm uzakta (klip tutamaklı duvar için yapılmış), görünen sağ diz 2,4 cm içeride. Merdiven: eller basamağın yaklaşık 4 cm üstünde (paketin el ve ayak basamak aralıkları 5-8 cm tutarsız) |
| Parmaklar şekilsiz | Tırmanışta parmak katmanları kapatılmıştı; parmaklar klibin başka iskeletten aktarılan yarı açık hâlindeydi. Eski tutma pozu ise sıkı yumruktu | El yakın çekimleri | MetaHuman el pozu kütüphanesi bağlandı (bölüm 2). Tutma pozu yalnızca el gerçekten sabitken (tutunurken) uygulanıyor; ağırlık bölge türüne göre: basamak / çubuk 1,0, kenar / direk 0,7, duvar 0,6 | Oyunda ölçülen ağırlıklar 1,0 / 0,7 / 0,6; serbest elde poz bırakılıyor | Parmak katmanı iki el için ortak (tek elin tutup diğerinin açık durması yok) |
| Kol ve bacağın birbirine girmesi | Üç kaynak ayrıştı: (1) yukarıdaki savrulmalar; (2) nesnenin yanlış yerde olması (direk-diz); (3) görünen bedenin oranları: uyluk 5,4 cm uzun, omuz 10 cm dar | Kapsül ölçümü: görünen bedende kol-bacak örtüşmesi en çok 6-9 cm, durumların küçük bir bölümünde; aynı karelerin çoğunda sürücüde de 2-9 cm var | (1) ve (2) çözüldü. El sabitlemesi artık el başına ve yalnızca el tutunurken ya da belden yukarıdayken açık | Bekleme pozlarında örtüşme 5 cm altı (destekli asılma 4,8 cm); hareketli kliplerde sürüyor: direk tırmanışında baldırlar 6 cm (sürücüde de 5,7), giriş kliplerinde el-uyluk 6-9 cm, destekli asılmadan çıkışta baldır-uyluk 11 cm | (3) çözülmedi: derin bükülmede görünen diz sürücüden 13-17 cm önde. Son eklenen "el başına sabitleme" ölçümde belirgin fark yaratmadı (7,9 → 8,2; 9,5 → 6,0 cm) |

Ölçümler (tırmanış boyunca, önce → sonra):

| Aile | El konum hatası p95 | En kötü | El dönüş hatası ort. |
|---|---|---|---|
| Direk | 18,3 → 10,3 cm | 73 → 19 cm | 31° → 2° |
| Destekli asılma | 20,2 → 16,2 cm | 59 → 22 cm | 36° → 7° |
| Merdiven | 14,0 → 6,5 cm | 46 → 22 cm | 49° → 7° |
| Kenar asılma | 20,2 → 11,3 cm | 46 → 18 cm | 33° → 5° |
| Duvar | 11,2 → 5,8 cm | 32 → 21 cm | 38° → 4° |

## 2. MetaHuman el pozu kütüphanesi

- Proje içinde 2026-11-30'dan beri duruyordu ama **hiç kullanılmıyordu** (kayıtta "test edilmedi"). 5.8 projesine yüklediğin kopya ile aynı dosyalar.
- İçerik: 71 Control Rig poz varlığı; her biri sağ elin 19 parmak kontrolünü tutuyor. Doğrudan animasyon grafiğinde kullanılamıyor.
- Yapılan: pozları okuyan (`hp_read.txt`) ve MetaHuman beden iskeletinde iki elli tek karelik animasyona çeviren (`hp_make.txt`) araç. Altı poz üretildi:
  Grip (çubuk tutma), Hold, Grab (kavrama), Flat (düz el), Relax, Push. Karşılaştırma: `media/v_el_pozlari.png`.
- Karar: bedenin tutma parmak katmanı artık kütüphanenin "çubuk tutma" pozunu kullanıyor (eski sıkı yumruk yerine). Rahat el katmanı değişmedi.
- Sınır: pozlar yalnızca sağ el; sol el aynı açıları ayna kemiklerde kullanıyor (yalnızca Grip gözle doğrulandı).

## 3. Regresyon

- 72 bölge: 72'si başladı, 72'si yürüme modunda, ayakta, kalça yüksekliği normal bitti (önceki tur: 66 temiz + 6 küçük sapma).
- Yürüyüş / koşuda tutma katmanı ağırlığı 0 (yeni poz yürüyüşü ve hafif koşuyu etkilemiyor). **Tam hız koşu ölçülmedi**: test zinciri bir bölgeye girdi.
- Paket: EK8 bölüm 3.

## 4. Test edilmeyenler ve sınırlar

- Görsel denetim beş tutunma ailesinde (direk, merdiven, kenar asılma, destekli asılma, duvar) ve bir çitte yapıldı. Kalan 60'tan fazla zincir bölgesi
  (atlamalar, pencereler, kaymalar, takla vb.) bu turda kare kare **incelenmedi**; nesneleri yeni klip köklerine göre otomatik yeniden yerleştirildi
  ve regresyondan geçti, ama el / ayak temasları gözle doğrulanmadı.
- Ev haritası ve paketlenmiş oyun bu turdaki değişikliklerle yeniden denenmedi.
- 30 / 60 / 120 FPS tekrarlanmadı.
- Sonuçlar teknik ölçüm ve kendi kare incelememdir; görsel kabul kullanıcıdadır.

## 5. Kalıcı kayıtlar

`registry/motion-intake-standard.md` 9. bölüm (bak, sonra ölç; zincir kök sözleşmesi; nesneler temas kemiğine göre; tik sırası; el sabitlemesi konum +
dönüş), `registry/CHANGELOG.md` (7 yeni satır), `registry/registry.json` (el pozu kütüphanesi: kullanımda), `registry/capability-map.md`.
Araçlar `tools/anatomy/`: `vis_zone.txt`, `a_self.py`, `chain_norm.py`, `chain_norm_run.txt`, `zone_clips.txt`, `zone_resample.txt`, `hp_read.txt`,
`hp_make.txt`, `hp_view.txt`, `m_abp_grip.txt`, `m_p05_mcp.py`, `m_p06_mcp.py`, `m_p07_mcp.py`, `tbik_read.txt`, `rtg_read.txt`.
Veri: `data/anatomy/vis/*.json`, `data/anatomy/zone_data.json`, `data/anatomy/chain_norm_run.json`, `data/anatomy/lab_test2.json`.
Kayıtlar kapılı çalıştırıcıyla yapıldı; depoya asset dosyası gitmedi.
