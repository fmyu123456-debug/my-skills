---
name: "ffmpeg-video-editor"
description: "Edit video/audio with FFmpeg: trim, cut, join, resize, subtitles, text, logos, color, audio levels, transitions, and exporting for Reels, TikTok or YouTube. Use whenever the user hands over a video/audio file and wants it cut, merged, cropped to 9:16, captioned (Korean subtitles burned in), watermarked, sped up, color-fixed, loudness-normalized, looped, or exported for upload — e.g. '영상 잘라줘', '9:16으로 바꿔줘', '자막 입혀줘', '릴스용으로 뽑아줘', '두 영상 이어 붙여줘', 'make this a Short'. Also for pulling frames or scene timings from a screen recording. Do NOT use for planning/scripting a reel (reels-content-pipeline), generating new AI footage (channel skills / Higgsfield), or uploading/posting."
---

# FFmpeg Video Editor

Adapted from the open-source ffmpeg-video-editor skill (MIT, bryanwhl/ffmpeg-video-editor). Use this skill for any video/audio editing request by constructing correct `ffmpeg` command lines. Always probe input files first, then pick the operation below. Work on a copy of the person's file, never the upload itself, and send the result back as a file.

## Steps

1. **Copy** the person's file to a working folder; never edit the upload itself.
2. **Probe** it (below): resolution, fps, duration, codecs, whether there is an audio stream.
3. **Pick the operation** from the sections below. For anything going to Reels/Shorts/TikTok, also apply **Export for Reach**.
4. **Run** the command; re-encode when clips differ in size/fps/codec.
5. **Check the result** (last section): 2-3 frames at busy moments + duration with ffprobe.
6. **Send the result back as a file.**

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

## Export for Reach (알고리즘에 잘 뜨는 출력)

Reach comes first, then making sure the promoted thing is clearly seen. Edits that help:

- **Vertical 9:16, full screen, no borders.** 1080x1920. Instagram's recommendation guidance asks for high-resolution 9:16 vertical video with no borders, text not covering most of the screen, and no watermarks or blurry/low-quality footage. Prefer center-crop over blurred-bar fill when the subject allows it.
- **Hook on the first frame.** Open on the strongest moment — no logo or intro. Move it to the front if needed (below). The first frame is also what people see before the video starts.
- **Burn captions in** (Draw Text / Burn Subtitles sections) inside the safe area, large and high-contrast; most viewers watch muted.
- **Loop cut.** Make the last moment flow back into the first so replays happen naturally (YouTube counts replays as Shorts views since 2025-03-31).
- **Length.** Cut to what the content can hold. Instagram recommends to non-followers only reels of 3 minutes or less. Trim dead air at the start and end.
- **Promo placement.** Keep any product/link/CTA out of the first 3 seconds; show it inside the content and once clearly at the end (last 2-3 s).
- **Upload quality.** Upload a high-quality master and let the platform re-compress; no watermarks from other apps.

```bash
# Upload master: 1080x1920, 30fps, high quality H.264 + AAC, faststart
# (practical high-quality settings, not an official platform spec)
ffmpeg -i reels.mp4 -c:v libx264 -crf 18 -preset slow -profile:v high -pix_fmt yuv420p -r 30 -maxrate 12M -bufsize 24M -g 60 -c:a aac -b:a 192k -ar 48000 -movflags +faststart upload.mp4

# Hook first: move the 5.0-6.5s moment to the very start, then play from 0
ffmpeg -i in.mp4 -filter_complex "[0:v]trim=5:6.5,setpts=PTS-STARTPTS[hv];[0:a]atrim=5:6.5,asetpts=PTS-STARTPTS[ha];[0:v]trim=0:8,setpts=PTS-STARTPTS[mv];[0:a]atrim=0:8,asetpts=PTS-STARTPTS[ma];[hv][ha][mv][ma]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac hookfirst.mp4

# Loop cut: crossfade the last 0.5s into the first frame (offset = duration - 0.5; here duration 8s)
ffmpeg -i in.mp4 -filter_complex "[0:v]split[main][hd];[hd]trim=0:0.5,setpts=PTS-STARTPTS[head];[main][head]xfade=transition=fade:duration=0.5:offset=7.5[v]" -map "[v]" -map 0:a -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -shortest loop.mp4

# Caption inside the bottom safe area (350px above the bottom edge)
ffmpeg -i reels.mp4 -vf "drawtext=text='자막':fontfile=/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc:fontsize=72:fontcolor=white:borderw=5:bordercolor=black:x=(w-text_w)/2:y=h-350-text_h" -c:a copy safe.mp4
```

Replace the times (5, 6.5, 8, 7.5) with values from ffprobe for the actual clip. The hook-first and loop examples need an audio stream; for silent clips drop the audio parts.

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

## Pitfalls

- Never edit the person's upload in place — work on a copy.
- Don't skip probing; times, sizes and audio presence come from ffprobe.
- `-c copy` concat only works when clips share size, frame rate and codec; otherwise re-encode first. A stream-copy trim also cuts on keyframes, so use the re-encode trim when it must be exact.
- `atempo` accepts only 0.5-2.0 per filter; chain it for bigger changes.
- Korean text needs a CJK font (`fc-list :lang=ko`); default fonts show boxes.
- Keep captions out of the top ~250px and bottom ~350px (app UI).
- Leave music out unless the person supplies a licensed track; suggest platform audio when posting.
- For Reels/Shorts/TikTok: no logo/intro on the first frame, no borders, no other apps' watermarks, nothing promotional in the first 3 seconds.
- `xfade` needs both inputs at the same size/fps; `offset` must be less than the first clip's duration.

## Checking the Result

Before sending, pull 2-3 frames at busy moments (`ffmpeg -ss T -i out.mp4 -frames:v 1 chk.jpg`) and look at them, and confirm duration with ffprobe.

## Completion Checklist

- [ ] Worked on a copy; input probed
- [ ] Command matches the request (and Export for Reach applied for short-form uploads: 9:16, hook on first frame, captions burned in safe area, loop if it fits, length trimmed)
- [ ] Korean text rendered with a CJK font, inside the safe area
- [ ] 2-3 frames at busy moments checked by eye; duration confirmed with ffprobe
- [ ] Result sent back as a file
