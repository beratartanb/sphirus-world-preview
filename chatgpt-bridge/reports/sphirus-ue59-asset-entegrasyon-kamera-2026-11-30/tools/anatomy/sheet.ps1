# sheet.ps1 -Out name.png -H 480 -Cols 4 -Files a.png,b.png,... [-Labels "a,b"]: contact sheet of anat/shot images (each scaled to height H).
param([string]$Out, [int]$H = 480, [int]$Cols = 4, [string[]]$Files, [string]$Dir = "C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Saved\UE59Work\anat\shot", [switch]$Label)
Add-Type -AssemblyName System.Drawing
$ims = @(); $names = @()
foreach ($f in $Files) { $p = Join-Path $Dir $f; if (Test-Path $p) { $ims += [System.Drawing.Image]::FromFile($p); $names += $f } else { Write-Output "skip $f" } }
if ($ims.Count -eq 0) { Write-Output "no images"; exit }
$ws = @(); foreach ($i in $ims) { $ws += [int]($i.Width * $H / $i.Height) }
$rows = [math]::Ceiling($ims.Count / $Cols); $W = 0
for ($r = 0; $r -lt $rows; $r++) { $s = 0; for ($c = 0; $c -lt $Cols; $c++) { $k = $r * $Cols + $c; if ($k -lt $ims.Count) { $s += $ws[$k] } }; if ($s -gt $W) { $W = $s } }
$bmp = New-Object System.Drawing.Bitmap $W, ($H * $rows); $g = [System.Drawing.Graphics]::FromImage($bmp); $g.Clear([System.Drawing.Color]::FromArgb(30, 30, 30))
$g.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$font = New-Object System.Drawing.Font "Consolas", 11; $br = [System.Drawing.Brushes]::Yellow; $bk = New-Object System.Drawing.SolidBrush ([System.Drawing.Color]::FromArgb(160, 0, 0, 0))
for ($k = 0; $k -lt $ims.Count; $k++) {
    $r = [math]::Floor($k / $Cols); $c = $k % $Cols; $x = 0; for ($j = $r * $Cols; $j -lt $k; $j++) { $x += $ws[$j] }
    $g.DrawImage($ims[$k], $x, $r * $H, $ws[$k], $H)
    if ($Label) { $t = $names[$k] -replace '\.png$', ''; $g.FillRectangle($bk, $x, $r * $H, [math]::Min($ws[$k], 9 * $t.Length + 8), 18); $g.DrawString($t, $font, $br, $x + 2, $r * $H) }
}
$bmp.Save((Join-Path $Dir $Out), [System.Drawing.Imaging.ImageFormat]::Png); foreach ($i in $ims) { $i.Dispose() }; $g.Dispose(); $bmp.Dispose()
Write-Output "$Out $W x $($H * $rows)"
