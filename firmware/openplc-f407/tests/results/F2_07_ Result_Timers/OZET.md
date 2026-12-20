# F2_07 Kart Zamanlayıcıları: fiziksel test özeti

Proje: F2_07_Kart_Zamanlayicilar (FAZ2_Testler\projeler)  
Kart: STM32F407 Discovery, giriş PA0 (USER butonu), çıkışlar PD12 yeşil / PD13 turuncu / PD14 kırmızı / PD15 mavi  
Görev periyodu: T#20ms  
Tarih: 05.11.2026

| Test | Konu | Beklenen (özet) | Durum | Klasör |
|---|---|---|---|---|
| F2_07-T0 | Mavi flaşör (zaman tabanı) | Yalnızca mavi LED yanıp söner: 0,5 s açık, 0,5 s kapalı (periyot 1 s). | GEÇTİ | `T0_Blink` |
| F2_07-T1 | Kısa basış (TOF + TP) | Turuncu+kırmızı yanar; kırmızı 2 s sonra, turuncu bırakıştan 2 s sonra söner; yeşil yanmaz. | GEÇTİ | `T1_Button_Short` |
| F2_07-T2 | Uzun basış (TON) | Yeşil 2. saniyede yanar, bırakınca hemen söner; kırmızı 2 s'de söner. | GEÇTİ | `T2_Button_Long` |
| F2_07-T3 | Art arda tetikleme | Kırmızı (TP) ilk basıştan 2 s sonra söner; ikinci basış süreyi uzatmaz. | GEÇTİ | `T3_Button_Arkaarkayabas` |
| F2_07-T4 | TON reset | 1 s'lik basışta yeşil yanmaz; sonraki basışta 2 s baştan sayılır. | GEÇTİ | `T4_Short+Long` |
| F2_07-T5 | 60 s zaman doğruluğu | 60 yanış (59–61 kabul). | GEÇTİ | `T5_60second` |

**Sonuç: 6/6 test geçti.** TON, TOF ve TP gerçek STM32F407 üzerinde beklendiği gibi çalıştı; zaman tabanı 60 s'de sapma göstermedi (kronometre hassasiyetinde).

Not: Gözlemler kart başında test eden kişiye aittir; videolar ve ekran görüntüleri kanıt olarak alt klasörlerdedir. Aynı senaryo host testinde de 43/43 kontrolle geçmiştir (`FAZ2_Testler\senaryolar\F2_07_Kart_Zamanlayicilar.txt`).
