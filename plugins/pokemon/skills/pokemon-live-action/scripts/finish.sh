#!/bin/bash
# loudnorm 2-pass(-14 LUFS, TP -1.5) → 완성본, 0.5초 프레임 시트, 커버(0.6초 프레임)
# 사용: bash finish.sh <edit폴더> <완성본.mp4> <커버.jpg> <시트.jpg>
E=$1; OUT=$2; COVER=$3; SHEET=$4
set -e; [ -f "$1/_pre.mp4" ] || { echo "_pre.mp4 없음: render.py 먼저"; exit 1; }
J=$(ffmpeg -hide_banner -i $E/_pre.mp4 -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -v error -y -i $E/_pre.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" -c:a aac -b:a 192k -movflags +faststart "$OUT"
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
ffmpeg -v error -y -i "$OUT" -vf "fps=2,scale=180:-1,tile=9x6" -frames:v 1 "$SHEET"
ffmpeg -v error -y -ss 0.6 -i "$OUT" -frames:v 1 -q:v 2 "$COVER"
