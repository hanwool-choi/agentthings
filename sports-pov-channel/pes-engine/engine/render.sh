#!/bin/bash
# render.sh <scene path without extension> <work dir> [processes]  -> work/full.mkv (near-lossless, scene resolution)
H=$(cd "$(dirname "$0")" && pwd);S=$1;W=$2;K=${3:-3};mkdir -p "$W";N=$(python3 -c "import json,sys;print(json.load(open('$S.json'))['n'])")
P=();for((i=0;i<K;i++));do a=$((N*i/K));z=$((N*(i+1)/K-1));node "$H/render.cjs" "$S" "$W/p$i.mkv" $a-$z > "$W/p$i.log" 2>&1 & P+=($!);done
for p in "${P[@]}";do wait $p || { echo failed;cat "$W"/p*.log;exit 1;};done
for((i=0;i<K;i++));do echo "file 'p$i.mkv'";done > "$W/l.txt";ffmpeg -y -v error -f concat -safe 0 -i "$W/l.txt" -c copy "$W/full.mkv";echo done $N;cat "$W"/p*.log
