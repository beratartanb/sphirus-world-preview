# SPHIRUS UE 5.9 | Açık hareket kusurları, ikinci tur (23 Aralık 2026)

[İlk raporun](../sphirus-hareket-devralma-2026-12-23/README.md) devamı. Proje sahibinin onayıyla beş hareket klibi düzeltildi. Görsel son karar sahibinde.

## Sonuç

"Önce" ilk rapordaki sürümdür. Aynı girdi ve rota, sabit 60 kare/sn.

| Hareket | Ölçü | Önce | Şimdi |
|---|---|---|---|
| Geri koşu freni, rota A | Gövde çökmesi / doğrulma hızı | 16 cm / 110 cm/sn | 14 cm / 68 cm/sn |
| Geri koşu freni, rota B | aynı | 11 cm / 81 cm/sn | 10 cm / 46 cm/sn |
| Geri koşu freni, rota C | aynı | 13 cm / 69 cm/sn | 10 cm / 35 cm/sn |
| Sprint duruşu | aynı | 30 cm / 70 cm/sn | 23 cm / 62 cm/sn |
| Koşarken sağa 90° dönüş | Gövde çökmesi | 24 cm | 17 cm |
| Sprintte kollar | En geniş el açıklığı | 41 cm | 38 cm (gerçek kare hızında 41,5) |

- Durma süresi ve mesafesi değişmedi (geri koşuda 0,67 sn, sprintte 0,85 sn).
- Basan ayağın kayması artmadı. Rota A'da sağ ayak 22 → 15 cm.
- Rota B'nin "önce" kaydı kol düzeltmesinden önceki sürümdendir. Gövde yüksekliği o düzeltmeden etkilenmez.

[Önce / sonra videosu: geri koşu freni](geri-fren-klip-once-sonra.mp4) (önce normal, sonra çeyrek hız)

![Üst sıra önce, alt sıra sonra](geri-fren-kareler.jpg)

*Kareler karşılaştırma için aydınlatıldı.* 17,03 sn'de baş ve omuz daha yüksekte. 17,23–17,37 sn arasında gövde artık birden yukarı kalkmıyor.

## Yapılanlar

1. **Beş klip:** `M_Relaxed_Run_Stop_B_Lfoot`, `M_Relaxed_Run_Stop_B_Rfoot`, `M_Relaxed_Sprint_Stop_F_Lfoot`, `M_Relaxed_Sprint_Stop_F_Rfoot`, `M_Relaxed_Run_Turn_R_090_Rfoot`. Gövde daha az çöküyor ve daha yavaş doğruluyor. Bacaklar yeniden hesaplandı, basan ayak yerinde tutuldu. Yalnız zaten hareket eden ayak birkaç santim içeri alındı. Eğriler, bildirimler ve kök hareketi aynı.
2. **Kollar** (`SphAstraBody.cpp`): sprintte daha güçlü toplama. Beklemede eller için de eklendi ama etkisi 1 cm'nin altında.

İlk iki klip denemesi bırakıldı: biri rota A'da çökmeyi azaltmadı, öbürü basan ayağı kaydırıyordu.

## Düzeltilen açıklamalar

- Koşarken 90° dönüşteki 24 cm çökmenin tamamı klipten gelmiyordu. Klip 16 cm çöküyor, kalanı test alanındaki eğimden geliyor.
- "180 → 90° dönüşte ayak sıçraması" bir dönüş hatası değil. Karakter o anda bir taşın kenarından geçiyor ve sağ ayak zemini bir kare düzensiz izliyor. Gövde pürüzsüz.

## Açık kalanlar

1. Geri koşu freni hâlâ 10–14 cm çöküyor. Adım çok açık olduğu için gövde daha fazla kalkarsa dizler kilitleniyor ya da ayak kayıyor. Daha iyisi için daha kısa adımlı yeni bir klip gerekli.
2. Geri frende sol kol hâlâ biraz açık.
3. Sprintte kollar 38–42 cm, koşarken sert dönüşte 44 cm açılabiliyor.
4. Yürüyüşten duruşta arkadaki ayak bazı evrelerde yere yakın sürünüyor (21–26 cm). Kaynak klipte de var.
5. Taş ve basamak kenarında ayağın bir kare düzensiz inmesi.
6. Yandan bekleme duruşu ve sprint duruşunda baldırın küçük oynaması ele alınmadı.
7. Yeni sürüm bağımsız gözle incelenmedi. Sprint duruşunda yalnız üst beden göründü, doğal bir öne eğilmeyle duruyor. Dönüşü çalılar kısmen kapattı. İkisinde de ayaklar görüntüden değerlendirilemedi.

## Gerçek kare hızında deneme

Sabit kare adımı ve grafik geçici çözümü olmadan yeniden açıldı, ev haritasında tuşlar betikle basıldı.

- Geri koşu freninde çökme 14 cm, doğrulma 52 cm/sn. Sprint duruşunda 22 cm ve 49 cm/sn (bu ölçüm önceki sürümde aynı koşulda 28 cm'ydi).
- Sprintte en geniş el açıklığı bu denemede 41,5 cm çıktı. Sabit adımdaki 38 cm'lik kazanç gerçek kare hızında doğrulanmadı.
- Koşarken 90° dönüşte kazanç görülmedi: önceki sürümde 11 cm, şimdi 12 cm. Bu kare hızında çökme zaten küçüktü.
- Sprint kollarının aynı koşuldaki önceki ölçümü 39 cm'ydi.
- Omuz değiştirme, envanter, çömelme ve pencereden gidip gelme betiği tamamlandı. Çökme olmadı, ev kayıtları değişmedi.

## Geri dönüş

Kliplerin asılları `Saved/AV12/backup_clips_dip_20261223`, kodun önceki hâli `Saved/MotionQA/SphAstraBody_before_M5.cpp`. Araçlar: `Tools/MotionQA/seq/clip_dump.py`, `dip_fix.py`, `dip_bake.py`, `dip_live.py`.
