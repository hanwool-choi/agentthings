#!/bin/bash
# full/ (raw frames) -> fullp/ (graded, Three.js) -> episode.mp4 with synthetic sound
set -e; cd "$(dirname "$0")"; IN=${1:-full}; OUT=${2:-episode.mp4}; N=$(ls $IN/*.png | wc -l); [ "$N" = 384 ] || { echo "missing frames: $N/384"; [ -n "$FORCE" ] || exit 1; }
rm -rf ${IN}p; node post/run.js $IN ${IN}p; python3 audio.py ep.wav
FT=/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf
ffmpeg -v error -y -framerate 24 -i ${IN}p/%03d.png -i ep.wav -vf "scale=1080:1920:flags=lanczos,drawtext=fontfile=$FT:text='CG recreation':fontcolor=white@0.78:fontsize=30:x=42:y=60:shadowcolor=black@0.5:shadowx=1:shadowy=1,format=yuv420p" -c:v libx264 -preset medium -crf 20 -af volume=-1dB -c:a aac -b:a 192k -shortest -movflags +faststart $OUT
ffprobe -v error -show_entries stream=codec_type,width,height,nb_frames,duration -of csv=p=0 $OUT; ffmpeg -hide_banner -i $OUT -af volumedetect -vn -f null - 2>&1 | grep -E "mean_v|max_v"
