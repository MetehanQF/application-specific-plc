# OpenPLC Editor F407 gelistirme surumunu baslatir (kaynak koddan, dev modu).
# Ilk derleme birkac dakika surer; pencere bu sirada beyaz kalabilir.
Set-Location "$HOME\Desktop\openplc-editor"
fnm env --shell powershell | Out-String | Invoke-Expression
fnm use 22
# Imzasiz F407 paketine yalnizca dev derlemesinde izin verir; olmazsa paket proje acilinca silinir.
$env:OPENPLC_DEV_ALLOW_UNSIGNED_PACKAGES = '1'
npm.cmd run dev
