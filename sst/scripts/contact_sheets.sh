#!/bin/bash
# Planche d'images par clip (rotation appliquée), horodatage en secondes dans le clip.
# Usage : contact_sheets.sh <dossier_videos> <dossier_sortie>
IN=$1; OUT=$2; FONT=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf
for f in "$IN"/*.mov; do
  b=$(basename "$f" .mov)
  d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
  n=24; step=$(python3 -c "print(max(0.25, $d/$n))")
  rows=$(python3 -c "import math; print(math.ceil(min($n, $d/$step)/8))")
  ffmpeg -v error -y -i "$f" -vf "fps=1/$step,scale=270:-2,drawtext=fontfile=$FONT:text='%{pts\:hms}':x=6:y=6:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=8x$rows:padding=4:color=black" -frames:v 1 "$OUT/$b.jpg"
  echo "$b  durée=$d  pas=$step s"
done
