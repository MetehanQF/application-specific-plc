# F2_06 Sayaçlar: fiziksel test sonucu

Proje: F2_06_Sayaclar (FAZ2_Testler\projeler)  
Kart: STM32F407 Discovery. Girişler: PA0 USER butonu (a), PE7 (b), PE8 (c), PE9 (d); jumper ile GND / 3V.  
Çıkışlar: PD12 yeşil = CTU0.Q (PV=3), PD13 turuncu = CTD0.Q (PV=3), PD14 kırmızı = CTUD0.QU (PV=2), PD15 mavi = CTUD0.QD  
Görev periyodu: T#20ms  
Tarih: 05.11.2026

| Test | Konu | Yapılan | Beklenen | Durum |
|---|---|---|---|---|
| F2_06-T0 | Açılış durumu | Dokunmadan bak | Turuncu (CTD.Q) ve mavi (CTUD.QD) yanık, yeşil ve kırmızı sönük (CV=0) | GEÇTİ |
| F2_06-T1 | Reset / yükleme (PE9) | PE9 3V → GND | CTU=0, CTD=3 yüklenir (turuncu söner), CTUD=0 (mavi yanık) | GEÇTİ |
| F2_06-T2 | Yukarı sayma (USER) | Butona 3 kez bas | 1. basış mavi söner, 2. basış kırmızı yanar (CTUD=2), 3. basış yeşil yanar (CTU=3) | GEÇTİ |
| F2_06-T3 | Basılı tutma | Reset sonrası butonu basılı tut | Yalnızca 1 sayım (kenar algılama) | GEÇTİ |
| F2_06-T4 | Aşağı sayma (PE7) | PE7 3 kez 3V | 3. dokunuşta turuncu yanar (CTD=0); CTUD azalır, 0 da mavi yanar | GEÇTİ |
| F2_06-T5 | CTUD yükleme (PE8) | PE8 3V | Kırmızı yanar, mavi söner (CTUD=PV=2) | GEÇTİ |
| F2_06-T6 | Reset önceliği | PE8 + PE9 birlikte 3V | Kırmızı söner, mavi yanar (R, LD den önce) | GEÇTİ |

**Sonuç: 7/7 test geçti** (gözlem: kart başında test eden). CTU, CTD ve CTUD; reset, yükleme ve R önceliği gerçek kartta beklendiği gibi çalıştı.

## Notlar

- **PE7 jumper ile aşağı sayma:** her dokunuş tek sayım üretti; kablo sıçraması (bounce) çoklu sayıma yol açmadı.
- **10 kez basma:** LED davranışı 3 sayım gibi göründü. Bu beklenen bir durum: CTU sayımı PV=3 te durur, CTD ise 0 da durur, bu yüzden 3 ten sonraki basışlar LED lerde görünmez. Bu proje ile 10 basışın 10 sayım ürettiği **doğrulanamadı**.
- **CV değeri debug ekranında görünmüyor:** projede blokların CV çıkışı bir değişkene bağlı değil (boş çıkış). Hızlı basış ve sayım doğruluğu için CV yi INT değişkenlere bağlayan, PV si yüksek ayrı bir test projesi gerekir.

## Kanıt
- `Board.mp4`
- `OpenPlc.mp4`
