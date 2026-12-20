# F2_07-T3 Art arda tetikleme

Proje: F2_07_Kart_Zamanlayicilar (FAZ2_Testler\projeler)  
Kart: STM32F407 Discovery, giriş PA0 (USER butonu), çıkışlar PD12 yeşil / PD13 turuncu / PD14 kırmızı / PD15 mavi  
Görev periyodu: T#20ms  
Tarih: 05.11.2026

## Yapılan
Kısa bas, 0,5–1 s sonra tekrar kısa bas.

## Beklenen sonuç
- Kırmızı (TP) ilk basıştan 2 s sonra söner; ikinci basış süreyi uzatmaz.
- Turuncu (TOF) ikinci bırakıştan 2 s sonra söner (süre yeniden başlar).
- Yeşil yanmaz.

## Gözlenen sonuç
Beklendiği gibi: TP yeniden tetiklenmedi, TOF yeniden başladı.

**Durum: GEÇTİ** (gözlem: kart başında test eden)

## Kanıt
- `Board.mp4`
- `OpenPlc.mp4`
