---
name: "ffmpeg-video-editor"
description: "Edit video/audio with FFmpeg: trim, cut, join, resize, subtitles, text, logos, color, audio levels, transitions, and exporting for Reels, TikTok or YouTube."
---

# FFmpeg Video Editor

Adapted from the open-source ffmpeg-video-editor skill (MIT, bryanwhl/ffmpeg-video-editor). Use this skill for any video/audio editing request by constructing correct `ffmpeg` command lines. Always probe input files first, then pick the operation below. Work on a copy of the person's file, never the upload itself, and send the result back as a file.

## Probe Input Files

```bash
ffprobe -v error -show_streams -show_format -of json input.mp4
```

## Instagram Reels / Shorts / TikTok Export (9:16)

```bash
# Fit any video into 1080x1920 with blurred background fill
ffmpeg -i in.mp4 -filter_complex "[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=20:2[bg];[0:v]scale=1080:1920:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2" -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -r 30 -c:a aac -b:a 160k -movflags +faststart reels.mp4

# Center-crop to 9:16 (no bars)
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih,scale=1080:1920" -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p -c:a aac -movflags +faststart reels.mp4
```

Korean text: use a CJK font, e.g. `/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc` (check with `fc-list :lang=ko`). Keep captions inside the safe area (avoid the top ~250px and bottom ~350px where app UI sits). Leave music out unless the person supplies a licensed track; suggest adding platform audio when posting.

## Trim / Cut

```bash
# Fast stream-copy trim (no re-encode)
ffmpeg -ss 00:01:00 -to 00:02:30 -i input.mp4 -c copy out.mp4

# Precise trim (re-encode)
ffmpeg -ss 00:01:00 -i input.mp4 -t 90 -c:v libx264 -crf 18 -c:a aac out.mp4
```

## Transcode

```bash
# H.264 web-safe
ffmpeg -i input.mp4 -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart out.mp4

# H.265 (smaller files)
ffmpeg -i input.mp4 -c:v libx265 -crf 28 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 128k out.mp4
```

## Concatenate Files

```bash
printf "file 'a.mp4'\nfile 'b.mp4'\n" > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy out.mp4
```
Clips must share size, frame rate and codec for `-c copy`; otherwise re-encode them to matching settings first.

## Scale / Resize / Crop

```bash
ffmpeg -i in.mp4 -vf "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:black" out.mp4
ffmpeg -i in.mp4 -vf "scale=1280:-2" out.mp4
ffmpeg -i in.mp4 -vf "crop=640:360:100:50" out.mp4
ffmpeg -i in.mp4 -vf "crop=min(iw\,ih):min(iw\,ih)" out.mp4
```

## Overlay / Watermark / Logo

```bash
ffmpeg -i video.mp4 -i logo.png -filter_complex "[0:v][1:v] overlay=W-w-10:10" out.mp4
ffmpeg -i main.mp4 -i pip.mp4 -filter_complex "[1:v]scale=320:-2[small];[0:v][small]overlay=W-w-10:H-h-10" out.mp4
```

## Draw Text / Titles

```bash
ffmpeg -i in.mp4 -vf "drawtext=text='제목':fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc:fontsize=64:fontcolor=white:borderw=4:bordercolor=black:x=(w-text_w)/2:y=300:enable='between(t,0,3)'" out.mp4
```

## Burn Subtitles

```bash
ffmpeg -i video.mp4 -vf "subtitles=subs.srt:force_style='FontName=Noto Sans CJK KR,FontSize=14,Outline=2'" out.mp4
ffmpeg -i video.mp4 -vf "ass=subs.ass" out.mp4
```

## Speed Change / Reverse

```bash
ffmpeg -i in.mp4 -vf "setpts=0.5*PTS" -af "atempo=2.0" out.mp4
ffmpeg -i in.mp4 -vf "setpts=2.0*PTS" -af "atempo=0.5" out.mp4
ffmpeg -i in.mp4 -vf "reverse" -af "areverse" out.mp4
```
(atempo accepts 0.5-2.0 per filter; chain it for larger changes.)

## Transitions (xfade)

```bash
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]xfade=transition=dissolve:duration=1:offset=5[v];[0:a][1:a]acrossfade=d=1[a]" -map "[v]" -map "[a]" out.mp4
```
Other transitions: fade, wipeleft, wiperight, slideup, slidedown, circleopen, circleclose, radial, smoothleft, zoomin, pixelize, and more (`ffmpeg -h filter=xfade`).

## Audio

```bash
ffmpeg -i in.mp4 -af "volume=1.5" out.mp4
ffmpeg -i in.mp4 -af "loudnorm=I=-16:TP=-1.5:LRA=11" out.mp4
ffmpeg -i in.mp4 -af "afade=t=in:d=2,afade=t=out:st=57:d=3" out.mp4
ffmpeg -i video.mp4 -i music.mp3 -filter_complex "[0:a][1:a]amix=inputs=2:duration=first:weights=1 0.3[a]" -map 0:v -map "[a]" -c:v copy out.mp4
```

## Color Grading

```bash
ffmpeg -i in.mp4 -vf "eq=brightness=0.05:contrast=1.2:saturation=1.3" out.mp4
ffmpeg -i in.mp4 -vf "hue=h=30:s=1.1" out.mp4
ffmpeg -i in.mp4 -vf "lut3d=file=lut.cube" out.mp4
```

## Chroma Key / Green Screen

```bash
ffmpeg -i foreground.mp4 -i background.mp4 -filter_complex "[0:v]chromakey=0x00FF00:0.3:0.2[fg];[1:v][fg]overlay" out.mp4
```

## Frame Rate / Frames / Slideshow

```bash
ffmpeg -i in.mp4 -vf "fps=30" out.mp4
ffmpeg -i in.mp4 -vf "fps=1" frames/%04d.png
ffmpeg -framerate 1/3 -i frames/%04d.png -c:v libx264 -r 30 -pix_fmt yuv420p out.mp4
```

## Stacking / Grid (before-after)

```bash
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]hstack=inputs=2" out.mp4
ffmpeg -i a.mp4 -i b.mp4 -filter_complex "[0:v][1:v]vstack=inputs=2" out.mp4
```

## Common Options

| Flag | Meaning |
|---|---|
| `-ss` | Start time (before `-i` = fast seek) |
| `-to` / `-t` | End time / duration |
| `-c copy` | Stream copy (no re-encode) |
| `-crf` | Quality (lower = better) |
| `-preset` | Speed/quality tradeoff (use veryfast unless best quality is asked) |
| `-movflags +faststart` | Web/social friendly |
| `-vf` / `-af` / `-filter_complex` | Filters |
| `-map` | Choose output streams |
| `-an` / `-vn` | Drop audio / video |

## Checking the Result

Before sending, pull 2-3 frames at busy moments (`ffmpeg -ss T -i out.mp4 -frames:v 1 chk.jpg`) and look at them, and confirm duration with ffprobe.