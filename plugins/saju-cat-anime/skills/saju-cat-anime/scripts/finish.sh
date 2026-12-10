#!/bin/bash
# 사용: finish.sh raw.mp4 sub.ass end.png out.mp4 [엔딩초=3]
# raw 영상에 어그로체 자막 입히고 → 엔딩 카드 붙이고 → 음량 -14 LUFS
set -e
RAW=$1; ASS=$2; END=$3; OUT=$4; ET=${5:-3}
FONTS=$(cd "$(dirname "$0")/../assets/fonts" && pwd)
T=$(mktemp -d)
ffmpeg -v error -y -i "$RAW" -vf "subtitles=$ASS:fontsdir=$FONTS" -c:v libx264 -crf 18 -c:a aac -b:a 192k -ar 44100 $T/main.mp4
ffmpeg -v error -y -loop 1 -t $ET -i "$END" -f lavfi -t $ET -i anullsrc=r=44100:cl=stereo \
  -vf "scale=720:1280,fps=24,format=yuv420p" -c:v libx264 -crf 18 -c:a aac -b:a 192k -shortest $T/end.mp4
ffmpeg -v error -y -i $T/main.mp4 -i $T/end.mp4 -filter_complex \
  "[0:v]fps=24,setsar=1[a];[1:v]setsar=1[b];[a][0:a][b][1:a]concat=n=2:v=1:a=1[v][au];[au]loudnorm=I=-14[ao]" \
  -map "[v]" -map "[ao]" -c:v libx264 -crf 18 -c:a aac -b:a 192k -ar 44100 -movflags +faststart "$OUT"
rm -rf $T; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
