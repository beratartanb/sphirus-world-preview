# AV12 performans ölçümleri (kaynak: Saved/AV12/game/REPORT.md P6; Saved/AV12/STATUS.md tur 7, 12, 15)

Donanım: Intel Core i7-13650HX, 32 GB RAM, NVIDIA GeForce RTX 4060 Laptop GPU (7956 MB), D3D12, 1920x1200 panel.

Uyarı: Bu ölçümler **son aday durumunu kapsamıyor**. Tur 13–46 arasında eklenen morph sürücüleri, malzeme kopyaları ve omuz kaldıracı ölçülmedi. Unreal Insights / GPU Profiler ile katman başına ölçüm yapılmadı.

## Tur 2 (2026-12-07), editör içi PIE, ev haritası, 60 sn betikli giriş, CSV profiler

| koşu | fps medyan | kare ms medyan / p95 | oyun iş parçacığı ms | GPU ms | animasyon (GT) ms | GPU belleği kullanılan / bütçe MB |
|---|---|---|---|---|---|---|
| aday 1 | 38.0 | 26.3 / 29.4 | 19.7 / 23.8 | 25.0 / 26.5 | 0.74 | 6774 / 7092 |
| üretim 1 | 36.4 | 27.5 / 30.5 | 18.9 / 23.0 | 26.0 / 28.5 | 0.73 | 6949 / 7092 |
| aday 2 | 35.7 | 28.0 / 30.8 | 19.2 / 23.8 | 26.6 / 28.7 | 0.75 | 6924 / 7092 |
| üretim 2 | 35.2 | 28.4 / 31.3 | 19.5 / 23.8 | 27.1 / 29.2 | 0.75 | 6963 / 7092 |

Okuma: koşu sırası kayması piyon farkından büyük; sahne GPU sınırlı; GPU belleği her iki piyonla %96–98.

## Tur 12 (2026-12-08), `-game` süreçleri, ev haritası, 3 üretim + 3 aday dönüşümlü

| ölçü | üretim | aday |
|---|---|---|
| kare ms | 26.40 ± 0.14 | 26.46 ± 0.05 |
| GPU ms | 25.30 | 25.39 |
| oyun iş parçacığı ms | 10.00 | 10.10 |
| animasyon GT ms | 0.686 | 0.781 (+0.095; bunun 0.073 ms'si AV12 PostEvaluate sürücüleri) |
| paralel animasyon ms | 2.38 | 2.38 |
| GPU belleği MB | 6224 | 6170 |

Motor LOD'u ile zorlanmış LOD0 arasında bu mesafede ölçülebilir fark yok. Piyon başına süreç belleği ölçülmedi.

## Diğer
- Koltuk altı + nefes sürücüleri (tur 7, editör CSV): 0.03–0.17 ms (koltuk altı), ikisi birlikte ~0.23 ms.
- Saç simülasyonu (tur 15, `-game`): gevşek groom +1.7 ms GPU, ana + gevşek +5.4 ms GPU; oyuna alınmadı.
- ML değerlendirme çağrılarında editör belleğinin tükenme nedeni: bu görevin kayıtlarında kanıt bulunamadı.
