# KiCad Şema İnceleme Raporu

Application Specific PLC – `Downloads` klasöründeki 7 KiCad şema PDF'inin BOM, rapor ve test rehberleriyle karşılaştırılması
Hazırlanma: 27.11.2026 · Hiçbir mevcut dosya değiştirilmedi.

| Dosya | KiCad sayfası | Tarih / Rev |
|---|---|---|
| `PLC_ANA-Normal_Dijital_Giris.pdf` | Normal Dijital Giriş (9 kanal, X0–X8), Id 3/4, A3 | 21.11.2026 / v1 |
| `PLC_ANA-HSC_Giris.pdf` | HSC Giriş, Id 4/5, A4 | yazılmamış |
| `PLC_ANA-Transistor_Cikis.pdf` | Transistör (PNP) Çıkış (6 kanal, Y0–Y5), Id 5/5, A3 | 21.11.2026 / v1 |
| `PLC_ANA-Role_Cikis.pdf` | Röle Çıkış (6 kanal, ULN2003A), Id 6/6, A4 | 21.11.2026 / v1 |
| `PLC_Analog_PT100.pdf` | Analog giriş + PT100 (1/2) ve Analog Çıkışlar (2/2), A4 | yazılmamış |
| `PLC_Haberlesme.pdf` | RS-485 + Mini USB + otomatik boot, Id 1/1, A4 | yazılmamış |
| `PLC_ANA-Guc.pdf` | Güç Kaynağı, Id 2/2, A3 | yazılmamış |

Etiketler: **[D]** şemada görülen, **[Ç]** benim çıkarımım ya da hesabım, **[E]** şemada ya da dosyalarda yok.
Yöntem: PDF'ler pdf.js ile çizdirildi, metin katmanı çıkarıldı ve her devre yakınlaştırılarak bağlantı bağlantı incelendi. MCU şeması bu PDF'lerde yok.

---

## 1. Özet: en önemli bulgular

| # | Bulgu | Şema | Önem |
|---|---|---|---|
| 1 | ~~+15 V kaynağı yok~~ **Düzeltildi:** 78L15 (U3) güç sayfasında var (`PLC_ANA-Guc.pdf`). Bkz. Bölüm 2.8. | Güç [D] | — |
| 2 | **Kanal sayıları BOM'dan az.** Şemada 1 akım girişi, 1 gerilim girişi, 1 PT100, 1 akım çıkışı ve 1 gerilim çıkışı var. BOM'larda analog G/Ç ve PT100 2'şer kanal. Ekip, şemadaki sayının (birer tane) hedeflendiğini belirtti; BOM ve raporlar buna göre düzeltilmeli. | Analog/PT100 [D] | Yüksek |
| 3 | **Transistör çıkışlarda ayrı +V klemensi yok, sigorta yok, yalnız seçenek A çizilmiş.** J4: Y0–Y5 + GND. Kanallar "+24V" ağından besleniyor. Güç sayfası, bu ağın F1 (1,25 A PTC) → D1 → L1 (1,8 A) **arkasında** olduğunu doğruluyor. Donanım kilidi (B/C) yok. | Transistör Çıkış + Güç [D] | Yüksek |
| 4 | **RS-485 sonlandırması (120 Ω) ve bias (560 Ω) jumpersız, kalıcı bağlı.** BOM'da JP1–JP3 jumper'ları var. Klemens 2 uçlu (A, B); BOM'da 3 uçlu (A, B, GND). | Haberleşme [D] | Orta |
| 5 | **PT100 kenetleme diyotları (BAV99W D1–D3) şemada yok.** BOM "PCB'de olacak" diyor. | PT100 [D] | Orta |
| 6 | **Analog akım çıkışı klemensinde +24 V ucu var**, sigortasız. Çıkışın akım çeken (sink) tipte olduğu bu şemayla da doğrulandı. | Analog Çıkışlar [D] | Orta |
| 7 | **MOSFET değeri BOM'dan farklı:** şemada IRFZ24, BOM'da IRFR024N (DPAK). | Analog Çıkışlar [D] | Orta |
| 8 | **Röle varistörlerinin değeri yazılmamış** ("Varistor"). RC snubber için PCB yeri bırakılmamış (BOM v2.3 "yeri bırakılır" diyor). | Röle [D] | Orta |
| 9 | **Optonun iki tarafı aynı GND'de:** transistör çıkışta sürüş optosunun LED katodu ve fototransistör emiteri aynı GND'ye bağlı. İzolasyon yok (önceki tartışma). | Transistör Çıkış [D] | Bilgi |
| 10 | **Sayfa numaraları tutarsız:** Id 3/4, 4/5, 5/5, 6/6. Analog ve Haberleşme ayrı projeler. Tek ve tutarlı bir hiyerarşik proje yok. | Hepsi [D] | Düşük |

---

## 2. Şema şema inceleme

### 2.1 Normal dijital giriş (9 kanal)

**BOM ile uyum [D]:** Tam uyumlu. Kanal başına R 3,9 kΩ, 560 Ω şönt, 100 nF, PC814, 4,7 kΩ çekme direnci, LED + 2,2 kΩ. Klemens J2 "DI_X0-X8" 10 uçlu (X0–X8 + IN_COM). Şemadaki not: "COM: 0V → PNP sensör, 24V → NPN sensör".

**Gözlemler:**
- [D] Durum LED'i (ör. D5 + R6 2,2 kΩ) **lojik tarafta**: PC814 emiteri → LED → 2,2 kΩ → GND, 4,7 kΩ ile paralel. LED akımını 3,3 V'tan fototransistör sağlıyor.
- [Ç] CTR'si düşük bir PC814'te (%20) LED, E_0 gerilimini ≈ 2,2–2,4 V civarında sınırlar. Rapordaki "16,5 V'ta E_0 = 2,19 V" sonucu bununla uyumlu, ama eşik payı dar (1,83 V'a karşı 2,19 V). LED de soluk yanabilir. Alternatif: LED saha tarafında, giriş akımıyla seri.
- [D] 9 kanalın hepsi tek IN_COM'u paylaşıyor; hepsi aynı tipte (hepsi PNP ya da hepsi NPN) bağlanmalı.
- [D] Girişlerde TVS yok (yalnız 3,9 kΩ seri direnç). HSC girişlerinde SMAJ40CA var.
- [D] Saha tarafı (IN_COM) lojik GND'ye bağlı değil, yani izole. Test 05 ile uyumlu.

### 2.2 HSC girişi (3 kanal)

**BOM ile uyum [D]:** Tam uyumlu. R 100 Ω, SMAJ40CA, MB6S köprü, 2 × 5,6 kΩ paralel, 560 Ω, H11L1, 1 kΩ pull-up, 100 nF. Klemens J3 "HSC_X0-X2" 4 uçlu.

**Gözlemler:**
- [D] Bağlantılar doğru: köprü çıkışı → 2 × 5,6 kΩ → H11L1 pin 1–2, 560 Ω LED'e paralel, çıkış pin 4 → 1 kΩ → 3,3 V, pin 6 VCC, pin 5 GND.
- [D] HSC şemasında da "IN_COM" adlı bir ağ var. Normal giriş sayfasındaki IN_COM ile aynı ağ mı (global etiket mi), yoksa ayrı mı, PDF'ten anlaşılmıyor [E]. Aynıysa HSC ve normal girişler aynı ortak ucu paylaşır.
- [D] Tarih ve revizyon alanı boş.
- [Ç] Test rehberi 06 MB6S yerine "50 kHz için hızlı" 1N4148 köprü kuruyor; şema MB6S'te kalmış. MB6S'in 50 kHz'te yeterliliği doğrulanmamış.

### 2.3 Transistör (PNP) çıkış (6 kanal)

**BOM ile uyum [D]:** BOM'daki **seçenek A** ile birebir. Kanal başına: 470 Ω, PC817 (sürüş), 2 × 10 kΩ gate bölücü, BZX84C15, MMBT3906 + 100 Ω, 1 Ω, IRF9Z24N, US1M, 10 kΩ + LED, PC817 + 10 kΩ (FAULT). Etiketler: DO0–DO5, FAULT0–FAULT5, Y0–Y5.

**Bağlantı kontrolü [D]:** +24V → 1 Ω → IRF9Z24N source (pin 3), drain (pin 2) → Y. MMBT3906 emiteri +24V'ta, bazı 100 Ω ile source'ta, kollektörü FAULT optosu üzerinden gate'e gidiyor. Gate → 10 kΩ → PC817 kollektörü, PC817 emiteri → GND. Zener katodu source'ta. Rapordaki devreyle uyumlu.

**Eksikler ve sorunlar:**
- [D] Klemens J4 "DO_Y0-Y5" 7 uçlu: Y0–Y5 + GND. **+V ucu yok.** Not: "yük Yx ile 0V arasına bağlanır, maks. 450 mA".
- [D] Kanallar global "+24V" ağından besleniyor. Bu ağ röle (+24V) ve analog çıkış (+24V) sayfalarında da kullanılıyor.
- [Ç] Güç kartı da aynı +24V ağındaysa 6 × 450 mA yük akımı güç kartındaki 1,25 A'lik PTC'den geçer (önceki tartışma).
- [D] Çıkış tarafında sigorta yok.
- [D] Kısa devre donanım kilidi (seçenek B/C: QT, QA, QB, CT) yok. Test rehberi 07 seçenek C'yi kuruyor; şema ile test uyumsuz.
- [D] Sürüş optosu U16'da LED katodu (pin 2) ve emiter (pin 3) aynı GND'ye bağlı; opto izolasyon sağlamıyor.
- [Ç] 6 FAULT sinyali MCU'da 6 giriş pini daha istiyor (pin planına eklenmeli).

### 2.4 Röle çıkış (6 kanal)

**BOM ile uyum [D]:** ULN2003A (U28), 6 × ALQ124, 6 × 10 kΩ + LED, 6 × varistör. Kullanılmayan I7 girişi GND'ye bağlı, COM (pin 9) +24V'ta.

**Gözlemler:**
- [D] Varistörlerin değeri yazılmamış ("Varistor"). BOM'da 10D431K.
- [D] RC snubber (RSN + CSN) için şemada yer yok. Korumalı BOM v2.3 "PCB'de yeri bırakılır" diyor.
- [D] Klemens J5 "ROLE_CIKIS" 12 uçlu: her röle için ayrı COM ve NO (RLx_COM, RLx_N0). **NC ucu yok.** Röle sembolü 4 bacaklı (1, 2, 3, 5).
- [Ç] ALQ124 tek kontaklı, normalde açık (1 Form A) bir röle olduğu için NC'si yok; şema bununla tutarlı. Ama **test rehberi 08** "COM ↔ NC < 0,2 Ω" ölçümü ve NC klemensi istiyor. ALQ124 veri sayfasından doğrulanmalı; doğruysa test rehberi düzeltilmeli.
- [Ç] Pin eşlemesi (1 ve 5 bobin, 2 ve 3 kontak) veri sayfasıyla kontrol edilmeli.
- [D] ULN2003A doğrudan MCU'dan (RL0–RL5) sürülüyor, opto yok.
- [D] Etiket hatası: "RL0_N0" (sıfır) yazılmış; "NO" olmalı. Kozmetik.

### 2.5 Analog giriş ve PT100 (sayfa 1/2)

**Analog akım girişi (0–20 mA) [D]:** J1 (2 uçlu: AI_I_IN, GND) → D1 SMAJ40CA (GND'ye) → F1 PTC 50 mA → R2 150 Ω şönt + D7 SMAJ12CA → R4 1 kΩ → C1 100 nF + BAV99W (D2, D3) → AI_I_ADC.

**Analog gerilim girişi (0–10 V) [D]:** J2 (2 uçlu) → D6 SMAJ40CA → R7 27 kΩ / R5 12 kΩ → R6 1 kΩ → C2 100 nF + BAV99W (D4, D5) → AI_V_ADC.

**PT100 [D]:** U1 (TLV9062) akım kaynağı ve VREF bölücü (RA 18 kΩ / RB 1 kΩ / CREF 1 µF), U2 fark yükselteci; R11 100 Ω ∥ R12 2,7 kΩ, R5A/R5B, R66, R4A/R4B, R3, RS + CS, RF + CADC, RIN + CF. Değerler BOM ile uyumlu. Boşta kalan U2B, girişi GND'ye bağlı tampon olarak çizilmiş. Klemens J3 "PT100_3_WIRE".

**Farklar ve sorunlar:**
- [D] **Kanal sayısı:** Şemada 1 akım girişi + 1 gerilim girişi + 1 PT100 var. BOM'da analog giriş "2 kanal (her kanalda akım + gerilim yolu)", PT100 "2 kanal".
- [Ç] Şemadaki yapı "1 akım + 1 gerilim girişi" olarak okunuyor; BOM ise "2 kanal × (akım + gerilim)" diyor. Hangisinin hedeflendiği netleşmeli.
- [D] **PT100 kenetleme diyotları (BAV99W D1–D3) şemada yok.** BOM: "Simülasyonda yok, PCB'de olacak".
- [D] Klemensler 2 uçlu (akım ve gerilim ayrı). BOM'da tek 3 uçlu (I+, V+, COM).
- [D] D1 SMAJ40CA PTC'nin **önünde**, D7 SMAJ12CA arkasında.
- [Ç] Surge anında PTC'nin uçları arasına ≈ (40 V'luk TVS'nin kenetlemesi − 12 V'luk TVS'nin kenetlemesi) düşer. Bu, PTC'nin 30 V'luk sınırının üstünde olabilir (önceki A5 sorusu).
- [D] Her ADC hattında iki ayrı BAV99W sembolü var (D2 + D3, D4 + D5).
- [Ç] Her sembol tam bir paketse bu, kanal başına 4 paket eder. BOM ise "her ADC hattına 1 paket" diyor. Sembol başına kullanılan diyotlar PCB'de kontrol edilmeli.

### 2.6 Analog çıkışlar (sayfa 2/2)

**Akım çıkışı [D]:** STM32_DAC1 → R8 1 kΩ + C11 10 nF → U3A LM358 → M1 **IRFZ24** gate, C1 100 nF kompanzasyon, source → R1 120 Ω → GND. Drain → AO_I_OUT. Klemens J4: pin 1 **+24V**, pin 2 AO_I_OUT. D8 SMAJ40CA.

**Gerilim çıkışı [D]:** STM32_DAC2 → R12 1 kΩ + C12 10 nF → U4A LM358 → R5 100 Ω → AO_V_OUT. Geri besleme R4 30 kΩ / R3 10 kΩ; CFV 10 nF; C2 100 nF; D10 SMAJ12CA. Klemens J5: AO_V_OUT, GND.

**Farklar ve sorunlar:**
- [D] LM358'ler (U3, U4) "+15V" ağından besleniyor. Bu ağı güç sayfasındaki 78L15 (U3) üretiyor (Bölüm 2.8).
- [D] **MOSFET:** şemada IRFZ24, BOM'da IRFR024N (DPAK). Kılıf ve parça numarası farklı. LTspice v3 de IRFZ24 modelini kullanıyor.
- [D] **Ek dirençler:** R8 ve R12 (1 kΩ) şemada var, BOM'da yok. BOM'da yalnız CDAC 10 nF var.
- [D] **Kanal yapısı:** DAC1 yalnız akım çıkışını, DAC2 yalnız gerilim çıkışını sürüyor. Toplam 1 akım + 1 gerilim çıkışı. BOM ise "2 kanal, her kanalda akım + gerilim katı" diyor (2 × LM358, 2 × MOSFET).
- [D] Akım çıkışı akım çeken (sink) tipte: yük J4'ün +24V ucu ile AO_I_OUT arasına bağlanıyor. J4'teki +24V doğrudan iç +24V ağı; sigorta yok.
- [Ç] +24V ucu dışarıda GND'ye kısa devre olursa korumasız kalır; akım güç kartının PTC'sine kadar gider.
- [D] İsimlendirme: BOM'da D9, şemada D10.

### 2.7 Haberleşme

**RS-485 [D]:** MAX3485 (BOM: MAX3485E). RE ve DE birlikte DIR sinyaline, RO → 10 kΩ pull-up → RX, DI → TX. A ve B → SM712 (orta ucu GND), RT1 120 Ω, RBU 560 Ω (+5V'a), RBD 560 Ω (GND'ye), PTC_A ve PTC_B 350 mA → J1 "RS485_KLEMENS" (2 uçlu).

**Mini USB [D]:** J2 USB_B_Mini → CH340G (VCC ve V3 +3,3V'ta, R232 GND'de), 12 MHz kristal + 2 × 22 pF, SMAJ5.0A (VBUS), 2 × BAV99W (D+, D−), kalkan: RSH 1 MΩ ∥ CSH. TXD → PA10_U1RX, RXD ← PA9_U1TX.

**Otomatik boot [D]:** Q1 (2N3904): DTR# ve RTS# ile NRST'yi kontrol ediyor. Q2 (2N3904) + Q3 (2N3906): BOOT0'ı kontrol ediyor (R5 470 Ω, R6 10 kΩ, CB 4,7 µF). SW1 reset, SW2 boot (RBT 1 kΩ), CRST 100 nF. Mantık test rehberi 09 ile uyumlu: yalnız DTR → BOOT0 yüksek, yalnız RTS → reset.

**Farklar ve sorunlar:**
- [D] **Sonlandırma ve bias jumpersız:** RT1, RBU ve RBD kalıcı bağlı. BOM'da JP1–JP3 jumper'ları var, test rehberi 09 da bunları kullanıyor.
- [Ç] PLC hattın ortasındaysa 120 Ω sonlandırma çıkarılamaz. Birden fazla cihazda bias varsa hat zayıflar.
- [D] **Klemens 2 uçlu** (A, B). BOM'daki TB2 3 uçlu (A, B, GND). RS-485'te ortak GND referansı genelde önerilir.
- [D] **CSH değeri "4.7nH"** yazılmış; BOM'da 4,7 nF. Muhtemelen yazım hatası.
- [D] Transistörler 2N3904/2N3906 (TO-92 sembolü), BOM'da MMBT3904/3906 (SOT-23). Kılıf seçimi netleşmeli.
- [D] Ethernet (W5500) şemada yok. BOM'da opsiyonel.
- [D] RNRST (NRST pull-up) yok. Test rehberi bunu yalnız test için ekliyor; MCU sayfasında olmalı [E].

### 2.8 Güç kaynağı (`PLC_ANA-Guc.pdf`, Id 2/2, A3)

**Devre [D]:**

```
J1 (24V_GIRIS) → F1 PTC 1,25 A 33 V ─┬─ 24V_SENSE etiketi
                                     └─ D1 1N5822 → D2 P6KE33A → C1 100n → L1 47 µH 1,8 A → C2 100n, C3 470 µF, C4/C5 100n → +24V
+24V → U1 LM2596HVT-ADJ (R1 8,2 kΩ / R2 2,7 kΩ, D3 1N5822, L2 47 µH 1,8 A, C6 470 µF, C7 100n) → +5V
+5V  → U2 LD1117V33 (C8 10 µF, C9 47 µF, C10 100n, R3 1 kΩ + D4 LED) → +3V3
+24V → U3 78L15 (C11 330 nF, C12 1 µF, C13 100n) → +15V
```

**BOM ile uyum [D]:** Güç kartı BOM'u ile uyumlu (LM2596HVT-ADJ, 8,2k/2,7k, 1N5822 × 2, P6KE33A, 47 µH × 2, 470 µF × 2, LD1117V33, LED + 1 kΩ). 78L15 ve kondansatörleri güç sayfasında, BOM'da ise analog BOM'unda (U5 78L15). C11 330 nF ve C12 1 µF analog BOM'unda yok; orada yalnız 100 nF dekuplaj var.

**Gözlemler:**
- [D] **Global "+24V" ağı L1'in arkasında.** Transistör çıkış, röle bobinleri, analog akım çıkışı ve 78L15 bu ağdan besleniyor; hepsinin akımı F1 (1,25 A), D1 (3 A) ve L1'den (1,8 A) geçiyor. Önceki çıkarım ("çıkış akımı güç kartındaki PTC'den geçer") artık doğrulandı.
- [D] **24V_SENSE etiketi** F1'in hemen arkasında (D1'den önce). Ham 24 V; MCU'ya gidiyorsa bölücü ve kenetleme gerekir. MCU sayfası olmadığı için kontrol edilemedi [E].
- [D] Ortak mod bobini yok (BOM ile uyumlu, açık konu).
- [Ç] 78L15'in kaybı: (24 − 15) V × ≈ 10–15 mA (2 × LM358 + 1 kΩ'luk yükteki gerilim çıkışı) ≈ 0,1–0,15 W. TO-92 için kabul edilebilir.
- [D] Sayfa numarası Id 2/2 (dijital sayfalar 3/4 – 6/6). Proje tutarlılığı sorunu sürüyor.

---

## 3. Sayfalar arası genel konular

| Konu | Bulgu | Etiket |
|---|---|---|
| Ortak +24V ağı | Transistör çıkış, röle ve analog akım çıkışı aynı global "+24V" ağında. Güç kartı ile bağlantısı ve sigortalanması şemalarda görünmüyor. | [D]/[E] |
| Eksik sayfalar | Güç kartı, MCU (STM32F103VCT6) ve kristal/SWD sayfaları PDF'lerde yok. Id numaralarından (3/4, 4/5, 5/5, 6/6) en az 1–2 sayfanın eksik olduğu anlaşılıyor. | [D] |
| Proje tutarlılığı | Dijital sayfalar "PLC_ANA" projesinde; analog/PT100 ve haberleşme ayrı projeler. Sayfa sayıları (4, 5, 6) birbirini tutmuyor; farklı zamanlarda dışa aktarılmış olabilir. | [D]/[Ç] |
| Başlık blokları | HSC, Analog/PT100 ve Haberleşme'de tarih, revizyon ve başlık boş. | [D] |
| MCU sinyalleri | DI0–DI8, HSC0–2, DO0–5, FAULT0–5, RL0–5, STM32_DAC1/2, AI_I_ADC, AI_V_ADC, PT100_ADC, PA9/PA10, RX/TX/DIR, NRST, BOOT0. Toplam ≈ 40 MCU pini; pin planı yapılmalı. | [D]/[Ç] |
| İzolasyon | Normal giriş ve HSC'de saha tarafı ayrı (IN_COM). Transistör çıkış, röle, analog ve haberleşme MCU GND'sinde. | [D] |

---

## 4. Yapılacaklar listesi (şemalar için)

| Öncelik | Yapılacak | Sayfa |
|---|---|---|
| Yüksek | BOM'u ve raporları şemadaki kanal sayısına (birer tane) göre düzelt; gereksinimin bunu karşıladığını hocayla teyit et | Analog/PT100 |
| Orta | 24V_SENSE'in MCU tarafındaki bölücü ve kenetlemesini kontrol et | Güç / MCU |
| Yüksek | Transistör çıkışa +V klemensi (gruplu ya da tek), sigorta ve gerekirse ters polarite koruması ekle | Transistör Çıkış |
| Yüksek | Kısa devre seçeneğini kesinleştir (A/B/C); şema, BOM ve test rehberini eşitle | Transistör Çıkış |
| Orta | MOSFET'i (IRFZ24 / IRFR024N) tek parçaya indir | Analog Çıkışlar |
| Orta | PT100 BAV99W kenetleme diyotlarını ekle | PT100 |
| Orta | RS-485'e sonlandırma ve bias jumper'ları ve 3 uçlu klemens (A, B, GND) ekle | Haberleşme |
| Orta | Varistör değerini (10D431K) yaz; RC snubber için yer bırakılacaksa ekle | Röle |
| Orta | Analog akım çıkışı klemensindeki +24V'a sigorta ekle (ya da çıkışı akım veren tipe çevir) | Analog Çıkışlar |
| Düşük | CSH değerini düzelt (4,7 nF), "RL0_N0" etiketlerini "NO" yap, başlık bloklarını doldur | Haberleşme, Röle, hepsi |
| Düşük | Test rehberi 08'deki NC ölçümünü ALQ124 veri sayfasına göre düzelt | Fiziksel Test |
| Düşük | Tüm sayfaları tek bir hiyerarşik projede topla; güç ve MCU sayfalarını ekle | Hepsi |
