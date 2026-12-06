#!/usr/bin/env bash
# Encodage du master 9:16 de l'aftermovie SST : images du compositing (media/render/frames) + mixage (media/render/mix_SST.wav).
# H.264 High 4.2, débit variable 2 passes (calculé d'après la durée, 7,5 Mb/s au plus : fichier < 100 Mo, limite de GitHub), Rec.709,
# AAC 320 kb/s 48 kHz, lecture progressive (faststart). Master haut débit : VBR=16M MAXR=20M BUF=32M bash scripts/encode.sh
# Variante WhatsApp : 720 × 1280, ≈ 0,9 à 1,15 Mb/s selon la durée, AAC 128 kb/s (moins de 16 Mo ; à 96 kb/s l'AAC dépassait −1 dBTP).
# Usage (depuis sst/) : bash scripts/encode.sh
#   V2 : FR=media/render/frames_v2 AU=media/render/mix_SST_V2.wav NAME=SST_Aftermovie_2026_V2 bash scripts/encode.sh
set -euo pipefail
cd "$(dirname "$0")/.."
FR=${FR:-media/render/frames}; AU=${AU:-media/render/mix_SST.wav}; NAME=${NAME:-SST_Aftermovie_2026}; OUT=../output
LOG=$(mktemp -d)/x264
# Débits calculés d'après la durée : master ≤ 94 Mo (plafond 7,5 Mb/s), WhatsApp ≤ 15,3 Mo (plafond 1,15 Mb/s), audio compris.
N=$(ls "$FR" | grep -c '^f_.*\.jpg$'); DUR=$(awk -v n="$N" 'BEGIN{print n/30}')
VK=$(awk -v d="$DUR" 'BEGIN{v=int(94e6*8/d/1000)-330; if(v>7500)v=7500; print v}')
WK=$(awk -v d="$DUR" 'BEGIN{v=int(15.3e6*8/d/1000)-135; if(v>1150)v=1150; print v}')
echo "durée ${DUR} s : master ${VK} kb/s, WhatsApp ${WK} kb/s"
mkdir -p "$OUT"
VF="scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv:flags=lanczos,format=yuv420p"
TAGS=(-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv)
X264=(-c:v libx264 -preset slow -profile:v high -level 4.2 -b:v "${VBR:-${VK}k}" -maxrate "${MAXR:-$((VK * 4 / 3))k}" -bufsize "${BUF:-$((VK * 2))k}" -g 60 -bf 3 -passlogfile "$LOG")

ffmpeg -v error -y -framerate 30 -i "$FR/f_%05d.jpg" -vf "$VF" "${X264[@]}" -pass 1 -an -f mp4 /dev/null
ffmpeg -v error -y -framerate 30 -i "$FR/f_%05d.jpg" -i "$AU" -map 0:v -map 1:a -vf "$VF" "${X264[@]}" -pass 2 "${TAGS[@]}" \
  -c:a aac -b:a 320k -ar 48000 -ac 2 -shortest -movflags +faststart \
  -metadata title="Santé Sans Tabou — Aftermovie 2026" -metadata comment="Alliance des Entrepreneures de Thiès · SST Consulting" \
  "$OUT/${NAME}_9x16.mp4"

VW="$VF,scale=720:1280:flags=lanczos"
ffmpeg -v error -y -framerate 30 -i "$FR/f_%05d.jpg" -vf "$VW" -c:v libx264 -preset slow -profile:v high -b:v ${WK}k -maxrate $((WK * 7 / 5))k -bufsize $((WK * 2))k \
  -passlogfile "$LOG.w" -pass 1 -an -f mp4 /dev/null
ffmpeg -v error -y -framerate 30 -i "$FR/f_%05d.jpg" -i "$AU" -map 0:v -map 1:a -vf "$VW" -c:v libx264 -preset slow -profile:v high \
  -b:v ${WK}k -maxrate $((WK * 7 / 5))k -bufsize $((WK * 2))k -passlogfile "$LOG.w" -pass 2 "${TAGS[@]}" -c:a aac -b:a 128k -ar 48000 -ac 2 -shortest \
  -movflags +faststart "$OUT/${NAME}_WhatsApp.mp4"
ls -la "$OUT/${NAME}"_*.mp4
