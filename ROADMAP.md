# Yol haritası

Proje aşama aşama ilerliyor. Bir aşama bittikçe işaretleyin ve [CHANGELOG.md](CHANGELOG.md)'ye bir satır ekleyin.

## Tamamlanan

- [x] Gereksinimler ve WBS
- [x] Alt sistem tasarımı + LTspice simülasyonları: güç, dijital giriş (normal + HSC), transistör çıkış (korumalı), röle çıkış, analog giriş/çıkış, PT100, haberleşme (USB/RS-232, RS-485, Ethernet soketi, otomatik boot)
- [x] BOM ve maliyet karşılaştırması, parça siparişi
- [x] Perfboard prototipleri: güç, analog girişler, PT100, analog çıkış, röle, normal + HSC giriş (işlevsel; sayısal kayıt yok)
- [x] Ana kart şeması ve PCB (PLC_ANA v2, 200×140 mm, 2 katman, ERC/DRC temiz)
- [x] PCB fiyat araştırması
- [x] OpenPLC Editor fork'u: STM32F407 Discovery kart paketi (Version 1), FAZ2 fonksiyon testleri, FAZ3 tarama süresi testleri
- [x] ENG401 tasarım raporu ve sunumu (EN + TR)

## Sıradaki

- [ ] Perfboard test formlarına ölçüm değerlerini girmek (`tests/physical`)
- [ ] Transistör çıkış ve haberleşme perfboard testleri
- [ ] PLC_ANA PCB üretimi ve montajı
- [ ] Kart üzerinde güç → MCU → I/O sırasıyla devreye alma
- [ ] Firmware'i STM32F103VCT6'ya taşımak (`firmware/f103-port`)
- [ ] Kart I/O pin eşlemesini OpenPLC paketine işlemek
- [ ] RS-485 Modbus RTU, USB/RS-232 program yükleme, otomatik boot testi
- [ ] RTC ve PID'in kartta denenmesi
- [ ] Ethernet modülü (W5500) temin edilince soket pin sırasının doğrulanması ve testi
- [ ] ENG402: prototip, tasarım süreci ve final tasarım bölümleri
