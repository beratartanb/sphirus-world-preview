# SPHIRUS AV12: Anatomik kas, fotogerçekçi karakter ve yaşayan insan (durum raporu, 2026-12-13)

Bu rapor, 6 Aralık tarihli AV12 görev tanımına göre 7–13 Aralık arasında yapılan işlerin dürüst bir dökümüdür. **Görev tamamlanmadı.** Tanımın birçok bölümü yalnızca laboratuvarda veya çevrimdışı yapıldı, bazılarına hiç başlanmadı. Üzerinde en çok çalışılan alan, oynanabilir adayın gövdesi oldu: retarget, duruş, boyun ve üst gövde formu, baş–gövde birleşimi. Sahip "gövde çalışmasını bitir ve raporu yükle" dedi. Bu rapor o noktadaki durumu anlatır.

**Üretim karakterinin kendi dosyası değişmedi.** Oyundaki varsayılan karakter `BP_SphirusRehabCandidate` (karma 56ff554f) olduğu gibi duruyor. Üst gövde çalışmasının yapıldığı son günlerde (tur 37–47) paylaşılan şu varlıklara da dokunulmadı: `ABP_Sph_GASP`, `ABP_Sph_Body_GASP`, `AC_Sph_Motion`, `BP_Sph_GASPCharacter`, `BP_HybridA_Player`, `AC_RehabLedge`, `MI_AV10c_Head`, `MI_AV12_Body_Sph8` ve ev haritası (`data/hashes_after_pass46.txt`). Görevin daha önceki turlarında ise üretimin de kullandığı üç paylaşılan varlığa sahibin onayıyla eklemeler yapıldı. Bunların çoğu varsayılanı kapalı kapılardır; biri (`AC_RehabLedge` tutunma toleransı) üretimde de etkindir. Hepsi "Geri dönüş" bölümünde listelenir. Aday yalnızca `Tools/Play-AV12.cmd` ile başlar. Üretime alınması sahibin son onayına bağlıdır.

Depoda yalnızca giyinik oyun görüntüleri (inceleme kıyafeti veya oyun kıyafeti) ve küçük metin tabloları vardır. Kıyafetsiz kareler, lisanslı ham varlıklar, model ağırlıkları, morph verileri, dokular, özel karakter dosyaları ve sahibin referans fotoğrafları bu depoya konmadı.

Durum sözcükleri: **geçti / kaldı / kısmi / denenmedi / başlanmadı**. "Kanıt bulunamadı" ifadesi, kaynaklarda o konuda kayıt olmadığı anlamına gelir.

## Hüküm tablosu

| Sistem | Kurulum | Teknik | Gerçek zamanlı | Görsel | Gerçek oynanış | Performans | Sahip onayı |
|---|---|---|---|---|---|---|---|
| Oynanabilir aday (BP_AV12_Candidate, başlatıcı) | var | geçti | geçti (PIE + `-game`) | kısmi | kısmi | ölçüldü, eski durum | üretime alma bekliyor |
| Retarget, diz, ayak teması | var (adaya özel retargeter) | geçti | geçti | kısmi | kısmi | — | bacaklar LG6: verildi |
| Omuz / koltuk altı / boyun düzeltmeleri (AV11c kusurları) | kısmi | kısmi | geçti (canlı morph'lar) | kısmi | kısmi | sürücüler 0.073 ms (tur 12) | kısmi |
| Üst gövde bölge formu + omuz kaldıracı (U7b/U7c, ClavRetract) | var, açık | geçti | geçti | kısmi | kısmi: tur 46'da göğüste giysi taşması görüldü; düzeltme kayıtlı ve ölçümle doğrulandı, giyinik görünümü denenmedi | ölçülmedi | "Getir" (verildi) |
| Baş–gövde birleşimi (normal + renk) | var, açık | geçti | geçti | kısmi | geçti (giyinik kareler) | ölçülmedi | "Getir" (verildi) |
| Fotogerçekçi cilt | kısmi (yalnız kusur düzeltmeleri) | kısmi | geçti | kısmi | denenmedi (ışık matrisi yok) | ölçülmedi | yok |
| Physics Asset / ragdoll | yalnız laboratuvar | kaldı (durulmuyor) | oyunda sürücü mankenin fizik varlığı | denenmedi | düşüş üretim gibi | — | yok |
| Kumaş çarpışma vekilleri | yalnız laboratuvar | kaldı (boşluklar) | yok | — | kapsam dışı (kıyafet) | — | — |
| LOD1–3 | yok (aday LOD0'a zorlu) | kaldı | yok | — | — | fark ölçülemedi | yok |
| Kas atlası V2 | çevrimdışı | kısmi | yok | ilk bakış | yok | — | yok |
| Efora bağlı kas aktivasyonu | çevrimdışı model + adayda sürücü (KAPALI) | geçti | geçti | kaldı (ayırt edilemiyor) | kapalı | denenmedi | yok |
| Chaos Flesh | çevrimdışı prototip | kısmi | yok | kısmi | yok | — | yok |
| ML Deformer K6 | başlanmadı (eğitilmedi) | — | — | — | — | — | — |
| MallangPhysics | başlanmadı (yeni gövdede) | — | — | — | — | — | — |
| TensionFX | başlanmadı (yeni gövdede) | — | — | — | — | — | — |
| Nefes | var (KAPALI) | geçti | geçti | kaldı (okunmuyor) | kapalı | ~0.23 ms koltuk altı ile birlikte | sahip "nefes olsun" dedi, uygulanmadı |
| Living Human durumu (efor, terleme, kızarma, yorgunluk) | başlanmadı (oyunda eklenti yok) | — | — | — | — | — | — |
| Yüz / göz | göz kırpma + yatay sakkad açık | geçti | geçti | kısmi | denenmedi | sürücülerin içinde | bekliyor |
| Saç | bağlamalar + saç derisi örtüsü | kısmi (simülasyon yok) | geçti (sert) | kısmi | kısmi | simülasyon +1.7 / +5.4 ms | yok |
| Kıyafet / Chaos Cloth | uyarlanmış giysiler; kumaş fiziği başlanmadı | — | — | — | kapsam dışı (sahip, 2026-12-08) | — | — |
| Duruş, kalkış, duruş (stop), boyun taşıma | var | geçti | geçti | bakıldı | kısmi | — | LG6, On1, M2, kollar canlı: verildi; NeckCarry bekliyor |
| Tırmanma / tutunma | kısmi (avuç üstte açık; v4 klipleri bağlanmadı) | kısmi | kısmi | kaldı (v4) | kısmi | — | geniş tutunma reddedildi |
| Işık ve sürüm karşılaştırma matrisi (bölüm 21) | başlanmadı | — | — | — | — | — | — |
| Performans (bölüm 22) | kısmi | — | — | — | — | son durumda ölçülmedi | — |

## 1. AV11c sorunlarının çözüm durumu (görev bölüm 3–4)

| Sorun | Durum | Kısa açıklama |
|---|---|---|
| Kol 90° üstünde omuz başı tümseği (N1) | çözülmedi | Motor ölçümü AV11d'de: 90° yana 2.27, 120° yana 2.89, 120° öne 3.83, 140° öne 4.21 cm (B127: 0.75 / 1.61 / 1.91 / 1.46). İlk hatalı aşama: upperarm_correctiveRoot salınımın yarısını geri çeviriyor, eklem 2.5 cm daha alçakta olduğu için kubbe gibi okunuyor. Ağırlık yeniden çözümü tümseği yarıya indirdi ama kol aşağıdayken 1.3 cm kayma, dikişte yeni kıvrım ve burulmada sönme yarattı. Kullanılmadı. |
| 120° öne kaldırmada arka-dış basamak (N2) | çözülmedi | Aynı mekanizma. |
| Koltuk altı kesesi (D1) / arkadan "perde" görünümü | kısmi | İleri kaldırmadaki kese çözülmedi. Arkadan perde görünümü kapılı düzeltme morph'u WebAx (v2) ile azaldı. Asılı dururken görünen farkın çoğu pozdan geliyordu ve asılıyken gövde kaldırmayla giderildi. |
| Boyun 40° öne eğilince çene altı kıvrımı (D3) | kısmi | Baş ağırlık çözümü (W3) ölçüde iyiydi ama kıvrımı ölçüm penceresinin altına kaydırdı ve boğaz tabanında yarık açtı. Reddedildi. Sonraki boyun formu çalışmaları (NeckColumn, NeckWhole, üst gövde formu) ön boynu değiştirdi. D3 oyunda yeniden ölçülmedi. Başı 40° çevirme ve ±25° yukarı / aşağı bakma üretim gibi görüldü (tur 23). |
| Koltuk altında 0.34 cm kalıntı | çözüldü (ölçüm hatası) | RigLogic yardımcı kemikleri eksen başına ölçekliyor, eski kemik dökümlerinde ölçek yoktu. Ölçekle birlikte kalıntı 0.0003 cm. |
| Uyluk ekseni 2.9° sapma | çözüldü | İskelet revizyon 3 (AV11d): 24 kemik yeniden hizalandı, konumlar aynı, bacaklar düzlemsel (B127'den 1.55°). Diz konumu sahibin dondurması nedeniyle değişmedi (eksenden 0.94 cm). |
| 174.0004 / 174.34 cm farkı | açıklandı | Fark yalnızca ölçüm referansından (zemin düzlemi mi, gerçek taban mı). Ölçek yeniden kurulmadı. |
| LOD1–3 | açık | Gövde LOD1–3 eski gövdeden 2.5–3 cm hata taşıyor (derin kalça bükümünde 7.2 cm). Morph'lar yalnız LOD0'da. Aday her yerde LOD0'a zorlu. |

## 2. Yeni düzeltici deformasyonlar ve üst gövde formu

Adayın gövde AnimBP'si (`ABP_AV12_Body`, paylaşılan gövde AnimBP'sinin çocuğu) bütün morph sürücülerinin tek sahibidir. Her sürücünün kendi ağırlık değişkeni vardır.

Canlı (adayda açık) olanlar, kronolojik sırayla:
- WebAx v2 (arka koltuk altı), ShoulderTop S4 (0.35 cm omuz tepesi), asılıyken gövde kaldırma (2.8 cm), OverTuck (kol başüstündeyken gövde yan duvarı; sahip 1.0 kazancını seçti), HangTrap / HangRoot / HangNeckCrease, NeckColumn 1.7, NeckShoulderProd v2, ShoulderArmProd, BackAxillaForm, ClavProd, BackSmoothProd, flankarm6 (sahip "6" dedi).
- Retarget pozu düzeltmeleri: omurga, boyun, köprücük +6°, kollar. Aday duruş kontrol sabitleri adayın kendi iskeletine göre yeniden kalibre edildi. Omuz genişliği −2.0 cm (sahip duruşu kabul etti).
- **Tur 46 (sahip "Getir", 2026-12-13):** bölge formu AV12_U7b_UpperForm 1.0 ve AV12_U7c_Residual 1.0, ikisi de dikiş-normal eşleriyle. Üretimin boyun–omuz–üst göğüs–üst sırt yüzeyi, adayın kendi iskeletine taşınıp yüzey normali boyunca izdüşürüldü. Bunlara ek olarak: SeamNWeight 1.0, baş LOD0 deri bölümünde Recompute Tangent kapalı, omuz-sırt kaldıracı ClavRetractDeg 4 (omuz eklemleri yaklaşık 9–15 mm geri), malzeme kopyaları MI_AV12_P45_Body / MI_AV12_P45_Head.

| Ölçü (tur 46) | Önce | Aday | Üretim |
|---|---|---|---|
| Yandan ense tümseği (mm) | 9.2 | 5.1–5.2 | 5.3–5.8 |
| Baş–gövde birleşiminde normal basamağı (°) | 9–12 | 0.5–1.7 | — |
| Işıklı birleşim çizgisi, ense (rake, %) | 7.3–7.8 | 4.4–4.8 | 4.6–4.8 |
| Işıklı çizgi, göğüs U | — | üretimin 0.3–0.5 puan üstünde | — |
| Base-color basamağı, ense (%) | 11.7 | 5.4 | 4.9 |

Poz regresyon şeridi (kıyafetsiz, yalnız yerelde): yürüme, depar, çömelme, kol 90° öne ve yana, kol başüstü, kenarda asılı: geçti. Boyun dönüşü: denenmedi.

**Tur 46'da bulunan kusur:** U7b göğüs ön yüzeyini 8.9 mm'ye kadar dışarı itiyor. Bekleme ve çömelme önden bakıldığında, RetroTop'un orta pilisinin iki yanından deri görünüyor. Nedeni A/B ile ayrıldı: U7b 0 olunca taşma kayboluyor, U7c veya kaldıraç 0 olunca kaybolmuyor. Düzeltme `AV12_U7b_ChestGuard` (+ dikiş-normal eşi) çevrimdışı tasarlandı. Dışarı taşma 8.9 → 0.3 mm (`data/p47_gogus_koruma_offline_kontrol.json`). 
**Tur 47 (2026-12-13):** düzeltme gövde ve baş ağına alındı, U7b ile aynı ağırlıkla sürülüyor ve adayda açık olarak kaydedildi. Motordan geri okunan morph verisiyle yapılan ölçümde ön göğsün U7b öncesi yüzeye göre dışarı taşması bekleme, yürüme, jog, çömelme ve kol 90° öne pozlarında 8.7–8.9 mm'den 0.26–0.28 mm'ye indi; pili bölgesinde 0.0 mm. Kıyafetsiz karelerde (yalnız yerelde) üst göğüs U7b öncesi derinliğine döndü; yaka hattında basamak veya çizgi görülmedi, köprücük kemikleri ve boyun çukuru tur 46'daki gibi. Yandan ense tümseği 5.3–5.4 mm (üretim 5.5–5.8). Birleşimde normal basamağı 0.8–1.9°. Göğüs U'sundaki ışıklı çizgi yumuşak ışıkta 1.95 % ölçüldü (tur 45: yaklaşık 1.0; üretim 0.82): bu değer kötüleşti, karede çizgi olarak seçilmiyor. Sahibin talimatı üzerine bu turda giyinik kare alınmadı; bu yüzden **düzeltmenin giyinik görünümü denenmedi** ve aşağıdaki giyinik görseller düzeltmeden önceki (tur 46) durumu gösterir. Tur 47 sonu karmaları: gövde f48fef59, baş 2b3be192, `ABP_AV12_Body` dc5175ad; diğer varlıklar `data/hashes_after_pass46.txt` ile aynı.

![Tur 46 giyinik regresyon, düzeltmeden önce: kayıtlı aday / üretim](media/av12_p46_giyinik_regresyon.jpg)
![Yaka yakın: bekleme ve çömelme önde iki küçük deri üçgeni](media/av12_p46_yaka_yakin.jpg)
![Taşmanın sahibi: kayıtlı / kaldıraç 0 / U7b 0 / U7c 0 / önceki / üretim](media/av12_p46_gogus_tasma_ab.jpg)
![Kenarda asılı, giyinik (kayıtlı durum)](media/av12_p46_asili_giyinik.jpg)

Hâlâ açık (sahibin kendi cümleleriyle): yandan boyun göğse sert bağlanıyor. Bunun yaklaşık yarısı baş taşımasından (üretimden 3.7 mm daha az önde), yarısı sahibin korunmasını istediği daha dolgun göğüsten geliyor. Kol ile sırt arasındaki izin bir kısmı duruyor. Sırt oluğu üretimden geniş (Furrow 1.0 daraltıyor, U7c 0.7 taşıyor). Omuz başının konumu kısmen düzeltildi. Göğüs U'sundaki birleşim çizgisi üretimin biraz üstünde. Boyun–göğüs için tasarlanan AV12_U7d_NeckChest giysi taşmasını yeniden üreteceği için, kol–sırt için tasarlanan AV12_U7d_ArmBack ise bekleme pozunda bir ters üçgen içerdiği için içe aktarılmadı.

## 3. Retarget ve gerçek ayak teması

Ayrıntılı tablolar: `data/retarget_ayak_olcumleri.md`.

- **Diz ölçüm yöntemi doğrulandı.** "Yürüyüşte −5° hiper-ekstansiyon" iddiası, eklem düzlemi dönünce işaret değiştiren eski ölçüden geliyordu. Yeni swing-twist ölçüsüyle kanıtlanmış hiper-ekstansiyon kalmadı.
- **"Bacaklar sola dönük" (sahip kusuru):** ilk hatalı aşama, retarget tarifindeki Pole Vector Alignment işlemiydi; rev 2 iskeletinde yanlış uyluk eksenini seçiyordu. AV11d ile uyluk burulması 104 / 90° → 18 / 1° oldu (üretim 16 / 0).
- **Tabanlar:** AV11d'nin ayak bileği tabandan 0.53 cm yüksek. Aday retargeter'ında bacak hedefi Z +0.53 cm düzeltmesinden sonra tabanlar her yürüyüş tipinde üretimin 0.0–0.3 cm içinde (tur 11).
- **Kayma:** aday ayak bilekleri üretimle aynı hedeflere 0.01–0.08 cm içinde gidiyor. Depardaki fark, basma fazını algılamanın artefaktı.
- **Merdiven:** jog çıkışında 2 karelik diz dönmesi ve inişte basamak burnuna giren taban, tur 11'de giderildi. Havada uzanma kareleri kaldı. Son durumda merdiven görüntüsü karanlık çıktı: görsel denenmedi.
- **Tırmanma:** sağ diz düzlem hatası 35.9 → 12.0° (tur 28d), ama dizin duvara girdiği kareler çözülmedi.
- **Denenmeyenler:** ağaç teması, sendeleme / toparlanma, tempolu yürüyüş, el–uyluk penetrasyonu, yağmur ve rüzgâr.

![Boyun taşıması: üretim / önce / sonra / yarım (tur 2, inceleme kıyafeti)](media/av12_p2_boyun_once_sonra.jpg)

## 4. Physics Asset ve ragdoll (bölüm 6)

- Laboratuvar fizik varlığında ragdoll **durulmuyor** (yeni varlıkla 9 düşüşün 2'si geçti).
- Gerçek nedenler bulundu. Eski PHYS_AV11d_Body'nin ve AV12 ragdoll'unun 20 ekleminin hepsinde açık bir SLERP açısal sürücü vardı (5000 / 100). Sürücüler kapatılınca ilk karedeki sıçrama gidiyor ve serbest düşüş tam doğru çıkıyor. Eklem projeksiyonu da durulmayı engelliyor; kapatılınca ayakta çöküş 3 düşüşün 3'ünde duruldu. Gövde bacakların üstüne düşünce bacaklar zeminden 13–80 cm geçiyor: açık.
- Sönümleme artırılmadı. Kütle de Leva oranlarıyla segmentlere dağıtıldı. En kötü kütle oranı 13.4:1 → 5.7:1.
- Oyunda ragdoll sürücü mankenin `PA_UEFN_Mannequin` varlığıyla çalışıyor; aday gövdesi hiç simüle edilmiyor. Düşüşler düz zeminde ve merdivende üretim gibi görünüyor.
- Kumaş çarpışma vekili ayrı tutuldu (268 kapsül), ama deri boşluğu hedefi tutmuyor: pelvis 0.9, uyluk 1.2, spine_04 2.2, üst kol 2.3, el 3.1 cm (hedef 0.7). Kıyafet işi sahip kararıyla kapsam dışı.

## 5. Kas atlası V2 (bölüm 7)

- Çevrimdışı oluşturuldu. Her yanda 51 kas gövdesi var (V1'de 29), Aşil ve patella tendonu dahil. 22 kemik parçası var: pelvis, kural tabanlı kürek kemiği, kalkaneus.
- Kas gövdelerinin hepsi kapalı, çakışma yok. Her yanda 62 kinematik yol; 38 hareket pozunda uzunluk ve 102 işaret denetimi geçti. 0.6 cm kafeste lif alanı tanımlandı.
- Lider bakışı: düzen anatomik okunuyor, ama kemikler şematik. Göğüs ve latissimus kenarları pürüzlü, rhomboidler büyük. Başvuru hacimleri bellekten alındı. "Bölge malzemesi, lif yönü ve aktivasyon için yeterli; anatomik başvuru modeli değil."
- Simülasyona bağlanmadı. Oyunda yok.

## 6. Efora bağlı kas aktivasyonu (bölüm 8)

- Çevrimdışı model aynı pozda farklı yük altında farklı aktivasyon veriyor (32 denetimin 31'i geçti). Sentetik poz ve yürüyüşle sınandı. **Tahmini değerlerdir, EMG ölçümü değildir.**
- 42 aktivasyon morph'u (Act_*) gövdede duruyor. Tur 29'da aday AnimBP'sine durum seçicili bir sürücü eklendi: yürüme 0.20, jog 0.45, depar 0.74, tutunma 1.33, asılı 1.55, çekilme 2.05 mm (pazı). Durum seçimi teknik olarak geçti.
- **Görsel hüküm: kaldı.** Sayısal olarak çalışıyor, görsel olarak ayırt edilemiyor. İki katı genlikte bile açık ile kapalı arasında fark görülmüyor. Sürücü varsayılan olarak KAPALI.

## 7. Chaos Flesh (bölüm 9)

Çevrimdışı tasarım ve kendi projektif-dinamik çözücümüzle prototip yapıldı. Laboratuvar motorunda çalıştırılmadı.

| Kontrol | Sonuç |
|---|---|
| Yerçekimi altında dinlenme şekli telafisi | kanıtlandı: sarkma ortalama 2.1 → 0.03 mm, ters eleman 0 |
| Kalça bükümü 30 / 60° | kanıtlandı: kalça kası deri kaplamaya göre 6.8 / 12.4 mm hareket, pürüz kaplamanın altında, hacim −0.3 / −1.6 %, geri dönen bölge %0 |
| Topuk vuruşu darbesi | −9.7 mm, +5.4 mm geri sekme, 0.5 sn'de duruluyor |
| Kalça bükümü 90 / 100° | kanıtlanmadı: uyluk–karın teması yakınsamıyor, hacim −4 / −5 % |
| Dirsek 130° | deri kaplamadan iyi değil |
| Aktivasyonla şişme | ulaşılmadı: 0.2–0.3 mm (beklenen 1.8) |

Bütün vücut için dörtyüzlü veri hazır (158 bin dörtyüzlü, bölmeler, lifler), ama bütün vücut simüle edilmedi.

## 8. ML Deformer K6 (bölüm 10)

**Eğitilmedi.** Görevin kendi kapısı geçilmedi: simülasyon referansının deri kaplamadan görsel olarak daha iyi olduğu yalnızca kalça 30–60°'de ve "orta" düzeyde gösterilebildi. Ek nedenler: ML Deformer çerçevesi oyun projesinde açık değil; K6'nın eğitim tabanı, yaklaşık 20 canlı düzeltme morph'u taşıyan aday gövdesi olmak zorunda; poza bağlı bir model atalet veremez. Sahip 2026-12-10'da verinin kapıyı neden geçemediğini sordu ve yanıtlandı. K6'yı kapatma kararı için kanıt bulunamadı.

K5 neden başarısız oldu (kalıcı bilgi sistemine kaydedildi): tek malzeme, yağdan 20–50 kat sert, yerçekimi kapalı. Kalite kapısı yüzeyin ortanca %24'ünü, tırmanma ve sert inişte %50'sini deri kaplamaya geri döndürdü. Dörtyüzlü ölçeğinde gürültü sinyal (mm) kadar büyüktü. Kapı sınırında basamak oluştu. Derin bükümde katlanma vardı. Genelleme zayıftı. Sonuçta ekranda deri kaplamadan ayırt edilemedi.

## 9. MallangPhysics ve TensionFX (bölüm 11–12)

Yeni gövdede **başlanmadı.** Oyun projesinde ikisinin de eklentisi veya içeriği yok. Sahip kararı (2026-12-10): eklentiler ancak laboratuvarda kanıtlanmış bir kazançtan ve sahibe sorulduktan sonra eklenecek. Laboratuvar denemesi yapılmadı. Ayrıca MallangPhysics'in eski gövdedeki 0.5 adayı için kayıtlar çelişiyor (bir kayıtta "dalgalı yumrular, görsel kaldı", başka bir kayıtta "0.5 temiz").

## 10. Fotogerçekçi dış görünüm ve baş–gövde malzeme bütünlüğü (bölüm 13–14)

Kapsamlı bir cilt lookdev çalışması yapılmadı; yalnızca kusurlar düzeltildi:
- **Bacak arkası ve beldeki koyu izler:** aday gövde malzemesi Use Bent Normal ve Use Material AO anahtarlarını açık devralmıştı (üretimde kapalı). Kapatıldı. Oyun kamerasında izler üretimdeki gibi kayboldu.
- **Omuz üstündeki keskin çizgi:** neden malzeme eşleşmesiydi. Üretimin gövde cildi tarifiyle aday kopyası yapıldı: 3.6–4.1 → 1.5–2.8 dE2000.
- **Boyun birleşim çizgisi:** baş LOD0 bölümünde Recompute Tangent kapatıldı ve dikiş-normal morph'ları eklendi (normal basamağı 9–12° → 0.5–1.7°). İki taraflı base-color bantlarıyla renk basamağı yarıya indi (ense 11.7 → 5.4 %).
- **Sırt ve kürek kemiğindeki kas okuması:** büyük kısmı geometride değil normal haritasındaydı. Bölge normal haritalarında 4 mm'den büyük kabartı kaldırıldı.
- **Açık:** yüz bazı ışıklarda üretimden sert okunuyor (form). Gövdeyi koyulaştıran ton dokusu çifti motorda "bronzluk çizgisi" yaptığı için kullanılmadı. Gözenek, SSS, ince tüy, el ve ayak cildi üzerine ayrı çalışma yapılmadı. Dokuz ışık koşulu ve altı sürümlük karşılaştırma matrisine başlanmadı.

![Bacak izleri: üretim / önce / sonra / sonra + hibrit normal (oyun kamerası)](media/av12_p13_bacak_izleri_once_sonra.jpg)
![Boyun birleşimi, giyinik: önce / sonra / üretim (tur 39)](media/av12_p39_boyun_birlesim_giyinik.jpg)
![Yüz kontrolü: Recompute Tangent açık / kapalı, bekleme, çene açık, yanak şişirme](media/av12_p39_yuz_kontrol.jpg)

## 11. Nefes ve Living Human (bölüm 15)

- Aday AnimBP'sinde bir nefes sürücüsü var. Değerler: dinlenmede 13 / dk, deparda yaklaşık 40 / dk, toparlanma kuyruğu. Gövde ve baş her karede aynı ağırlıkta. Kapalıyken etkisi sıfır. Teknik olarak geçti.
- **Görsel: okunmuyor.** Bekleme pozunda üst giysinin altında görünmüyor, toparlanmada çok az görünüyor. Varsayılanı KAPALI.
- Üretimin iskelet nefesiyle aynı anda çalışan "iki saat" sorunu bulundu. Tek saatli yeniden yazım çevrimdışı tasarlandı. Sahip 2026-12-10'da "nefes olsun" dedi, ama yeniden yazım oyuna uygulanmadı.
- SphLivingHuman (efor, terleme, ıslaklık, kızarma, yorgunluk) oyun projesinde yok: **başlanmadı.**

## 12. Yüz, göz ve mikro davranışlar (bölüm 16)

- Aday yüzünde ayrı bir çocuk AnimBP çalışıyor. 2–6 sn arası rastgele göz kırpıyor (0.133 sn kapalı), arada çift kırpma yapıyor ve 45 ms'lik yatay sakkadlar üretiyor. Teknik olarak geçti, sahip bakışı açık.
- Denenmeyenler: dikey bakış (yüz AnimGraph değişikliği gerekir), göz bebeği tepkisi, zorlanma / nefes / yorgunluk ifadeleri.

![Göz kırpma: aday (çift kırpma) / üretim, 33 ms aralıkla](media/av12_p12_goz_kirpma.jpg)

## 13. Saç ve kıyafet (bölüm 17)

- **Saç:** dört groom bağlaması yeni başa yapıldı. Adayda tepede saç derisi görünüyordu; saç derisi örtüsü uyarlanınca düzeldi. Saç oyunda iki piyonda da sert, simülasyon yok. Adaya özel simülasyon denendi: gevşek groom +1.7 ms, ana + gevşek +5.4 ms GPU. Ana simülasyon saç modelini değiştirdiği için bağlanmadı.
- **Kıyafet:** 17 giysi yeni gövdeye uyarlanmış olarak taşındı. Boş malzeme yuvaları üretim malzemeleriyle dolduruldu. Bazı düzeltme morph'ları dört giysiye aktarıldı. Sahip 2026-12-08'de kıyafet ve atlet işini kapsam dışına aldı. Chaos Cloth, kumaş fiziği ve vekiller başlanmadı.

## 14. Gerçek oynanabilir karakter (bölüm 20)

- `BP_AV12_Candidate` üretim piyonunun çocuğu olarak kuruldu. Gövde ve baş AV11d, gövde AnimBP'si `ABP_AV12_Body`, adaya özel retargeter ve omuz genişliği son işlem AnimBP'si kullanıyor. Başlatıcı `Tools/Play-AV12.cmd` doğrulandı: aday yükleniyor; varsayılan Play üretim piyonunu yüklüyor ve hiçbir aday varlığı yüklenmiyor.
- Gerçek oyun kamerasıyla denenenler (yakın omuz kamerası, ev haritası ve test haritası): ev içinde bekleme, yürüme, koşu, depar, duruş, 90° dönüş, ileri-geri dönüş, çömelme ve çömelerek yürüme, zıplama ve iniş, merdiven (test ve evin ana merdiveni), orman eğimi (14°, inişte ve çıkışta), 160 cm kutuda tutunma ve tırmanma, kenarda asılı durma ve yan kayma.
- Denenmeyenler: tempolu yürüyüş, sendeleme / toparlanma, ağaç teması, yağmur ve rüzgâr, son durumda gövdenin 180° dönmesi, hareket ederken önden oyun kamerası (sahip açık bıraktı), laboratuvarda pencere uzanma testi.
- Sahibin seçtiği hareket ayarları:

| Ayar | Seçim |
|---|---|
| Bacak duruşu | LG6 (hafif ağırlık aktarması) |
| Harekete başlarken öne eğilme | On1 (gövde fazlası jog +15.5 → +9.4°, depar +13.0 → +8.2°) |
| Duruş (stop) | M2 |
| Kollar | canlı (klipten gelen) |
| Sönümlü duruş | kapalı |

- Bekleyen kararlar: NeckCarry (N1 / N2 / kapalı), kollar canlı + el düzeltmesi, depar duruşu için üç paylaşılan dosyada varsayılanı kapalı bir aday kapısı (bu dosyalara dokunulmadı).
- Tırmanma: tutunurken avuçlar üste konuyor (paylaşılan AnimBP'lerde sahip onaylı, varsayılanı kapalı kapı). Tırmanma v4 klipleri gerçek gövdede dirsek-yukarı ve diz-duvara kusurları gösterdi, bağlanmadı. Geniş tutunmayı sahip reddetti.

![Dönüş, giyinik, HDR yumuşak ışık: üretim / aday (tur 23)](media/av12_p23_donus_giyinik.jpg)
![Duruş varyantları, yandan: üretim / canlı / V6+LG5 / V6+LG6 / V7+LG6 (tur 30)](media/av12_p30_durus_yan.jpg)
![Kalkış, yandan: canlı / On1 / On2 (tur 33)](media/av12_p33_kalkis_yan.jpg)
![Boyun taşıma NeckCarry 0 / 0.5 / 0.8 / 1.0 (tur 35)](media/av12_p35_boyun_tasima_yan.jpg)
![Tırmanma v4, 182 cm kutu, kırmızı = diz testi başarısız (tur 28b, test düzeneği)](media/av12_p28b_tirmanma_v4_182.jpg)

## 15. Hareketli kayıtlar

| Dosya | İçerik |
|---|---|
| `media/av12_p38_kosu_arka_yavas.mp4` | Jog, arkadan, yarım hız: o anki durum / U4 / U4 + dikiş düzeltmesi (tur 38) |
| `media/av12_p38_kosu_on_yavas.mp4` | Aynısı, önden |
| `media/av12_p35_boyun_kosu_yavas.mp4` | Jog, yandan yakın: canlı / NeckCarry 0.8 / NeckCarry 0.8 + NeckFollow |
| `media/av12_p33_kalkis.mp4` | Kalkış: canlı / On1 / On2, yandan ve önden 3/4 |
| `media/av12_p32_durus_karsilastirma.mp4` | Duruş (stop): canlı / sönümlü / M1 / M2, yandan ve arkadan |

Bunlar laboratuvar ışıklı test haritasında, oyunun kendi piyon ve giriş zinciriyle alındı. Kamera oyunun yakın omuz kamerası değil, yörüngeye alınmış inceleme görünümüdür.

## 16. Performans (bölüm 22)

Ayrıntı: `data/performans.md`. Donanım: i7-13650HX, 32 GB, RTX 4060 Laptop 8 GB.

`-game` ölçümü (tur 12, ev haritası, 3 + 3 dönüşümlü süreç):

| Ölçü | Üretim | Aday |
|---|---|---|
| Kare | 26.40 ms | 26.46 ms |
| GPU | 25.30 ms | 25.39 ms |
| Animasyon (GT) | 0.686 ms | 0.781 ms (AV12 sürücüleri 0.073 ms) |
| GPU belleği | 6224 MB | 6170 MB |

Sahne GPU sınırlı; GPU belleği bütçenin %96–98'inde. **Bu ölçüm son aday durumunu kapsamıyor:** tur 13–46 eklemeleri ölçülmedi. Unreal Insights ve GPU profiler ile katman başına ölçüm yapılmadı. ML değerlendirmesinde belleğin tükenme nedeni için kanıt bulunamadı.

## 17. Başarısız yöntemler

- **Eklem konumunu taşımak (R18) ve 24 anahtarlı RBF düzeltme seti:** ölçü hedefe indi, ama görüntüde omuz başında çukur ve kıvrımlar oluştu. Ölçüyü tutturmak görüntüyü iyileştirmedi.
- **Omuz başı ağırlık çözümü:** tümsek yarıya indi; karşılığında kol aşağıdayken kayma, dikişte kıvrım ve burulmada sönme oluştu. **Baş boyun ağırlıkları (W3):** kıvrım ölçüm penceresinin altına kaydı.
- **Omuz daraltma ve yuvarlatma (S1 / S3):** sahip "fazla dar, sönük, şekilsiz" diyerek reddetti. **Yüksek açıda koltuk altı düzeltmesi WebAxHi:** yalnızca çukur oluşturdu.
- **Ham trapez eğimi morph'u (TrapSlope):** alanlar asimetrik tasarlanmıştı. Ders: her morph alanına teslimden önce ayna testi yapılmalı.
- **Milimetre düzeyinde, yalnız içe doğru yama morph'ları (U3, U4, U5, U6):** U3 ve U4 motorda görünür bir kazanç vermedi; U5 ve U6'yı sahip kil görüntülerde yetersiz buldu. Yerlerini tek parça bölge formu aldı.
- **Çevrimdışı dikiş-normal modeli:** birleşim çizgisini doğru öngördü, ama asıl sahip baş bölümündeki Recompute Tangent bayrağıydı.
- **Kil (clay) render'ları:** normal haritasındaki kabartıyı gösteremiyor. Kaslı okuma normal haritasındaydı.
- **Bu grafikte ModifyBone ile köprücük döndürmek:** 40°'de bile etkisi yok. Kaldıraç bu yüzden üst kolu geri öteleyerek yapıldı.
- **Yalnız gövde renk bandı:** ışıklı çizgiyi düşürmedi. **Gövdeyi koyulaştıran ton çifti:** bronzluk çizgisi yaptı.
- **Bir giysinin altında yüzeyi dışarı iten bölge morph'u (U7b):** giysi taşması denetimi olmadan kullanılamaz.
- **Görünmez kalan düzeltmeler:** LumbarFillProd, ThighBandProd, PitBand, arka dikiş ton dokusu. Motorda görünür bir kazanç vermedi.
- **Aktivasyon morph'ları (iki katı genlik dahil):** ayırt edilemedi. **NeckFollow:** bakışı kötüleştirdi. **Saç ana simülasyonu:** saç modelini değiştirdi.
- **K5:** bkz. bölüm 8.
- **Süreç hatası:** 2026-12-10'da bir temizlik ajanı, araçların girdi olarak kullandığı poz kayıtlarını sildi. Kayıtlar yeniden alındı. Kural: kayıtlar araç girdisidir; silme yalnızca okunmuş bir listeden yapılır.

## 18. Çözülemeyen sorunlar ve açık kararlar

- Omuz başı tümseği (N1), 120° arka-dış basamak (N2), ileri kaldırmada koltuk altı kesesi (D1). Çene altı kıvrımı (D3) oyunda yeniden ölçülmedi.
- Tur 46 göğüs taşması: düzeltme kayıtlı ve ölçümle doğrulandı (0.3 mm), giyinik görünüm denenmedi. Göğüs U'sundaki birleşim çizgisi düzeltmeden sonra yumuşak ışıkta ölçüde kötüleşti (1.95 %).
- Yandan boyun–göğüs geçişi sert. Kol–sırt izinin bir kısmı duruyor. Sırt oluğu üretimden geniş. Omuz başı konumu kısmen düzeltildi. Göğüs U çizgisi üretimin biraz üstünde. Boyun dönüşü denenmedi.
- Ragdoll durulması ve bacakların zeminden geçmesi (laboratuvar). Kumaş vekili boşlukları. LOD1–3.
- K6, MallangPhysics, TensionFX, Living Human durumu, nefesin görünürlüğü, yüz ifadeleri, saç simülasyonu, kumaş fiziği.
- Tırmanma v4: dirsekler, sağ diz, baş bakışı.
- Işık ve sürüm matrisi, katman başına performans, bağımsız görsel inceleme (yalnızca bir inceleme yapıldı, 2026-12-08, video yoktu).
- Sahip kararları: NeckCarry (N1 / N2 / kapalı); kollar canlı + el düzeltmesi; depar duruşu için paylaşılan üç dosyada kapı; nefesin açılması; adayın üretime alınması.

## 19. Geri dönüş mekanizması

- **Ağırlıklar:** her canlı katmanın, adayın kendi sınıf varsayılanında bir ağırlık değişkeni var. Değer 0 yapılınca katman kapanır. Örnekler: AV12_U7bWeight, AV12_U7cWeight, AV12_SeamNWeight, NeckColumnWeight; nefes, aktivasyon ve yüz anahtarları. U7b'yi tek başına geri almak tümseği yaklaşık 9 mm'ye geri getirir ve taşmayı kaldırır.
- **Dosya yedekleri:** her yazımdan önce doğrulanmış yedek alındı (`Saved/AV12/game/pNN/backups/` ve `Saved/Codex/SHME_V233_20261027/checkpoint/manifests/`). Tur 46 öncesine dönmek için editör kapalıyken `p46/backups/` altındaki ABP_AV12_Body, ABP_AV12_ShoulderWidth ve BP_AV12_Candidate geri kopyalanır, karmalar raporla karşılaştırılır. Tur 47 öncesi gövde, baş ve AnimBP yedekleri `p47/backups/` altında.
- **Bütün aday:** aday varlıkları yalnızca `/Game/Sphirus/Playable/AV12/` ve `/Game/CRL/Anatomy/AV11c|AV11d/` altında. Listesi `Saved/AV12/game/ADDED_FILES.txt` içinde. Silinmeleri üretimi etkilemez; varsayılan Play zaten üretim piyonunu açıyor.
- **Paylaşılan varlıklara sahip onayıyla yapılan eklemeler:** kapılar kapalıyken üretimin davranışının aynı kaldığı ölçülerek yapıldı; tek istisna tablonun altında belirtilen tutunma toleransıdır.

| Varlık | Ekleme | Yedek |
|---|---|---|
| `ABP_Sph_Body_GASP` | retargeter değişkeni (tur 1); asılıyken gövde kaldırma değişkeni, varsayılan 0 (tur 9); tutunma avucu kapıları, varsayılan kapalı (tur 28) | manifest av12_rtgvar, av12p9_gasp, av12p28_i2b |
| `ABP_Sph_GASP` | FootPlacement kapısı, varsayılan kapalı (tur 28) | manifest av12p28_i1 |
| `AC_RehabLedge` | tutunma toleransı +1.5 cm (tur 17); aday avuç fonksiyonu (tur 28) | manifest av12p17_rehabledge, av12p28_i2a |

`AC_RehabLedge`'deki tolerans, varsayılanı kapalı bir kapı değildir; doğrudan etkin bir değişikliktir ve üretimde de çalışır. Ölçümlerde üretimin davranışı aynı çıktı.

## 20. Sonraki adımlar

1. Göğüs koruma düzeltmesinin giyinik görünümünü kontrol etmek (kıyafetsiz kontrol ve ölçüm yapıldı) ve göğüs U'sundaki birleşim çizgisini yeniden ele almak.
2. Boyun–göğüs geçişi ve kol–sırt izi için giysi taşması denetimli yeni bir bölge çalışması (U7d). İçe aktarmadan önce giyinik kontrol şart.
3. Sahip kararları: NeckCarry, el düzeltmesi, depar duruşu kapısı, nefesin tek saatli sürümü.
4. Son aday durumunda katman başına performans (Insights / GPU) ve bağımsız görsel inceleme (video ile).
5. Laboratuvarda TensionFX ve MallangPhysics'i AV11d gövdesinde denemek. Kazanç kanıtlanırsa eklenti kararı sahibe sorulacak.
6. Ragdoll: SLERP sürücüleri ve projeksiyon kapalıyken bacakların zeminden geçme sorunu.
7. Işık ve sürüm karşılaştırma matrisi; denenmeyen oynanış durumları (tempolu yürüyüş, sendeleme, ağaç teması, yağmur ve rüzgâr).

## Veri

`data/`:
- `ust_govde_olcumleri.json`: tur 46 aktif ayarları ve üst gövde ölçüleri.
- `retarget_ayak_olcumleri.md`: diz, taban, kayma, merdiven ve tırmanma ölçüleri.
- `performans.md`: tur 2 ve tur 12 ölçümleri.
- `tur_sonuclari_26_47.md`: tur başına sonuç tablosu.
- `hashes_after_pass46.txt`: tur 46 sonu varlık karmaları.
- `p47_gogus_koruma_offline_kontrol.json`: göğüs koruma morph'unun motordan geri okunan veriyle ölçümü (tur 47).
