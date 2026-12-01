# EK11 — Temel animasyon altyapısı: retarget kök nedeni, temas planı, 72 hareketin görsel incelemesi ve kabul tablosu (2026-12-01)

İstek: "Zorunlu kalite düzeltmesi ve tamamlanmamış görevlerin kapatılması". Yeni özellik eklemeden, önce karakterin güvenilir hareket etmesi.

**Özet durum.** Kök neden retarget aşamasında bulundu ve kaynağında düzeltildi; önceki turlarda eklenen belirti katmanları kaldırıldı. 72 hareketin
tamamı başlangıçtan bitişe görsel olarak incelendi. **72 hareket henüz kabul edilebilir durumda değil:** kabul tablosunda 7 geçti, 28 kısmi,
37 başarısız. Başarısızların neredeyse hepsinde aynı kusur sürücü iskelette de var: sorun artık retarget değil, deneme geometrisi ve hareketin
yerleşimi. EnviroSense ve kamera yönetmenine başlanmadı (iş sırası gereği). Sonuçlar teknik ölçüm ve ajan görsel incelemesidir; kullanıcı kabulü ayrıdır.

## 1. Kök neden ve kanıt (izole test)

124 bölge klibi, karakter Blueprint'i ve bizim hiçbir katmanımız olmadan retarget edilip kaynakla karşılaştırıldı (`tools/foundation/iso_make.txt`,
`iso_sum.py`; sonuç `data/foundation/iso_sum.txt`).

- Görünen beden sürücüden büyük (çalışma anında ölçüldü): uyluk +5,5 cm, bacak +6,1, gövde +2,9, kol +2,4; omuz genişliği −9,5 cm.
- Retarget varlığı her karede iki ayağı sürücünün ayaklarına çekiyor, ayak havadayken bile.

| Retarget biçimi (katmansız) | Diz açısı sapması, serbest ayak p95 | Basan ayak p95 | En çok | Basan ayağın sürücü ayağına uzaklığı |
|---|---|---|---|---|
| Mevcut (ayaklar her karede sabit) | 33° | 22° | 96° | 0 cm |
| Saf FK | 7° | 7° | 10° | p50 8,5 cm (±7 cm havada, 7–10 cm kayma) |
| Kaynağı ölçekleme 1,045 | 20° | 16° | 55° | p95 25 cm |

Mevcut retarget ile 124 klibin 55'inde diz sapması 20°'nin üstünde. Saf FK açıları korur ama temasları bozar; tek oranla ölçekleme her ikisini de
düzeltmez. Önceki turlarda eklenen diz koruması, ayak ucu itmesi, basamağa oturtma, el-uyluk itmesi ve dünya konumlu el sabitlemesi bu bozulmanın
belirtilerini yamıyordu.

## 2. Yeni yapı: temas planı

Her klip için çevrimdışı bir temas planı çıkarılıyor (`contact_solve.py`) ve sürücü klibe 13 eğri olarak yazılıyor (`ct_bake.txt`). Görünen bedenin
animasyon grafiği planı retarget'ten hemen sonra uyguluyor (`m_abp10.txt`, `m_abp10_event.txt`, `m_abp11.txt`). Retarget varlığına dokunulmadı.

- Temas etmeyen uzuv kaynak animasyonun eklem açılarını korur.
- Temas eden el / ayak sürücünün temas noktasına gider. Eller kapalı çevrim: hedef, aynı karede okunan sürücü el kemiği (canlı nefes katmanı kolu
  2–3 cm oynattığı için önceden hesaplanmış ofset tutamağı 2–4 cm kaçırıyordu).
- Beden, taşıyıcı temaslarının istediği kaymanın ağırlıklı ortalaması kadar kayar (asılırken ellerden sarkar); uzvun yetişemediği temasa doğru çekilir.
- Duvara / direğe basan ayak yüzey boyunca serbesttir (beden aşağı sarkınca diz göğse itilmez); merdiven basamağı sabit tutamaktır.
- Parmak biçimi plandan, el başına: tutunan el kavrar, alçak yüzeye basan el açılır (`m_p19_mcp.py`).
- Bölgeye girişte lokomosyonun dünya konumlu ayak IK'sı bölge boyunca kapalı (`m_p18_mcp.py`): giriş karesinde ayak sıçraması 17,8 → 3,8 cm.
- Eğri yokken (yürüme, koşu, zıplama, çömelme) tüm plan değişkenleri 0: lokomosyon değişmedi (ölçüldü).

Kaldırılanlar (`m_p17_mcp.py`): dünya konumlu el sabitlemesi, diz koruması, ayak ucu itmesi, basamağa oturtma, el-uyluk itmesi.

## 3. 72 bölgede eski → yeni (teknik ölçüm, `data/foundation/ct_all_n8_vs_s4.txt`)

| Ölçü (bölge sayısı) | Eski | Yeni |
|---|---|---|
| Serbest kolda dirsek sapması p95 > 20° | 72 | 1 |
| Tutunan el tutamaktan > 3 cm | 39 | 5 |
| Temasta dirsek sapması p95 > 20° | 34 | 23 |
| Tutunan elde > 3 cm ek kayma | 13 | 5 |
| Bir karede > 6 cm eklenen sıçrama | 62 | 9 |
| Temasta diz sapması p95 > 20° | 2 | 9 (kötüleşti) |
| Basan ayak sürücü ayağından > 5 cm | 11 | 14 (6'sı bilerek: duvar ayağı) |
| Basan ayakta > 3 cm ek kayma | 2 | 3 |

Diz kötüleşti: beden ellere doğru kayınca temas eden bacak daha çok bükülüyor (sürücüden büyük bir bedenin aynı temaslara sığması). Açık.
Nesnelere göre durum bu turda değişmedi: 35 bölge temiz, 25 bölgede sürücü beden nesnenin içinden geçiyor, 12 bölgede ayak nesnenin içinde.
Regresyon: 72 bölgenin 72'si başlıyor ve önceki testle aynı yerde bitiyor (5 koşu çıkışlı bölgede fark ölçüm anıdır; EK10'daki "daha ileride
bitiyor" kalemi kusur değil).

## 4. Görsel inceleme

72 hareketin her biri başlangıçtan bitişe 0,3 sn aralıkla üç kameradan kaydedildi: görünen beden yandan ve önden, sürücü manken aynı anlarda
yandan (`sheet_zone.txt`). İnceleme tabakalarında görünen beden sıraları ile sürücü sıraları alt alta (`mk_review.py`). İncelemeyi ana ajandan
bağımsız sekiz gözden geçiren yaptı (talimat `data/foundation/BRIEF.md`, sonuçlar `data/foundation/verdict_*.json`).

- Sonuç: 24 geçti, 24 kısmi, 24 başarısız.
- Başarısızların nedeni: geometri eksik ya da yanlış yerde ve sürücü de aynı kusuru gösteriyor. Örnekler: delik yok (Hole), kapı kanadı yok,
  pencerede beden açıklığın üstünden geçiyor, zipline halatı ve bar elde değil, çit hareketi çitin üstünde değil, tic-tac duvarı yok, partner
  karakterin içinde duruyor, kenar yürüyüşünde kollar duvarın içinde.
- Yalnız görünen bedene ait kesin bulgu: emeklemede yumruk duran eller (düzeltildi, yakın plan bakılmadı). Birkaç poz bulgusu daha yalnız görünen
  bedende işaretlendi (ör. LedgeWalk'ta ön kol duvara katlanıyor); açık.
- Sınırlar: altı bölgede ön kamera duvarın arkasında kaldı; pencere kararları yükseklikten çıkarıldı; 0,3 sn aralık tek karelik sıçramayı
  göstermez (o ölçümle değerlendirildi); 20 bölge duruşta değil koşu / fren pozunda bitiyor, gerçek hızda bakılmalı.

Örnek tabakalar: `media/ek11_direk.png`, `media/ek11_destekli_asilma.png`, `media/ek11_cit91.png`.

## 5. Kabul tablosu ve kalıcı görev listesi

- `registry/motion-acceptance.md`: hareket başına satır; teknik bulgular, görsel inceleme ve kullanıcı kabulü ayrı sütunlar. 7 geçti (ajan),
  28 kısmi, 37 başarısız. Kullanıcı kabulü sütunu boş.
- `registry/open-issues.md`: kalıcı açık sorun listesi ve iş sırası. Proje talimatlarına zorunlu okuma olarak bağlandı.

## 6. Açık kalanlar

- **Deneme geometrisi (sıradaki iş):** 37 başarısız hareketin nesneleri klibin gerçek temas noktalarından (temas planı bunu üretiyor) yeniden
  kurulmalı ve her biri yeniden incelenmeli.
- Uzuvların birbirine girmesi: 17 bölgede 6–16 cm (kapsül ölçümü, gerçek mesh'e göre ayarlı değil). Çözülmedi; elin dokunduğu beden parçasına
  göre konumlanması gerekiyor.
- Temasta diz sapması (9 bölge), basan ayağın açık çevrim olması, ayağın basışa 0,2 sn'de yaklaşması.
- Farklı yön / hız / art arda tekrar, 30/60/120 FPS, ev haritası, paket: yapılmadı.
- Son iki değişiklikten (el biçimi, duvar ayağı) sonra 72 bölgelik tam tur tekrarlanmadı; yalnız etkilenen bölgeler çalıştırıldı.
- EnviroSense genel yüzeyler / ev haritası ve Black Eye kamera yönetmeni: başlanmadı.

## 7. Kayıt ve tuzaklar

Kayıtlar kapılı çalıştırıcıyla, yedekli yapıldı (manifestler ctclips1–7, ctabp, ctpawn, ctzone; kirli paket 0). Editör bir kez çöktü: 124 klibe
tek çağrıda eğri yazmak motorun türetilmiş veri önbelleği istemcisini düşürdü; 5'er kliplik gruplarla sorun yok. Depoya asset dosyası gitmedi;
klip başına kemik örnekleri ve temas planı eğrileri (satın alınmış animasyondan türeyen veri) depoya konmadı, yalnız özet tablolar kondu.
