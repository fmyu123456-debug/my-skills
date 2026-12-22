#!/bin/bash
# 실사화 엔딩 = 클래스 광고 컷 + 도현 TTS 한 줄 (2026-12-15 대표 지시: "뒤에 내 클래스를 소개해 주는 3초 분량 광고 영상, 도현 목소리로 TTS까지")
# 사용: add_end_voice.sh 본편.mp4 광고이미지.png 도현_광고멘트.(mp3|wav) 출력.mp4 [배속=1.2]
# 길이 = 멘트 길이(배속 적용) + 앞 0.2초 + 뒤 0.5초, 최소 3.0초 · 최대 4.5초. 멘트가 4.5초를 넘으면 멘트를 줄여서 다시 만든다.
# 소리 = 도현 멘트 + 밝은 화음·방울 효과음(-16dB 깔기). 본편 BGM은 끝 0.25초 페이드아웃으로 끊어 광고 컷에 안 섞임.
set -e; IN=$1; PNG=$2; VO=$3; OUT=$4; SP=${5:-1.2}; T=$(mktemp -d); D=$(dirname "$0")
ffmpeg -v error -y -i "$VO" -af "atempo=$SP,aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5" $T/vo.wav
VL=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $T/vo.wav)
ET=$(python3 -c "v=$VL+0.7;print(round(min(max(v,3.0),4.5),2))")
python3 -c "import sys;sys.exit(0 if $VL+0.7<=4.6 else 1)" || { echo "멘트가 너무 길어요(${VL}s) — 4초 안으로 줄여서 다시 만드세요" >&2; exit 2; }
python3 "$D/end_sfx.py" $T/sfx.wav $ET
ffmpeg -v error -y -loop 1 -t $ET -i "$PNG" -i $T/vo.wav -i $T/sfx.wav -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p,zoompan=z='min(zoom+0.0006,1.04)':d=1:s=1080x1920:fps=30,fade=in:st=0:d=0.2[v];[1:a]adelay=200|200,apad[vo];[2:a]aresample=48000,aformat=channel_layouts=stereo,volume=-16dB,apad[s];[vo][s]amix=inputs=2:normalize=0,atrim=0:$ET,afade=out:st=$(python3 -c "print($ET-0.3)"):d=0.3[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -c:a aac -b:a 192k $T/end.mp4
MD=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
ffmpeg -v error -y -i "$IN" -i $T/end.mp4 -filter_complex "[0:v]fps=30,setsar=1[a];[1:v]setsar=1[b];[0:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-14:TP=-1.5,afade=out:st=$(python3 -c "print($MD-0.25)"):d=0.25[x];[1:a]anull[y];[a][x][b][y]concat=n=2:v=1:a=1[v][ao]" -map "[v]" -map "[ao]" -c:v libx264 -crf 18 -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$OUT"
rm -rf $T; echo "엔딩 ${ET}초"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
