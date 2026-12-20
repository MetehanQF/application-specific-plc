# OpenPLC F407 – Sürümler

| Dosya | Ne işe yarar |
|---|---|
| `OpenPLC F407 (Dev).lnk` | Çift tıklayınca F407 destekli geliştirme sürümünü açar (ilk açılış birkaç dakika beyaz kalabilir). |
| `OpenPLC-F407-Baslat.ps1` | Kısayolun çalıştırdığı betik. |
| `Yeni-Surum-Yedekle.ps1` | Bir sonraki `Version N` klasörünü oluşturur ve yedeği alır. |
| `SURUM_GECMISI.md` | Tüm sürümlerin listesi. |
| `_araclar\` | Raporu şablondan üreten betik ve şablonun kopyası. |

## Yeni sürüm yedeği almak

PowerShell'de:

```powershell
cd "$HOME\Desktop\OpenPLC-F407-Surumler"
powershell -ExecutionPolicy Bypass -File .\Yeni-Surum-Yedekle.ps1 -Not "Ne değişti" -Derle
```

- `-Derle`: projeyi derleyip firmware'i (`.bin/.elf/.hex/.map`) de yedekler; birkaç dakika sürer.
- `-Proje "<klasör>"`: başka bir PLC projesi için. Verilmezse editörün en son açtığı proje alınır.
- Betik kaynak koda, projeye veya profile **yazmaz**; yalnızca okur ve kopyalar.

## Bir sürüme geri dönmek

Her `Version N\SURUM_BILGISI.md` dosyasında o sürüm için adım adım geri dönüş komutları vardır.
Kaynak kod yeni bir dala alınır, mevcut çalışmanız silinmez.

## Her Version klasörünün içeriği

| Klasör | İçerik |
|---|---|
| `01_Rapor` | Şablona göre hazırlanmış sürüm raporu (.docx + .pdf) |
| `02_Kaynak_Kod` | `main`'e göre tüm değişiklikler (`degisiklikler.patch`), değişen dosyaların kopyası, git durumu |
| `03_Kart_Paketi` | Kurulabilir kart paketi (`.vpp`) |
| `04_PLC_Projesi` | Ladder projesinin kopyası |
| `05_Firmware` | Derlenmiş firmware ve derleme günlüğü; doğrudan karta yüklenebilir |
| `06_Ayarlar` | `arduino-cli.yaml` (kısa veri yolu ayarı) |
