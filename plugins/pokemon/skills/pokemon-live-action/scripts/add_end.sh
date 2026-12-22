#!/bin/bash
# 사용: add_end.sh 본편.mp4 end.png 출력.mp4 [엔딩초=2.5]
# 엔딩 카드 소리 = 효과음(밝은 화음+방울)만. 본편 BGM은 끝 0.25초 페이드아웃 후 카드로 넘어가 섞이지 않음.
set -e; IN=$1; PNG=$2; OUT=$3; ET=${4:-2.5}; T=$(mktemp -d); D=$(dirname "$0")
python3 "$D/end_sfx.py" $T/sfx.wav $ET
MD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
ffmpeg -v error -y -loop 1 -t $ET -i "$PNG" -i $T/sfx.wav -filter_complex "[0:v]scale=1080:1920,fps=30,format=yuv420p,fade=in:st=0:d=0.25[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:$ET[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -c:a aac -b:a 192k $T/end.mp4
ffmpeg -v error -y -i "$IN" -i $T/end.mp4 -filter_complex "[0:v]fps=30,setsar=1[a];[1:v]setsar=1[b];[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5,afade=out:st=$(python3 -c "print($MD-0.25)"):d=0.25[x];[1:a]volume=-6dB[y];[a][x][b][y]concat=n=2:v=1:a=1[v][ao]" -map "[v]" -map "[ao]" -c:v libx264 -crf 18 -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
rm -rf $T; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
