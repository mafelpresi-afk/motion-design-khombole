#!/usr/bin/env bash
# Encodage du master 9:16 de l'aftermovie SST : images du compositing (media/render/frames) + mixage (media/render/mix_SST.wav).
# H.264 High 4.2, débit variable 2 passes (7,5 Mb/s par défaut, pointe 10 : fichier < 100 Mo, limite de GitHub), Rec.709,
# AAC 320 kb/s 48 kHz, lecture progressive (faststart). Master haut débit : VBR=16M MAXR=20M BUF=32M bash scripts/encode.sh
# Variante WhatsApp : 720 × 1280, ≈ 1,2 Mb/s, AAC 128 kb/s (moins de 16 Mo ; à 96 kb/s l'AAC dépassait −1 dBTP).
# Usage (depuis sst/) : bash scripts/encode.sh
set -euo pipefail
cd "$(dirname "$0")/.."
FR=media/render/frames; AU=media/render/mix_SST.wav; OUT=../output
LOG=$(mktemp -d)/x264
mkdir -p "$OUT"
VF="scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv:flags=lanczos,format=yuv420p"
TAGS=(-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv)
X264=(-c:v libx264 -preset slow -profile:v high -level 4.2 -b:v "${VBR:-7500k}" -maxrate "${MAXR:-10M}" -bufsize "${BUF:-15M}" -g 60 -bf 3 -passlogfile "$LOG")

ffmpeg -v error -y -framerate 30 -i "$FR/f_%05d.jpg" -vf "$VF" "${X264[@]}" -pass 1 -an -f mp4 /dev/null
ffmpeg -v error -y -framerate 30 -i "$FR/f_%05d.jpg" -i "$AU" -map 0:v -map 1:a -vf "$VF" "${X264[@]}" -pass 2 "${TAGS[@]}" \
  -c:a aac -b:a 320k -ar 48000 -ac 2 -shortest -movflags +faststart \
  -metadata title="Santé Sans Tabou — Aftermovie 2026" -metadata comment="Alliance des Entrepreneures de Thiès · SST Consulting" \
  "$OUT/SST_Aftermovie_2026_9x16.mp4"

VW="$VF,scale=720:1280:flags=lanczos"
ffmpeg -v error -y -framerate 30 -i "$FR/f_%05d.jpg" -vf "$VW" -c:v libx264 -preset slow -profile:v high -b:v 1150k -maxrate 1600k -bufsize 2300k \
  -passlogfile "$LOG.w" -pass 1 -an -f mp4 /dev/null
ffmpeg -v error -y -framerate 30 -i "$FR/f_%05d.jpg" -i "$AU" -map 0:v -map 1:a -vf "$VW" -c:v libx264 -preset slow -profile:v high \
  -b:v 1150k -maxrate 1600k -bufsize 2300k -passlogfile "$LOG.w" -pass 2 "${TAGS[@]}" -c:a aac -b:a 128k -ar 48000 -ac 2 -shortest \
  -movflags +faststart "$OUT/SST_Aftermovie_2026_WhatsApp.mp4"
ls -la "$OUT"/SST_Aftermovie_2026_*.mp4
