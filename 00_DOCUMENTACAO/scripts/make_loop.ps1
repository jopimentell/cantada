# Monta um fundo em loop a partir de 1 clipe (ou mais) do Veo, mantendo o audio ambiente.
# Uso: .\make_loop.ps1 -Clips "a.mp4","b.mp4" -Seconds 240 -Out "saida.mp4"
# Video: clipes em sequencia repetidos ate a duracao pedida (1080p, 24 fps).
# Audio: cada repeticao emendada com crossfade de 1 s (sem estalo).
param(
  [Parameter(Mandatory)][string[]]$Clips,
  [Parameter(Mandatory)][int]$Seconds,
  [Parameter(Mandatory)][string]$Out,
  [double]$Xfade = 1.0
)
$ff = "C:\Users\JO\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
$tmp = Join-Path $env:TEMP ("loop_" + [guid]::NewGuid().ToString("N"))
New-Item -ItemType Directory -Force $tmp | Out-Null

# 1) une os clipes (um ciclo)
$list = Join-Path $tmp "list.txt"
$Clips | ForEach-Object { "file '" + ((Resolve-Path $_).Path -replace "\\","/") + "'" } | Set-Content -Encoding ascii $list
$cycle = Join-Path $tmp "cycle.mp4"
& "$ff\ffmpeg.exe" -y -v error -f concat -safe 0 -i $list -vf "scale=1920:1080:flags=lanczos,fps=24" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -ar 48000 -ac 2 $cycle
$dur = [double](& "$ff\ffprobe.exe" -v error -show_entries format=duration -of csv=p=0 $cycle)

# 2) audio com crossfade entre repeticoes
$n = [math]::Ceiling(($Seconds - $Xfade) / ($dur - $Xfade)) + 1
$aud = Join-Path $tmp "aud.m4a"
$split = "[0:a]asplit=$n" + ((0..($n-1) | ForEach-Object { "[s$_]" }) -join "")
$chain = ""; $prev = "[s0]"
for ($i=1; $i -lt $n; $i++) { $chain += ";$prev[s$i]acrossfade=d=$($Xfade):c1=tri:c2=tri[x$i]"; $prev = "[x$i]" }
& "$ff\ffmpeg.exe" -y -v error -i $cycle -filter_complex ($split + $chain) -map $prev -t $Seconds -c:a aac -b:a 192k $aud

# 3) video repetido + audio, cortado na duracao
$reps = [math]::Ceiling($Seconds / $dur) - 1
& "$ff\ffmpeg.exe" -y -v error -stream_loop $reps -i $cycle -i $aud -map 0:v -map 1:a -t $Seconds -c:v copy -c:a copy -movflags +faststart $Out
Remove-Item -Recurse -Force $tmp
"OK: $Out  ($Seconds s)"
