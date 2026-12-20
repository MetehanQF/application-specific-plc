# Application Specific PLC

STM32 tabanlı, OpenPLC ile programlanan, 24 VDC endüstriyel giriş/çıkışlara sahip uygulamaya özel bir PLC.
Bitirme projesi olarak geliştiriliyor; **proje bitmiş bir ürün değil, aşama aşama ilerliyor** ve bu repo her aşamada güncellenecek.

> Durum: **ENG401 tasarım aşaması tamamlandı** (rapor + sunum, Aralık 2026). Ana kart PCB'si çizildi (ERC/DRC temiz), alt devreler perfboard'da tek tek denendi, OpenPLC çalışma zamanı STM32F407 Discovery üzerinde çalışıyor. Sıradaki büyük adımlar: PCB üretimi/montajı ve firmware'in karttaki STM32F103'e taşınması. Ayrıntı: [ROADMAP.md](ROADMAP.md).

## Amaç ve gereksinimler

Kaynak: [docs/requirements](docs/requirements/Application_Specific_PLC_Requirements.docx)

| Başlık | Gereksinim | Şu anki durum |
|---|---|---|
| Besleme | 24 VDC ±%15, en fazla 3 W | LM2596 (24→5 V) + LD1117 (3,3 V); LTspice'ta doğrulandı, perfboard'da çalıştı |
| Programlama | OpenPLC (ladder): mantık, matematik, haberleşme, HSC, zamanlayıcı/sayaç, özel FB | OpenPLC Editor fork'u + F407 kart paketi çalışıyor; F103 portu planlandı |
| Program döngüsü | en fazla 20 kHz | F407'de tarama süresi/jitter testleri (FAZ3) yapıldı |
| RTC | Tarih/saate göre programlama | 32,768 kHz kristal şemada; yazılım tarafı planlandı |
| Mini USB / RS-232 | Program yükleme, bağlantı | CH340G Mini USB + FX3U tipi MAX3232 RS-232, jumper ile seçimli; otomatik boot devresi |
| RS-485 | 4800–115200 baud, Modbus RTU | Donanım tasarlandı, LTspice'ta denendi |
| Ethernet (opsiyonel) | 100 Mbps | W5500 modül soketi (SPI2, PD7/PD8/PD9); modül takılınca kullanılacak |
| Dijital giriş | ≥12 kanal, 16,5–26 VDC PNP/NPN, 3 HSC (50 kHz) / enkoder | Normal + HSC giriş devreleri tasarlandı, perfboard'da çalıştı |
| Transistör çıkış | ≥6 kanal, 24 VDC 450 mA, kısa devre korumalı PNP | Korumalı çıkış devresi tasarlandı, simüle edildi |
| Röle çıkış | ≥6 kanal, 5 A @ 250 VAC | ALQ124 röle; perfboard'da çalıştı |
| Analog giriş | 0–10 V / 0–20 mA / 4–20 mA, 12 bit | 1 gerilim + 1 akım girişi; perfboard'da çalıştı |
| PT100 | 12 bit | 1 kanal (gereksinim 1 kanala revize edildi) |
| Analog çıkış | 0–20 mA / 0–10 V | 1 gerilim + 1 akım çıkışı, 12 bit (gereksinim 14 bit → 12 bit revize) |
| PID | Dahili PID | OpenPLC PID bloğu; kartta denenmedi |
| Bellek | Program ≥196 kB, değişken ≥10 kB | STM32F103VCT6: 256 kB Flash / 48 kB RAM |
| Ortam | 0–50 °C, %5–95 rH | Test edilmedi |

"Perfboard'da çalıştı" = devre elle kurulan prototipte işlev olarak doğrulandı, sayısal ölçüm kaydı henüz yok. Bu tablo her aşamada güncellenecek.

## Klasör yapısı

```
docs/
  requirements/        Gereksinim belgesi
  project-management/  WBS
  report/              ENG401 tasarım raporu (EN + TR, docx + pdf) — güncel
  presentation/        Sunum (EN + TR, pptx + pdf) — güncel
  figures/             Rapor ve sunumda kullanılan görseller
  design-reviews/      Şema/BOM inceleme notları, hocaya sorular
  cost/                Maliyet karşılaştırması, sipariş kontrolü, PCB fiyat araştırması
hardware/
  pcb/PLC_ANA/         Ana kart KiCad projesi (200×140 mm, 2 katman) + uretim/ (Gerber, montaj)
  schematics-pdf/      Tüm şemaların PDF çıktısı
  subsystems/          Alt sistem başına rapor, BOM, LTspice simülasyonları, görseller
  kicad-generators/    Alt sistem şemalarını üreten Python betikleri + üretilen KiCad şemaları
firmware/
  openplc-f407/        STM32F407 Discovery kart paketi, sürüm yedekleri, FAZ2/FAZ3 testleri ve raporları
  plc-programs/        OpenPLC ladder test projeleri
  f103-port/           Hedef karttaki STM32F103 için port (planlandı)
tests/
  physical/            Perfboard yerleşimleri ve doldurulabilir test formları (devre başına)
archive/               Önceki rapor/sunum ve alt sistem sürümleri (geçmişi görmek için)
tools/                 sync_from_local.ps1 — yerel çalışma klasörlerinden repoya kopyalama
```

## OpenPLC Editor fork'u

Editör değişiklikleri (STM32F407 Discovery desteği) ayrı bir fork'ta, `stm32f407-port` dalında tutuluyor:
<!-- Fork GitHub'a yüklendiğinde linki buraya ekleyin -->
`https://github.com/<kullanıcı>/openplc-editor/tree/stm32f407-port`

Bu repodaki `firmware/openplc-f407/board-package` o dalın `f407-board-dev` klasörünün kopyasıdır.

## Araçlar

- KiCad 10, LTspice, OpenPLC Editor 4.x (fork), Arduino STM32 çekirdeği 2.12.0, ST-LINK (SWD)

## Ekip

İstanbul Ticaret Üniversitesi, Elektrik-Elektronik Mühendisliği — ENG401 Tasarım Projesi (2026–2027 Güz)
*Design and Implementation of an Application-Specific Programmable Logic Controller*

Metehan Öztürk · Aslınur Yaldızlı · Erva Toprak

## Lisans

Henüz belirlenmedi. `firmware/openplc-f407` altındaki kart paketi ve yamalar GPL-3.0 lisanslı [OpenPLC Editor](https://github.com/Autonomy-Logic/openplc-editor)'den türetilmiştir ve GPL-3.0 koşullarına tabidir.
