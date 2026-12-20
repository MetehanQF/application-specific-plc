fnm env --shell powershell | Out-String | Invoke-Expression
fnm use 22 | Out-Null
Set-Location "$HOME\Desktop\openplc-editor"
$env:OPENPLC_DEV_ALLOW_UNSIGNED_PACKAGES = '1'
npx electron ./openplc-cli.dev.js --cli packages install "$HOME\Desktop\OpenPLC-F407-Surumler\FAZ3_Testler\stm32f407-discovery-timing-0.1.0.vpp"
"exit=$LASTEXITCODE"
