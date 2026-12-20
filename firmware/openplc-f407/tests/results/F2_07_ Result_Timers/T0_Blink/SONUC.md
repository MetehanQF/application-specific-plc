# F2_07-T0 Mavi flaşör (zaman tabanı)

Proje: F2_07_Kart_Zamanlayicilar (FAZ2_Testler\projeler)  
Kart: STM32F407 Discovery, giriş PA0 (USER butonu), çıkışlar PD12 yeşil / PD13 turuncu / PD14 kırmızı / PD15 mavi  
Görev periyodu: T#20ms  
Tarih: 05.11.2026

## Yapılan
Butona dokunmadan kartı izlemek.

## Beklenen sonuç
- Yalnızca mavi LED yanıp söner: 0,5 s açık, 0,5 s kapalı (periyot 1 s).
- 10 saniyede 10 yanış.
- Yeşil, turuncu, kırmızı sönük kalır.

## Gözlenen sonuç
Mavi düzenli yanıp söndü, diğer LED'ler sönüktü. Editörde canlı debug açık; blink / q3 bobinleri yeşil (enerjili), TBLINK_B sayıyor.

**Durum: GEÇTİ** (gözlem: kart başında test eden)

## Kanıt
- `Blink_Board.mp4`
- `Blink_OpenPlc.mp4`
- `Blink_OpenPlc.png`
