# F2_07-T2 Uzun basış (TON)

Proje: F2_07_Kart_Zamanlayicilar (FAZ2_Testler\projeler)  
Kart: STM32F407 Discovery, giriş PA0 (USER butonu), çıkışlar PD12 yeşil / PD13 turuncu / PD14 kırmızı / PD15 mavi  
Görev periyodu: T#20ms  
Tarih: 05.11.2026

## Yapılan
Butonu 4 s basılı tutup bırakmak.

## Beklenen sonuç
- Basınca turuncu + kırmızı yanar.
- 2. saniyede kırmızı söner, yeşil (TON) yanar.
- Bırakınca yeşil hemen söner.
- Turuncu bırakıştan 2 s sonra söner.

## Gözlenen sonuç
Beklendiği gibi.

**Durum: GEÇTİ** (gözlem: kart başında test eden)

## Kanıt
- `Board.mp4`
- `OpenPlc.mp4`
