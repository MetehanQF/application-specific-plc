<#
  OpenPLC F407 - yeni surum yedegi.
  "Version N" klasorunu (N = en buyuk mevcut numara + 1) olusturur ve icine:
    02_Kaynak_Kod   : main'e gore tum degisiklikler (patch), degisen dosyalarin kopyasi, git durumu
    03_Kart_Paketi  : f407-board-dev klasorunden uretilen .vpp
    04_PLC_Projesi  : PLC projesinin kopyasi (build klasoru haric)
    05_Firmware     : (-Derle verilirse) projenin derlenmis .bin/.elf/.hex/.map dosyalari
    06_Ayarlar      : dev profilinin arduino-cli.yaml dosyasi
  Kaynak koda, projeye veya profile hicbir sey YAZMAZ; yalnizca okur ve kopyalar.

  Ornek:
    .\Yeni-Surum-Yedekle.ps1 -Not "4 LED yuruyen isik" -Derle
#>
param(
  [string]$Not = '',
  [string]$Repo = "$HOME\Desktop\openplc-editor",
  [string]$Proje = '',
  [switch]$Derle
)

$ErrorActionPreference = 'Stop'
$Kok = $PSScriptRoot
$Profil = Join-Path $env:APPDATA 'open-plc-editor-f407-dev'
$Hedef = 'STM32F407 Discovery (SWD)'

# Proje verilmediyse dev editorunun en son actigi proje kullanilir.
if (-not $Proje) {
  $gecmis = Get-Content (Join-Path $Profil 'User\History\projects.json') -Raw -Encoding UTF8 | ConvertFrom-Json
  $Proje = ($gecmis | Sort-Object { [datetime]$_.lastOpenedAt } -Descending | Select-Object -First 1).path
}
if (-not (Test-Path (Join-Path $Proje 'project.json'))) { throw "PLC projesi bulunamadi: $Proje" }

$mevcut = Get-ChildItem $Kok -Directory | Where-Object { $_.Name -match '^Version (\d+)$' } |
  ForEach-Object { [int]($_.Name -replace '^Version ', '') }
$N = 1 + (($mevcut | Measure-Object -Maximum).Maximum)
$V = Join-Path $Kok "Version $N"
$dirs = '01_Rapor', '02_Kaynak_Kod', '03_Kart_Paketi', '04_PLC_Projesi', '05_Firmware', '06_Ayarlar'
foreach ($d in $dirs) { New-Item -ItemType Directory -Force (Join-Path $V $d) | Out-Null }
Write-Host "Olusturuluyor: $V"

# --- Kaynak kod -------------------------------------------------------------
$kk = Join-Path $V '02_Kaynak_Kod'
$taban = (git -C $Repo merge-base main HEAD).Trim()
$head = (git -C $Repo rev-parse HEAD).Trim()
$dal = (git -C $Repo branch --show-current).Trim()
# Patch: taban commit'ten calisma agacina (commit'li + commit'siz izlenen degisiklikler).
# --output: git dosyayi bayt bayt yazar; PowerShell boru hatti UTF-8 karakterleri bozar.
git -C $Repo diff --binary "--output=$(Join-Path $kk 'degisiklikler.patch')" $taban
$izlenmeyen = @(git -C $Repo ls-files --others --exclude-standard)
$degisen = @(git -C $Repo diff --name-only $taban) + $izlenmeyen | Sort-Object -Unique
foreach ($f in $degisen) {
  $src = Join-Path $Repo $f
  if (Test-Path $src -PathType Leaf) {
    $dst = Join-Path (Join-Path $kk 'dosyalar') $f
    New-Item -ItemType Directory -Force (Split-Path $dst) | Out-Null
    Copy-Item $src $dst
  }
}
@(
  "dal          : $dal"
  "HEAD         : $head"
  "taban (main) : $taban"
  ''
  '--- git status ---'
  (git -C $Repo status --short)
  ''
  '--- main sonrasi commitler ---'
  (git -C $Repo log --format='%h %ad %s' --date=iso "$taban..HEAD")
  ''
  '--- izlenmeyen dosyalar (patch icinde YOK, dosyalar\ altinda kopyasi var) ---'
  $izlenmeyen
) | Out-File (Join-Path $kk 'git-durum.txt') -Encoding utf8

# --- Kart paketi ------------------------------------------------------------
$paket = Join-Path $Repo 'f407-board-dev'
$manifestMetin = Get-Content (Join-Path $paket 'manifest.json') -Raw -Encoding UTF8
$manifest = ($manifestMetin | ConvertFrom-Json).package
# Pakete yalnizca manifest ve onun referans verdigi dosyalar girer (kurulu paketle ayni icerik).
$sahne = Join-Path $env:TEMP 'f407dev\vpp-sahne'
if (Test-Path $sahne) { Remove-Item -Recurse -Force $sahne }
New-Item -ItemType Directory -Force $sahne | Out-Null
Copy-Item (Join-Path $paket 'manifest.json') $sahne
$refs = [regex]::Matches($manifestMetin, '"((?:assets|hal|screens)/[^"]+)"') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique
foreach ($r in $refs) {
  $dst = Join-Path $sahne $r
  New-Item -ItemType Directory -Force (Split-Path $dst) | Out-Null
  Copy-Item (Join-Path $paket $r) $dst
}
Add-Type -AssemblyName System.IO.Compression.FileSystem
$vpp = Join-Path $V "03_Kart_Paketi\stm32f407-discovery-$($manifest.version).vpp"
# Girdi adlari '/' ile yazilir; PowerShell 5.1'in ZipFile/Compress-Archive'i '\' kullanir.
$arsiv = [IO.Compression.ZipFile]::Open($vpp, 'Create')
try {
  Get-ChildItem $sahne -Recurse -File | ForEach-Object {
    $ad = $_.FullName.Substring($sahne.Length + 1) -replace '\\', '/'
    [void][IO.Compression.ZipFileExtensions]::CreateEntryFromFile($arsiv, $_.FullName, $ad)
  }
} finally { $arsiv.Dispose() }

# --- PLC projesi ------------------------------------------------------------
$pAd = Split-Path $Proje -Leaf
$pHedef = Join-Path $V "04_PLC_Projesi\$pAd"
New-Item -ItemType Directory -Force $pHedef | Out-Null
Get-ChildItem $Proje -Force | Where-Object { $_.Name -ne 'build' } | Copy-Item -Destination $pHedef -Recurse -Force

# --- Ayarlar ----------------------------------------------------------------
Copy-Item (Join-Path $Profil 'User\arduino-cli.yaml') (Join-Path $V '06_Ayarlar')

# --- Firmware (istege bagli) ------------------------------------------------
$fwOzet = 'derlenmedi (-Derle verilmedi)'
if ($Derle) {
  # Kisa yol: arm-none-eabi-gcc Windows MAX_PATH sinirina takilmasin.
  $tmp = Join-Path $env:TEMP 'f407dev\surum-derleme'
  if (Test-Path $tmp) { Remove-Item -Recurse -Force $tmp }
  Copy-Item $pHedef $tmp -Recurse
  $log = Join-Path $V '05_Firmware\compile.log'
  fnm env --shell powershell | Out-String | Invoke-Expression
  fnm use 22 | Out-Null
  $env:OPENPLC_DEV_ALLOW_UNSIGNED_PACKAGES = '1'
  Push-Location $Repo
  try { cmd /c "npx electron ./openplc-cli.dev.js --cli compile `"$tmp`" --target `"$Hedef`" --json > `"$log`" 2>&1" }
  finally { Pop-Location }
  $kod = $LASTEXITCODE
  $metin = Get-Content $log -Raw
  $elf = [regex]::Matches($metin, '"([^"]+\\+sketches\\+[0-9A-F]+)[\\/]+Baremetal\.ino\.elf"') | Select-Object -Last 1
  if ($kod -ne 0 -or -not $elf) { throw "Derleme basarisiz (exit=$kod). Ayrinti: $log" }
  $sk = $elf.Groups[1].Value -replace '\\\\', '\'
  foreach ($e in 'bin', 'elf', 'hex', 'map') { Copy-Item (Join-Path $sk "Baremetal.ino.$e") (Join-Path $V '05_Firmware') }
  $def = Get-ChildItem (Join-Path $tmp 'build') -Recurse -Filter defines.h | Select-Object -First 1
  if ($def) { Copy-Item $def.FullName (Join-Path $V '05_Firmware') }
  $fwOzet = (([regex]::Matches($metin, '(Sketch uses|Global variables use)[^\r\n]*') | ForEach-Object { $_.Value }) -join "`n")
  $sha = (Get-FileHash (Join-Path $V '05_Firmware\Baremetal.ino.bin') -Algorithm SHA256).Hash
  $fwOzet += "`nBaremetal.ino.bin SHA-256: $sha"
}

# --- Kisayol kopyasi --------------------------------------------------------
$lnk = Get-ChildItem $Kok -Filter '*.lnk' | Select-Object -First 1
if ($lnk) { Copy-Item $lnk.FullName $V }

# --- Surum bilgisi ----------------------------------------------------------
$tarih = Get-Date -Format 'yyyy-MM-dd HH:mm'
$bilgi = @"
# Version $N

- Tarih: $tarih
- Not: $Not
- Kaynak: dal ``$dal``, HEAD ``$head``, taban (main) ``$taban``
- Kart paketi: ``$($manifest.id)`` $($manifest.version)
- PLC projesi: ``$Proje``

## Firmware

``````
$fwOzet
``````

## Bu surume geri donme

Hicbir adim mevcut dosyalari silmez; once mevcut calismanizi commit'leyin veya yedekleyin.

1. **Kaynak kod** (yeni bir dalda, mevcut daliniza dokunmadan):
   ``````powershell
   cd "$Repo"
   git switch -c f407-v$N-geri $taban
   git apply --binary "$kk\degisiklikler.patch"
   ``````
   ``02_Kaynak_Kod\git-durum.txt`` icinde izlenmeyen dosya varsa ``dosyalar\`` altindan elle kopyalayin.
2. **Kart paketi:** editorde Device -> paket yoneticisi -> "Add from file..." ile ``03_Kart_Paketi`` icindeki .vpp.
3. **PLC projesi:** ``04_PLC_Projesi`` icindeki klasoru yeni bir yere kopyalayip editorde acin.
4. **Firmware'i dogrudan yukleme** (ST-LINK, derleme gerektirmez):
   ``````powershell
   & "C:\Program Files\STMicroelectronics\STM32Cube\STM32CubeProgrammer\bin\STM32_Programmer_CLI.exe" ``
     -c port=SWD mode=UR -w "$V\05_Firmware\Baremetal.ino.bin" 0x08000000 -v -rst
   ``````
"@
$bilgi | Out-File (Join-Path $V 'SURUM_BILGISI.md') -Encoding utf8

$gecmisDosya = Join-Path $Kok 'SURUM_GECMISI.md'
$kisa = $head.Substring(0, 9)
"| $N | $tarih | $($manifest.version) | ``$kisa`` | $Not |" | Out-File $gecmisDosya -Append -Encoding utf8
Write-Host "Tamam: $V"
