#!/bin/bash
# variante_b.sh clip_wan.mp4 salida.mp4 : primer plano del final del corte (queso estirándose) en cámara lenta, para un segundo reel con el mismo clip
set -e
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$1")
S=$(python3 -c "print(max(0,round($D*0.35,2)))")
ffmpeg -v error -y -ss $S -i "$1" -vf "crop=iw*0.78:ih*0.78:(iw-iw*0.78)/2:ih*0.15,scale=480:832:flags=lanczos,setpts=PTS/0.7" -an "$2"
