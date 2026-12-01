# pkg_run.ps1: boot smoke test of the packaged lab build. Starts the game windowed with a CSV capture, grabs the game window after -ShotAt seconds,
# waits for the exit. No input is driven (a packaged build has no editor tools): this checks boot, game mode, pawn spawn, log and frame times only.
param([int]$Frames = 2400, [int]$ShotAt = 30, [string]$Tag = 'run2')
$root = 'C:\Users\berat\Documents\Unreal Projects\sphirus_UE59\Saved\UE59Work\anat'
$exe = "$root\pkg\Windows\sphirus.exe"; $log = "$root\pkg\Windows\pkg_$Tag.log"
Add-Type -AssemblyName System.Drawing
Add-Type @'
using System; using System.Runtime.InteropServices;
public class W32 { [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("user32.dll")] public static extern bool SetForegroundWindow(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware(); }
'@
[W32]::SetProcessDPIAware() | Out-Null
$a = @('/Game/Sphirus/Test/L_Sph_TraversalLab_Play', '-windowed', '-ResX=1280', '-ResY=720', "-csvCaptureFrames=$Frames", '-ExitAfterCsvProfiling', '-unattended', '-log', "-abslog=`"$log`"")
$p = Start-Process -FilePath $exe -ArgumentList $a -PassThru
Start-Sleep -Seconds $ShotAt
$g = Get-Process | Where-Object { $_.ProcessName -like 'sphirus*' -and $_.MainWindowHandle -ne 0 -and $_.MainWindowTitle -notlike '*Output*' } | Select-Object -First 1
if ($g) {
  [W32]::SetForegroundWindow($g.MainWindowHandle) | Out-Null; Start-Sleep -Milliseconds 700
  $r = New-Object W32+RECT; [W32]::GetWindowRect($g.MainWindowHandle, [ref]$r) | Out-Null
  $w = $r.R - $r.L; $h = $r.B - $r.T
  if ($w -gt 100 -and $h -gt 100) {
    $bmp = New-Object System.Drawing.Bitmap $w, $h; $gr = [System.Drawing.Graphics]::FromImage($bmp)
    $gr.CopyFromScreen($r.L, $r.T, 0, 0, $bmp.Size); $bmp.Save("$root\shot\pkg_$Tag.png"); "SHOT $w x $h"
  } else { "SHOT_SKIPPED rect $w x $h" }
} else { 'NO_WINDOW' }
$all = Get-Process | Where-Object { $_.ProcessName -like 'sphirus*' }
foreach ($q in $all) { if (-not $q.WaitForExit(420000)) { "TIMEOUT kill $($q.Id)"; $q.Kill() } }
"DONE exit $($p.ExitCode) log $((Get-Item $log).Length) bytes"
