# Hocaya Sorular ve BOM İncelemesi

Application Specific PLC – donanım dosyalarının (BOM, rapor, LTspice, fiziksel test rehberi) çapraz incelemesi
Hazırlanma: 26.11.2026 · Kapsam: `Analog IO`, `Dijital IO`, `Dijital IO korumalı`, `Fiziksel Test`, `FX3U RS485-RS232`, `Guc Kaynagi`, `Haberlesme`, `PT100` (+ `Maliyet_Karsilastirma.xlsx`)
Hiçbir mevcut dosya değiştirilmedi.

## 0. Okuma kuralı

Her bulgu üç etiketten biriyle işaretlidir:

- **[D] Doğrulanmış:** Değer veya ifade dosyada aynen yazıyor (dosya adı verilmiştir).
- **[Ç] Çıkarım:** Dosyadaki değerlerden hesapla ya da genel veri sayfası bilgisiyle vardığım sonuç. Kontrol edilmesi gerekir.
- **[E] Eksik veri:** Dosyalarda yok. Tahmin edilmedi, sorulması veya ölçülmesi gerekiyor.

İnceleme yöntemi: BOM'lar hücre değerleriyle okundu, raporlar `.docx` metninden okundu. PDF sürümleri ayrıca karşılaştırılmadı. LTspice `.asc` dosyalarından parça/model adları ve simülasyon komutları çıkarıldı. Simülasyonlar yeniden koşturulmadı, yalnızca PT100 `.log` sonucu okundu.

---

## 1. Önce bakılması gerekenler (en önemli 8 konu)

| # | Konu | Neden önemli | Etiket |
|---|------|--------------|--------|
| 1 | **Transistör çıkışı kısa devre seçeneği dosyalar arasında farklı.** Her iki Dijital IO BOM'unda C5 = **A**, `Maliyet_Karsilastirma.xlsx`'te **C**, test rehberi `07` **C** (jumper ile B) kuruyor. | A seçeneğinde MCU yokken koruma yok, MOSFET kısa devrede 15–17 W harcıyor. | [D] |
| 2 | **"Güç transistörü" isteği:** Mevcut tasarımda anahtar eleman zaten güç MOSFET'i (IRF9Z24N, TO-220). Hocanın kastettiği şey dosyalarda yazmıyor. | Yanlış anlaşılırsa gereksiz yeniden tasarım yapılabilir ya da asıl istek kaçabilir. | [D]/[E] |
| 3 | **Saha 24 V ile lojik GND'nin izolasyon sınırı tanımlı değil.** Güç kartı izolesiz buck (LM2596). Girişler ve transistör çıkışı optolu, röle sürücüsü (ULN2003A), analog G/Ç ve RS-485 izolesiz. | Optolar izolasyon sağlamıyorsa gereksiz, sağlaması gerekiyorsa röle/analog/RS-485 eksik. | [D]/[Ç] |
| 4 | **Çıkış yük akımlarının hangi 24 V'tan geçtiği belirsiz.** Güç kartında F101 = 1,25 A PTC var. 6 × 450 mA transistör çıkışı tek başına ≈ 2,7 A eder. | Çıkışlar F101'in arkasından beslenirse PTC atar. | [Ç]/[E] |
| 5 | **Analog akım çıkışı akım çeken (sink) tipte.** Test `04`'e göre yük **+24 V ile I_OUT arasına** bağlanıyor. | Çoğu 4–20/0–20 mA alıcı, çıkıştan COM'a akan kaynak akımı bekler. Uyumluluk sorulmalı. | [D]/[Ç] |
| 6 | **3,3 V / 5 V toplam yük bütçesi hiçbir dosyada birleştirilmemiş.** MCU akımı hiçbir yerde yok. W5500 eklenince yalnız haberleşme ≈ 0,9 W çekiyor. | LD1117V33 (0,8 A) ve buck seçimi doğrulanmamış oluyor. | [E] |
| 7 | **RS-485 iki farklı tasarım halinde.** `Haberlesme`'de MAX3485E (3,3 V), `FX3U RS485-RS232`'de MAX485 (5 V, RO 5 V çıkışlı). RS-232 ise hiç tasarlanmadı. | Hangisinin nihai olduğu ve RS-232'nin gerekip gerekmediği belli değil. | [D] |
| 8 | **Raporlarda var olmayan bölümlere atıf yapılıyor, bazı bölümler eksik.** Ayrıntı Bölüm 2.3'te. | Teslim edilecek raporlarda tutarsızlık olarak görülür. | [D] |

---

## 2. BOM incelemesi

### 2.1 Kartlar arası tutarsızlıklar

| Konu | Bulgu | Kaynak | Etiket |
|------|-------|--------|--------|
| Kısa devre seçeneği | Dijital IO BOM C5 = A (iki klasörde de). Maliyet Özet C5 = "c" ("ekip henüz seçmedi" notuyla). Test 07 C'yi kuruyor. Dijital IO raporu (Bölüm 11) "test aşamasında B veya C daha güvenli" diyor. | `Dijital IO*/Dijital_IO_BOM.xlsx`, `Maliyet_Karsilastirma.xlsx`, `Fiziksel Test/07` | [D] |
| Röle RC snubber | Korumalı BOM'da J5 = **H** (takılmaz), BOM toplamı 810,88 TL. Maliyet dosyasında **E** (+31,38 TL). | `Dijital IO korumalı/Dijital_IO_BOM.xlsx`, `Maliyet_Karsilastirma.xlsx` | [D] |
| Klasör / sürüm adı | Maliyet dosyası "Dijital IO v2.3" klasörüne atıf yapıyor. Diskte bu ad yok; v2.3 içeriği `Dijital IO korumalı` klasöründe. `Dijital IO` klasörü Rev 2.1. | aynı | [D] |
| RS-485 alıcı-verici | MAX3485E 3,3 V (Haberleşme) ile MAX485CSA 5 V (FX3U) aynı anda duruyor. FX3U notu: "RO 5 V, MCU pini FT olmalı". | `Haberlesme_BOM.xlsx`, `FX3U_RS485_RS232_BOM.xlsx` | [D] |
| RS-485 TVS | Haberleşme'de SM712 (−7,5/+13,3 V). FX3U'da SMAJ6.8CA yerine SMAJ12CA ("daha yüksek gerilimde kenetler"). | aynı | [D] |
| SMAJ12CA ve alıcı-verici sınırı | `RS485_T3_yanlis_baglanti.asc` notu: MAX3485 bacak mutlak maksimumu −7,5…+12,5 V. SMAJ12CA'nın kenetleme gerilimi bunun üstünde (veri sayfasına göre ≈ 19–20 V). FX3U varyantında TVS, çipi tam koruyamayabilir. | `Haberlesme/LTspice`, `FX3U_RS485_RS232_BOM.xlsx` | [D] + [Ç] |
| Röle bobin gücü | G5NB (200 mW) → ALQ124 (400 mW). Eski LTspice notu bobini 200 mW varsayımıyla hesaplıyor (6,8/8,1/9,3 mA). Güncel değerler 13,7/16,2/18,7 mA. | `Dijital_IO_Rapor.docx` Bölüm 3 ve 7 | [D] |
| Saha klemensleri | Dijital IO BOM'larında DI/DO/röle klemensleri yok. Maliyet dosyası ≈ 55 TL'lik bu kalemi düşmüş gösteriyor. Test rehberi 00 klemensleri "ek parça" olarak ayrıca listeliyor. | `Dijital_IO_BOM.xlsx`, `Maliyet_Karsilastirma.xlsx`, `00_Genel_Rehber` | [D] |
| Kılıf karışıklığı | Pasifler 0603 SMD, kritik dirençler THT metal film, H11L1 yalnız DIP-6, ULN2003A yalnız DIP-16 (SOIC tükendi), PC814 SOIC-4 (12,70 TL; DIP-4 6,05 TL). | ilgili BOM'lar | [D] |
| 0603 minimum sipariş | Birden çok BOM'da "minimum sipariş 100 adet olabilir" notu var. Kart başı maliyet buna göre değişebilir. | Analog/PT100/Haberleşme BOM | [D] |

### 2.2 Eksik, belirsiz veya doğrulanmamış parçalar

| Kart | Parça | Sorun | Etiket |
|------|-------|-------|--------|
| Dijital IO | DZ (15 V zener, SOT-23) | BOM notu: "linkte 18V yazıyor, sipariş öncesi doğrulanmalı". Test kartında 1N4744A ile değiştiriliyor. | [D] |
| Dijital IO | CT 1 µF | SMD seramik bulunamadığı için elektrolitik 5×11 seçildi. Lamba veya kapasitif yükte 4,7 µF gerekebilir ("fiziksel testte denenmeli"). | [D] |
| Dijital IO | MB6S köprü (HSC) | BOM'da var. Test 06 bunu "50 kHz için hızlı" diye 4 × 1N4148 ile değiştiriyor. PCB'de MB6S'in 50 kHz'te yeterli olduğu ayrıca doğrulanmamış. | [D] + [Ç] |
| Dijital IO korumalı | CSN 47 nF X2 | "X2 baskılı olduğu teslimde kontrol edilmeli". | [D] |
| Güç | L_EMI | Ortak mod bobini (2×1 mH) bulunamadı, yerine 47 µH fark mod bobini konuldu. Ortak mod bastırma yok. Rapor "Açık Konular" diyor ama böyle bir bölüm yok. | [D] |
| Güç | R102 | Görsü sayfası için "Stokta (sayfada çelişkili ifade)". | [D] |
| Haberleşme | C3, C4 (22 pF) | Kategori fiyatı, stok kontrol edilmeli. | [D] |
| FX3U | DB9 erkek 90° | Tükendi. Dişi stokta, cinsiyet kabloya göre seçilmeli. | [D] |
| FX3U | C79, C80 | 30 pF standart değil, 33 pF'e çevrildi. | [D] |
| PT100 | 1k ve 18k (direnc.net) | "%1 (sayfada belirtilmemiş)", fiyatın adet mi paket mi olduğu kontrol edilmeli. | [D] |
| PT100 | Kritik 15k dirençler | "8 adedin hepsi aynı paketten olmalı". %5 kullanılırsa kartların ≈ %42'si ölçüm sınırına dayanıyor (Monte Carlo). | [D] |
| Analog | F1 MF-USMF005-2 (50 mA, 30 V) | Önünde SMAJ40CA var. Bu TVS'nin kenetleme gerilimi PTC'nin 30 V sınırının üstünde (veri sayfasına göre ≈ 64 V). Surge anında PTC'nin üzerine düşen gerilim doğrulanmamış. | [D] + [Ç] |
| Güç | F101 (33 V PTC) ve D101 (P6KE33A) | Kenetleme ≤ 45,7 V, PTC 33 V'luk. P6KE33A'nın çalışma (standoff) gerilimi veri sayfasına göre ≈ 28,2 V, en yüksek giriş 27,6 V. Payı çok dar. | [D] + [Ç] |

### 2.3 Rapor ile BOM ve diğer dosyalar arasındaki uyuşmazlıklar

| Dosya | Uyuşmazlık | Etiket |
|-------|-----------|--------|
| `Guc_Kaynagi_Rapor.docx` | "Bölüm 5.5" ve "Açık Konular" atıfları var, raporda bu bölümler yok. Bölüm 1 de yok. | [D] |
| `PT100_Rapor.docx` | BOM notu "Rapor Bölüm 6.5"e atıf yapıyor, raporda yalnız 6.1–6.3 var. Bölüm 2, 3 ve 5 yok. v1 sorun tablosundaki "Toleransa hassasiyet" satırı boş. | [D] |
| `Haberlesme_Rapor.docx` | BOM "Rapor Bölüm 3.4" (yanlış bağlantı) ve "Bölüm 7" (boşta güç) atıfları yapıyor, raporda Bölüm 2, 3 ve 7 yok. RS-232 kararı raporda değil, yalnız BOM'da yazıyor. | [D] |
| `Analog_IO_Rapor.docx` | Şekil 3 yok (1, 2, 4, 5 var). "Kritik dirençler" listesinde değerler eksik ("üst direnç"). | [D] |
| `Dijital IO korumalı/Dijital_IO_Rapor.docx` | Bölümler 1, 2, 3, 3.1, 7, 7.1 sırasıyla gidiyor. Normal giriş, HSC, transistör çıkış ölçüm tabloları, güç bütçesi ve açık konular bu sürümde yok, eski sürümde (`Dijital IO`) var. | [D] |
| `Dijital IO/Dijital_IO_Rapor.docx` | Röle kontak koruması "kart tasarımında eklenecek" diyor. Bu koruma yalnız korumalı sürümde eklendi. | [D] |
| Transistör çıkışı LTspice | Simülasyon PC817 yerine `LTV354T_approx` AC opto modeli ve `IRF9Z24S_L` modeli kullanıyor. BOM'da ise PC817 ve IRF9Z24N var. Rapor modellerin yaklaşık olduğunu kabul ediyor. | [D] |
| Transistör çıkışı kapanma süresi | Eski ngspice notu (`OKU_BENI.txt`) kapanmayı ≈ 0,5–0,6 ms veriyor, güncel rapor 21–33 µs. Farkın nedeni dosyalarda açıklanmamış. | [D]/[E] |
| `analog_output_v3.asc` | BOM'da 78L15 ve IRFR024N var. Simülasyon ise ideal `V15 15` kaynağı ve `IRFZ24` modeli kullanıyor. Rapor "ideal 15 V kaynakları → 78L15" diyor ama v3 simülasyonu hâlâ ideal kaynakla çalışıyor. | [D] |
| RS-485 LTspice | T1 simülasyonu MAX3485E yerine LTC2862-1 modeli kullanıyor (dosyadaki notta yazıyor). LTC2862 hata korumalı bir çip, MAX3485E değil. Bu yüzden T1 sonucu yalnız veri iletimini gösterir, korumayı göstermez. | [D] + [Ç] |
| Güç `ilk_versiyon` | Rapor: "Zip dosyasındaki .asc eski sürümdü, ekran görüntüsünden yeniden kuruldu". v1 kaynağı belirsiz. | [D] |

### 2.4 "Dijital IO" ile "Dijital IO korumalı" farkları

| Başlık | Dijital IO | Dijital IO korumalı | Etiket |
|--------|-----------|---------------------|--------|
| Revizyon / tarih | Rev 2.1, 15.11.2026 | Rev 2.3 (röle kontak koruması), 19.11.2026 | [D] |
| BOM satırları 1–33 | — | Aynı (parça, değer, adet, fiyat birebir) | [D] |
| Yeni satır 34 | yok | RV: **10D431K varistör** × 6, COM–NO arası, 4,08 TL/adet | [D] |
| Yeni satır 35 | yok | RSN + CSN: **100 Ω 1 W + 47 nF 275 VAC X2**, isteğe bağlı (J5 = E/H), şu an H | [D] |
| Seçim hücreleri | Kısa devre (A/B/C) | Kısa devre (A/B/C) + RC snubber (E/H) | [D] |
| Genel toplam | 786,40 TL (A) | 810,88 TL (A + varistör) | [D] |
| LTspice `role_cikis` | ULN2003 testi | + `ROLE_kontak_AC_kontaktor.asc`, `ROLE_kontak_DC_valf.asc` | [D] |
| Rapor | Tam (gereksinimler, doğrulama, güç bütçesi, test notları, açık konular) | Kısaltılmış. Ölçüm tabloları ve güç bütçesi yok, 7.1 kontak koruması eklenmiş. | [D] |
| Diğer LTspice | Aynı dosya kümesi | Aynı dosya kümesi | [D] |

Korumalı sürümün asıl katkısı röle kontak koruması. Raporda yazdığına göre korumasız durumda 230 VAC kontaktörde 20 kV, 24 VDC valfte 18 kV görülüyor [D]. Varistör bunu ≈ 535–600 V'a indiriyor ve bu değer ALQ124'ün açık kontak dayanımının (≈ 1060 V tepe) altında [D]. Korumalı sürümün raporu tek başına tam değil. Teslimde iki raporun birleştirilmesi gerekir [Ç].

---

## 3. Kart bazında açık konular

### 3.1 Güç kartı
- [D] 24 V ±%15 (20,4–27,6 V). Seçilen yol: LM2596HVT-ADJ (5 V = 4,97 V), ardından LD1117V33. Kart boşta 0,16–0,31 W çekiyor.
- [D] Ortak mod bobini yok, yalnız fark mod π filtresi var.
- [D] Simülasyon yükleri: 5 V hattında 22 Ω (≈ 227 mA), 3,3 V hattında 68 Ω (≈ 48 mA). Test 01'de 1 A kısa süreli tam yük deneniyor.
- [E] Tüm PLC'nin 5 V ve 3,3 V akım bütçesi yok: STM32F103VCT6, CH340G, MAX3485E, TLV9062 × 4, LM358'ler (15 V'tan), H11L1 × 3, W5500, LED'ler. LDO kaybı "≈ 0,09 W" yalnız güç kartı yüküyle hesaplanmış.
- [E] 5 V hattını kimin kullandığı net değil. Haberleşme bias dirençleri 5 V'a çekilmiş, FX3U MAX485 5 V'luk.
- [Ç] Tasarım izolesiz. Saha 24 V'u ile lojik GND ortak (bkz. Genel soru G1).

### 3.2 Dijital giriş (9 normal)
- [D] PC814 (AC opto), 3,9 kΩ 1/2 W. 24 V'ta 5,87 mA. Açılma eşiği CTR'ye göre 9,1–14,7 V. 16,5 V'ta E_0 ≥ 2,19 V, 1,8 mA kaçakta ≤ 0,40 V.
- [D] Test 05: "İki tarafın GND'leri birbirine bağlanmaz" (izole). Bu izolasyon sistem genelinde korunuyor mu, belirsiz.
- [Ç] CTR %20'lik en kötü durumda açılma eşiği (14,7 V), gereksinimin alt sınırına (16,5 V) yakın. Pay ≈ 1,8 V.

### 3.3 HSC (3 kanal)
- [D] H11L1 (yerelde yalnız DIP-6), SMAJ40CA, MB6S, 2 × 5,6 kΩ. 50 kHz'te 10 µs darbe 9,66–9,84 µs olarak okunuyor, gecikme ≈ 2 µs.
- [D] Ekip kararı: tam enkoder (3 × A, B, Z) yerine 3 hızlı sayıcı.
- [D] H11L1 modeli davranışsal. Boşta tüketimin çoğunu bu çip oluşturuyor (en kötü 50 mW).
- [E] Hangi MCU timer pinine bağlanacağı (pin planı) yok.

### 3.4 Transistör (PNP) çıkış ve "güç transistörü" sorusu

**Mevcut tasarımda ne var [D]:**

| Görev | Parça | Değer |
|-------|-------|-------|
| Ana anahtar (yük akımını taşıyan) | **IRF9Z24N** P-MOSFET | 55 V, 12 A, TO-220 (IRFR9024 tükendiği için) |
| Gate sürüşü | PC817 + RGS/RG2 10 kΩ bölücü + DZ 15 V | V_SG 9,9 / 11,7 / 13,4 V (20,4 / 24 / 27,6 V'ta) |
| Akım sınırı | RS 1 Ω 1 W (2512) + QL MMBT3906 (SOT-23) | Sınır 0,63–0,71 A |
| Serbest geçiş | US1M | Endüktif yükte −0,79 V |
| Kısa devre kapatma (B/C) | QT, QA MMBT3906 + QB MMBT3904 + CT 1 µF | 0,6–1,4 ms'de kilitlenir, 9–19 mJ |

İlk tasarım planında entegre bir high-side anahtar vardı: ISO8200B (`ilk_versiyon_zip/.../OKU_BENI.txt`: "Kartta ISO8200B kullanilacak"), maliyet tahmininde de 2 × IPS4140HQ. ISO8200B NRND durumda ve Türkiye'de bulunamadı. IPS4140HQ'nun perakende satışı yok. Bu yüzden 6 kanal ayrık devreye geçildi [D].

**Akım, ısı ve koruma değerlendirmesi:**
- [D] Normal çalışmada toplam düşüm 0,45–0,61 V (374–506 mA).
- [Ç] Bu düşümün çoğu RS (1 Ω) üzerinde: 0,37–0,51 V. MOSFET'in payı ≈ 0,08–0,10 V, kaybı ≈ 0,04–0,05 W. Normal çalışmada MOSFET'in ısınması sorun değil. RS normalde ≈ 0,2–0,26 W harcıyor (1 W'lık direnç).
- [D] Kısa devrede akım sınırlanıyor ama kesilmiyor. MOSFET 14,7–16,6 W harcıyor. Rapora göre "soğutucusuz TO-220 bunu ancak birkaç saniye taşır".
- [Ç] Seçenek A (BOM'daki mevcut seçim) firmware arızalandığında veya MCU yokken MOSFET'i korumaz. Seçenek B ve C, MOSFET'i 0,6–1,4 ms içinde kapatarak enerjiyi 9–19 mJ'e indiriyor. Bu seviyede TO-220'nin soğutucuya ihtiyacı yok (anlık termal empedans ve SOA veri sayfasından doğrulanmalı).
- [D] Darbe çıkışı (Y0/Y1) ≤ 10 kHz hedefleniyor. Kapanma süresi 21–33 µs.
- [Ç] 10 kHz'te periyot 100 µs, kapanma gecikmesi bunun ≈ 1/3'ü. Darbe genişliği belirgin biçimde bozulur. Darbe frekansı yükseldikçe PC817'nin yavaşlığı sınır olur.
- [Ç] 6 çıkışın hepsi aynı anda 450 mA çekerse toplam ≈ 2,7 A eder. Bu akımın güç kartındaki 1,25 A'lik F101'den geçip geçmediği belli değil [E].
- [E] Hocanın "güç transistörü" ile neyi kastettiği dosyalarda yok. Üç olasılık var:
  1. Mevcut IRF9Z24N yeterli; isteği zaten karşılıyor.
  2. Kısa devrede ısıyı taşıyacak bir eleman isteniyor (soğutucu, daha büyük kılıf).
  3. Entegre korumalı high-side anahtar isteniyor (ISO8200B veya IPS4140HQ benzeri).

**Önerilebilecek seçenekler (stoğu dosyalarda doğrulanmayanlar belirtildi):**

| Seçenek | Ne değişir | Durum |
|---------|-----------|-------|
| a) IRF9Z24N + seçenek **B veya C** | Parça değişmez, donanım kilidi eklenir (+35,40 / +55,74 TL, 6 kanal) | Dosyalarda var, simülasyonla doğrulanmış [D] |
| b) IRF9Z24N + seçenek A + soğutucu veya PCB bakır alan | Firmware'e bağlı kalır, ısı payı artar | Soğutucu boyutu hesaplanmamış [E] |
| c) PNP güç BJT (TIP/BD serisi) | Baz sürüşü ≈ 1/10 × I_C ≈ 45 mA gerekir, V_CE(sat) MOSFET düşümünden yüksek | Dosyalarda yok. Türkiye stoğu doğrulanmadı [Ç]/[E] |
| d) Entegre akıllı high-side anahtar (termal kapamalı) | Ayrık koruma bloğu kalkar | ISO8200B NRND, IPS4140HQ perakende yok [D]. Başka muadilin stoğu doğrulanmadı [E] |

### 3.5 Röle çıkışı
- [D] ALQ124: 24 V bobin, 10 A / 250 VAC (gereksinim 5 A). Bobin 400 mW, 6 röle birlikte ≈ 2,3 W. Sürücü ULN2003A ve COM ucu 24 V'a bağlı. MCU pin akımı 0,7 mA.
- [D] Varistör COM–NO arasında. RC isteğe bağlı ve 230 VAC'de 3,4–3,9 mA kaçak geçiriyor. 24 VDC endüktif yüklerde öneri: kart dışında 1N4007 kurulumu (kurulum notu).
- [D] ULN2003A MCU'dan doğrudan sürülüyor, opto yok. Bobin 24 V'tan besleniyor.
- [Ç] Bu bağlantıda röle tarafının GND'si lojik GND ile ortak. Transistör çıkışındaki opto izolasyonuyla tutarsız.
- [E] Röle COM gruplaması (her rölenin kendi COM'u mu, FX3U'daki gibi grup mu), 230 VAC için PCB yalıtım ve kaçak mesafeleri, NC ucunun klemense çıkıp çıkmayacağı belirtilmemiş. Test 08'de NC klemense çıkıyor.
- [D] İsteğe bağlı firmware önerisi: röle çektikten sonra bobin PWM ile sürülürse bobin gücü ≈ %25'e iner.

### 3.6 Analog giriş / çıkış
- [D] AI: V ve I için ayrı klemens ve ayrı ADC pini. 20 mA → 3,00 V, 10 V → 3,08 V. Yanlış bağlantıya karşı 50 mA PTC + SMAJ12CA.
- [D] AI klemensi J1 üç uçlu: I+, V+, COM.
- [E] Yalnız bu üç uç olduğu için 2 telli (loop-powered) 4–20 mA transmitter beslemesi için 24 V ucu yok. Desteklenip desteklenmeyeceği yazmıyor.
- [D] AO: STM32 dahili 12-bit DAC (hocayla 19.11.2026'da 12-bit üzerinde mutabakat var), ardından LM358 (15 V), IRFR024N, 120 Ω (tam ölçek 20,8 mA) ve 78L15.
- [D] Test 04: Akım çıkışında yük **+24 V ile I_OUT arasına** bağlanıyor, yani çıkış akım çekiyor. Yazılım sınırı 10,5 V / 21,9 mA (VCTRL ≤ 2,63 V).
- [Ç] Donanım tarafında aşırı çıkış sınırı yok. DAC 3,3 V verirse çıkış ≈ 13,2 V / 27,5 mA olur.
- [Ç] Akım çıkışının sürebileceği en yüksek yük direnci (uyum gerilimi) yazılmamış. 20,4 V beslemede kabaca (20,4 − 2,5 − MOSFET payı) / 20,8 mA ≈ 800 Ω mertebesinde. Test 500 Ω ile yapılıyor.
- [D] AO çıkışı 1–3 ms'de oturuyor. Kritik dirençler %1, ±50 ppm. Offset kalibrasyonla düzeltiliyor.
- [Ç] AI ve AO izolesiz, COM lojik GND'ye bağlı.

### 3.7 PT100
- [D] 3 telli, 0–300 °C → 0,1–3,1 V. Kanal başına 2 × TLV9062 (4 op-amp'tan biri boşta). VREF 18k/1k bölücüyle 3,3 V'tan üretiliyor (ADC ile oranlı).
- [D] LTspice sonucu: 100 Ω → 0,0964 V, 212,05 Ω → 3,1226 V (`pt100_0-300C_TLV9062.log`).
- [D] Monte Carlo (2 noktalı kalibrasyondan sonra, en kötü durum): 20 Ω kablo hatası 1,05 °C, ortam 25→50 °C kayması 2,04 °C.
- [E] Ölçüm doğruluğu hedefi (ör. ±1 °C) gereksinim olarak dosyalarda yok.
- [E] PT100 uyarma akımı ve kendi kendine ısınma raporda açıkça yazmıyor.
- [E] ADC referansının (VREF+/VDDA) aynı 3,3 V rayına bağlanıp bağlanmayacağı belirtilmemiş. Oranlı ölçümün çalışması buna bağlı.
- [D] Sensör kopuksa ADC ≈ 3,3 V, kısaysa ≈ 0 V. Algılama firmware'de yapılacak.

### 3.8 Haberleşme (USB, RS-485, Ethernet, RS-232)
- [D] Mini USB → CH340G → USART1 (ROM bootloader), DTR/RTS ile otomatik boot. CH340G 3,3 V'tan beslendiği için programlama sırasında PLC'nin 24 V ile beslenmesi gerekiyor.
- [D] RS-485: MAX3485E + SM712 + 2 × 350 mA PTC. Sonlandırma ve bias jumper'la seçiliyor.
- [D] Rapora göre "24 V yanlış bağlantıda MAX3485 korunamaz". Önlem mekanik: 3,81 mm klemens.
- [D] Hata korumalı (±60 V) alıcı-vericiler (LTC2862, THVD14xx) Türkiye'de bulunamadı.
- [D] Ethernet: W5500 modülü (USR-ES1), 383,82 TL. Tek başına en pahalı kalem, opsiyonel.
- [D] Ethernet üzerinden program yükleme açık konu.
- [D] RS-232 tasarlanmadı. Gerekçe: gereksinim "Mini USB / RS-232" diyor ve USB seçildi. FX3U'da MAX3232 + DB9 referansı var (49,42 TL).
- [D] Pin planında SPI1 (PA5–PA7) analog girişlerle çakışıyor, bu yüzden SPI2 seçildi. DAC PA4/PA5'te.
- [E] Tüm modülleri kapsayan birleşik MCU pin planı yok. En az 6 ADC (4 AI + 2 PT100), 2 DAC, 3 HSC timer girişi, 6 + 6 çıkış, FAULT girişleri (C seçeneğinde EXTI), 2–3 USART ve SPI2 gerekiyor [Ç].

---

## 4. Hocaya sorulacak sorular

Öncelik: **Y** = yüksek (tasarımı ya da güvenliği değiştirir), **O** = orta, **D** = düşük. Her grup kendi içinde öneme göre sıralı. Genel sorular birden çok kartı ilgilendirdiği için başa alındı.

### Genel (tüm kartlar)

**G1 (Y) – İzolasyon sınırı.**
Bağlam: Güç kartı izolesiz (LM2596 buck, `Guc_Kaynagi_BOM.xlsx`). Dijital girişler (PC814, H11L1) ve transistör çıkış sürüşü (PC817) optolu. Röle sürücüsü ULN2003A, analog G/Ç ve RS-485 doğrudan MCU GND'sine bağlı. Test 05/06 saha ve lojik GND'lerini ayrı tutuyor.
Soru: Saha 24 V'u ile lojik 3,3 V arasında galvanik izolasyon zorunlu mu?
Seçenekler: (a) İzolasyon yok, optolar yalnız gürültü bağışıklığı için. (b) Saha ve lojik için ayrı izole besleme (izole DC/DC); röle, analog ve RS-485 de izole edilir. (c) Yalnız dijital G/Ç izole, analog ve haberleşme izolesiz.

**G2 (Y) – Çıkış yük akımlarının beslemesi.**
Bağlam: F101 1,25 A PTC (güç kartı). 6 × 450 mA transistör çıkışı ≈ 2,7 A eder [Ç].
Soru: Transistör çıkışlarının ve röle kontaklarının sahaya verdiği akım PLC besleme girişinden mi alınacak, ayrı bir saha beslemesinden mi?
Seçenekler: (a) Ayrı "+V çıkış" klemensi ve ayrı sigorta. (b) Ortak giriş, F101 büyütülür. (c) Çıkışlar gruplanıp grup başına sigorta konur.

**G3 (O) – 3,3 V / 5 V güç bütçesi.**
Bağlam: MCU akımı hiçbir dosyada yok. W5500 eklenince haberleşme ≈ 0,9 W çekiyor (`Haberlesme_BOM.xlsx`). LD1117V33 0,8 A'lik.
Soru: Toplam akım bütçesinin rapora eklenmesi gerekiyor mu? LD1117 (TO-220, lineer) yerine ikinci bir buck tercih edilir mi?

**G4 (O) – Rapor tutarlılığı.**
Bağlam: Raporlar var olmayan bölümlere atıf yapıyor, bazı bölümler eksik (Bölüm 2.3).
Soru: Teslimde her kart için tek ve tam bir rapor mu bekleniyor, yoksa birleşik bir sistem raporu mu?

### Güç kartı

**P1 (O) – Ortak mod filtresi.**
Bağlam: 2 × 1 mH ortak mod bobini bulunamadı, yerine 47 µH fark mod π filtresi konuldu. Ortak mod bastırma yok (`Guc_Kaynagi_BOM.xlsx`, Değişiklikler).
Soru: Ortak mod bastırma olmadan devam etmek kabul edilebilir mi?
Seçenekler: (a) Mevcut haliyle devam. (b) Yurt dışından ortak mod bobini. (c) PCB'de yerini bırakıp test sonrası karar vermek.

**P2 (O) – PTC ve TVS gerilim uyumu.**
Bağlam: F101 1,25 A / 33 V. D101 P6KE33A, kenetleme ≤ 45,7 V. P6KE33A'nın çalışma gerilimi ≈ 28,2 V [Ç], en yüksek giriş 27,6 V.
Soru: Surge anında PTC'nin 33 V sınırının aşılması ve TVS'nin dar çalışma payı kabul edilebilir mi?
Seçenekler: P6KE36A veya SMBJ30A gibi bir TVS (stok doğrulanmadı), daha yüksek gerilimli bir PTC.

**P3 (D) – Ters polarite.**
Bağlam: D102 1N5822 seri diyot. 1 A'de ≈ 0,5 W kayıp [Ç].
Soru: Seri Schottky yeterli mi, yoksa P-MOSFET ile ideal diyot devresi mi isteniyor?

### Dijital giriş (normal)

**DI1 (O) – Giriş tipi ve eşik.**
Bağlam: Açılma eşiği CTR'ye göre 9,1–14,7 V, 24 V'ta 5,87 mA, 1,8 mA kaçakta lojik 0 (`Dijital_IO_Rapor.docx` Bölüm 4).
Soru: Girişlerin IEC 61131-2 Tip 1 ya da Tip 3 sınırlarına göre değerlendirilmesi gerekiyor mu? 16,5 V alt sınırı ile 14,7 V en kötü eşik arasındaki pay yeterli mi?

**DI2 (D) – Opto kılıfı.**
Bağlam: PC814 SOIC-4 12,70 TL, DIP-4 6,05 TL. 9 kanalda fark ≈ 60 TL.
Soru: SMD zorunlu mu? THT kabul edilirse maliyet düşer.

### HSC girişi

**H1 (O) – Enkoder ya da sayıcı.**
Bağlam: Gereksinim "3 enkoder (A, B, Z) veya 3 hızlı sayıcı". Ekip 15.11.2026'da 3 sayıcı seçti.
Soru: 3 tek fazlı hızlı sayıcı kabul edilir mi, yoksa en az bir kanalın A/B (yön algılamalı) olması gerekir mi?

**H2 (D) – Köprü diyot hızı.**
Bağlam: BOM'da MB6S var. Test 06 "50 kHz için hızlı" diye 1N4148 köprüsü kuruyor.
Soru: PCB'de MB6S mi kalsın, hızlı diyot köprüsü (4 × 1N4148 veya Schottky) mü konsun?

**H3 (D) – H11L1 kılıfı.**
Bağlam: Türkiye'de yalnız DIP-6 var.
Soru: DIP-6 kabul edilir mi, yoksa yurt dışından SMD mi alınmalı?

### Transistör çıkış

**T1 (Y) – "Güç transistörü" isteğinin netleştirilmesi.**
Bağlam: Ana anahtar zaten IRF9Z24N P-MOSFET (55 V, 12 A, TO-220). Normal çalışmada kaybı ≈ 0,05 W [Ç]. MMBT3906'lar yük akımını taşımıyor, yalnız akım algılama ve kilit için kullanılıyor (`Dijital_IO_BOM.xlsx` satır 19–29).
Soru: "Güç transistörü" ile kastedilen şu seçeneklerden hangisi?
Seçenekler: (a) Mevcut güç MOSFET'i yeterli. (b) Kısa devre ısısı için soğutucu veya daha büyük kılıf. (c) PNP güç BJT'si. (d) Entegre korumalı high-side anahtar.

**T2 (Y) – Kısa devre koruma seçeneği.**
Bağlam: Seçenek A'da koruma firmware'e bağlı, MOSFET kısa devre boyunca 15–17 W harcıyor. B ve C donanımla 0,6–1,4 ms'de kapatıyor (9–19 mJ). BOM'da A, maliyet dosyasında ve testte C seçili.
Soru: Hangi seçenek kesinleşsin?
Öneri: C (donanımla kapatma + FAULT bilgisi, 6 kanal için +55,74 TL). Kararın ardından BOM C5 hücresi ve maliyet dosyası eşitlenmeli.

**T3 (O) – "Kısa devre korumalı" tanımı.**
Bağlam: B ve C kilitleniyor ve çıkış ancak MCU kapatıp açınca geri dönüyor.
Soru: Gereksinimde kilitlemeli kapatma mı, otomatik yeniden deneme (ör. 1 s sonra) mı, yoksa termal kapama mı bekleniyor?

**T4 (O) – Darbe çıkışının hızı.**
Bağlam: Kapanma 21–33 µs, hedef ≤ 10 kHz. 10 kHz'te periyodun ≈ 1/3'ü kapanma gecikmesine gidiyor [Ç]. Eski ngspice notu 0,5–0,6 ms veriyordu.
Soru: Y0/Y1 için 10 kHz yeterli mi, yoksa bu iki kanal için daha hızlı opto ve sürücü mü kullanılmalı?

**T5 (D) – Kapasitif yük ve lamba.**
Bağlam: CT 1 µF ile ≈ 10 µF'a kadar kapasitif yük açılabiliyor. Lamba yükünde 4,7 µF önerilmiş, "fiziksel testte denenmeli".
Soru: Hangi yük tiplerinin (lamba, kapasitif) destekleneceği tanımlansın mı?

### Röle çıkış

**R1 (O) – DC endüktif yük koruması.**
Bağlam: Kartta 10D431K varistör var. Varistör darbeyi ≈ 535–600 V'ta kesiyor. 24 VDC yüklerde öneri kart dışında 1N4007 (`Dijital IO korumalı/Dijital_IO_Rapor.docx` 7.1).
Soru: DC yükler için kurulum notu yeterli mi, yoksa kartta seçilebilir bir DC koruma (TVS veya diyot yeri) mi olsun?

**R2 (O) – RC snubber.**
Bağlam: Snubber BOM'da kapalı (H), maliyet dosyasında açık (E). Açıkken 230 VAC'de 3,4–3,9 mA kaçak geçiriyor.
Soru: Snubber varsayılan olarak takılsın mı, yoksa yalnız PCB'de yeri mi bırakılsın?

**R3 (O) – Yalıtım ve gruplama.**
Bağlam: 230 VAC kontaklar 3,3 V lojik ile aynı kartta. COM gruplaması ve PCB mesafeleri dosyalarda tanımlanmamış [E].
Soru: Her rölenin kendi COM'u mu olsun, FX3U'daki gibi gruplu COM mu? Hangi yalıtım mesafesi kuralı uygulanmalı?

**R4 (D) – Bobin sürüş izolasyonu.**
Bağlam: ULN2003A doğrudan MCU'dan sürülüyor, transistör çıkışında ise opto var.
Soru: Röle sürücüsü için de opto gerekir mi? (G1 kararına bağlı.)

### Analog giriş / çıkış

**A1 (Y) – Akım çıkışının tipi.**
Bağlam: Test 04'e göre yük +24 V ile I_OUT arasına bağlanıyor (akım çeken çıkış). Devre LM358 + IRFR024N + 120 Ω.
Soru: Akım çeken çıkış kabul edilir mi, yoksa COM'a akım veren (source) çıkış mı gerekiyor?
Not: Source çıkış istenirse çıkış katı yeniden tasarlanmalı (ör. P-MOSFET veya PNP ile).

**A2 (O) – Akım çıkışının yük sınırı.**
Bağlam: Kabaca ≈ 800 Ω mertebesinde [Ç], test 500 Ω ile yapılıyor.
Soru: Desteklenmesi gereken en yüksek yük direnci ne olmalı (500 Ω mu, 600 Ω mu)?

**A3 (O) – 2 telli transmitter desteği.**
Bağlam: AI klemensi I+, V+, COM. Transmitter beslemesi için 24 V ucu yok.
Soru: Loop-powered 4–20 mA sensörler desteklenecek mi? Desteklenecekse klemense sigortalı bir 24 V çıkışı eklensin mi?

**A4 (D) – Donanım çıkış sınırı.**
Bağlam: Sınır yalnız yazılımda (10,5 V / 21,9 mA). DAC 3,3 V verirse çıkış ≈ 13,2 V / 27,5 mA olur [Ç].
Soru: Donanım tarafında da bir sınır (ör. bölücü ya da zener) gerekli mi?

**A5 (D) – AI PTC ve TVS uyumu.**
Bağlam: MF-USMF005-2 30 V'luk. Önündeki SMAJ40CA'nın kenetlemesi bu değerin üstünde [Ç].
Soru: Surge durumunda PTC'nin aşırı gerilim görmesi kabul edilebilir mi?

### PT100

**PT1 (O) – Doğruluk hedefi.**
Bağlam: Kalibrasyondan sonra en kötü durumda kablo hatası 1,05 °C, ortam kayması 2,04 °C (`PT100_BOM.xlsx`, Direnç Seçimi).
Soru: Hedef doğruluk ne? ±2 °C kabul edilirse mevcut tasarım yeterli. Daha sıkı bir hedef için %0,1 direnç (yurt dışı) gerekir.

**PT2 (O) – ADC referansı.**
Bağlam: VREF 3,3 V'tan bölünüyor (oranlı ölçüm). STM32'nin VREF+/VDDA bağlantısı belirtilmemiş [E].
Soru: VDDA ayrı bir filtreyle aynı 3,3 V rayından mı beslensin, ayrı bir referans mı kullanılsın?

**PT3 (D) – Uyarma akımı.**
Bağlam: Raporda uyarma akımı açıkça yok [E].
Soru: Kendi kendine ısınma hesabı rapora eklensin mi?

**PT4 (D) – Kullanılmayan op-amp.**
Bağlam: Kanal başına 4 op-amp'ın biri boşta (2 kanalda 2 boş op-amp).
Soru: Op-amp sayısı azaltılsın mı (ör. 2 kanal için 3 × TLV9062), yoksa kanal simetrisi için mevcut haliyle mi kalsın?

### Haberleşme / RS-485 / RS-232

**C1 (Y) – RS-232 gerekli mi?**
Bağlam: Gereksinim "Mini USB / RS-232". Ekip USB'yi seçti, RS-232 tasarlanmadı. FX3U'daki MAX3232 + DB9 referansı 49,42 TL.
Soru: USB tek başına yeterli mi, yoksa RS-232 de ayrı bir USART'a eklenmeli mi?

**C2 (Y) – Nihai RS-485 devresi.**
Bağlam: MAX3485E (3,3 V, Haberleşme) ile MAX485 (5 V, FX3U, RO 5 V) iki ayrı tasarım.
Soru: FX3U devresi yalnız referans mı?
Öneri: MAX3485E. Seviye çevirici ve FT pin gereksinimi ortadan kalkar.

**C3 (O) – 24 V yanlış bağlantı koruması.**
Bağlam: MAX3485E 24 V'a dayanmıyor. Hata korumalı çipler Türkiye'de bulunamadı. Önlem 3,81 mm klemens + SM712 + PTC.
Soru: Mekanik önlem yeterli mi, yoksa hata korumalı alıcı-verici yurt dışından mı alınmalı?
Not: LTspice T1 bu çipin (LTC2862) modeliyle koşturulmuş.

**C4 (O) – RS-485 izolasyonu.**
Bağlam: RS-485 izolesiz (G1 ile bağlantılı).
Soru: Uzun hatlarda toprak potansiyel farkı için izole alıcı-verici gerekli mi?

**C5 (O) – Ethernet.**
Bağlam: W5500 modülü 383,82 TL, tek başına en pahalı kalem. Gereksinimde opsiyonel. Ethernet'ten program yükleme açık konu.
Soru: İlk prototipte Ethernet olacak mı? Olacaksa yalnız Modbus TCP yeterli mi?

**C6 (D) – USB besleme.**
Bağlam: CH340G 3,3 V'tan beslendiği için programlama sırasında PLC 24 V ile beslenmeli.
Soru: Bu kısıt kabul edilebilir mi, yoksa USB'den (VBUS) programlama beslemesi mi isteniyor?

**C7 (D) – Bias beslemesi.**
Bağlam: RBU 5 V'a, alıcı-verici 3,3 V'a bağlı. 560 Ω bias ile hattın iki ucu da 120 Ω ile sonlandırılmışsa boşta fark gerilimi 5 V'ta ≈ 0,25 V, 3,3 V'ta ≈ 0,17 V olur [Ç]. Alıcı eşiği ±200 mV (`RS485_T2` notu).
Soru: 5 V bias korunsun mu? Bias 3,3 V'a alınırsa dirençlerin küçültülmesi gerekir.

---

### 4.1 Test rehberlerinin bağlantı tablolarından ek bulgular

- [D] Test 07 (transistör çıkış): lojik GND (J_L) ile 24 V GND (J24, J_OUT) aynı ağa bağlı (A7 → F5, J11 → Z13, AC4 → AC15). PC817 bu kartta izolasyon sağlamıyor.
- [D] Test 08 (röle): J24 GND ile J_L GND birbirine bağlı (A4 → A12).
- [D] Test 04 (analog çıkış): J24 GND, J_CTRL GND (DAC yerine) ve J2 COM aynı ağda. R1 (120 Ω), MOSFET source'u ile GND arasında. Çıkış, alçak tarafta akım çeken tipte.
- [D] J2 klemensinde yalnız I_OUT, V_OUT ve COM var, +24 V ucu yok. Testte yük, ayrı bir +24 V kaynağı ile I_OUT arasına bağlanıyor.
- [D] Test 09 (haberleşme): USB GND, RS-485 TB2 GND ve 3,3 V GND aynı ağda. Bias JP2 üzerinden +5 V'a bağlı.
- [D] Test 05 ve 06 (girişler): saha COM'u ile lojik GND arasında > 10 MΩ isteniyor. Yalnız bu iki kart izole.
- [D] Test 01 (güç kartı): 24 V yolu sırasıyla J101 → F101 (1,25 A) → D102 1N5822 (3 A) → L_EMI 47 µH (1,8 A) → V24. Giriş GND'si ile çıkış GND'si aynı ağ.
- [D] FX3U RS-485 bloğunda bias 4,7 kΩ (R95, R96). 120 Ω sonlandırma takılıysa boşta fark gerilimi 5 V × 120 / (2 × 4700 + 120) ≈ 63 mV olur ve ±200 mV eşiğin altında kalır [Ç].

## 5. Dört konunun ayrıntılı analizi

### 5.1 İzolasyon sınırı

| Kart | Saha GND'si ile lojik GND'si | Kaynak |
|---|---|---|
| Güç kartı | **Aynı ağ.** LM2596 izolesiz bir buck; giriş GND'si çıkış GND'siyle ortak. | Test 01 tel listesi [D] |
| Normal giriş (PC814) | **Ayrı.** "COM ↔ lojik GND > 10 MΩ" isteniyor. | Test 05 [D] |
| HSC (H11L1) | **Ayrı.** | Test 06 [D] |
| Transistör çıkış (PC817) | **Aynı ağ.** Lojik GND, opto LED katoduna (A7 → F5) ve oradan opto emiterine, 24 V GND'sine ve çıkış GND'sine bağlanıyor. Opto burada izolasyon sağlamıyor, yalnız seviye çeviriyor. | Test 07 [D] |
| Röle (ULN2003A) | **Aynı ağ** (A4 → A12). Opto yok; MCU pini ULN2003A'yı doğrudan sürüyor. | Test 08 [D] |
| Analog çıkış | **Aynı ağ.** 24 V GND, DAC GND'si (J_CTRL) ve klemens COM'u ortak. | Test 04 [D] |
| Analog giriş, PT100 | COM, ADC GND'sine bağlı (izolesiz). | BOM ve rapor [D] |
| RS-485, USB | **Aynı ağ.** TB2 GND, USB GND ve 3,3 V GND ortak. | Test 09 [D] |

**Ne anlama geliyor? [Ç]**

- **Optolar yalnız 2 kartta işe yarıyor.** Güç kartı izolesiz olduğu için girişleri süren sensörler PLC'nin kendi 24 V'undan beslenirse girişlerdeki optolar da izolasyon sağlamaz.
- **Yük akımları ortak GND'den dönüyor.** Transistör çıkışlarının dönüş akımı (≈ 2,7 A) ve röle bobin akımları ADC ile aynı GND'den geçiyor. 12-bit ADC'de 3,3 V ölçekte 1 LSB ≈ 0,8 mV eder. Ortak yolda 10 mΩ'luk bir iz direnci 2,7 A'de ≈ 27 mV, yani ≈ 34 LSB hata demektir. PT100 ve analog giriş kalibrasyonu yük durumuna bağlı hale gelir.
- **Sahadan gelen darbeler MCU'ya ulaşabilir.** Surge ve ESD ortak GND üzerinden MCU'ya gelebilir.

**Eksik [E]:** PCB'de GND ayrımı (yıldız toprak, ayrı saha GND'si) hiçbir dosyada tanımlı değil.

| Seçenek | Ne gerekir | Artı / eksi |
|---|---|---|
| **A. Tamamen izolesiz** | Ortak GND kalır; PCB'de yıldız toprak ve ayrı dönüş yolları çizilir. | En ucuz, mevcut tasarıma en yakın. Gürültüye ve saha hatalarına karşı en zayıfı. |
| **B. Yalnız dijital G/Ç izole** | Lojik için izole DC/DC (24 V → 5 V, stok doğrulanmadı). Transistör çıkışında saha GND'si ayrılır. Röle sürücüsüne opto eklenir. | Kompakt PLC'lerde sık görülen yapı [Ç]. Maliyet ve kart alanı artar. |
| **C. Tamamen izole** | B'ye ek olarak izole RS-485 ve izole analog. | En sağlamı. Analog izolasyon pahalı; yerel parça doğrulanmadı. |

### 5.2 Çıkış akımlarının besleme yolu

Güç kartında 24 V yolu (Test 01 tel listesi) [D]:

```
J101 → F101 PTC 1,25 A / 33 V → D102 1N5822 (3 A) → L_EMI 47 µH (1,8 A) → V24 → C101 / LM2596
```

Bu yolda iki sınır daha var: L_EMI'nin anma akımı 1,8 A, D102'ninki 3 A. F101'i büyütmek tek başına yetmez.

| Tüketici (24 V) | Akım | Kaynak |
|---|---|---|
| Güç kartının boşta akımı | 7–13 mA | Test 01 [D] |
| 6 röle bobini | 82–112 mA | Rapor [D] |
| Röle LED'leri (0,32 W) | ≈ 13 mA | Rapor [D] / [Ç] |
| Transistör çıkış sürüşü (0,49 W) | ≈ 20 mA | Rapor [D] / [Ç] |
| Girişler, hepsi açık (1,81 W; sensör PLC'den besleniyorsa) | ≈ 75 mA | Rapor [D] / [Ç] |
| Analog çıkış: boşta akım + 2 × 20,8 mA | ≈ 50 mA | Test 04 [D] / [Ç] |
| 3,3 V / 5 V lojik (MCU dahil) | bilinmiyor | [E] |
| **6 transistör çıkışının yükü (6 × 450 mA)** | **≈ 2,7 A** | Gereksinim [D] |
| Kısa devrede (kanal başı 0,63–0,71 A) | ≈ 4,3 A'e kadar | [D] / [Ç] |

**Değerlendirme [Ç]:**

- Yük akımları hariç toplam ≈ 0,25–0,35 A (artı bilinmeyen lojik yükü); 1,25 A'lik F101'e sığıyor.
- Yük akımları dahil ≈ 3 A eder. Bu F101'i attırır, L_EMI'yi doyurur, D102'yi zorlar.
- PTC'nin tutma akımı sıcaklıkla düşer; 50 °C'deki değer veri sayfasından doğrulanmalı.
- Röle kontakları kuru kontak. Kullanıcı PLC'nin 24 V'unu kontaklara bağlamazsa röle yük akımı PLC'den geçmez.

**Seçenekler:**

1. **Ayrı "+V çıkış" klemensi ve grup sigortası (önerilen).** Güç kartı ve F101 değişmez. İzolasyondaki B seçeneğiyle uyumlu.
2. **Ortak giriş, büyütülmüş ön kat.** F101 ≈ 4 A, D102 ≥ 5 A (ya da P-MOSFET ideal diyot), L_EMI ≥ 4 A. EMI filtresi yeniden hesaplanmalı.
3. **Çıkışları 3 + 3 gruba ayırıp grup başına sigorta koymak.**

### 5.3 Analog akım çıkışı (akım çeken tip)

**Dosyada ne var [D]:**

- Test 04 bağlantısı: R1 (120 Ω), MOSFET source'u ile GND arasında; drain I_OUT'a gidiyor. Akım I_OUT ucundan içeri girip GND'ye akıyor (alçak tarafta akım çeken çıkış).
- Test adımı: "Yük 500 Ω: +24 V ile I_OUT arasına".
- J2 klemensinde yalnız I_OUT, V_OUT ve COM var; **+24 V ucu yok.**
- Gerilim çıkışı (V_OUT) COM'a göre kaynak gibi çalışıyor. İki çıkışın referansı farklı.

**Ne anlama geliyor? [Ç]**

- **Yaygın alıcılarla çalışmayabilir.** Panel göstergeleri, başka PLC'lerin analog girişleri ve sürücülerin 4–20 mA girişleri genellikle akımın çıkıştan verilip COM'dan dönmesini bekler; şöntün bir ucu kendi GND'lerine bağlıdır. Akım çeken çıkışla bunları sürmek için alıcının yüzer ya da izole olması gerekir.
- **Kullanıcı +24 V'u başka bir klemensten almak zorunda;** kablolama hatasına açık.
- **Yük sınırı:** 20,4 V beslemede (20,4 − 2,5 − ≈ 0,5) / 20,8 mA ≈ 800 Ω.
- **Kablo kopma algılama yok;** hat koparsa çıkış sessizce sıfır akımda kalıyor.

| Seçenek | Devre değişikliği | Not |
|---|---|---|
| **a) Akım çeken çıkışla devam** | Klemense sigortalı +24 V ucu ve kullanım notu | En az değişiklik; alıcı uyumu kısıtlı. |
| **b) Yüksek tarafta akım veren çıkış** | 24 V tarafında algılama direnci + op-amp + P-MOSFET/PNP | Ticari PLC'lerde yaygın yapı [Ç]. Yeniden simülasyon gerekir. |
| **c) Howland akım pompası** | LM358 ile, yük COM'a bağlı | Uyum gerilimi 15 V ile sınırlı (≈ 500–600 Ω); direnç eşleşmesine duyarlı. |
| **d) Hazır V/I dönüştürücü entegre** | Ör. XTR111 sınıfı | Türkiye stoğu doğrulanmadı [E]. |

### 5.4 RS-485 tasarımları ve RS-232

| Özellik | `Haberlesme` (MAX3485E) | `FX3U RS485-RS232` (MAX485) |
|---|---|---|
| Kaynak | Rapor + LTspice + test rehberi 09 [D] | FX3U klon şemasından yalnız BOM; rapor, LTspice ve test yok [D] |
| Besleme | 3,3 V | 5 V |
| MCU'ya bağlantı | Doğrudan | RO 5 V seviyesinde; MCU pini FT olmalı [D] |
| ESD | ±15 kV (çipte) [D] | Belirtilmemiş [E] |
| TVS | SM712 (−7,5 / +13,3 V) | SMAJ12CA × 2 (aslı SMAJ6.8CA) [D] |
| Seri koruma | 2 × 350 mA PTC | 2 × 10 Ω [D] |
| Bias | 560 Ω, 5 V'a ve GND'ye (jumper) | 4,7 kΩ [D] |
| Sonlandırma | 120 Ω, jumper ile | 120 Ω, "NC" [D] |
| Klemens | 3,81 mm (24 V fişi takılamaz) | CON7 (GND, DAC ve Y5 ile ortak) [D] |
| Maliyet | ≈ 93 TL | 49,23 TL [D] |

**Hesapla bulunan farklar [Ç]:**

- **FX3U bias'ı yetersiz.** 120 Ω sonlandırmayla boşta fark gerilimi ≈ 63 mV; alıcı eşiği ±200 mV. Hat boştayken UART sahte bayt okuyabilir.
- **Haberleşme bias'ı yeterli ama payı dar.** Tek sonlandırmayla ≈ 0,48 V (test 09'un beklediği 0,45–0,50 V ile uyumlu), iki uç sonlandırılırsa ≈ 0,25 V. Bias 3,3 V'a alınırsa ≈ 0,17 V olur ve eşiğin altında kalır; 5 V korunmalı ya da dirençler küçültülmeli.
- **SMAJ12CA çipi tam koruyamayabilir.** Kenetleme ≈ 19–20 V, bacak sınırı +12,5 V. Simetrik olduğu için −7 V alt sınırına da uygun değil.
- **Hiçbiri 24 V hata bağlantısına dayanmıyor.** FX3U'nun CON7 klemensi 24 V'luk uçlarla ortak, riski daha yüksek.
- **T1 simülasyonu LTC2862-1 modeliyle koşmuş** (dosya notu [D]). Sonuç korumayı değil, yalnız veri iletimini gösterir.

**Önerim:** MAX3485E tasarımı nihai olsun; FX3U BOM'u referans olarak kalsın.

**RS-232:**

- [D] Gereksinim "Mini USB / RS-232"; ekip USB'yi (CH340G) seçti.
- [D] FX3U referans devresi: MAX3232CSE + 5 × 100 nF + 10 µF + SMAJ18CA + 100 Ω + LED'ler + DB9, 49,42 TL. Erkek 90° DB9 tükenmiş.
- [D] FX3U'da bu blok "串口下载模块" (seri yükleme modülü); yani RS-232 orada programlama portu.
- [Ç] STM32F103'ün ROM bootloader'ı yalnız USART1'i dinliyor. Ayrı bir USART'a konan RS-232 program yüklemede kullanılamaz, yalnız haberleşmeye yarar. Programlama için de isteniyorsa USART1 jumper ya da analog anahtarla paylaştırılmalı.

| Seçenek | Maliyet | Not |
|---|---|---|
| 1. RS-232 yok | 0 | Gereksinim USB ile karşılanmış sayılır. |
| 2. Ayrı USART'ta RS-232 (USART2 veya UART4/5 [Ç]) | ≈ 50 TL | Yalnız haberleşme; pin planına eklenmeli. |
| 3. USART1'i USB ve RS-232 jumper ile paylaşır | ≈ 50 TL + jumper | İkisi de programlama portu olur. |

## 6. Eksik veri listesi (sorulmalı veya ölçülmeli)

1. Birleşik MCU pin planı (ADC, DAC, timer/HSC, EXTI/FAULT, USART, SPI, GPIO).
2. Tüm PLC'nin 3,3 V / 5 V / 15 V / 24 V akım bütçesi (MCU dahil).
3. İzolasyon mimarisi ve GND ayrımı.
4. Saha çıkış beslemesinin yolu ve sigortalanması.
5. Röle COM gruplaması, PCB yalıtım mesafeleri ve klemens listesi (Dijital IO BOM'larında klemens yok).
6. PT100 doğruluk hedefi, uyarma akımı ve ADC referans bağlantısı.
7. Analog akım çıkışının sürebileceği en yüksek yük ve çıkış tipi (çeken/veren).
8. "Güç transistörü" isteğinin tam içeriği.
9. Transistör çıkış kapanma süresinin iki sürüm arasındaki farkının nedeni (0,5–0,6 ms ile 21–33 µs).
10. IRF9Z24N'nin kısa devredeki anlık termal empedans ve SOA kontrolü (veri sayfasından).
11. Raporların eksik bölümleri (Bölüm 2.3).
