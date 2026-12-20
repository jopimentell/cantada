#!/bin/bash
# uso: mv_clip.sh <cena> <take> <NN>   (move o download mais recente para 03_VIDEOS_BRUTOS)
cd "G:/PROJETOS CLAUDE/CANTATA 2026"
f=$(ls -t 01_ENTRADA_DOWNLOADS/*.mp4 | head -1)
d="03_VIDEOS_BRUTOS/$1/$2"; mkdir -p "$d"
mv "$f" "$d/$1_$2_clip$3.mp4"
ffprobe -v error -show_entries stream=codec_type,width,height,duration -of csv=p=0 "$d/$1_$2_clip$3.mp4"
