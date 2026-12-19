# Kullanılan kaynak ve tekrar kontrolü

UE 5.9.0 CL 61469031 ile [Epic Game Animation Sample](https://www.fab.com/listings/880e319a-a59e-4ed2-b268-b32dac7fa016) dağıtımının yerel 5.9 projesi kullanıldı. [Örnek manken videosu](Sample2/frames.mp4) 18,87 saniye. 3.896 Unreal paketi listelendi. İmzalı katalogla eşitlik doğrulanmadı. SPHIRUS'ta bulunan 1.688 paketin 1.588'i aynıydı. 98 yürüyüş ve koşu klibindeki projeye özgü Pose Search bildirimleri ile iki kayma geçişi ayrıldı. Ortak çalışmaları ezmeden 223 eksik paket ve 115 kadın önizleme bağımlılığı eklendi. Bağımsız örnek vitrinleri topluca kopyalanmadı.

Quinn ve Echo ortak hareket kaynağı kullanıyor. İncelenen 14 Chooser içinde kadınlara özel bağımsız yürüyüş seçimi görülmedi. Kadın MetaHuman önizlemesi ile A215'in 68 yerel referans dönüşümü beş ondalıkta örtüştü. Bu eşleşme tek başına yürüyüşün estetik kalitesini belirlemez.

Evde BP_GM_GR_GraceRanger, BP_PC_GR_GraceRanger ve BP_Sph_CameraManager korunuyor. CharacterMover kapsülü yönetiyor. Physics Control UEFN sürücüsünde, görünen bedende RTG_Mover59_A215 ve ABP_Mover59_A51 ile ABP_Mover59_A164 çalışıyor. Bu oyuncuda CMC ve Jolt aynı hareketi sürmüyor. Independent zaman politikası, fizik sonrası poz okuma ve eski kalça/diz zorlamalarının ayrılması birlikte sınandı. Eski ABJ/B47 seçicileri artık kullanılmıyor.

## Proje içindeki araç

Aşağıdaki komut yerel projenin kurulu aktarım aracını çağırır. Bu rapor kaynak kodu veya proje varlıklarını içermez.


Editörün Python konsolunda aşağıdakileri çalıştır. `runtime` çağrısını evde Play başladıktan sonra yap.

```python
import runpy, unreal
rig = runpy.run_path(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir() + ".agents/skills/sphirus-rig-retarget/scripts/rig.py"))["run"]
v = rig("verify")
print(v["action"], v["written"])
# Play sırasında
print(rig("runtime")["live"]["pair_present"])
```


[Son denetim](Rig.json) mevcut çifti kullandı ve yeni paket yazmadı. [Sürüm doğrulaması](versions.json) son iki engel kaydındaki kimlikleri ve Home13 sonrasındaki değişen dosyaları gösterir. Hareket aktarımının kendisi [Play ölçümünde](Play.json) kayıtlıdır.

## Geçiş ve disk alanı

Temizlik sırasında ölçülen boş alan artışı ayrı işlem aralıklarında yaklaşık 7,15 GiB oldu. Sonraki 14 ham kamera tamponu kaldırıldığında ek 986,62 MiB açıldı. Derleme ve yeni kayıtlar bu alanın bir bölümünü tüketti. Sıkıştırılmış video özgün pikselleri kayıpsız geri getirmez. Eşzamanlı yazımlar nedeniyle ayrıca kaldırılan 40 eski hareket dosyasına bir kazanç atfedilmedi.

5.8'den 58.421 kaynak ve proje kaydı ile 103.788 geçmiş deneme ve kanıt kaydı, toplam 162.209 eşleme doğrulandı. Eski kök olmadan açılış ve 11 dizinin eksiksiz okunması doğrulanamadı. İzin takibi durduruldu. 5.8 projesi ile motoru korunuyor. Eski proje silinmediği için bundan kazanılan alan 0 bayt. Önceki büyük grafik dökümünde bellek tükenmişti. Son olağan ev açılışında Play tamamlandı. Ev haritasının diskteki özeti değişmedi.
