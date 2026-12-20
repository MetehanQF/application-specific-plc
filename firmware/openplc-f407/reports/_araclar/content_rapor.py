F = r'C:\Users\meteh\AppData\Local\Temp\f407dev\p3\figs' + '\\'
W2 = [2300, 6729]

CONTENT = [
    ('ana', '[WBS KODU] — STM32F407 Discovery için OpenPLC: V1, FAZ 1 ve FAZ 2 Doğrulama Raporu'),
    ('alt', 'Application-Specific Programmable Logic Controller (PLC) — Bitirme Projesi'),
    ('bilgi', [
        '[WBS kodu] — 1.8.1, 1.8.3, 1.8.4–1.8.5, 1.8.9, 1.8.11, 1.8.12',
        'Metehan Öztürk | 03.11.2026 – 05.11.2026',
        'Doğrulama raporu, 8 test projesi, fiziksel test kayıtları | Taslak v1.1',
    ]),
    ('bosluk', ''),

    ('bolum', '1. Çalışmanın amacı'),
    ('metin', 'Bu raporun amacı, OpenPLC Editor v4 ile STM32F407 Discovery kartı için geliştirilen V1 prototipinin '
              'yazılım temelini (FAZ 1) ve Ladder / IEC 61131-3 fonksiyon bloklarının doğru çalıştığını (FAZ 2) '
              'belgelemektir. Ladder programları bilgisayarda derlenip karta firmware olarak yüklenmektedir; ayrı bir '
              'runtime veya yorumlayıcı geliştirilmemiştir.'),
    ('metin', 'Her sonuç kaynağına göre ayrılmıştır: **kaynak koddan doğrulanan**, **otomatik testle doğrulanan** ve '
              '**kart üzerinde fiziksel olarak doğrulanan**. Ölçülmemiş bir değer ölçülmüş gibi gösterilmemiştir.'),

    ('bolum', '2. Kapsam ve genel bilgiler'),
    ('metin', '**Kapsam:** HAL / BSP, tarama zamanlayıcısı ve zaman tabanı, PLC bellek modeli ve G/Ç eşlemesi, '
              'OpenPLC entegrasyonu (FAZ 1); Ladder mantığı, SET/RESET, mühürleme, R_TRIG/F_TRIG, TON/TOF/TP ve '
              'CTU/CTD/CTUD (FAZ 2).'),
    ('metin', '**Kapsam dışı:** STM32F103VCT6 portu, analog G/Ç’nin donanım testi, Ethernet, üretim (imzalı) sürümü. '
              'Normal kurulu OpenPLC, imzalı paketler ve imza doğrulaması değiştirilmemiştir.'),
    ('resim', (F + 'fig2_kart_gc.png', 15.0)),
    ('aciklama', 'Şekil 1. Kart G/Ç haritası: PA0 butonu ve jumper girişleri (PE7–PE9), dört LED çıkışı, debug ve yükleme bağlantıları.'),

    ('bolum', '3. Teknik içerik / İnceleme'),
    ('metin', 'Ladder programı editörün ST transpiler’ı ve STruC++ ile C++’a çevrilir; kart paketi HAL’i, editörün '
              'ürettiği defines.h ve sabit Baremetal runtime ile birlikte arduino-cli tarafından derlenir. Firmware '
              'ST-LINK (SWD) ile yüklenir, canlı izleme USB-UART üzerinden Modbus RTU ile yapılır.'),
    ('resim', (F + 'fig1_derleme_hatti.png', 15.8)),
    ('aciklama', 'Şekil 2. Ladder kaynağından karttaki çalışmaya kadar derleme ve debug hattı.'),
    ('metin', 'Şekil 2’deki hat, editörde **Build & Upload**’a basıldığında sırasıyla aşağıdaki adımları izler. '
              'Örnekler F2_07 test projesinden alınmıştır; her adımın çıktısı derleme klasöründe incelenmiştir.'),
    ('tablo', (['Adım', 'Girdi', 'Ne yapılır', 'Çıktı'], [
        ['1. Ladder kaynağı', 'Editörde çizilen rung’lar',
         'Kontak, bobin ve blok düğümleri ile aralarındaki bağlantılar JSON olarak saklanır.',
         'pous/programs/main.ld'],
        ['2. ST transpiler', 'main.ld + değişken tablosu',
         'Editörün TypeScript transpiler’ı rung’ları soldan sağa dolaşıp Structured Text üretir. '
         'Örnek: TON0(IN := a, PT := T#2s); q0 := TON0.Q;',
         'program.st (bellekte)'],
        ['3. STruC++ 0.7.0', 'program.st + IEC standart kütüphanesi',
         'ST, C++ sınıflarına çevrilir: her FB örneği bir nesne, program Program_MAIN::run() olur; '
         'AT %IX/%QX değişkenleri “located” tablosuna yazılır. Örnek: TON0.PT = 2000000000LL;',
         'pou_MAIN.cpp, configuration.cpp, generated.hpp'],
        ['4. defines.h', 'Pin Mapping, görev ayarları',
         'Pin listesi, G/Ç sayıları, süreç görüntüsü boyutları, program MD5 ve debug ayarları üretilir. '
         'Örnek: #define PINMASK_DOUT PD12, PD13, PD14, PD15',
         'defines.h'],
        ['5. HAL ve runtime', 'Kart paketi (F407) + sabit Baremetal kaynakları',
         'Kart paketindeki HAL dosyası arduino.cpp olarak kopyalanır; Baremetal.ino tarama döngüsünü, '
         'Modbus/debug sunucusunu ve G/Ç tamponlarını içerir.',
         'arduino.cpp, Baremetal.ino, arduino_runtime_glue.cpp'],
        ['6. Derleme', 'Tüm C/C++ kaynakları',
         'arduino-cli, STM32duino 2.12.0 çekirdeği ve arm-none-eabi-gcc 14.2 ile derler '
         '(-mcpu=cortex-m4, -mfpu=fpv4-sp-d16, -Os) ve bağlar.',
         'Baremetal.ino.elf / .bin / .hex (~25–27 KB)'],
        ['7. Yükleme', '.bin dosyası',
         'STM32CubeProgrammer, kart üstü ST-LINK/V2 üzerinden SWD ile Flash’ın 0x08000000 adresine yazar ve kartı yeniden başlatır.',
         'Kartta çalışan firmware'],
        ['8. Çalışma ve debug', 'Çalışan firmware',
         'Her 20 ms’de bir girişler okunur, program çalışır, çıkışlar yazılır. Editör USB-UART (COM8) üzerinden '
         'Modbus RTU özel fonksiyon kodlarıyla (0x41–0x4D) bağlanır; MD5 ile karttaki programın editördekiyle aynı '
         'olduğu doğrulanır ve değişkenler canlı izlenir.',
         'LED’ler, canlı debug ekranı'],
    ], [1500, 1750, 4129, 1650])),
    ('resim', (F + 'fig3_tarama_dongusu.png', 15.0)),
    ('aciklama', 'Şekil 3. Tarama döngüsü: zamanlayıcılar gerçek saat yerine tarama başına 20 ms ilerleyen mantıksal saati kullanır.'),
    ('tablo', (['WBS', 'Mevcut uygulama ve doğrulama', 'Durum'], [
        ['1.8.1 HAL / BSP', 'pinMode/digitalRead/digitalWrite; pinler PINMASK_* listelerinden. ELF’te pin maskeleri '
                            'doğrulandı (PA0=207, PD12–15=18/57/19/58). Analog okuma 10 bit idi → 12 bite düzeltildi.',
         'Dijital doğrulandı'],
        ['1.8.3 Zaman tabanı', 'micros() tabanlı kooperatif döngü, T#20ms; IEC zamanı tarama başına +20 ms. '
                               'Watchdog yok; tarama aşımı art arda taramayla telafi edilir.', 'Kaynakta doğrulandı'],
        ['1.8.4–5 Bellek / G/Ç', '%IXa.b → bool_input[a][b], %QX → bool_output, %IW/%QW → int_input/output. '
                                 'Adres, pin tablosundaki sıradan gelir.', 'Doğrulandı'],
        ['1.8.9 Entegrasyon', 'Ladder → ST → C++ → firmware zinciri izlendi; Version 1 firmware’i bit düzeyinde '
                              'yeniden üretildi (SHA-256 aynı).', 'Doğrulandı'],
    ], [2000, 5629, 1400])),

    ('bolum', '4. Yöntem / Çalışma adımları'),
    ('metin', 'Davranış testleri için firmware’e giren C++ kodu (program, FB kütüphanesi ve gerçek runtime_plc_cycle()) '
              'bilgisayarda sahte G/Ç ile derlenip tarama tarama çalıştırıldı. Beklenen sonuçlar kütüphanedeki IEC '
              'tanımlarından çıkarıldı; testlerin hatayı yakaladığı negatif kontrollerle doğrulandı.'),
    ('tablo', (['Aşama', 'Yapılan işlem / Çıktı'], [
        ['1. Test projeleri', '8 Ladder projesi betikle üretildi (F2_01–F2_08); orijinal proje değiştirilmedi.'],
        ['2. Editör kontrolü', 'Projeler derlenmiş editörde ayrı bir test profiliyle açıldı; düğüm sayıları ve hata kayıtları kontrol edildi.'],
        ['3. F407 derlemesi', 'Her proje editör CLI’ı ile STM32F407 için derlendi (exit 0).'],
        ['4. Host testleri', '255 davranış kontrolü + 7 STruC++ FB birim testi.'],
        ['5. Fiziksel testler', 'F2_07 (zamanlayıcılar, yalnız kart üstü) ve F2_06 (sayaçlar, PE7–PE9 jumper) kartta test edildi; video kaydı alındı.'],
    ], W2)),
    ('resim', (F + 'fig4_test_kapsami.png', 15.8)),
    ('aciklama', 'Şekil 4. Proje başına otomatik kontroller ve kartta yapılan fiziksel testler.'),
    ('resim', (F + 'fig5_f207_zaman.png', 15.8)),
    ('aciklama', 'Şekil 5. F2_07 zaman diyagramı (firmware kodunun simülasyonu): TON 2 s gecikmeli açılır, TOF bırakıştan 2 s sonra kapanır, TP sabit 2 s darbe üretir.'),
    ('resim', (F + 'fig7_f207_ladder.png', 12.5)),
    ('aciklama', 'Şekil 6. F2_07 test projesinin editördeki görünümü (TON, TOF, TP rung’ları).'),
    ('resim', (F + 'fig8_canli_debug.png', 11.5)),
    ('aciklama', 'Şekil 7. Kart çalışırken editörde canlı debug: flaşör rung’larında enerji akışı (yeşil) görülüyor.'),
    ('tablo', (['Fiziksel test', 'Beklenen', 'Sonuç'], [
        ['F2_07-T0 Flaşör', 'Mavi LED 1 Hz, diğerleri sönük', 'GEÇTİ'],
        ['F2_07-T1 Kısa basış', 'TP 2 s, TOF bırakıştan 2 s sonra söner, TON yanmaz', 'GEÇTİ'],
        ['F2_07-T2 Uzun basış', 'TON 2. saniyede yanar, bırakınca söner', 'GEÇTİ'],
        ['F2_07-T3 Art arda tetikleme', 'TP uzamaz, TOF yeniden başlar', 'GEÇTİ'],
        ['F2_07-T4 TON reset', 'Yarım kalan süre eklenmez', 'GEÇTİ'],
        ['F2_07-T5 60 s doğruluk', '60 yanış (59–61)', 'GEÇTİ (60)'],
        ['F2_06-T0…T6 Sayaçlar', 'Açılış, reset, yukarı/aşağı sayma, LD, R önceliği', 'GEÇTİ (7/7)'],
        ['F2_08 Hızlı sayaç (CV)', '10. darbede LED, CV debug’da görünür', 'Bekliyor'],
    ], [3000, 4429, 1600])),

    ('bolum', '5. Bulgular / Gereksinimler'),
    ('tablo', (['ID', 'Bulgu / Aksiyon'], [
        ['01', 'F407 HAL analog okumayı 10 bitte bırakıyordu (%IW en fazla 16 368). analogReadResolution(12) eklendi; '
               'paket 0.1.2. Repoda, henüz dev profiline kurulmadı ve commit’lenmedi.'],
        ['02', 'Zamanlayıcılar tarama periyoduna yuvarlanır: PT=50 ms, 20 ms taramada 60 ms’de; 10 ms taramada 50 ms’de.'],
        ['03', 'Tarama süresinden (20 ms) kısa giriş darbeleri görülmez; en hızlı sayılabilen darbe ≈ 25 Hz.'],
        ['04', 'CTU sayımı PV’de, CTD 0’da durur; CTD/CTUD açılışta Q=TRUE verir. Kütüphane tasarımı, hata değil.'],
        ['05', 'Aynı bobini yazan rung’larda sonraki rung kazanır (SET+RESET → RESET).'],
        ['06', 'PE7 jumper ile aşağı saymada sıçrama (bounce) kaynaklı çoklu sayım görülmedi.'],
        ['07', 'Betikle üretilen zamanlayıcı projeleri editörde açılmıyordu (eksik variableType alanı); üretici düzeltildi, 8/8 proje açılıyor.'],
        ['08', 'Editörden Build & Upload, build klasöründen defines.h’yi siler; host testleri için önce CLI derlemesi gerekir.'],
        ['09', 'CV çıkışı bağlı değilse debug’da görünmez; F2_08 projesi CV’yi değişkenlere bağlar.'],
    ], [700, 8329])),
    ('resim', (F + 'fig6_bellek.png', 15.0)),
    ('aciklama', 'Şekil 8. Test firmware’lerinin Flash ve RAM kullanımı: kaynakların yalnızca %2–3’ü kullanılıyor.'),
    ('metin', '**STM32F103VCT6’ya geçişte bellek ihtiyacı.** Projenin bir sonraki hedefi olan STM32F103VCT6 '
              '(Cortex-M3, 72 MHz, 256 KB Flash, 48 KB RAM, FPU yok) için ne kadar alan gerekeceğini tahmin etmek yerine '
              'ölçtük: aynı derleme kaynakları (Version 1 ve dört test projesi), STM32duino’nun genel F103VCTx varyantı '
              'için arduino-cli ile ayrıca derlendi. Bu bir port değildir; F103 için kart paketi veya HAL yazılmamış, '
              'hiçbir dosya değiştirilmemiştir.'),
    ('resim', (F + 'fig10_f407_f103.png', 15.8)),
    ('aciklama', 'Şekil 9. Aynı firmware’in STM32F407VG ve STM32F103VCT6 üzerindeki boyutu ve kapasite kullanımı (ölçüm).'),
    ('tablo', (['Konu', 'STM32F407VG (mevcut)', 'STM32F103VCT6 (hedef)'], [
        ['Flash kapasitesi', '1024 KB', '256 KB'],
        ['En büyük test (F2_07) Flash', '26,7 KB → %2,6', '26,4 KB → %10,3'],
        ['RAM kapasitesi', '128 KB (+64 KB CCM)', '48 KB'],
        ['F2_07 statik RAM', '2,9 KB → %2,3', '2,8 KB → %5,9'],
        ['Boş Flash / RAM', '≈ 997 KB / 125 KB', '≈ 230 KB / 45 KB'],
        ['Çekirdek / saat / FPU', 'Cortex-M4F, 168 MHz, FPU var', 'Cortex-M3, 72 MHz, FPU yok'],
    ], [3029, 3000, 3000])),
    ('metin', '**Ölçümden çıkan sonuç:** Aynı firmware F103’te yaklaşık 0,35 KB daha küçük çıkıyor (Cortex-M3 kodu ve '
              'FPU desteğinin olmaması). Çip küçük olduğu için oran büyüyor ama alan bol kalıyor: Flash’ın yaklaşık '
              '%10’u, statik RAM’in yaklaşık %6’sı kullanılıyor. Firmware’in büyük kısmı programdan değil, sabit '
              'runtime’dan (tarama döngüsü, Modbus/debug, Arduino çekirdeği) geliyor; mantık projesi (F2_01) ile en büyük '
              'zamanlayıcı projesi (F2_07) arasındaki fark yalnızca ~2,4 KB.'),
    ('metin', '**Henüz doğrulanmamış (çıkarım):** (1) RAM ölçümü yalnızca statik değişkenleri içerir; yığın (stack) ve '
              'heap kullanımı ayrıca ölçülmelidir. (2) 72 MHz ve FPU olmaması tarama süresini uzatır; REAL işlemleri '
              'yazılımla yapılır. 20 ms görev periyodu için yeterli olması beklenir, ancak kartta ölçülmelidir. '
              '(3) Modbus TCP, Ethernet veya daha büyük programlar eklendikçe boyut artar; 230 KB boş Flash buna pay bırakır. '
              '(4) Ölçüm genel F103VCTx varyantıyla yapıldı; F103VCT6 kart paketi ve HAL’i yazıldığında birkaç yüz bayt fark beklenir.'),

    ('bolum', '6. Sonuç ve sonraki adımlar'),
    ('metin', 'SONUÇ: STM32F407 Discovery V1 prototipinde HAL, tarama zamanlayıcısı, G/Ç eşlemesi ve OpenPLC '
              'derleme zinciri doğrulandı. Ladder mantığı ve IEC fonksiyon blokları 255 otomatik kontrolden geçti; '
              'zamanlayıcılar (6/6) ve sayaçlar (7/7) gerçek kart üzerinde beklendiği gibi çalıştı. Zaman tabanı 60 s’de '
              'sapma göstermedi (kronometre hassasiyetinde).'),
    ('metin', '**Sonraki adımlar:** (1) F2_08 hızlı sayaç testinin kartta yapılması, (2) F2_01–F2_03 mantık, SET/RESET '
              've kenar testlerinin kartta yapılması, (3) tarama süresi ve jitter’in osiloskop/lojik analizörle ölçülmesi, '
              '(4) 0.1.2 analog düzeltmesinin kurulup analog G/Ç’nin test edilmesi, (5) değişikliklerin onayla commit’lenmesi '
              've yeni sürüm yedeği (Version 2).'),

    ('bolum', '7. Kaynaklar'),
    ('kaynak', '[K1] Autonomy Logic, OpenPLC Editor kaynak kodu, https://github.com/Autonomy-Logic/openplc-editor'),
    ('kaynak', '[K2] Autonomy Logic, STruC++ (IEC 61131-3 ST → C++ derleyicisi) 0.7.0 ve standart FB kütüphanesi.'),
    ('kaynak', '[K3] STMicroelectronics, STM32 core support for Arduino 2.12.0, https://github.com/stm32duino/Arduino_Core_STM32'),
    ('kaynak', '[K4] STMicroelectronics, UM1472: Discovery kit with STM32F407VG MCU, kullanıcı kılavuzu.'),
    ('kaynak', '[K5] IEC 61131-3: Programmable controllers — Part 3: Programming languages.'),
]
