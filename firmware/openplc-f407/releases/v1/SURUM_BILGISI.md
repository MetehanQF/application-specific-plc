# Version 1

- Tarih: 2026-11-05 10:06
- Not: Ilk calisan surum: F407 paketi, PA0 buton, PD12-PD15 LED, ladder yuruyen isik
- Kaynak: dal `stm32f407-port`, HEAD `72d0567bda1390b4d5d16502dd1f178ccf8d4531`, taban (main) `3a6d2c53009a445b19d6cc4ad09e1d27003d79a0`
- Kart paketi: `com.local.stm32f407-discovery` 0.1.1
- PLC projesi: `C:\Users\meteh\Documents\OpenPLC clone1`

## Firmware

```
Sketch uses 26352 bytes (2%) of program storage space. Maximum is 1048576 bytes.
Global variables use 2836 bytes (2%) of dynamic memory, leaving 128236 bytes for local variables. Maximum is 131072 bytes.
Baremetal.ino.bin SHA-256: 70843D836205351CD680A8DD306A24693FD9461E83E211C73DF3E74C81992080
```

## Bu surume geri donme

Hicbir adim mevcut dosyalari silmez; once mevcut calismanizi commit'leyin veya yedekleyin.

1. **Kaynak kod** (yeni bir dalda, mevcut daliniza dokunmadan):
   ```powershell
   cd "C:\Users\meteh\Desktop\openplc-editor"
   git switch -c f407-v1-geri 3a6d2c53009a445b19d6cc4ad09e1d27003d79a0
   git apply --binary "C:\Users\meteh\Desktop\OpenPLC-F407-Surumler\Version 1\02_Kaynak_Kod\degisiklikler.patch"
   ```
   `02_Kaynak_Kod\git-durum.txt` icinde izlenmeyen dosya varsa `dosyalar\` altindan elle kopyalayin.
2. **Kart paketi:** editorde Device -> paket yoneticisi -> "Add from file..." ile `03_Kart_Paketi` icindeki .vpp.
3. **PLC projesi:** `04_PLC_Projesi` icindeki klasoru yeni bir yere kopyalayip editorde acin.
4. **Firmware'i dogrudan yukleme** (ST-LINK, derleme gerektirmez):
   ```powershell
   & "C:\Program Files\STMicroelectronics\STM32Cube\STM32CubeProgrammer\bin\STM32_Programmer_CLI.exe" `
     -c port=SWD mode=UR -w "C:\Users\meteh\Desktop\OpenPLC-F407-Surumler\Version 1\05_Firmware\Baremetal.ino.bin" 0x08000000 -v -rst
   ```

## Git etiketi

Bu sürüm repoda `f407-v1` etiketiyle de kayıtlı (commit `1a85e558f`, içerik `degisiklikler.patch` ile birebir aynı).
En kısa geri dönüş yolu:

```powershell
cd "C:\Users\meteh\Desktop\openplc-editor"
git switch -c f407-v1-geri f407-v1
```
