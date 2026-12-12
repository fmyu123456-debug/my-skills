#!/bin/bash
# 사용: add_end.sh 본편.mp4 end.png bgm.wav 출력.mp4 [엔딩초=2.5]
set -e; IN=$1; PNG=$2; BGM=$3; OUT=$4; ET=${5:-2.5}; T=$(mktemp -d)
ffmpeg -v error -y -loop 1 -t $ET -i "$PNG" -ss 20 -t $ET -i "$BGM" -filter_complex "[0:v]scale=1080:1920,fps=30,format=yuv420p,fade=in:st=0:d=0.25[v];[1:a]volume=-12dB,afade=out:st=$(python3 -c "print($ET-0.6)"):d=0.6,aresample=48000,aformat=channel_layouts=stereo[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -c:a aac -b:a 192k $T/end.mp4
ffmpeg -v error -y -i "$IN" -i $T/end.mp4 -filter_complex "[0:v]fps=30,setsar=1[a];[1:v]setsar=1[b];[0:a]aresample=48000,aformat=channel_layouts=stereo[x];[a][x][b][1:a]concat=n=2:v=1:a=1[v][au];[au]loudnorm=I=-14:TP=-1.5[ao]" -map "[v]" -map "[ao]" -c:v libx264 -crf 18 -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
rm -rf $T; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
