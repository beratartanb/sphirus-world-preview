# Engeller ve fiziksel temas · UE 5.9

A215, F219, H215 ve D1 atlet. Evde bağımsız oyunda aynı Mover oyuncusu ve aynı giriş yolu kullanıldı. Ölçüm eklentisi geçici bir Epic engeli ile fiziksel küreler oluşturdu. Ev haritasına kaydedilmediler. Engel geçişinde W ve Boşluk kullanıldı. Test oyuncuyu taşımadı.

[Kanal düzeltilmeden önceki yüksek deneme](Reach3/frames.mp4) zıplamayla sınırlıydı. Epic bloğunun aradığı kanal SPHIRUS'ta varsayılan olarak yanıt vermiyordu. Evde yalnız bu sınıfın görünürlük ve geçiş yanıtını ayarladım. Ortak kanal adlarını değiştirmedim. İlk denemelerde 220 cm genişliğe ölçeklenen blokta tutunma çizgisi 100 cm kaldı. Son denemelerde sadece geçici blokta eğrileri yeniden hesapladım. Proje oyuncusu dört kayıtta aynı.

| Kayıt | Ön kenar (cm) | Yanal değişim (cm) | Sol / sağ elin en derin girişi (cm) | Son durum | Kayıt |
|---|---:|---:|---:|---|---|
| [Reach4 · 250 cm · ilk](mlstage/Reach4/Reach4/outcome.json) | 100,00 | 40,96 | 16,78 / 17,91 | Walking | [Oyuncu](Reach4/frames.mp4) · [Yan](Reach4/witness.mp4) · [Kare 332](mlstage/Reach4/Reach4/frames_332.jpg) |
| [Reach6 · 250 cm · yenilenmiş](mlstage/Reach4/Reach6/outcome.json) | 220,00 | -0,10 | 12,71 / 13,59 | Walking | [Oyuncu](Reach6/frames.mp4) · [Yan](Reach6/witness.mp4) · [Kare 331](mlstage/Reach4/Reach6/frames_331.jpg) |
| [Reach5 · 100 cm · ilk](mlstage/Reach4/Reach5/outcome.json) | 100,00 | 41,96 | 0,00 / 0,00 | Walking | [Oyuncu](Reach5/frames.mp4) · [Yan](Reach5/witness.mp4) · [Kare 41](mlstage/Reach4/Reach5/frames_41.jpg) |
| [Reach7 · 100 cm · yenilenmiş](mlstage/Reach4/Reach7/outcome.json) | 220,00 | -0,01 | 6,31 / 6,13 | Walking | [Oyuncu](Reach7/frames.mp4) · [Yan](Reach7/witness.mp4) · [Kare 45](mlstage/Reach4/Reach7/frames_45.jpg) |

Yanal fark, Traversing başlangıcından üç kayıt önceki dünya Y değeri ile bitişten dört kayıt sonraki farktır. Koşu ve tırmanış yönü +X. El verisi LOD0 kemiklerinden, ML ağırlıklarından ve blok sınırından hesaplanmıştır. Derinlik bir yüzey tahminidir. Avuç desteğinin süresini veya fiziksel kuvveti ölçmez. Hareket evreleri ve zaman aralıkları birebir aynı değildir.

[Reach4 yandan çarpışmalar](Reach4/contact.json) · 4 kapsül çarpışmasında 3 üst kol tepkisi kaydedildi.

[Reach6 yandan çarpışmalar](Reach6/contact.json) · 4 kapsül çarpışmasında 4 üst kol tepkisi kaydedildi.

1,8 kg ve 4 kg küreler sırasıyla 265 ve 420 cm/sn başlangıç hızıyla atıldı. İlk temas kapsülde. Yeterli yakınlık ve açı varsa çarpışma sonucunun bir bölümü benzetimdeki ilgili üst kola uygulanıyor. Physics Control geri topluyor. Görünür bedendeki tepki küçük. Fiziksel kuvvet gövdenin her noktasına bağımsız dağılmıyor. Koruyucu adım, kendiliğinden düşme ve denge kazanımı bu sonuçtan çıkarılamaz. Home13 içindeki düşüş R girişinden kaynaklıdır.

## Son iki kaydın görsel kontrolü

[Reach6, kare 324](mlstage/Reach4/Reach6/frames_324.jpg) iki elin kenara geldiğini gösteriyor. [Kare 331](mlstage/Reach4/Reach6/frames_331.jpg) önkolların kesildiği anı gösteriyor. 329–334 arasında iki elin bütün örnekleri blok içindeydi. Yan sapma gerilerken dizin hesaplanan en büyük girişi solda 2,04 → 4,12 cm ve sağda 4,34 → 6,66 cm oldu. Yüksek denemede dört yan darbenin hepsi ilgili üst kola aktarıldı. Hareketli sahnenin örnekleme aralığı en uzun 163,36 ms oldu.

[Reach7, kare 45](mlstage/Reach4/Reach7/witness_45.jpg) ile [kare 46](mlstage/Reach4/Reach7/witness_46.jpg) alçak geçişte elin kaybolmasını ve önkolun engel üstünü kesmesini gösteriyor. İlk alçak geçişte bu kesişim yoktu. Son iki kayıtta da geçiş işlevi çalışıyor ancak el desteği görsel kabul almıyor. Önce iki el için temas süresini, avuç yönünü ve hareketli omuz hedefini ayrı ölç. Yüksek ve alçak animasyonlarda aynı sabit bilek payını kullanma.
