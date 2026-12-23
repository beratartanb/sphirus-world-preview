# SPHIRUS UE 5.9 | Yorgun duruş, saç ve bitki teması (2026-12-23)

Hepsi canlı oyuncu karakterinde açıktır. Harita, vücut, yüz, kıyafet ve paylaşılan animasyon dosyaları değişmedi. Görsel son karar proje sahibinindir.

## Ne değişti

- **Yorgun duruş:** Karakter yorulunca kambur duruyordu. Neden, bir önceki turda eklenen efor katmanıydı. Eğim azaltıldı ve üst sırttan bele taşındı. Gövde zaten eğikse yorgunluk eğim eklemiyor. Sert duruştaki aşırı katlanma yumuşatıldı. Çömelme bu düzeltmenin dışında.
- **Pencere önünde saç:** Topuz, arkasında cam olduğunda gri görünüyordu. TSR saydam nesneleri ayrı tutup saçın üstüne bindiriyordu. `r.SeparateTranslucency` ve `r.TSR.ForceSeparateTranslucency` oyun sırasında 0 yapılıyor.
- **Dururken net alan:** Dururken daha geniş bir alan net. Koşudaki bulanıklık aynı.
- **Bitki ve duvar teması:** Jolt çifti artık darbe dışında da çalışıyor. Yaprak ve dallar ile katı yüzeyler kolları, omuzları ve göğsü geri itiyor. Kapsül, hız ve ayaklar bu katmandan etkilenmiyor.

## Ölçümler

| Gövdenin öne eğimi | Önce | Sonra, sabit 60 kare | Sonra, gerçek hız |
|---|---|---|---|
| Yorgun dururken, ortalama | 13° | 5° | 6° |
| Yorgun yürürken, ortalama | 16° | 9° | 7° |
| Üç sert duruş, en fazla | 37°, 51°, 41° | 23°, 31°, 22° | 21°, 19°, 23° |

| Temas, aynı rotada kapalı ve açık | Sonuç |
|---|---|
| Çalıda elin yer değiştirmesi | en fazla 7 cm |
| Test duvarında elin yer değiştirmesi (bir önceki derleme) | en fazla 8 cm |
| Ayakların yer değiştirmesi | 1 cm'den az |
| Katmanın süresi, gerçek hız | ortanca 0,09 ms, en fazla 1,5 ms |

Yürüme, koşma, depar, dönüş, üç darbe, yokuş ve pencere geçişi son doğrulanan sürümle karşılaştırıldı: hız, düşme sayısı ve darbe sonucu aynı, basan ayağın kayması en fazla 0,3 cm/s farklı. Gerçek hızda çökme yok, üç darbenin üçünde de adım attı.

## Açık kalanlar

- Çalı temasının etkisi gözle hafif.
- Duvar teması evin duvarlarında ve ağaç gövdelerinde denenmedi.
- Temas katmanı ara sıra tek karede 1,5 ms'ye çıkıyor.
- Yorgun dururken baş hâlâ biraz öne bakıyor.
- Pencereden çıkarken kamera başa fazla yakın, tırmanırken kollar kukla gibi.
- Saç güneşte mat, verandada ve içeride siyaha yakın.
- Uzun yokuşta iki kısa düşme var.
- Bu tur bağımsız bir gözle değerlendirilmedi. Gece, yağmur, diğer odalar, HDR çıkışı ve paketlenmiş oyun denenmedi.

## İlk dakikada denenecekler

1. Shift ile birkaç kez koşup dur, sonra yürü ve kamerayı yana çevir.
2. Evde pencerenin önünde dur ve saçına bak.
3. Çalıların içinden yürü ve koş.

Ayarlar: `sph.TiredLean` (1 şimdiki, 0 eğim yok), `sph.Brush 0` (teması kapatır), `sph.BrushGain` (bitki direnci).
