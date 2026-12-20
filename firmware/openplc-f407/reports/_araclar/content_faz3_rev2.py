F = r'C:\Users\meteh\Desktop\OpenPLC-F407-Surumler\Raporlar\sekiller' + '\\'

FOOTER_TEXT = 'WBS 1.8.10 / 1.8.7 — FAZ 3 Haftalık İlerleme Raporu, rev. 3 (12.11.2026)'
W2 = [2300, 6729]

CONTENT = [
    ('ana', 'Haftalık İlerleme Raporu — STM32F407 OpenPLC: Tarama Çevrimi, Bellek Kullanımı ve Güvenli Durum Hazırlığı (FAZ 3)'),
    ('alt', 'Application-Specific Programmable Logic Controller (PLC) — Bitirme Projesi'),
    ('bilgi', [
        'WBS 1.8.10 — Deterministik tarama çevrimi doğrulaması; WBS 1.8.7 — Açılış, başlangıç ve güvenli durum',
        'Metehan Öztürk | 06.11.2026 – 12.11.2026 (dönem teyit edilecek) | rapor tarihi: 12.11.2026',
        'Haftalık ilerleme raporu, rev. 3 | 1.8.10 kısmen doğrulandı; 1.8.7 hazırlık aşamasında',
    ]),
    ('bosluk', ''),

    # ------------------------------------------------------------------
    ('bolum', 'Yönetici özeti'),
    ('metin', 'Bu hafta STM32F407 Discovery prototipi üzerinde çalışan OpenPLC Ladder runtime’ının tarama süresi, '
              'bellek kullanımı ve açılış davranışı incelendi. Karmaşıklığı artan üç test programı (1, 11 ve 244 rung) '
              'derlendi, karta yüklendi ve yürütme süreleri iki bağımsız yöntemle (osiloskop ve firmware içi DWT '
              'sayacı) ölçüldü. Güvenli durum testleri için ayrı bir test projesi hazırlandı; fiziksel güvenli durum '
              'testleri henüz yapılmadı.'),
    ('vurgu', '**Ana bulgu:** 244 rung’luk stres programı (F3_C) yaklaşık **64,1 KB Flash** (tam Flash imajı; 1 MiB’ın %6,12’si) ve '
              'yaklaşık **14,2 KB statik RAM** (128 KiB RAM bölgesinin %10,81’i) kullanmakta, PE10 ile işaretlenen '
              'tarama bölümünü yaklaşık **379 µs**’de yürütmektedir. Bu, yapılandırılan 20 ms tarama aralığının '
              'yaklaşık **%1,9**’udur. Sonuç yalnızca test edilen üç program için geçerlidir; azami PLC program '
              'kapasitesini, tüm fonksiyon bloğu kombinasyonlarını veya endüstriyel güvenlik doğrulamasını kanıtlamaz.'),
    ('madde', '**Ölçüldü:** DWT ve osiloskop yürütme süreleri ±0,5 µs içinde uyumlu (7,02 / 27,48 / 378,8 µs). '
              'Debug bağlı değilken F3_A tarama aralığı 1002 ölçümde 19,94–20,02 ms (ortalama 19,96 ms).'),
    ('madde', '**Doğrulanmadı:** Debug bağlıyken görülen 25–47 ms’lik aralıkların nedeni (seri port bekleme hipotezi) '
              've otomatik ölçülen kısa “periyotlar” (40 µs, 800 ns); bir kısmı imkânsız, bir kısmı henüz ayırt '
              'edilemedi (Bölüm 6.1). Jitter sonucu olarak kullanılmamıştır.'),
    ('madde', '**Bu hafta tamamlanan / kalan:** 1.8.10 için ölçüm altyapısı, üç program ve yürütme süresi/bellek '
              'ölçümleri tamamlandı; aralık istatistiği ve uzun süre testi kaldı (kısmen doğrulandı). 1.8.7 için test '
              'projesi, host testi ve test rehberi hazır; fiziksel testlerin tamamı kaldı. STM32F407 prototipi '
              'işlevseldir; nihai hedef STM32F103VCT6’ya port henüz yapılmamıştır.'),

    # ------------------------------------------------------------------
    ('bolum', '1. Haftanın kapsamı ve kanıt türleri'),
    ('metin', 'Bu haftanın hedefi, mevcut mimariyi değiştirmeden runtime’ın zamanlama ve bellek davranışını ölçmek '
              '(WBS 1.8.10) ve açılış/güvenli durum testlerini hazırlamaktır (WBS 1.8.7). Çalışan F407 kart paketine '
              've Version 1 firmware’ine dokunulmamış; ölçümler ayrı bir “STM32F407 Discovery Timing” test paketiyle '
              'yapılmıştır. Rapordaki her sonuç aşağıdaki kanıt türlerinden biriyle etiketlenmiştir.'),
    ('tablo_aciklama', 'Tablo 1. Raporda kullanılan kanıt türleri.'),
    ('tablo', (['Kanıt türü', 'Anlamı ve bu haftaki örnek'], [
        ['Fiziksel ölçüm', 'Kartta osiloskopla ölçülen değer (PE10 darbe genişliği, debug bağlı değilken periyot).'],
        ['Firmware içi ölçüm', 'Kartta çalışan DWT çevrim sayacıyla ölçülüp debug ekranından okunan değer.'],
        ['Derleme çıktısı', 'arduino-cli derleme günlüğü ve ELF bölüm boyutları (arm-none-eabi-size -A).'],
        ['Otomatik test', 'Firmware C++ kodunun bilgisayarda sahte G/Ç ile çalıştırılması (F3_S: 21/21 kontrol).'],
        ['Kaynak kod analizi', 'Davranışın koddan çıkarılması (zamanlayıcı, seri port gönderimi, açılış sırası).'],
        ['Hipotez / açık konu', 'Gözlemle uyumlu ama kanıtlanmamış açıklama; doğrulama adımları Bölüm 6 ve 9’da.'],
    ], W2)),

    # ------------------------------------------------------------------
    ('bolum', '2. Sistem mimarisi ve önceden çalışan işlevler'),
    ('metin', 'Ladder programları OpenPLC Editor’de hazırlanır; editör programı IEC Structured Text’e, STruC++ '
              'derleyicisi C++’a çevirir. Bu kod, Baremetal runtime ve F407 HAL ile birlikte arduino-cli/GCC tarafından '
              'firmware’e derlenip SWD ile karta yüklenir. Kartta ayrı bir yorumlayıcı yoktur: firmware her 20 ms’de '
              'girişleri okur, Ladder programını çalıştırır, çıkışları yazar ve kalan sürede Modbus/debug isteklerine '
              'yanıt verir (Şekil 1).'),
    ('resim', (F + 'f3r_fig1_mimari.png', 13.8)),
    ('aciklama', 'Şekil 1. Derleme hattı ve kart üzerindeki tarama döngüsü. Turuncu kesikli alan, PE10 darbesi ve DWT ile '
                 'ölçülen bölümü gösterir; tarama dışı servis süresi bu ölçüme dahil değildir.'),
    ('metin', '**Önceden tamamlanmış temel (bu haftanın işi değildir):** FAZ 1–2 raporunda dijital G/Ç HAL’i, PLC '
              'bellek eşlemesi, Ladder → firmware entegrasyonu ve IEC zamanlayıcı/sayaç blokları host testleri ile '
              'doğrulanmış; zamanlayıcı ve sayaç testleri kartta fiziksel olarak geçmiştir. Önceki raporda yer alan '
              'STM32F103VCT6 boyut karşılaştırması, genel F103VCTx varyantıyla yapılmış **ön derleme (compile-only) '
              'karşılaştırmasıdır**; F103VCT6 için kart paketi, HAL ve firmware portu henüz yapılmamıştır.'),

    # ------------------------------------------------------------------
    ('bolum', '3. Ölçüm yöntemi ve test programları'),
    ('metin', '**PE10 zaman işareti:** Timing paketinin HAL’i her taramada girişler okunurken PE10 pinini HIGH, çıkışlar '
              'yazıldıktan sonra LOW yapar. Böylece osiloskopta görülen darbe genişliği “giriş okuma → program → çıkış '
              'yazma” süresine, ardışık iki yükselen kenar arası ise tarama aralığına karşılık gelir. PE10, UM1472 '
              'Tablo 5’te “Free I/O” olarak listelenen P1 konnektörü pin 28’dir [K1].'),
    ('metin', '**DWT CYCCNT:** Aynı bölüm Cortex-M4 DWT çevrim sayacıyla (168 MHz, ≈6 ns çözünürlük) firmware içinde de '
              'ölçülür ve ortalama değer debug ekranından okunur [K2]. İki yöntem birbirinden bağımsız olduğundan '
              'uyumları ölçümün güvenilirliğini destekler. Osiloskop: Hantek DSO2D10, CH1, DC kuplaj, 2 V/div, '
              'yükselen kenar tetik 1,52 V. Debug bağlantısı: USART2 (PA2/PA3) → USB-UART, 115 200 baud, Modbus RTU.'),
    ('tablo_aciklama', 'Tablo 2. FAZ 3 test programları ve derleme sonuçları (hedef: STM32F407 Discovery Timing, T#20ms).'),
    ('tablo', (['Program', 'Rung', 'İçerik', 'Flash imajı (B) [arduino-cli]', 'Statik RAM (B)', 'Amaç'], [
        ['F3_A_Minimal', '1', '1 kontak, 1 bobin', '26 012 [25 584]', '2 516', 'Taban maliyet'],
        ['F3_B_Orta', '11', '7 fonksiyon bloğu', '30 140 [29 708]', '3 296', 'Küçük uygulama'],
        ['F3_C_Stres', '244', '120 FB (60 TON + 60 CTU)', '64 128 [63 696]', '14 168', 'Yoğun FB yükü'],
        ['F3_S_GuvenliDurum', '–', 'TON, CTU, NOT, flaşör', '27 656 [27 224]', '2 988', 'Güvenli durum'],
    ], [1900, 650, 2400, 1650, 1000, 1429])),

    # ------------------------------------------------------------------
    ('bolum', '4. Bellek kullanımı: Flash ve statik RAM'),
    ('metin', '**Birimler:** 1 KB = 1000 B, 1 KiB = 1024 B, 1 MiB = 1 048 576 B. Yüzdeler doğrudan bayt '
              'değerlerinden hesaplanmıştır.'),
    ('metin', '**Payda seçimi (derleme ayarlarından doğrulandı):** Flash yüzdesi linker’ın FLASH bölgesine '
              '(LD_MAX_SIZE = 1 048 576 B = 1 MiB) göre hesaplanmıştır. RAM için STM32F407VG’nin toplam fiziksel '
              'SRAM’i (192 KiB) **kullanılmamıştır**: linker betiğinde statik değişkenlerin (.data, .bss) yerleştiği '
              'RAM bölgesi 0x2000 0000 adresinden başlayan 128 KiB’tır (LD_MAX_DATA_SIZE = 131 072 B; SRAM1 + SRAM2). '
              '64 KiB’lık CCMRAM ayrı bir bölgedir ve bu yüzdelere dahil değildir [K3, K5].'),
    ('metin', '**Flash değeri (ELF ile doğrulandı):** arduino-cli’nin “Sketch uses” değeri yalnızca .text + .rodata + '
              '.data’yı sayar; vektör tablosu (392 B), .ARM.exidx (8 B) ve .init/.fini_array (28–32 B) dışarıda kalır. '
              'Bu yüzden grafikte karta yazılan tam Flash imajı (.bin = ELF FLASH bölümleri toplamı, günlükten 428–432 B '
              'büyük) kullanılmıştır. Statik RAM (.data + .bss + .noinit) ELF ile birebir uyumludur.'),
    ('resim', (F + 'f3r_fig2_flash.png', 12.6)),
    ('aciklama', 'Şekil 2. Tam Flash imajı (.bin; ELF FLASH bölümlerinin toplamı). Yüzdeler 1 MiB’a göredir.'),
    ('resim', (F + 'f3r_fig3_ram.png', 12.6)),
    ('aciklama', 'Şekil 3. Statik RAM kullanımı (derleme çıktısı: .data + .bss + .noinit). Yüzdeler linker RAM bölgesine '
                 '(128 KiB) göredir; ölçülmüş yığın (stack) ve heap tepe kullanımı değildir.'),
    ('metin', '**Yorum:** Statik RAM değeri, derleme anında ayrılan global değişkenleri ve fonksiyon bloğu örneklerini '
              'gösterir; **ölçülmüş tepe yığın (stack) ve heap kullanımını içermez** (linker’daki 1 KiB / 512 B asgari '
              'yığın/heap yalnızca derleme kontrolüdür). F3_C’de statik RAM’in 5,6 kat artması, 120 FB örneğinin durum '
              'değişkenlerini statik bellekte tutmasıyla uyumludur (çıkarım; FB başına bayt ölçülmedi).'),

    # ------------------------------------------------------------------
    ('bolum', '5. Yürütme süresi ve Ladder karmaşıklığı'),
    ('metin', 'Üç programda PE10 darbe genişliği ile DWT ortalaması birbirine ±0,5 µs içinde uymaktadır (Tablo 3). '
              'Şekil 4 bu süreleri bellek grafiklerinden ayrı bir µs ölçeğinde ve 20 000 µs’lik tarama bütçesine göre '
              'gösterir.'),
    ('tablo_aciklama', 'Tablo 3. Yürütme süresi ölçümleri (fiziksel ölçüm + firmware içi ölçüm).'),
    ('tablo', (['Program', 'Rung', 'DWT ortalama', 'Osiloskop PE10 +Width', '20 ms bütçe kullanımı'], [
        ['F3_A Minimal', '1', '7 µs', '7,02 µs', '%0,035'],
        ['F3_B Orta', '11', '27 µs', '27,48 µs', '%0,137'],
        ['F3_C Stres', '244', '379 µs', '378,8 µs', '%1,894'],
    ], [2200, 900, 1700, 2229, 2000])),
    ('resim', (F + 'f3r_fig4_yurutme.png', 13.6)),
    ('aciklama', 'Şekil 4. PE10 ile işaretli bölümün yürütme süresi (µs) ve en ağır programın 20 ms bütçe içindeki payı.'),
    ('resim', (F + 'f3r_fig5_darbe_genislikleri.png', 15.9)),
    ('aciklama', 'Şekil 5. Osiloskopta PE10 darbe genişlikleri (Hantek DSO2D10, +Width ölçümü): F3_A 7,02 µs, '
                 'F3_B 27,48 µs, F3_C 378,8 µs. Zaman ekseni ölçekleri farklıdır (2, 10 ve 100 µs/div).'),
    ('altbolum', '5.1 Karmaşıklığa göre büyüme'),
    ('tablo_aciklama', 'Tablo 4. Programlar arası büyüme oranları (oran ×, değişim %). Süre olarak osiloskop değerleri kullanılmıştır.'),
    ('tablo', (['Büyüklük', 'A → B', 'B → C', 'A → C', 'A → C mutlak artış'], [
        ['Rung sayısı', '×11,0', '×22,2', '×244', '+243 rung'],
        ['Flash (tam imaj)', '×1,16 (+%15,9)', '×2,13 (+%112,8)', '×2,47 (+%146,5)', '+38 116 B (+38,1 KB)'],
        ['Statik RAM', '×1,31 (+%31,0)', '×4,30 (+%329,9)', '×5,63 (+%463,1)', '+11 652 B (+11,7 KB)'],
        ['Yürütme süresi', '×3,91 (+%291,5)', '×13,78 (+%1 278,5)', '×53,96 (+%5 296)', '+371,8 µs'],
    ], [1700, 1750, 1800, 1850, 1929])),
    ('metin', '**Gözlem:** Üç büyüklüğün hiçbiri rung sayısıyla orantılı artmamaktadır. Flash’ta 1 rung’luk programın '
              'bile 26,0 KB tutması, Flash’ın büyük kısmının runtime, HAL ve Modbus/debug kodundan oluşan sabit bir '
              'tabandan geldiğini gösterir (çıkarım). Statik RAM ve yürütme süresi FB sayısıyla daha belirgin '
              'artmaktadır.'),
    ('metin', '**Sınır:** Programların işlem içerikleri farklı olduğundan (A: tek kontak, B: karışık FB, C: TON/CTU '
              'yoğun) rung başına ortalama süreden azami rung sayısı türetilmemiştir. Sonuçlar yalnızca test edilen '
              'üç programı temsil eder; farklı FB türleri (ör. aritmetik, karşılaştırma, string) farklı maliyet '
              'gösterebilir.'),

    # ------------------------------------------------------------------
    ('bolum', '6. Tarama aralığı ve zamanlama kararlılığı'),
    ('metin', 'Zamanlama ile ilgili beş farklı kavram ayrı tutulmalıdır; bunlar karıştırıldığında yanlış “jitter” '
              'sonuçları ortaya çıkar (Tablo 5).'),
    ('tablo_aciklama', 'Tablo 5. Zamanlama kavramları ve bu haftaki kanıt durumu.'),
    ('tablo', (['Kavram', 'Bu haftaki bulgu', 'Kanıt türü'], [
        ['1. Program yürütme süresi', '7,02 / 27,48 / 378,8 µs (PE10 darbe genişliği)', 'Fiziksel + firmware içi ölçüm'],
        ['2. Yapılandırılan tarama aralığı', 'T#20ms; kooperatif zamanlayıcı, micros() tabanlı', 'Proje ayarı + kaynak kod'],
        ['3. Gerçek aralık değişkenliği', 'F3_A, debug bağlı değil: ortalama 19,96 ms, min 19,94 ms, max 20,02 ms, 1002 ölçüm',
         'Fiziksel ölçüm (yalnız F3_A)'],
        ['4. Debug iletişim blokajı', 'Debug bağlıyken 25–47 ms’lik uzun aralıklar; seri port gönderiminde bekleme',
         'Hipotez (kaynak kod ile uyumlu)'],
        ['5. Ölçüm artefaktı', 'Darbe genişliğinden kısa otomatik değerler: F3_B 800 ns, F3_C 40 µs. F3_A/F3_B’deki 40 µs ayırt edilemedi', 'İmkânsız değerler geçersiz; diğerleri açık konu'],
    ], [2350, 4479, 2200])),
    ('resim', (F + 'f3r_fig6_periyot.png', 14.0)),
    ('aciklama', 'Şekil 6. (a) Debug bağlı değilken F3_A: 1002 periyotta 19,94–20,02 ms. (b) F3_B: imleçle ölçülen '
                 'aralık 20 ms iken osiloskobun otomatik istatistiği “Min 800 ns” göstermektedir.'),
    ('altbolum', '6.1 Kısa otomatik periyot değerlerinin değerlendirilmesi'),
    ('metin', 'Firmware’de PE10 tarama başına bir kez HIGH yapılır ve program bittikten sonra LOW’a döner (kaynak kod '
              'analizi). Bu nedenle iki tarama başlangıcı arasındaki süre, o programın darbe genişliğinden kısa olamaz. '
              '**Fiziksel olarak imkânsız (geçersiz):** F3_B’de 800 ns < 27,48 µs ve F3_C’de 40 µs < 378,8 µs. '
              '**Bu testle dışlanamayan:** F3_A’da (7,02 µs) ve F3_B’de (27,48 µs) görülen 40 µs. Zamanlayıcı geciken '
              'taramayı “last_run += 20 ms” ile art arda telafi ettiğinden, bir gecikmeden sonra iki tarama arası birkaç '
              'on µs’ye inebilir (kaynak kod analizi); bu değerler gerçek telafi taraması da, sahte kenar da olabilir.'),
    ('metin', '5,25–12,11 ms’lik otomatik ortalamalar istatistiğe çok sayıda kısa aralığın karıştığını gösterir; '
              'hangilerinin gerçek tarama olduğu bu verilerle ayrılamaz. Olası sahte kenar nedenleri (prob '
              'kompanzasyonu, uzun toprak kablosu, açık kalan 4 MHz üreteç) **hipotezdir**; ayrım st_int_min ile yapılacaktır.'),
    ('tablo_aciklama', 'Tablo 6. Debug bağlıyken veya durumu belirsizken alınan otomatik periyot ölçümleri (özet).'),
    ('tablo', (['Ölçüm', 'Avg', 'Min', 'Max', 'Sayı', 'Değerlendirme'], [
        ['F3_A, debug bağlı', '17,88 ms', '40 µs', '47,48 ms', '1002', 'Min ayırt edilemedi; Max: debug gecikmesi?'],
        ['F3_B, “debug kapalı” etiketli', '11,33 ms', '40 µs', '20,02 ms', '1004', 'Min ayırt edilemedi; Avg şüpheli'],
        ['F3_B, imleç ekranı', '11,23 ms', '800 ns', '20,02 ms', '893', 'Min < darbe: geçersiz'],
        ['F3_B, debug bağlı', '12,11 ms', '40 µs', '30,64 ms', '1017', 'Min ayırt edilemedi; Max: debug gecikmesi?'],
        ['F3_C, debug bağlı', '5,25 ms', '40 µs', '25,02 ms', '994', 'Min < darbe: geçersiz; Max: debug gecikmesi?'],
    ], [2300, 900, 850, 950, 650, 3379])),
    ('altbolum', '6.2 Debug bağlantısının etkisi (hipotez)'),
    ('metin', 'Debug açıkken editöre gönderilen her yanıt seri porttan gönderilir ve gönderim bitene kadar beklenir '
              '(flush). 115 200 baud’da bir bayt ≈87 µs sürdüğünden en büyük yanıt çerçevesi (272 B) ≈24 ms bekleme '
              'yaratabilir. Bu değer kaynak koddan ve baud hızından hesaplanan **teorik bir tahmindir; fiziksel olarak '
              'ölçülmemiştir**. Bu bekleme PE10 darbesinin dışında kalır; yürütme süresini değil '
              'tarama aralığını uzatır. Debug bağlıyken görülen 25,02–47,48 ms’lik en uzun değerler bu mekanizmayla '
              'uyumludur; sahte kenarlar aralığı kısaltabilir ama uzatamaz. Yine de neden-sonuç ilişkisi firmware içi '
              'aralık istatistiği (st_int_max, st_late) ile teyit edilene kadar **hipotez** olarak tutulmaktadır.'),
    ('metin', '**Açık konular:** Debug bağlı değilken ortalamanın 19,96 ms (−%0,2) çıkması açıklanmamıştır. F3_B ve '
              'F3_C için debug bağlı değilken geçerli periyot istatistiği yoktur.'),

    # ------------------------------------------------------------------
    ('bolum', '7. Açılış ve güvenli durum hazırlığı (WBS 1.8.7)'),
    ('metin', 'F3_C, açılışta görünür bir çıkış durumu üretmediği için güvenli durum testlerine uygun değildir. Bu '
              'nedenle ayrı bir **F3_S_GuvenliDurum** projesi hazırlanmıştır. Proje “STM32F407 Discovery Timing” '
              'hedefi için hatasız derlenmiş (Flash imajı 27 656 B, statik RAM 2 988 B; derleme günlüğü ve ELF ile doğrulandı), normal açılış ve butona basılı açılış '
              'senaryolarında bilgisayardaki 21/21 kontrolü geçmiş ve bir fiziksel test rehberi yazılmıştır. '
              '**Kart üzerinde henüz hiçbir güvenli durum testi yapılmamıştır.**'),
    ('metin', 'F3_S’de çıkışların rolleri: PD12 (TON 2 s) açılışta LOW kalması gereken **glitch nöbetçisi**; PD13 '
              '(NOT PA0) ilk taramada HIGH olarak firmware’in çıkışları devraldığı anı gösterir; PD14 (CTU, PV=3) sayaç '
              'sıfırlanmasını, PD15 1 Hz flaşörle RUN durumunu gösterir; LED’siz PD11 ise yüksek empedans penceresinin '
              'ölçümünde kullanılır. PE10 ilk taramanın zamanını işaretler.'),
    ('tablo_aciklama', 'Tablo 7. Planlanan fiziksel güvenli durum doğrulamaları (G-1 … G-7).'),
    ('tablo', (['Senaryo', 'Yöntem', 'Geçme ölçütü'], [
        ['G-1 Güç verme', 'CH2 = 3V, CH1 = PD12 / PD13 / PE10; tek atış tetik', 'PD12 hiç 1,5 V’u geçmez; PD13 ilk taramadan önce yükselmez'],
        ['G-2 Donanım reseti', 'CH2 = NRST yükselişi; PD12, PD13, PE10 ayrı ayrı', 'Glitch yok; reset → ilk tarama süresi kaydedildi'],
        ['G-3 10 ardışık reset', 'PD12, sonra PD14 tetik kaynağı', '10 resette hiç tetik yok; takılı LED yok'],
        ['G-4 USER basılıyken açılış', 'PD12 ve NRST, 500 ms/div', 'Yeşil 2,00 s ± 0,1 s sonra yanar; sayaç beklenen basışta'],
        ['G-5 PLC STOP / START', 'Editörden Stop, PD13 düşen kenar', 'Çıkışlar ≤1 taramada sıfırlanır; START sonrası program baştan başlar'],
        ['G-6 Reset / güç sonrası durum', 'Sayaç ve TON durumunu kurup reset', 'Önceki durum geri gelmez (retain yok)'],
        ['G-7 Yüksek empedans penceresi', 'PD11 – 3V arası 100 kΩ; NRST ↔ PD11 düşüşü', 'Süre (t_hiZ) ölçülür; bilgi amaçlı'],
    ], [2300, 3329, 3400])),
    ('metin', '**Çıkış başlangıcı ve kısa glitch’ler:** Reset sırasında ve hardwareInit() çalışana kadar GPIO’lar giriş '
              '(yüzer) durumundadır [K3]; çıkışlar ancak bu fonksiyonda LOW sürülür (kaynak kod analizi). LED pinlerinde '
              '0 V görmek pinin sürüldüğünü kanıtlamaz, çünkü LED ve direnç yüzen pini de toprağa çeker; G-7 bu pencereyi '
              'görünür kılmak için tasarlanmıştır. Glitch sonucu osiloskobun algılama sınırıyla birlikte (“≥ ~50 ns '
              'glitch görülmedi” biçiminde) raporlanacaktır.'),
    ('metin', '**Açık teknik riskler:** Firmware’de watchdog yoktur ve HardFault için varsayılan işleyici sonsuz döngüye '
              'girer; bu durumda çıkışlar son durumlarında kalabilir (kaynak kod analizi). Bu davranış yıkıcı test '
              'gerektirdiğinden bu planın dışındadır ve ayrı bir iş (test planında WBS 1.8.18) olarak ele alınacaktır. '
              'Nihai donanımda sürücü girişlerinde pull-down ve gerekirse bir “enable” hattı ihtiyacı açık bir '
              'tasarım girdisidir. WBS 1.8.7 fiziksel olarak **tamamlanmış sayılmamaktadır**.'),

    # ------------------------------------------------------------------
    ('bolum', '8. Haftalık WBS ilerleme özeti'),
    ('tablo_aciklama', 'Tablo 8. WBS bazında bu haftanın ilerlemesi (biçimsel tamamlanma yüzdesi verilmemiştir).'),
    ('tablo', (['WBS', 'Bu hafta yapılan', 'Kanıt', 'Güncel durum', 'Kalan iş'], [
        ['1.8.10 Deterministik tarama çevrimi', 'Timing paketi, A/B/C projeleri; yürütme süresi, Flash/RAM ve periyot ölçümleri',
         'Osiloskop + DWT, derleme günlüğü + ELF, Şekil 2–6', 'Kısmen doğrulandı', 'Debug açık/kapalı aralık istatistiği; B/C periyot; uzun süre testi'],
        ['1.8.7 Açılış, başlangıç ve güvenli durum', 'F3_S projesi, host testi, fiziksel test rehberi ve kayıt tablosu',
         'Derleme (27 656 B imaj), host 21/21, kaynak kod analizi', 'Hazırlık; fiziksel test yok', 'G-1 … G-7 testleri; watchdog/HardFault değerlendirmesi'],
        ['1.8.1, 1.8.9, 1.8.11, 1.8.12 (arka plan)', 'Bu hafta yeni iş yapılmadı', 'FAZ 1–2 raporu (05.11.2026)',
         'Önceki raporda doğrulandı', 'F103VCT6 portunda yeniden doğrulama'],
        ['F103VCT6 hedefi', 'Bu hafta yeni iş yapılmadı', 'Yalnız ön derleme karşılaştırması (FAZ 2)', 'Port edilmedi',
         'Kart paketi, HAL ve firmware portu'],
    ], [1800, 2200, 1900, 1400, 1729])),

    # ------------------------------------------------------------------
    ('bolum', '9. Sorunlar, sınırlamalar ve açık riskler'),
    ('tablo_aciklama', 'Tablo 9. Bu hafta tespit edilen konular.'),
    ('tablo', (['No', 'Konu', 'Tür', 'Etki / planlanan işlem'], [
        ['1', 'İmkânsız (800 ns, F3_C 40 µs) ve ayırt edilemeyen (40 µs) otomatik periyotlar', 'Ölçüm artefaktı / açık konu',
         'BW sınırı 20 MHz, holdoff, kompanze 10x prob, kısa toprak, üreteç kapalı; DWT ile çapraz kontrol'],
        ['2', 'Debug bağlıyken 25–47 ms aralıklar', 'Hipotez',
         'st_int_max / st_late ile teyit; doğrulanırsa gönderim yöntemi değerlendirilecek'],
        ['3', 'Debug bağlı değilken −%0,2 ortalama sapma', 'Açık konu', 'DWT ortalama aralığı ile karşılaştırma'],
        ['4', 'Watchdog yok; HardFault’ta çıkışlar son durumda kalabilir', 'Teknik risk', 'Ayrı iş olarak (1.8.18) ele alınacak'],
        ['5', 'Açılışta yüksek empedans penceresi', 'Teknik risk', 'G-7 ile süresi ölçülecek; donanımda pull-down gereksinimi'],
        ['6', 'Statik RAM yığın tepe kullanımını içermiyor; sonuçlar üç programla sınırlı', 'Sınırlama',
         'Yığın boyama (stack painting) önerisi; azami kapasite iddiası yok, farklı FB türleriyle ek test'],
    ], [500, 3300, 1600, 3629])),

    # ------------------------------------------------------------------
    ('bolum', '10. Sonuç ve gelecek hafta'),
    ('metin', 'Bu hafta STM32F407 prototipinde üç test programının karta yüklenip başarıyla çalıştığı ve yürütme '
              'sürelerinin iki bağımsız yöntemle uyumlu ölçüldüğü gösterilmiştir. Test edilen en ağır program (244 rung, '
              '120 FB) yaklaşık 64,1 KB Flash ve 14,2 KB statik RAM kullanmakta ve 20 ms tarama aralığının yaklaşık '
              '%1,9’unu tüketmektedir. Debug bağlı değilken F3_A tarama aralığı bu ölçümde 19,94–20,02 ms arasında '
              'kalmıştır. Bu sonuçlar yalnızca bu test programları içindir; azami PLC kapasitesini veya endüstriyel '
              'güvenlik doğrulamasının tamamlandığını göstermez. WBS 1.8.10 kısmen doğrulanmış, WBS 1.8.7 hazırlık '
              'aşamasındadır (fiziksel güvenli durum testleri yapılmadı).'),
    ('tablo_aciklama', 'Tablo 10. Gelecek haftanın faaliyetleri.'),
    ('tablo', (['Faaliyet', 'WBS', 'Çıktı'], [
        ['F3_S ile G-1 … G-7 fiziksel güvenli durum testleri', '1.8.7', 'Kayıt tablosu ve osiloskop görüntüleri'],
        ['A/B/C için debug açık/kapalı DWT aralık istatistiği (st_int_min/max, st_late)', '1.8.10', 'Jitter tablosu (firmware içi ölçüm)'],
        ['F3_B ve F3_C için düzeltilmiş osiloskop ayarlarıyla periyot ölçümü', '1.8.10', 'Geçerli periyot istatistiği'],
        ['≥75 dk uzun süreli çalışma (micros() taşması)', '1.8.10', 'Taşma sonrası aralık ölçümü'],
        ['Watchdog ve HardFault güvenli durum önerisinin değerlendirilmesi', '1.8.18', 'Tasarım notu (onay sonrası)'],
    ], [5000, 900, 3129])),

    # ------------------------------------------------------------------
    ('bolum', 'Kaynaklar'),
    ('kaynak', '[K1] STMicroelectronics, UM1472: Discovery kit with STM32F407VG MCU, Table 5 (MCU pin description versus board function).'),
    ('kaynak', '[K2] ARM, Cortex-M4 Technical Reference Manual; ARMv7-M Architecture Reference Manual (DWT, CYCCNT).'),
    ('kaynak', '[K3] STMicroelectronics, RM0090: STM32F405/407 reference manual (bellek haritası, GPIO reset durumu).'),
    ('kaynak', '[K4] Autonomy Logic, OpenPLC Editor kaynak kodu (Baremetal runtime, STM32F407 HAL).'),
    ('kaynak', '[K5] STMicroelectronics, STM32duino Arduino Core 2.12.0: boards.txt (DISCO_F407VG), platform.txt ve F407V(E-G)T linker betiği.'),
    ('kaynak', '[K6] Hantek, DSO2000 serisi osiloskop kullanım kılavuzu.'),
    ('kaynak', '[K7] IEC 61131-3:2013, Programmable controllers — Part 3: Programming languages.'),
]
