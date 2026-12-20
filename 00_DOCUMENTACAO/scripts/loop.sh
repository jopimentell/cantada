#!/bin/bash
# uso: loop.sh <saida> <segundos> <clip1> [clip2 ...]
cd "G:/PROJETOS CLAUDE/CANTATA 2026"
out="$1"; sec="$2"; shift 2
mkdir -p "$(dirname "$out")"
args=$(printf '"%s"," ' "$@"); args=$(for c in "$@"; do printf "'%s'," "$c"; done); args=${args%,}
powershell -NoProfile -Command "& '.\\00_DOCUMENTACAO\\scripts\\make_loop.ps1' -Clips $args -Seconds $sec -Out '$out'"
ffprobe -v error -show_entries format=duration:stream=codec_type -of csv=p=0 "$out"
