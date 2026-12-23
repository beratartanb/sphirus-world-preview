# SPHIRUS: yaşayan kamera ve gerçek insan hareketi (23 Aralık 2026)

Canlı oyuncu ve evin önündeki orman, UE 5.9. Görsel son karar proje sahibinindir; burada "PASS" yalnız ölçülen veya karelerde görülen şey için kullanılır.

![Önce ve sonra](kamera-once-sonra.jpg)

Videolar: [yürüyüş, koşu, sprint, duruş](kamera-once-sonra.mp4), [30 kg'lık darbe](darbe-once-sonra.mp4). Videolar oyunu her karede durdurarak çekildiği için hareket bulanıklığını eksik gösterir. Yukarıdaki kareler oyun akarken alındı.

## Kamera

Eski kamera karakteri düzgün izliyordu ama hiç yaşamıyordu: dönüşü tam sıfır oynuyor, yürürken baş 3,0 cm inip çıkarken kamera 0,4 cm kıpırdıyor, görüş açısı 75–77° arasında kalıyor, uzak yakın her şey aynı keskinlikte çiziliyordu.

| | Önce | Sonra |
|---|---|---|
| Görüş açısı (duruş / koşu / sprint) | 75 / 75 / 77° | 67 / 70 / 77° (engel kamerayı sıkıştırınca 9° kadar genişler) |
| Koşuya kalkışta | Aynı mesafe | Kamera geride kalır, koşuda bacaklar kadrajda |
| Duruşta | 162 cm | 8–10 cm sokulur, sonra yerine oturur |
| Darbede kamera yatması | 0° | En çok 1,0–1,4° |
| Odak | Her şey keskin | Karakter keskin, uzaklık dururken yumuşak, hareket ederken daha net |
| Hareket bulanıklığı | Yok | Hızla artar, karakter net kalır |
| Mercek | Yok | Hafif fıçı bükülmesi, kenarda renk ayrışması ve kararma |

- **Momentum:** kamera, karakterin gerçek ivmesiyle çalışan bir yay üzerinde. Kalkışta geride kalır, frende sokulur.
- **Adım ve nefes:** ayak yere değince küçük bir vuruş alır. Yorgunluk arttıkça nefes ve el titremesi artar, durunca sakinleşir.
- **Darbe:** itme gücü ve yönü oyundaki denge çözümünden (Jolt ile hesaplanan tepki) gelir, hazır bir sarsıntı değildir.
- **Rahatlık:** nişan alırken, dar alanda ve "azaltılmış hareket" ayarında etkiler kısılacak şekilde yazıldı. Nişan ve bu ayar oyunda denenmedi.

## Hareket

| Kusur | Önce | Sonra | Durum |
|---|---|---|---|
| Yürüyüş duruşunda arka ayak yeri süpürüyordu | 4,6 / 4,4 cm kalkış | 7,4 / 7,2 cm | PASS |
| Sprintte dirsekler kanat gibi açılıyordu | 31,0 cm | 28,1 cm | Azaldı |
| Koşuda dirsek | 30,4 cm | 27,4 cm | Azaldı |
| Dururken bacak ve kol dimdik | dirsek 13–17°, diz 11–16° | dirsek 17–23°, diz 20–25° | Azaldı |
| Önden darbede eller kalçanın arkasına kaçıyordu | 14 / 24 cm arkada | 2 / 13 cm önde | Karelerde görüldü |
| Bir kareden diğerine 1 cm'den büyük bacak sıçraması (üç kayıt) | 89 | 77 | Az azaldı |
| En büyük tek sıçrama | 2,7 cm | 2,6 cm | Değişmedi |
| Sprintte ellerin genişliği | 33 cm | 33 cm | Değişmedi |

Dirsek değerleri, gidiş yönüne dik ölçülen genişliğin yüzde 95'lik sınırıdır.

Duruş süresi ve mesafesi değişmedi: yürüyüş 0,45 sn / 38 cm, sprint 0,85 sn / 233 cm, geri koşu 0,67 sn / 125 cm.

## Gerçek insanla karşılaştırma

- **Koşudan duruş:** yetişkinler ortalama 0,72 saniyede durur ve gövdeleri ayakta duruşa göre yaklaşık 13 cm alçalır ([PMC4570872](https://pmc.ncbi.nlm.nih.gov/articles/PMC4570872/)). Bizim geri koşu frenimiz 0,67 saniye ve 14 cm. Kaynak ileri koşuyu ölçtüğü için bu yaklaşık bir karşılaştırmadır. Önceki raporda "kusur" dediğim bu çöküş insan aralığında, o yüzden daha fazla düzleştirmedim.
- **Tempo:** yürüyüş 1,66 m/sn, dakikada 112 adım, 88 cm adım. Koşu 3,8 m/sn, dakikada 170 adım, 132 cm adım. Hızlar kadınlarda ölçülen aralığın içinde ([PMC7440644](https://pmc.ncbi.nlm.nih.gov/articles/PMC7440644/)).

## Denenen ve sonuç

- **Gerçek kare hızı:** son sürüm editörde saniyede yaklaşık 29 kareyle de kaydedildi. Dirsek 28,4 cm, sprint duruşu 0,95 sn / 232 cm. Çökme olmadı, oyuncu kayıtları değişmedi. Kayıtta 229 ms'lik tek bir takılma var.
- **Maliyet:** önceki yapıda kamera etkileri açıkken 39,7 ms, kapalıyken 40,6 ms (kare ortancası). Ölçülebilir yavaşlama yok.
- **Kör inceleme:** hangisinin yeni olduğunu bilmeyen bir inceleyici, ara sürümü eskisine yaklaşık yüzde 60 güvenle tercih etti. Koşu, sprint ve frende yeniyi; yürüyüş, ani yön değişimi ve darbede eskisini iyi buldu. Bulanıklık, görüş açısı ve darbe kolları bunun üzerine değişti. Son sürüm ikinci bir kör incelemeden geçmedi.
- **Denenen yerler:** orman yolu, çömelme, kapı, pencereden giriş çıkış, önden ve sağdan 30 kg'lık darbe.

## Açık kalanlar

1. **Pencereden çıkınca kamera başa çok yaklaşıyor (35–60 cm).** Evin duvarı hemen arkada kalıyor ve başın üstü kadrajdan taşıyor. Genişleyen mercek bunu hafifletiyor, çözmüyor.
2. **Ağaç gibi engellerde kamera adımı.** Ani yön değişiminde ve sprintte kamera kısa süre sıçrayarak yaklaşıyor; bu eski sürümde de vardı, sprintteki en büyük adım biraz arttı.
3. **Yokuş yukarı koşu kalkışında arka ayak tek karede bırakılıyor.** Kaynağı paylaşılan animasyon dosyası; sahibinin onayı olmadan değiştirilmedi.
4. **Bacakta tek karelik küçük sıçramalar** (en çok 2,6 cm) ve sprintte ellerin genişliği sürüyor.
5. **Darbeden sonra** sol el toparlanırken kısa süre arkada kalıyor.
6. **Kıyafet:** şort sağ kalçada toplanıyor ve ağda sıkışıyor.
7. **Rahatlık:** uzun oyunda baş dönmesi veya yorgunluk yapıp yapmadığını yalnız oynayan biri söyleyebilir. Paketlenmiş oyun denenmedi.

## Geri dönüş

`sph.Lens 0` kamera hareketini, `sph.LensOptics 0` merceği kapatır. `sph.LensAmount` (0–2) hareketin gücünü ayarlar. Duruş klipleri ve kodun önceki hali projede yedekli.
