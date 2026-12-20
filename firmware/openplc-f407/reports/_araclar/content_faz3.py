F = r'C:\Users\meteh\AppData\Local\Temp\f407dev\p3\figs_f3' + '\\'
S = r'C:\Users\meteh\Desktop\OpenPLC-F407-Surumler\Test Sonuçları\F3_Osiloskop' + '\\'

CONTENT = [
    ('ana', '[WBS KODU] — Haftalık İlerleme: STM32F407 Tarama Çevrimi Zamanlaması ve Güvenli Durum (FAZ 3)'),
    ('alt', 'Application-Specific Programmable Logic Controller (PLC) — Bitirme Projesi'),
    ('bilgi', [
        '[WBS kodu] — 1.8.10 Deterministik tarama çevrimi; 1.8.7 Açılış ve güvenli durum',
        'Metehan Öztürk | [GG.AA.YYYY – GG.AA.YYYY]',
        'Ölçüm altyapısı, A/B/C test projeleri, osiloskop ölçümleri | Devam ediyor',
    ]),
    ('bosluk', ''),

    ('bolum', '1. Çalışmanın amacı'),
    ('metin', 'Bu hafta, STM32F407 Discovery V1 prototipinde OpenPLC Ladder runtime’ının tarama çevrimi zamanlamasını '
              'ölçmek (WBS 1.8.10) ve açılış/güvenli durum davranışını incelemek (WBS 1.8.7) hedeflendi. Mevcut '
              'mimari değiştirilmeden, yalnızca ölçüm amaçlı ayrı bir test paketi ve test projeleri kullanıldı.'),
    ('metin', 'Sonuçlar kaynağına göre ayrılmıştır: **osiloskopla ölçülen**, **firmware içi sayaçla (DWT) ölçülen**, '
              '**kaynak koddan çıkarılan** ve **henüz doğrulanmamış**. Doğrulanmamış jitter ve güvenli durum riskleri '
              'tamamlanmış doğrulama olarak gösterilmemiştir.'),

    ('bolum', '2. Kapsam, yöntem ve ekipman'),
    ('metin', '**Runtime entegrasyonu durumu:** Ladder programları bilgisayarda derlenip SWD ile karta yükleniyor; '
              'firmware her 20 ms’de girişleri okuyup programı çalıştırıyor ve çıkışları yazıyor (T#20ms görevi). '
              'Önceki haftalarda HAL, bellek eşlemesi ve fonksiyon blokları doğrulanmıştı (FAZ 1–2).'),
    ('metin', '**Ölçüm altyapısı:** Çalışan F407 kart paketine dokunulmadan ayrı bir “STM32F407 Discovery Timing” test '
              'paketi hazırlandı. Bu paketin HAL’i, her taramada girişler okunurken **PE10** pinini HIGH, çıkışlar '
              'yazıldıktan sonra LOW yapar ve Cortex-M4 **DWT çevrim sayacı** (168 MHz) ile yürütme süresini ölçerek '
              'debug ekranına aktarır. PE10, ST UM1472 Tablo 5’te “Free I/O” olarak işaretli (P1 konnektörü, pin 28).'),
    ('tablo', (['Öğe', 'Ayrıntı'], [
        ['Osiloskop', 'Hantek DSO2D10, kanal 1, DC kuplaj, 2 V/div; tetik yükselen kenar 1,52 V'],
        ['Ölçülen sinyal', 'PE10 (P1 pin 28) – GND; darbe genişliği = giriş okuma → çıkış yazma süresi'],
        ['Firmware içi ölçüm', 'DWT çevrim sayacı; ortalama yürütme süresi debug ekranında (%IW6)'],
        ['Test projeleri', 'F3_A Minimal (1 rung), F3_B Orta (11 rung, 7 FB), F3_C Stres (244 rung, 60 TON + 60 CTU)'],
        ['Tarama periyodu', 'T#20ms (üç projede de)'],
        ['Firmware boyutu', 'A: 25,6 KB Flash / 2,5 KB RAM; B: 29,7 KB / 3,3 KB; C: 63,7 KB / 14,2 KB'],
    ], [2400, 6629])),

    ('bolum', '3. Teknik içerik — tarama zamanlayıcısı (kaynak koddan)'),
    ('metin', 'Zamanlayıcı kooperatiftir: micros() ile geçen süre 20 ms’ye ulaşınca tarama başlatılır ve '
              '“last_run += 20 ms” yapılır. Gecikmiş taramalar art arda koşturularak telafi edilir; bu nedenle '
              'uzun vadede ortalama periyot korunur, ancak tek tek aralıklar dalgalanabilir. Zamanlayıcılar '
              '(TON/TOF/TP) gerçek saati değil “tarama sayısı × 20 ms” mantıksal saatini kullanır.'),
    ('metin', 'Debug bağlantısı açıkken editöre gönderilen her yanıt seri porttan write() + flush() ile gönderilir; '
              'flush() tüm baytlar gidene kadar bekler. 115200 baud’da bu bayt başına ≈87 µs’dir; en büyük çerçevede '
              '(272 bayt) ≈24 ms bekleme olabilir. Bu bekleme PE10 darbesinin dışında kalır, tarama aralığını etkiler.'),

    ('bolum', '4. Ölçüm sonuçları'),
    ('metin', '**4.1 Yürütme süresi (ölçüldü).** PE10 darbe genişliği ile DWT ortalaması üç programda da '
              '±0,5 µs içinde uyumludur. En ağır program bile 20 ms bütçenin %2’sinden azını kullanmaktadır.'),
    ('tablo', (['Program', 'DWT ortalama', 'Osiloskop darbe genişliği', '20 ms bütçe kullanımı'], [
        ['F3_A Minimal (1 rung)', '7 µs', '7,02 µs', '%0,035'],
        ['F3_B Orta (11 rung, 7 FB)', '27 µs', '27,48 µs', '%0,137'],
        ['F3_C Stres (244 rung, 120 FB)', '379 µs', '378,8 µs', '%1,894'],
    ], [3029, 1900, 2200, 1900])),
    ('resim', (F + 'f3_fig1_darbe_genislikleri.png', 15.8)),
    ('aciklama', 'Şekil 1. PE10 darbe genişliği ölçümleri (Hantek DSO2D10): F3_A 7,02 µs, F3_B 27,48 µs, F3_C 378,8 µs.'),
    ('resim', (F + 'f3_fig2_yurutme_butce.png', 15.0)),
    ('aciklama', 'Şekil 2. DWT ve osiloskop yürütme süresi karşılaştırması ve 20 ms bütçe kullanımı.'),
    ('metin', 'F3_A ile F3_C arasındaki fark (≈372 µs / 243 ek rung) rung başına ortalama ≈1,5 µs eder. Bu değerle '
              'kaba bir dış değerlendirme, benzer karışımda birkaç bin rung’a kadar 20 ms bütçenin aşılmayacağını '
              'gösterir; bu bir **tahmindir**, ölçülmemiştir.'),
    ('metin', '**4.2 Tarama periyodu (F3_A, debug kapalı — ölçüldü).** 1002 ardışık periyotta ortalama 19,96 ms, '
              'en kısa 19,94 ms, en uzun 20,02 ms ölçüldü (osiloskop RMS göstergesi 17,58 µs). Tepeden tepeye '
              'sapma 80 µs’dir (periyodun %0,4’ü). Bu, debug kapalıyken tarama aralığının kararlı olduğunu gösterir.'),
    ('resim', (S + 'M1_Minimal_02_debug_OFF_period_1002.png', 12.0)),
    ('aciklama', 'Şekil 3. F3_A, debug kapalı: 1002 periyot; ortalama 19,96 ms, min 19,94 ms, max 20,02 ms.'),
    ('tablo', (['Ölçüm', 'Avg', 'Min', 'Max', 'Sayı', 'Durum'], [
        ['F3_A, debug kapalı', '19,96 ms', '19,94 ms', '20,02 ms', '1002', 'Geçerli ölçüm'],
        ['F3_A, debug açık', '17,88 ms', '40 µs', '47,48 ms', '1002', 'Şüpheli (aşağıya bakın)'],
        ['F3_B, “debug kapalı” etiketli', '11,33 ms', '40 µs', '20,02 ms', '1004', 'Şüpheli'],
        ['F3_B, imleç ekranı (debug durumu kayıtlı değil)', '11,23 ms', '800 ns', '20,02 ms', '893', 'Şüpheli'],
        ['F3_B, debug açık', '12,11 ms', '40 µs', '30,64 ms', '1017', 'Şüpheli'],
        ['F3_C, debug açık', '5,25 ms', '40 µs', '25,02 ms', '994', 'Şüpheli'],
    ], [2729, 1200, 1100, 1300, 900, 1800])),
    ('metin', 'F3_B ve F3_C’de imleçle ölçülen, ardışık görünen iki darbe arasındaki süre 20 ms’dir (tek aralık; jitter değildir).'),
    ('resim', (S + 'M2_Orta_03_cursor_20ms.png', 12.0)),
    ('aciklama', 'Şekil 4. F3_B: imleçle iki darbe arası 20 ms. Aynı ekranda otomatik “Min = 800 ns” — fiziksel olarak imkânsız (aşağıya bakın).'),
    ('resim', (S + 'M3_Stres_02_debug_ON_cursor_20ms.png', 12.0)),
    ('aciklama', 'Şekil 5. F3_C, debug açık: imleçle 20 ms; otomatik istatistikler (Avg 5,25 ms, Min 40 µs) güvenilir değil.'),

    ('metin', '**4.3 Şüpheli otomatik periyot değerlerinin incelenmesi.** Firmware kaynak kodunda PE10 yalnızca '
              'runtime_plc_cycle() içinde, tarama başına bir kez HIGH yapılır. Bu nedenle iki tarama başlangıcı '
              'arasındaki süre, o programın darbe genişliğinden kısa olamaz. F3_C’de ölçülen 40 µs < 378,8 µs ve '
              'F3_B’de ölçülen 800 ns < 27,48 µs olduğundan, bu kısa değerler **gerçek tarama aralığı olamaz**; '
              'osiloskobun sahte kenar algılamasından kaynaklanmaktadır. Ayrıca kaçırılan taramaların telafisi '
              'ortalama periyodu 20 ms’de tutar; ölçülen 5,25–17,88 ms ortalamalar bu yüzden fazladan sayılmış '
              'kenarlara işaret eder.'),
    ('metin', '**Belirsiz kalanlar:** (1) F3_A debug açıkken görülen 40 µs, darbe genişliğinden (7 µs) uzun olduğu için '
              'tek başına çürütülemez; gerçek bir telafi taraması olabilir. (2) Debug açıkken ölçülen 47,48 ms (A), '
              '30,64 ms (B) ve 25,02 ms (C) en uzun değerleri, sahte kenarlar aralıkları kısaltabilir ama uzatamayacağı '
              'için büyük olasılıkla gerçek gecikmelerdir ve kaynak kod analiziyle (flush beklemesi) uyumludur; bunlar '
              'firmware içi aralık istatistiği (st_int_max) ile teyit edilmelidir. (3) Debug kapalı ortalamanın '
              '20,00 yerine 19,96 ms çıkması (−%0,2) açıklanamadı; MCU 8 MHz kristal kullandığı için osiloskop ölçüm '
              'yöntemi veya zaman tabanı kaynaklı olabilir, ayrıca doğrulanmalı.'),
    ('resim', (S + 'M1_Minimal_03_debug_ON_period_anomaly.png', 12.0)),
    ('aciklama', 'Şekil 6. F3_A, debug açık: otomatik max 47,48 ms (muhtemel debug gecikmesi), min 40 µs (doğrulanmadı).'),
    ('metin', '**Ölçüm kalitesi notu:** F3_C darbesinde yükselen kenarda aşma ve sarkma, düşen kenarda negatif taşma '
              'görülmektedir (Şekil 1, sağ). Bu, prob kompanzasyonu veya uzun toprak kablosundan kaynaklanabilir ve '
              'otomatik kenar sayımını bozabilir. Ekranda osiloskobun dahili sinyal üretecinin (G: 4 MHz, 0,57 Vpp) '
              'etkin göründüğü de not edilmiştir; ölçüm sırasında kapalı olması önerilir.'),

    ('bolum', '5. Açılış ve güvenli durum (WBS 1.8.7)'),
    ('metin', 'Bu başlıkta yalnızca **kaynak kod analizi ve bilgisayar testleri** tamamlanmıştır; kart üzerinde '
              'güvenli durum testleri (S1–S8) **henüz yapılmamıştır**.'),
    ('tablo', (['Konu', 'Kaynak koddan / bilgisayar testinden', 'Fiziksel doğrulama'], [
        ['Çıkış pinlerinin ilk durumu', 'hardwareInit()’te OUTPUT ve LOW; öncesinde pinler giriş (yüzer)', 'Bekliyor (S1–S4)'],
        ['Otomatik RUN', 'Mod anahtarı yok; açılışta RUN, ilk tarama ≈20 ms sonra', 'Bekliyor'],
        ['FB başlangıcı', 'IEC varsayılanları; USER basılıyken açılışta R_TRIG kenar görür (host testi geçti)', 'Bekliyor (S5, S7)'],
        ['Reset / güç kesilmesi', 'Retain yok; her açılışta değerler sıfırdan başlar', 'Bekliyor (S2–S4, S6)'],
        ['Hata (HardFault)', 'Varsayılan işleyici sonsuz döngü, watchdog yok → çıkışlar son durumda kalabilir', 'Yıkıcı test yapılmayacak; düzeltme önerildi'],
        ['STOP komutu', 'Çıkışlar her taramada sıfırlanır, program yeniden başlatılır', 'Bekliyor (S8)'],
    ], [2400, 4429, 2200])),

    ('bolum', '6. Sonuç ve sonraki adımlar'),
    ('metin', 'SONUÇ: Yürütme süresi iki bağımsız yöntemle (DWT ve osiloskop) ölçülmüş ve uyumlu bulunmuştur; 244 '
              'rung’luk stres programı bile 20 ms bütçenin %1,9’unu kullanmaktadır. Debug kapalıyken tarama periyodu '
              '19,94–20,02 ms aralığında kararlıdır. Debug açıkken uzun aralıklar (≈25–47 ms) gözlenmiş ve kaynak '
              'kodda tespit edilen seri port bekleme mekanizmasıyla uyumlu bulunmuştur; ancak jitter değerleri '
              'firmware içi istatistikle teyit edilmeden **doğrulanmış sayılmamaktadır**. WBS 1.8.10 kısmen, '
              'WBS 1.8.7 yalnızca analiz düzeyinde tamamlanmıştır.'),
    ('tablo', (['Kalan iş', 'Yöntem'], [
        ['Debug açık/kapalı aralık istatistiği', 'DWT st_int_min / st_int_max / st_late değerlerinin A/B/C için kaydı'],
        ['Şüpheli kenarların ayıklanması', 'BW sınırı 20 MHz, tetik bekleme (holdoff), kompanze 10x prob, kısa toprak; üreteç kapalı; ≤19 ms darbe tetiği (single)'],
        ['F3_C debug kapalı periyot', 'Osiloskop + DWT'],
        ['−%0,2 ortalama sapma', 'DWT ortalama aralığı ile osiloskop karşılaştırması'],
        ['Uzun süreli test (M4)', '≥75 dk çalıştırma (micros() taşması)'],
        ['Güvenli durum testleri (S1–S8)', 'Buton ve LED’lerle; kısa çakma için osiloskop'],
        ['Güvenli durum düzeltmeleri', 'Watchdog ve HardFault işleyicisi önerisinin değerlendirilmesi (onay sonrası)'],
    ], [3000, 6029])),

    ('bolum', '7. Kaynaklar'),
    ('kaynak', '[K1] STMicroelectronics, UM1472: Discovery kit with STM32F407VG MCU, Table 5 (MCU pin description versus board function).'),
    ('kaynak', '[K2] ARM, Cortex-M4 Technical Reference Manual — Data Watchpoint and Trace (DWT) birimi.'),
    ('kaynak', '[K3] Autonomy Logic, OpenPLC Editor kaynak kodu (Baremetal runtime, arduino_runtime_glue).'),
    ('kaynak', '[K4] Hantek, DSO2000 serisi osiloskop kullanım kılavuzu.'),
]
