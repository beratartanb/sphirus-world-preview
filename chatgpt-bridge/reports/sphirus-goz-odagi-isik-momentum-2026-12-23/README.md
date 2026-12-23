# SPHIRUS UE 5.9 | Göz odağı, ışık, momentum ve yokuş (2026-12-23)

Hepsi canlı oyuncu karakterinde açıktır. Harita, vücut, yüz, kıyafet ve paylaşılan animasyon dosyaları bu turda değişmedi. Görsel son karar proje sahibinindir.

## Ne değişti

**Kamera ve odak**
- Odak artık karakterin baktığı yerde. Kenarlar yumuşak, kendi bedeni hafif bulanık. Yüzü kameraya dönükse yüzü net kalır, nişan alırken göz odağı kapanır.
- Merceğe değen yapraklar çizilmiyor. Sınırı karakterin merceğe en yakın kemiği ve yakındaki katı cisimler belirler, bedeni kesilmez.
- Pencereden geçişte bir karelik 3 m/s'lik kamera sarsıntısı kalktı, başın tepesi kadrajda kalıyor.

**Işık ve renk** (yalnızca oyun sırasında uygulanır, harita dosyası aynı)
- Güneş, gökyüzü dolgusu, ışık huzmeleri, pozlama ve ton eğrisi yeniden dengelendi. Güneşteki ten ve atlet artık yanmıyor, gölgeler derin.
- Saç gölgede siyah, evde parlak turuncu görünüyordu. Evde koyu kızıl kahveye indi, verandada ise hâlâ siyaha yakın (aşağıda).

**Hareket**
- Virajda gövde içe yatar, sprintten sonra yorgunluk duruşta ve hızda görünür, yokuşta öne eğilip yavaşlar.
- Alçak taşların üstünden takılmadan geçer.
- Darbe gerçek kare hızında yarı güçte okunuyordu ve arkadaki cisim engel sayılıyordu, bu yüzden karakter adım atmadan yerinde kalıyordu. İkisi de düzeltildi.

## Ölçümler

| Konu | Önce | Sonra |
|---|---|---|
| Taşlı yokuşta takılma: koşuda hız | 217 → 22 cm/s | 256 → 194 cm/s |
| Aynı rotada bir karelik hız kayıplarının toplamı | 955 cm/s | 400–531 cm/s |
| Ev yanındaki yokuşta kısa düşme (3 başlangıç) | 4 kez | 0 |
| Yokuş yukarı yürüyüş hızı | 159 cm/s | 138 cm/s |
| Art arda sprintlerde hız | 586 cm/s | 562 cm/s'ye iner |
| Sağdan darbede kalçanın tek karelik kayması | 7,5 cm | 3,1 cm |
| Gerçek kare hızında 30 kg, 6 m/s darbede okunan itme (kg·cm/s) | yaklaşık 9.300 (adım yok) | altı denemede 9.300–23.800, altısında da adım atıp dengeledi |
| Yürüyüş, koşu, sprintte basan ayağın kayması | 2–4 cm/s | 2–4 cm/s |

Gerçek kare hızında çökme olmadı. Göz odağı ve ışık katmanının her biri kare süresini yaklaşık 0,1–0,6 ms artırıyor (kare süresi 32–35 ms, ölçüm dalgalanması da bu büyüklükte). Oyun kayıtları değişmedi.

## Bağımsız kör inceleme

İnceleyen, hangisinin yeni olduğunu bilmeden iki rotada da yeni sürümü seçti (orman yaklaşık %85, yokuş yaklaşık %70 güvenle). Bu inceleme bir önceki derlemede yapıldı.

- Daha iyi bulduğu: ışık ve renk, ten ve kıyafet, odak derinliği.
- Eski sürümde daha iyi bulduğu: saç tellerinin belirginliği, yokuşta biraz da kadraj.
- Kararı: orman "neredeyse hazır", yokuş ve pencere "hazır değil".

İncelemeden sonra kenar bulanıklığı yaklaşık %30, beden bulanıklığı yaklaşık %20 azaltıldı ve merceği kapatan yapraklar düzeltildi. Bu son düzeltmeler yeniden kör incelemeden geçmedi.

## Açık kusurlar

- Yokuşta ağaca çarpınca sert yavaşlama sürüyor. Bu gerçek bir çarpma.
- Cisim önce kola çarparsa darbe birkaç kareye bölünüyor ve hâlâ zayıf okunabiliyor (altı denemede bir kez).
- Uzun yamaçta iki kısa düşme anı kalıyor (eskiden üç). Yokuş aşağı düşme başlarken ayak bir kez tek karede 12,7 cm oynadı.
- Ağaç gövdesine çok yakın dönüşte bir yaprak kısa süre hâlâ yüzü kapatabiliyor. Gövde de kesileceği için orada kesme kapalı.
- Pencereye tırmanırken kollar kukla gibi duruyor.
- Çalıların içinden tepki vermeden geçiyor.
- Saç güneşte mat ve tek renk, verandada siyaha yakın. Parlak pencere önünde kenarı kareli görünüyor.
- Haritadaki bir ağacın dibi yere oturmuyor. Harita dosyasına dokunulmadı.
- Pencereden çıkınca kamera, arkadaki duvar yüzünden başa yakın kalıyor.
- Paylaşılan animasyon dosyasındaki ayak ayarı değiştirilmedi. Yokuştaki kusurun nedeni o değil, taşlara takılmaydı.
- Jolt yalnızca darbe anında çalışıyor. Viraj ve yorgunluk katmanı ayrı bir yay fiziği.

## Denenmeyenler

Gece, yağmur, evin diğer odaları, HDR ekran çıkışı, nişan alma, azaltılmış hareket ayarı ve paketlenmiş oyun.

## İlk dakikada deneyin

1. Evden çıkıp durun, kamerayı göle çevirin: ağaçlar net, beden ve kenarlar yumuşak olmalı.
2. Shift ile iki kez uzun koşun, sonra bırakın: nefes ve öne eğilme görünmeli.
3. Evin yanındaki taşlı yokuşa koşun: takılmadan çıkmalı.
4. Pencereden verandaya çıkın: kamera sarsılmamalı, saç parlamamalı.

## Kapatma

`sph.GazeFocus 0`, `sph.Light 0`, `sph.Momentum 0`, `sph.EffortPace 0`, `sph.GroundBump 0`, `sph.LeafGap 0`, `sph.ArmKeep 0`, `sph.LegKeep 0`. Odağın gücü: `sph.GazeSoft` (0–2, şimdi 1).

## Görseller

- `orman-once-sonra.mp4`, `yokus-once-sonra.mp4`: solda önce, sağda sonra
- `isik-once-sonra.jpg`, `goz-odagi.jpg`, `sac-pencere.jpg`
