# SPHIRUS · ABJ19 alan denetimi

C sürücüsündeki **152 yayın kontrol kopyası** kaldırıldı. Bunlar 97 PNG, 35 JPG ve 20 MP4 dosyasıydı. Dört işlem sırasında boş alan **339,52 MiB** arttı. Başlangıç ölçümünden son gruba kadar net fark **297,98 MiB**. İlk ölçümle temizliğin başlaması arasında C sürücüsünün boş alanı **41,54 MiB** azaldı. Bunun sebebi tek bir sürece atfedilemiyor.

## C sürücüsünün ölçüm kaydı

| Aşama | Dosya | Önce, bayt | Sonra, bayt | Artış, MiB |
|---|---:|---:|---:|---:|
| R222 | 43 | 4.537.663.488 | 4.811.087.872 | 260,76 |
| R223 | 28 | 4.811.087.872 | 4.831.203.328 | 19,18 |
| R224 | 34 | 4.831.203.328 | 4.864.045.056 | 31,32 |
| R225 | 47 | 4.864.045.056 | 4.893.675.520 | 28,26 |

Başlangıç 19.12.2026 00.07.52 tarihinde 4.581.216.256 bayt (4,27 GiB). Son grup sonunda 4.893.675.520 bayt (4,56 GiB). Rapor hazırlanırken 19.12.2026 00.18.32 tarihinde yapılan ek ölçüm 4.864.471.040 bayt (4,53 GiB). Saatler yerel. Çalışma sırasında C değiştiği için son iki ölçüm farkı temizlik kazancına eklenmedi.

Kaldırılan dosyaların mantıksal boyutu toplam 355.689.614 bayttı. Saklanan 152 asıl dosyanın her birinin boyutu, bağlantı sayısı ve SHA-256 özeti yeniden denetlendi. Silinen yolların tamamının boş olduğu doğrulandı. [Grup günlüğü](cleaned.jsonl) ve [başlangıç kaydı](start.json) boş alan ölçümlerini içeriyor. Tam dosya yollarını ve kurtarma konumlarını içeren listeler yerelde kaldı.

## Alan ve kapsam

İnceleme kapsamında 14.952 dosya tarandı. 14.800 öğe korundu. Düzenlenebilir kaynaklar, kurtarma kayıtları, ortak önbellekler, kurulumlar ve tekil kanıtlar temizlenmedi.

## Çalışma bütçesi

İlk ölçümdeki 4,53 GiB kullanılabilir alan üzerinden hesaplanan iki seçenek aşağıda. Kayıtlar ve derlemelerin ardından 3,55 GiB kaldı. Temiz örnek için son tahmini açık 8,45–11,45 GiB.

| İş | Tepe bütçesi | Ek ölçüme göre eksik |
|---|---:|---:|
| A/B, kısa ve sıkıştırılmış karşılaştırma | 1–2 GiB | Açık yok |
| C dahil temiz Epic örneği ve çalışma | 12–15 GiB | 7,47–10,47 GiB |

A/B bütçesi mevcut kurulumla sınırlı kısa çekime göre hesaplandı. Kamera başına 12 Mbit/sn varsayımıyla iki sürüm, iki kamera ve sürüm başına 60 saniye yaklaşık 343 MiB video üretir. Ek karşılaştırma, ölçümler ve artımlı derleme için kalan pay ayrıldı. Uzun ham kare dizileri, sıfırdan derleme veya ortak önbelleğin yeniden oluşması bu dar bütçeye dahil değil. Çekimden önce serbest alan yeniden ölçülmeli.

C için kurulu 5.8 örneğindeki eski bağımlılık listesinin 2.861 dosyası 4.703.013.449 mantıksal bayt (4,38 GiB). Bu değer tam örnek için yalnızca bir alt tahmin sağlar. Yaklaşık 4,4 GiB açılım, 4,4 GiB eşzamanlı indirme veya hazırlama, 2–4 GiB derleme ve önbellek, 1–2 GiB ölçüm ve kayıt öngörüldü. Gerçek paket boyutu ortaya çıktığında bütçe güncellenmeli.

**Temiz C kaynağı doğrulanamadı.** Kurulu 5.8 örneği değiştirilmişti. Daha önceki hazırlama klasörü, Epic Vault ve Fab kayıtlarında tam ve temiz bir örnek bulunamadı. UE 5.9'da görülen 1.688 paket bağımsız Epic örneği yerine kullanılmadı.
