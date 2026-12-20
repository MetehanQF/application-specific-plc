# F2_07-T1 Kısa basış (TOF + TP)

Proje: F2_07_Kart_Zamanlayicilar (FAZ2_Testler\projeler)  
Kart: STM32F407 Discovery, giriş PA0 (USER butonu), çıkışlar PD12 yeşil / PD13 turuncu / PD14 kırmızı / PD15 mavi  
Görev periyodu: T#20ms  
Tarih: 05.11.2026

## Yapılan
Butona yarım saniyeden kısa basıp bırakmak.

## Beklenen sonuç
- Basınca turuncu (TOF) ve kırmızı (TP) hemen yanar.
- Kırmızı basıştan 2 s sonra söner (bırakmak etkilemez).
- Turuncu bırakıştan 2 s sonra söner.
- Yeşil (TON) hiç yanmaz.

## Gözlenen sonuç
Beklendiği gibi.

**Durum: GEÇTİ** (gözlem: kart başında test eden)

## Kanıt
- `Board.mp4`
- `OpenPlc.mp4`
