fnm env --shell powershell | Out-String | Invoke-Expression
fnm use 22 | Out-Null
Set-Location C:\Users\meteh\Desktop\openplc-editor
$env:OPENPLC_DEV_ALLOW_UNSIGNED_PACKAGES='1'
$root = Join-Path $PSScriptRoot 'projeler'
foreach ($p in Get-ChildItem $root -Directory) {
  $log = Join-Path $PSScriptRoot "log_$($p.Name).txt"
  cmd /c "npx electron ./openplc-cli.dev.js --cli compile `"$($p.FullName)`" --target ""STM32F407 Discovery Timing (SWD)"" --json > `"$log`" 2>&1"
  "$($p.Name) exit=$LASTEXITCODE"
}
