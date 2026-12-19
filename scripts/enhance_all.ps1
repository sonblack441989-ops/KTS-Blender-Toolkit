$BIN="F:\ffmpeg\bin\ffmpeg.exe"
$R="F:\Projects\Nha9x10\render"; $O="$R\enhanced"
New-Item -ItemType Directory -Force -Path $O | Out-Null
if(-not (Test-Path $BIN)){ Write-Host "THIEU ffmpeg.exe" -Fore Red; exit }
$imgs = Get-ChildItem "$R\*.png" | Where-Object { $_.FullName -notlike "*enhanced*" }
if(-not $imgs){ Write-Host "CHUA CO ANH DE NANG -> render truoc" -Fore Yellow; exit }
foreach($i in $imgs){
  $out="$O\"+$i.BaseName+"_4K.png"
  & $BIN -y -i $i.FullName -vf "scale=iw*2:ih*2:flags=lanczos,hqdn3d=1.5:1.5:6:6,unsharp=5:5:0.8,eq=contrast=1.05:saturation=1.08" $out
  Write-Host ("  [OK] "+$i.Name+" -> "+(Split-Path $out -Leaf)) -Fore Green
}
Write-Host "=== XONG ===" -Fore Green
Start-Process $O