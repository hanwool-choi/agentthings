#!/bin/bash
# post.sh <full.mkv> <sound.wav> <out.mp4> [1080:1920]  PS2-era output: 5 bits per colour (ordered dither), half-line vertical softening, then the output size
S=${4:-1080:1920}
if [ "${LOOK:-ps2}" = ps2 ]; then   # small frame buffer, colour steps and stretching are already done by the engine
  exec ffmpeg -y -v error -i "$1" -i "$2" -vf "scale=$S:flags=bicubic:out_color_matrix=bt709,format=yuv420p" -map 0:v -map 1:a -c:v libx264 -crf ${CRF:-17} -preset medium -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
fi
ffmpeg -y -v error -i "$1" -i "$2" -filter_complex "[0:v]scale=sws_dither=bayer,format=rgb555le,scale=sws_dither=none,format=gbrp,convolution='0 1 0 0 2 0 0 1 0:0 1 0 0 2 0 0 1 0:0 1 0 0 2 0 0 1 0:0 0 0 0 1 0 0 0 0:1/4:1/4:1/4:1',scale=$S:flags=bicubic:out_color_matrix=bt709,format=yuv420p[v]" -map "[v]" -map 1:a -c:v libx264 -crf ${CRF:-17} -preset medium -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart "$3"
