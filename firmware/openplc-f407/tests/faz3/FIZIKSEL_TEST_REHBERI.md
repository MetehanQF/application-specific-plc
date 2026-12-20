# FAZ 3 – Fiziksel Test Rehberi (STM32F407 Discovery V1)

> **Karta yükleme yalnızca onayınızdan sonra.** Bu testlerde tüm yüklemeler normal yüklemedir; çip silme yapılmaz.
> Version 1'e dönmek için: `Version 1\SURUM_BILGISI.md` (SWD ile .bin yükleme komutu).

## 0. Hazırlık

| Ne | Ayrıntı |
|---|---|
| Editör | Masaüstündeki **OpenPLC F407 (Dev)** kısayolu |
| Kart (ölçüm testleri) | Device listesinde **STM32F407 Discovery Timing (SWD)** — ayrı test paketi; normal "STM32F407 Discovery (SWD)" değişmedi |
| Debug | USB-UART adaptörü COM8 (RX→PA2, TX→PA3, GND) — istatistikleri okumak için |
| Ölçüm pini | **PE10** = kartın **P1 konnektörü, pin 28** (UM1472 Table 5'te "Free I/O"). Kart üzerindeki yazıyla doğrulayın. |
| Ölçüm aleti | Osiloskop **veya** lojik analizör (≥ 1 MS/s yeterli). Prob ucu PE10'a, toprak GND'ye. |
| PE10 sinyali | Taramada **girişler okunurken HIGH**, **çıkışlar yazıldıktan sonra LOW**. Darbe genişliği = tarama yürütme süresi, darbeden darbeye süre = tarama aralığı. |

**Debug ekranındaki istatistikler (Timing paketi, mikrosaniye):**

| Değişken | Adres | Anlamı |
|---|---|---|
| `st_exec_last` | %IW0 | Son taramanın yürütme süresi (giriş okuma → çıkış yazma) |
| `st_exec_max` | %IW1 | Açılıştan beri en uzun yürütme |
| `st_int_min` | %IW2 | En kısa tarama aralığı (başlangıçtan başlangıca) |
| `st_int_max` | %IW3 | En uzun tarama aralığı |
| `st_late` | %IW4 | Aralığı 22 ms'yi (periyot +%10) aşan tarama sayısı |
| `st_scans` | %IW5 | Tarama sayacı (65535'ten sonra başa döner) |
| `st_exec_avg` | %IW6 | Ortalama yürütme süresi (yaklaşık) |

Ölçümler DWT çevrim sayacıyla (168 MHz) yapılır; değerler 65 535 µs'de doyar. İstatistikler yalnızca kart reset/güç ile sıfırlanır.
**Not:** Debug bağlantısının kendisi tarama aralığını etkiler (yanıt gönderilirken `flush()` bekler). Bu yüzden aralık ölçümü **debug kapalıyken osiloskopla**, yürütme süresi **debug ekranından** okunur.

---

## A. WBS 1.8.10 – Tarama süresi ve jitter

Her proje için: `FAZ3_Testler\projeler\<proje>` → File → Open → Build & Upload (onaydan sonra).

### M1 – F3_A_Minimal (1 kontak, 1 bobin)
1. Yükledikten sonra **debug'ı bağlamayın.** Osiloskop: PE10, tetik yükselen kenar, zaman ekseni 5 ms/div, sonra 2 µs/div.
2. **Kaydedin:** darbe periyodu (min/max), darbe genişliği (min/max), en az 1000 taramalık "persistence" veya ölçüm istatistiği.
3. Butona basın → yeşil LED yanmalı (fonksiyon kontrolü).
4. Sonra debug'ı bağlayın, 60 s bekleyin; `st_exec_last/max/avg`, `st_int_min/max`, `st_late`, `st_scans` değerlerini yazın.
5. Debug bağlıyken osiloskopta periyodun nasıl değiştiğini (en kısa/en uzun) kaydedin.

### M2 – F3_B_Orta (7 FB, 11 rung) ve M3 – F3_C_Stres (60 TON + 60 CTU, 244 rung)
M1 adımlarının aynısı. B'de mavi LED 1 Hz yanıp söner; C'de mavi LED butonu izler.

### M4 – Uzun süreli (micros() taşması, ≥ 75 dk)
F3_B_Orta yüklü, debug kapalı, kart 75 dakika çalışsın (micros() ~71,6 dk'da taşar). Sonra debug'ı bağlayıp `st_late` ve `st_int_max`'ı okuyun; mavi LED hâlâ 1 Hz.

**Beklenen ve GEÇTİ/KALDI ölçütleri (öneri):**

| Ölçüm | Beklenen (tahmin, ölçülmedi) | GEÇTİ | KALDI |
|---|---|---|---|
| Periyot, debug kapalı (osiloskop) | ≈ 20,000 ms | 20 ms ± 0,1 ms | ± 0,1 ms dışında herhangi bir aralık |
| Yürütme süresi A | birkaç µs – onlarca µs | `st_exec_max` < 10 000 µs | ≥ 10 000 µs (periyodun yarısı) |
| Yürütme süresi B | onlarca µs | aynı | aynı |
| Yürütme süresi C | ~0,1–0,5 ms | aynı | aynı |
| `st_late`, debug kapalıyken açılıp hemen okunduğunda | 0 veya çok küçük | kaydedin | — |
| Debug bağlıyken periyot | 20 ms etrafında dalgalanır; tek tek aralıklar ~0 ile ~44 ms arası olabilir | **ölçün ve kaydedin** (karakterizasyon) | — |
| M4: 75 dk sonra | `st_late` artmamış, flaşör çalışıyor | ikisi de sağlanıyor | flaşör durmuş veya `st_late` taşma anında sıçramış |

> LED'e bakarak veya kronometreyle **mikro/milisaniye düzeyinde jitter ölçülemez.** M1–M3'ün aralık sonuçları için osiloskop/lojik analizör şarttır.
> Osiloskop yoksa: yalnızca debug istatistikleri kaydedilir; bunlar debug trafiğinden etkilendiği için "debug bağlıyken" diye not edilmelidir.

---

## B. WBS 1.8.7 – Açılış ve güvenli durum (yalnız buton ve LED'ler)

Proje: **F2_07_Kart_Zamanlayicilar** (normal "STM32F407 Discovery (SWD)" kartı) ve **F2_06_Sayaclar**.
Ölçüm aleti: göz + kronometre. Mikrosaniyelik "LED kısa süre yandı mı" kontrolü için isteğe bağlı: osiloskop PD12–PD15'te, tek atış (single) tetik, güç verilirken.

| # | Test | Nasıl | Beklenen | GEÇTİ / KALDI |
|---|---|---|---|---|
| S1 | Normal açılış | F2_07 yüklü. USB'yi çıkarın, 5 s bekleyin, takın | Açılışta hiçbir LED çakmaz; ~0,5 s içinde yalnız mavi 1 Hz yanıp sönmeye başlar | Açılışta herhangi bir LED gözle görülür yanarsa KALDI |
| S2 | Reset düğmesi | Siyah **RESET** (B2) düğmesine bir kez basın | S1 ile aynı | Aynı |
| S3 | Ardışık reset | RESET'e 10 kez hızlıca basın, sonra bekleyin | Her seferinde temiz başlar; son resetten sonra mavi flaşör çalışır, takılı kalan LED yok | Takılı LED veya flaşör başlamıyorsa KALDI |
| S4 | Güç kesilip gelmesi (zamanlayıcı ortasında) | Butonu basılı tutun, turuncu/kırmızı yanarken USB'yi çekin; 5 s sonra takın (buton bırakılmış) | Tüm LED'ler sönük başlar, mavi flaşör çalışır; önceki durum geri gelmez (retain yok) | Turuncu/kırmızı açılışta yanarsa KALDI |
| S5 | USER basılıyken açılış | Butonu basılı tutun, RESET'e basıp bırakın, butonu tutmaya devam edin | Turuncu + kırmızı hemen yanar; **yeşil, resetten ~2 s sonra** yanar | Yeşil hemen yanarsa veya 2 s'den çok farklıysa KALDI |
| S6 | Sayaç sıfırlanması (F2_06) | F2_06 yüklü, PE7–PE9 GND'de. PE9 darbesi, sonra butona 2 kez basın (kırmızı yanar). RESET'e basın | Resetten sonra kırmızı söner; turuncu + mavi yanar (CV=0, IEC gereği) | Kırmızı yanık kalırsa KALDI |
| S7 | USER basılıyken açılış (F2_06) | Butonu basılı tutup RESET | **Mavi sönük** başlar (R_TRIG açılışta kenar görür → CTUD=1). Butonsuz açılışta mavi yanıktır. | Fark görülmezse not edin |
| S8 | (Varsa) Editörden STOP | Debug ekranında PLC'yi durdurun | Tüm çıkış LED'leri söner; RUN'da program kaldığı yerden değil, baştan başlar | Stop'ta LED yanık kalırsa KALDI |

**Kaydedilecekler:** her test için GEÇTİ/KALDI, gözlem, video (ör. `Test Sonuçları\F3_...`).

> **Önemli:** LED'lerin sönük olması, ileride bağlanacak endüstriyel çıkış sürücüsünün güvenli olduğu anlamına gelmez.
> Resetten `hardwareInit()`'e kadar çıkış pinleri **yüzer (giriş)** durumdadır; sürücü girişinde pull-down direnci olmalıdır.
