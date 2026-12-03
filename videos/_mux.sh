#!/bin/sh
# uso: sh ../_mux.sh  (dentro da pasta do vídeo) -> reel.mp4 (<20 MB para o jsDelivr)
set -e
ffmpeg -loglevel error -y -i ov.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset slow -b:v 1450k -maxrate 2200k -bufsize 4000k -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -shortest reel.mp4
ls -la reel.mp4; ffprobe -v error -show_entries format=duration -of csv=p=0 reel.mp4
