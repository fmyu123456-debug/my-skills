#!/usr/bin/env bash
# 업로드용 원본 만들기 + 규격 검사 (가이드: guide/upload-settings.md)
# 사용: scripts/upload_ready.sh 입력.mp4 [출력.mp4]
# 규격: 1080x1920(9:16) · H.264 High · yuv420p · 30fps · 영상 8~12Mbps · AAC 48kHz 192k · faststart
set -euo pipefail
in="$1"; out="${2:-${in%.*}_업로드용.mp4}"
{ read -r w; read -r h; read -r fps; read -r br; } < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,bit_rate -of default=nw=1:nk=1 "$in")
br=${br//[^0-9]/}; br=${br:-0}
echo "입력: ${w}x${h} ${fps} $((br/1000))kbps"
if [ "$w" = 1080 ] && [ "$h" = 1920 ] && [ "$fps" = "30/1" ] && [ "$br" -ge 2000000 ]; then
  # 규격 맞음 → 다시 압축하지 않고 faststart만 (화질 손실 없음)
  ffmpeg -v error -y -i "$in" -c copy -movflags +faststart "$out"
else
  ffmpeg -v error -y -i "$in" -vf "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,fps=30,format=yuv420p" \
    -c:v libx264 -profile:v high -preset slow -crf 17 -maxrate 12M -bufsize 24M \
    -c:a aac -b:a 192k -ar 48000 -movflags +faststart "$out"
fi
ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,bit_rate -of csv=p=0 "$out"
echo "완료: $out ($(du -h "$out" | cut -f1)) — 100MB 넘으면 Windsor 유튜브 업로드 불가"
