# Yerel çalışma klasörlerindeki güncel dosyaları bu repoya kopyalar.
# Kaynak klasörlere yazmaz; yalnızca okur. Her güncellemeden sonra tekrar çalıştırın:
#   powershell -ExecutionPolicy Bypass -File tools\sync_from_local.ps1
# Kaynak yolu değişirse aşağıdaki $Map tablosunu güncelleyin.

$ErrorActionPreference = 'Stop'
$Repo = Split-Path -Parent $PSScriptRoot
$H    = $HOME
$Dev  = "$H\Desktop\PLC Devre"
$Fw   = "$H\Desktop\OpenPLC-F407-Surumler"

# Her yerde dışarıda bırakılanlar (yerel/üretilmiş/yedek dosyalar)
$XD = @('.history','yedek','yedek_v2','__pycache__','node_modules','build','.git')
$XF = @('*.kicad_prl','*.raw','*.op.raw','*.lnk','~$*','*.lck','fp-info-cache','*-bak','*.inspect.ndjson')

function Sync($Src, $Dst, [string[]]$ExtraXD = @(), [string[]]$ExtraXF = @()) {
    if (-not (Test-Path -LiteralPath $Src)) { Write-Warning "BULUNAMADI: $Src"; return }
    $d = Join-Path $Repo $Dst
    if ((Get-Item -LiteralPath $Src).PSIsContainer) {
        robocopy $Src $d /E /NFL /NDL /NJH /NJS /NP /XD ($XD + $ExtraXD) /XF ($XF + $ExtraXF) | Out-Null
    } else {
        New-Item -ItemType Directory -Force (Split-Path $d) | Out-Null
        Copy-Item -LiteralPath $Src $d -Force
    }
    if ($LASTEXITCODE -ge 8) { throw "robocopy hata: $Src" }
    Write-Host "ok  $Dst"
}

# ---------- docs ----------
Sync "$H\Desktop\Application Specific PLC Requirements.docx" 'docs\requirements\Application_Specific_PLC_Requirements.docx'
Sync "$H\Downloads\Application_Specific_PLC_WBS_V4.xlsx"     'docs\project-management\Application_Specific_PLC_WBS_V4.xlsx'
Sync "$Dev\Bitirme_Raporu_ve_Sunum_v1.2" 'docs\report' -ExtraXF @('*Sunumu*','*Presentation*','Metehan_*')
Sync "$Dev\Bitirme_Raporu_ve_Sunum_v1.5" 'docs\presentation'
Sync "$Dev\Bitirme_Raporu_ve_Sunum_v1.0\Kaynak_Gorseller" 'docs\figures'
Sync "$Dev\Hocaya_Sorular_ve_BOM_Inceleme.md"  'docs\design-reviews\Hocaya_Sorular_ve_BOM_Inceleme.md'
Sync "$Dev\Hocaya_Sorular_ve_BOM_Inceleme.pdf" 'docs\design-reviews\Hocaya_Sorular_ve_BOM_Inceleme.pdf'
Sync "$Dev\Sema_Inceleme_Raporu.md"  'docs\design-reviews\Sema_Inceleme_Raporu.md'
Sync "$Dev\Sema_Inceleme_Raporu.pdf" 'docs\design-reviews\Sema_Inceleme_Raporu.pdf'
Sync "$Dev\Maliyet_Karsilastirma.xlsx"           'docs\cost\Maliyet_Karsilastirma.xlsx'
Sync "$H\Desktop\PLC_Siparis_Kontrolu.xlsx"      'docs\cost\PLC_Siparis_Kontrolu.xlsx'
Sync "$H\Desktop\PCB_Fiyat_Arastirma\outputs\20261211_plc" 'docs\cost\pcb-price-research' -ExtraXD @('Kanitlar') -ExtraXF @('*.zip')

# ---------- hardware ----------
Sync "$H\Downloads\PLC_ANA_v2_200x140\PLC_ANA" 'hardware\pcb\PLC_ANA'
Sync "$Dev\Hoca_Sematikler" 'hardware\schematics-pdf'
Sync "$Dev\Guc Kaynagi"          'hardware\subsystems\01_guc-kaynagi'
Sync "$Dev\Dijital IO korumalı"  'hardware\subsystems\02_dijital-io'
Sync "$Dev\Analog IO"            'hardware\subsystems\03_analog-io'
Sync "$Dev\PT100"                'hardware\subsystems\04_pt100'
Sync "$Dev\Haberlesme v1.2"      'hardware\subsystems\05_haberlesme' -ExtraXD @('Referans')
Sync "$Dev\FX3U RS485-RS232"     'hardware\subsystems\06_fx3u-rs485-rs232-referans'
Sync "$Dev\MCU"                  'hardware\kicad-generators\mcu'
Sync "$Dev\Programlama"          'hardware\kicad-generators\programlama-ch340'
Sync "$Dev\Programlama FT232RL"  'hardware\kicad-generators\programlama-ft232rl' -ExtraXF @('FTDI_DS_*.pdf')
Sync "$Dev\Ethernet"             'hardware\kicad-generators\ethernet'
Sync "$Dev\Haberlesme Birlesik"  'hardware\kicad-generators\haberlesme-birlesik'

# ---------- firmware ----------
Sync "$H\Desktop\openplc-editor\f407-board-dev" 'firmware\openplc-f407\board-package'
Sync "$Fw\Version 1"      'firmware\openplc-f407\releases\v1'
Sync "$Fw\Raporlar"       'firmware\openplc-f407\reports'
Sync "$Fw\FAZ2_Testler"   'firmware\openplc-f407\tests\faz2'
Sync "$Fw\FAZ3_Testler"   'firmware\openplc-f407\tests\faz3'
Sync "$Fw\Test Sonuçları" 'firmware\openplc-f407\tests\results' -ExtraXF @('*.zip')
Sync "$Fw\SURUM_GECMISI.md"       'firmware\openplc-f407\SURUM_GECMISI.md'
Sync "$Fw\BENIOKU.md"             'firmware\openplc-f407\BENIOKU.md'
Sync "$Fw\Yeni-Surum-Yedekle.ps1" 'firmware\openplc-f407\Yeni-Surum-Yedekle.ps1'
Sync "$Fw\OpenPLC-F407-Baslat.ps1" 'firmware\openplc-f407\OpenPLC-F407-Baslat.ps1'
Sync "$H\Documents\OpenPLC Project" 'firmware\plc-programs\PLC_F407_Test_01'

# ---------- tests ----------
Sync "$Dev\Fiziksel Test" 'tests\physical'

# ---------- archive (eski sürümler) ----------
foreach ($v in '1.0','1.1','1.3','1.4') {
    Sync "$Dev\Bitirme_Raporu_ve_Sunum_v$v" "archive\rapor-sunum\v$v" -ExtraXD @('Kaynak_Gorseller')
}
Sync "$Dev\Bitirme_Raporu_ve_Sunum_v1.2" 'archive\rapor-sunum\v1.2' -ExtraXF @('PLC_Bitirme_Projesi_Raporu_TR.*','PLC_Graduation_Project_Report_EN.*')
Sync "$Dev\Dijital IO"        'archive\subsystems\dijital-io_v1'
Sync "$Dev\Haberlesme"        'archive\subsystems\haberlesme_v1.0'
Sync "$Dev\Haberlesme v1.1"   'archive\subsystems\haberlesme_v1.1' -ExtraXD @('Referans')
Sync "$Dev\Hoca_Teslim"       'archive\hoca-teslim_2026-12-07'

# ---------- public repo: öğrenci numaralarını kopyalardan sil ----------
python "$PSScriptRoot\redact_ids.py"
if ($LASTEXITCODE -ne 0) { throw "redact_ids.py hata verdi; commit etmeyin" }
