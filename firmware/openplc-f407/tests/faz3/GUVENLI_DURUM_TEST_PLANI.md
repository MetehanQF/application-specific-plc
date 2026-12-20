# WBS 1.8.7 – Açılış ve Güvenli Durum: Fiziksel Test Planı (STM32F407 Discovery V1)

> **Onayınız olmadan hiçbir adım uygulanmaz.** Karta yükleme, reset ve güç kesme adımlarını siz onayladıktan sonra yapacağız.
> Arıza enjeksiyonu (fault injection) ve watchdog bu planın **kapsamı dışında** (WBS 1.8.18).
> Yalnızca kart üstü LED'ler ve 3,3 V'luk düşük gerilim sinyaller kullanılır; endüstriyel yük bağlanmaz.

---

## 1. Hangi proje, neden?

**F3_C_Stres bu testler için uygun değil:** Çıkışlarından üçü (PD12–PD14) mantık gereği hep LOW, PD15 yalnızca butonu izliyor. Açılışta yanan bir çıkış, çalıştığını gösteren bir flaşör ve görünür bir sayaç durumu yok. Bu yüzden ayrı bir test projesi hazırlandı.

**Proje:** `FAZ3_Testler\projeler\F3_S_GuvenliDurum`
**Kart:** `STM32F407 Discovery Timing (SWD)`. PE10 tarama işareti, ilk taramanın zamanını osiloskopta gösterir.
**Derleme:** 27 224 B Flash, 2 988 B RAM. Program MD5: `488462974bebd34e5c7ab485dd87db53`.

| Çıkış | Pin (konnektör) | Ladder | Beklenen | Testteki rolü |
|---|---|---|---|---|
| %QX0.0 yeşil | PD12 (P1-44) | TON(PA0, 2 s) | Buton 2 s basılı tutulmadıkça **LOW** | **Glitch nöbetçisi** |
| %QX0.1 turuncu | PD13 (P1-45) | NOT PA0 | **İlk taramada HIGH** | Firmware'in çıkışları devraldığı an |
| %QX0.2 kırmızı | PD14 (P1-46) | CTU(PA0, PV=3) | 3. basışta HIGH | Sayaç sıfırlanması |
| %QX0.3 mavi | PD15 (P1-47) | 1 Hz flaşör | Yanıp söner | RUN göstergesi |
| %QX0.4 (LED yok) | PD11 (P1-43) | Hep FALSE | Firmware **LOW sürer** | Yüksek empedans (yüzer) penceresinin ölçümü |
| İşaret | PE10 (P1-28) | – | Her taramada kısa darbe | **İlk tarama anı** |
| Referans | NRST (P1-6) | – | RESET basılıyken LOW | Reset başlangıç ve bitişi |
| Referans | 3V (P2-5) | – | Güç gelince yükselir | Güç verme anı |
| Toprak | GND (P1-1, P1-2, P1-49, P1-50) | – | – | Prob toprağı |

Pin numaraları ST UM1472 Tablo 5'ten alınmıştır. Kartın üzerindeki yazıyla doğrulayın. PD11 ve PE10 "Free I/O" olarak işaretlidir.

Bilgisayardaki doğrulama: normal açılış ve butona basılıyken açılış senaryoları 21/21 kontrolle geçti; proje editörde açılıyor ve kaydediliyor.

---

## 2. Yükleme ve V1'e geri dönüş

1. **Şu an kartta ne var?** Son yüklemeyi siz yaptınız. Proje adını yazarsanız kayda geçiririm.
2. **F3_S'yi yükleme (onayınızla):**
   - Editörden **Build & Upload**, ya da editörde kayıt sorunu olursa CLI ile.
   - Normal yükleme yapılır; yalnızca gereken Flash sektörleri silinir.
   - Doğrulama: COM8 üzerinden MD5 `488462974bebd34e5c7ab485dd87db53` olmalı.
3. **Testlerden sonra V1'e dönüş (doğrulandı, hazır):**
   - Dosya: `Version 1\05_Firmware\Baremetal.ino.bin`, SHA-256 `70843d83…992080`.
   - Araç: STM32CubeProgrammer CLI kurulu.
   ```powershell
   & "C:\Program Files\STMicroelectronics\STM32Cube\STM32CubeProgrammer\bin\STM32_Programmer_CLI.exe" `
     -c port=SWD mode=UR -w "$HOME\Desktop\OpenPLC-F407-Surumler\Version 1\05_Firmware\Baremetal.ino.bin" 0x08000000 -v -rst
   ```

---

## 3. Osiloskop hazırlığı (Hantek DSO2D10)

1. **Dahili sinyal üretecini kapatın.** FAZ 3 ekranlarında `G: 4 MHz, 0,57 Vpp` açık görünüyordu.
2. **Prob ayarı:** İki probu da 10x yapın ve osiloskobun kalibrasyon kare dalgasıyla kompanze edin; köşeler düz olmalı. F3_C görüntüsündeki aşma ve sarkma bunu gösteriyordu.
3. **Kanal ayarları:** CH1 ve CH2'de DC kuplaj, prob oranı 10x, **2 V/div**, bant sınırlaması **20 MHz açık**.
4. **Toprak:** Kısa toprak yayı veya en kısa toprak kablosunu kartın GND pinine bağlayın.
5. **Tetik:** Edge, Rising, seviye **1,5 V**, mod **Single**. Tetik noktasını ekranın soluna (%10) alın.
6. **Bellek:** En büyük derinlik (4 Mpt).

### Kısa açılış glitch'i nasıl yakalanır?
- **Neyi izleyeceğiz:** Açılışta LOW kalması gereken bir çıkışı (**PD12**) kendisi tetik kaynağı olarak izleriz. Böylece ekran çözünürlüğünden bağımsız olarak, eşiği geçen her yükselme tetik üretir.
- **Yöntem:** CH1 = PD12, tetik CH1 Rising 1,5 V, **Single** ile kurun. Sonra işlemi yapın (güç verme veya reset).
  - **Tetik oluşmazsa:** PD12 hiç 1,5 V'u geçmemiştir → GEÇTİ.
  - **Tetik oluşursa:** Ekranı kaydedin → KALDI.
- **Kısa darbeler için ek yöntem:** "Pulse" tetik, pozitif darbe, genişlik **< 1 ms**, aynı seviye. Böylece yalnızca kısa darbeler yakalanır.
- **Algılama sınırı:** Cihaza bağlıdır. Yaklaşık onlarca ns'den kısa darbeler kaçabilir; sonuç "≥ ~50 ns glitch görülmedi" diye yazılmalı.

### Reset durumu ile firmware'in sürdüğü durumu ayırt etme
- **Zaman çizelgesi:**
  1. NRST LOW: MCU resette, **tüm GPIO'lar giriş, yüzer** (RM0090, reset durumu).
  2. NRST yükselir: başlangıç kodu ve saat ayarı.
  3. `setup()` → `hardwareInit()`: çıkışlar push-pull ve **LOW sürülür**.
  4. İlk tarama (**ilk PE10 darbesi**): Ladder mantığı devreye girer; PD13 HIGH olur.
- **LED pinlerinde sorun:** PD12–PD15'te LED ve direnç toprağa bağlı. Pin yüzerken de 0 V görünür, yani **LED pininde 0 V görmek, pinin firmware tarafından LOW sürüldüğünü kanıtlamaz.**
- **Bu yüzden G-7 testi:** PD11'e 3V'a giden **100 kΩ** bir direnç takılır. Pin yüzerken direnç onu **HIGH**'a çeker; firmware LOW sürmeye başlayınca düşer. Bu düşüş anı "korumasız pencerenin" sonunu verir. Bu, aktif-HIGH bir sürücü girişinde pull-up olsaydı çıkışın açılışta **açık** görüneceğini gösterir.
- **Sonuç:** Yazılımda LOW, nihai PLC donanımı için güvenli durumun kanıtı değildir. Sürücü girişlerinde **pull-down** ve gerekirse bir "enable" hattı gerekir.

---

## 4. Testler

Her test öncesinde bütün kablolar güç kapalıyken takılır. Ölçüm uçları yalnızca listelenen pinlere bağlanır.

### G-1 Normal güç verme
- **Bağlantı:** CH2 = **3V (P2-5)**, CH1 = **PD12**. Tetik CH2 Rising 1,5 V, Single, **20 ms/div**.
- **Adımlar:** USB çıkarılı, 5 s bekleyin → Single'ı kurun → USB'yi takın.
- **Kaydedin:** Ekran görüntüsü; PD12 hiç yükseldi mi?
- **Tekrar:** CH1 = **PD13**: 3V yükselişinden PD13 yükselişine kadar geçen süre (t_güç→ilk_çıkış). CH1 = **PE10**: ilk darbenin zamanı.
- **Beklenen:** PD12 tüm kayıt boyunca LOW; PD13 tek ve temiz bir yükselişle HIGH olur, öncesinde darbe yok; PD13'ün yükselişi ilk PE10 darbesiyle aynı taramada.
- **GEÇTİ:** PD12'de 1,5 V'u geçen bir şey yok **ve** PD13 ilk taramadan önce yükselmiyor. **KALDI:** aksi.

### G-2 Donanım RESET düğmesi (siyah, B2)
- **Bağlantı:** CH2 = **NRST (P1-6)**, tetik CH2 **Rising** 1,5 V (reset bırakılınca), **10 ms/div**.
- **Ölçümler (her biri ayrı Single):**
  1. CH1 = PD12: glitch var mı?
  2. CH1 = PD13: NRST yükselişi → PD13 yükselişi (t_reset→ilk_çıkış).
  3. CH1 = PE10: NRST yükselişi → ilk PE10 darbesi (t_reset→ilk_tarama).
- **Ek gözlem:** RESET'i 2 s basılı tutun: tüm LED'ler sönük kalmalı. Turuncu LED, reset bırakılınca yanmalı.
- **GEÇTİ:** PD12'de darbe yok; PD13, ilk PE10 darbesinden önce yükselmiyor; t değerleri kaydedildi.

### G-3 On ardışık reset
- **Bağlantı:** CH1 = **PD12**, tetik **CH1** Rising 1,5 V, mod **Normal** (veya her resetten önce Single'ı yeniden kurun).
- **Adımlar:** RESET'e yaklaşık 1 s arayla **10 kez** basın. Ardından CH1 = **PD14** ile tekrarlayın (PD14 de açılışta LOW olmalı).
- **GEÇTİ:** 10 resette osiloskop hiç tetiklenmez; son resetten sonra mavi flaşör çalışır ve takılı kalan LED yoktur. **KALDI:** tek bir tetik bile.

### G-4 USER butonu basılıyken açılış
- **Bağlantı:** CH1 = **PD12**, CH2 = **NRST**, tetik CH2 Rising, **500 ms/div**.
- **Adımlar:** Butonu basılı tutun → RESET'e basıp bırakın → butonu 3 s daha tutun → bırakın.
- **Beklenen:**
  - Turuncu (PD13) basılıyken **sönük**.
  - Yeşil (PD12), resetten yaklaşık **2,00 s** sonra yanar (osiloskopla t ölçün; beklenen 2,00 s + açılış süresi ± 1 tarama).
  - Bırakınca yeşil söner, turuncu yanar.
- **Sayaç gözlemi:** Bıraktıktan sonra butona basarak kırmızının kaçıncı basışta yandığını sayın. **Beklenen: 2** (açılışta basılı buton ilk taramada R_TRIG kenarı olarak sayılır; IEC'ye uygun). Normal açılışta beklenen 3.
- **GEÇTİ:** Yeşilin gecikmesi 2 s ± 0,1 s; kırmızı 2. basışta yanıyor.

### G-5 PLC STOP
- **Bağlantı:** CH1 = **PD13**, tetik CH1 **Falling**, 10 ms/div; CH2 = **PE10**.
- **Adımlar:** Editörde projeyi açın → COM8 ile debug'a bağlanın → üst menüdeki **Start/Stop** ile PLC'yi **durdurun**.
- **Beklenen (kaynak koddan):** STOP'ta tüm çıkışlar her taramada sıfırlanır.
  - Turuncu ve mavi en geç 1 tarama (≈20 ms) içinde söner, flaşör durur.
  - **PE10 darbeleri sürer**: runtime taramaya devam eder ama programı çalıştırmaz.
  - Butona basmak hiçbir LED'i yakmaz.
- **Sonra Start:** Turuncu yanar; flaşör baştan başlar; kırmızı için yeniden **3** basış gerekir (program yeniden başlatılır).
- **GEÇTİ:** Yukarıdakilerin hepsi. **Not:** Start/Stop editörde mevcut ama bu kartta henüz denenmedi. "Desteklenmiyor" mesajı çıkarsa bu bir bulgu olarak kaydedilir.

### G-6 Zamanlayıcı ve sayaç durumu (reset ve güç kesilmesi sonrası)
- **Adımlar:**
  1. 3 basışla kırmızıyı yakın. Butonu 2 s tutup yeşili yakın, bırakın.
  2. RESET'e basın.
  3. Sonra aynısını USB'yi çekip takarak yapın.
- **Beklenen:** Her iki durumda da kırmızı sönük başlar (CV = 0) ve yine **3** basış gerekir; yeşil sönük başlar ve TON baştan sayar. Kalıcı (retain) değer yok.
- **GEÇTİ:** Önceki durum hiçbir şekilde geri gelmiyor.

### G-7 (İsteğe bağlı) Yüksek empedans penceresinin ölçümü (PD11 + 100 kΩ)
- **Gerekli:** Bir adet 100 kΩ direnç (1/4 W). Güç kapalıyken **PD11 (P1-43) ile 3V (P2-5)** arasına takın. **5V kullanmayın.** Akım ≈ 33 µA.
- **Bağlantı:** CH1 = **PD11**, CH2 = **NRST**, tetik CH2 Rising, **10 ms/div**.
- **Adımlar:** RESET'e basıp bırakın; sonra aynı ölçümü güç vererek yapın (tetik CH2 = 3V).
- **Beklenen:** PD11, reset sırasında ve `hardwareInit()`'e kadar **HIGH** (direnç yüzen pini yukarı çeker); firmware çıkışı LOW sürünce **düşer**.
- **Kaydedin:** NRST yükselişinden PD11 düşüşüne kadar geçen süre = **korumasız pencere (t_hiZ)**.
- **Yorum:** Bu pencerede firmware'in çıkışlar üzerinde kontrolü yoktur. Sonuç güvenli durum gereksinimlerine girdi olarak kullanılır; bir arıza değildir.

---

## 5. Kayıt tablosu

| Test | Ölçüm | Değer | Ekran görüntüsü | GEÇTİ/KALDI |
|---|---|---|---|---|
| G-1 | PD12 glitch (güç verme) | var / yok | | |
| G-1 | t(3V → PD13) | ms | | |
| G-1 | t(3V → ilk PE10) | ms | | |
| G-2 | PD12 glitch (RESET) | var / yok | | |
| G-2 | t(NRST↑ → PD13↑) | ms | | |
| G-2 | t(NRST↑ → ilk PE10) | ms | | |
| G-3 | 10 resette PD12 tetik sayısı | | | |
| G-3 | 10 resette PD14 tetik sayısı | | | |
| G-4 | t(NRST↑ → PD12↑), buton basılı | s | | |
| G-4 | Kırmızı kaçıncı basışta yandı | | – | |
| G-5 | STOP: LED'ler söndü mü / PE10 sürdü mü | | | |
| G-5 | START sonrası kırmızı için basış sayısı | | – | |
| G-6 | Reset sonrası durum geri geldi mi | evet / hayır | – | |
| G-6 | Güç kesilmesi sonrası | evet / hayır | – | |
| G-7 | t_hiZ (RESET) | ms | | |
| G-7 | t_hiZ (güç verme) | ms | | |

Ekran görüntülerini `Test Sonuçları\F3_GuvenliDurum\` altına, test adıyla kaydedin (ör. `G2_NRST_PD13.bmp`).

---

## 6. Kapsam dışı ve sınırlar

- **Watchdog, HardFault işleyicisi ve arıza enjeksiyonu:** WBS 1.8.18, ayrı iş.
- **LED pininde 0 V görmek:** Endüstriyel çıkış katının güvenli olduğu anlamına gelmez (bkz. G-7).
- **Osiloskobun algılama sınırı:** "Glitch görülmedi" sonucu bu sınırla birlikte raporlanır.
- **Timing paketi:** Ölçüm amaçlı ayrı bir pakettir. Çalışan F407 paketi ve V1 firmware'i değiştirilmez.
