# F2_07-T4 TON reset

Proje: F2_07_Kart_Zamanlayicilar (FAZ2_Testler\projeler)  
Kart: STM32F407 Discovery, giriş PA0 (USER butonu), çıkışlar PD12 yeşil / PD13 turuncu / PD14 kırmızı / PD15 mavi  
Görev periyodu: T#20ms  
Tarih: 05.11.2026

## Yapılan
Butonu ~1 s tut, bırak; hemen tekrar bas ve basılı tut.

## Beklenen sonuç
- İlk 1 s'lik basışta yeşil yanmaz.
- Yeşil ikinci basıştan 2 s sonra yanar (ilk süre eklenmez; TON sıfırlanır).
- Bırakınca yeşil hemen söner.

## Gözlenen sonuç
Beklendiği gibi: TON yarıda bırakılınca sıfırlandı.

**Durum: GEÇTİ** (gözlem: kart başında test eden)

## Kanıt
- `Board.mp4`
- `OpenPlc.mp4`
