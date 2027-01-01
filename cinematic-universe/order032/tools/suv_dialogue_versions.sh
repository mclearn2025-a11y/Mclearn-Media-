#!/usr/bin/env bash
# Order 032-C, Assignment D: SUV (Chapter Three opening) dialogue versions.
# Builds five deliverables from the Gemini SUV clip without touching the original.
# Usage: suv_dialogue_versions.sh <SUV.mp4> <out_dir> <text_bubbles.ass> [music_bed.wav]
# Refuses to overwrite existing outputs (ffmpeg -n).
set -euo pipefail
SRC="$1"; OUT="$2"; ASS="$3"; BED="${4:-}"
mkdir -p "$OUT"
# This ffmpeg build exits 0 when -n refuses, so refuse explicitly before any work.
for f in SUV_ORIGINAL_dialogue.mp4 SUV_dialogue_ORIGINAL.wav SUV_dialogue_CLEANED_isolated.wav SUV_CLEANED_dialogue.mp4 \
         SUV_SILENT_text_bubbles.mp4 SUV_dialogue_MUSIC_UNDER.wav SUV_MUSIC_UNDER_dialogue.mp4; do
  [ -e "$OUT/$f" ] && { echo "REFUSED: $OUT/$f exists; choose a new output folder" >&2; exit 3; }
done
[ -e "$SRC" ] || { echo "missing source $SRC" >&2; exit 2; }

# 1. Original: stream copy of the clip, plus its audio as 24-bit WAV.
ffmpeg -v error -n -i "$SRC" -c copy "$OUT/SUV_ORIGINAL_dialogue.mp4"
ffmpeg -v error -n -i "$SRC" -vn -c:a pcm_s24le "$OUT/SUV_dialogue_ORIGINAL.wav"

# 2. Cleaned + isolated dialogue WAV.
#    highpass 70 Hz removes the 39 Hz road rumble; afftdn -8 dB broadband noise;
#    afftdn delays audio by exactly 1200 samples (25.0 ms at 48 kHz, measured), so the
#    delay is trimmed off the front and padded at the end to keep lip sync at 0 samples.
#    +5 dB make-up gain (peak stays below -0.5 dBFS). No music is touched.
CLEAN="highpass=f=70:poles=2,afftdn=nr=8:nf=-45:tn=1,atrim=start_sample=1200,asetpts=PTS-STARTPTS,apad=pad_len=1200,volume=5.0dB"
ffmpeg -v error -n -i "$OUT/SUV_dialogue_ORIGINAL.wav" -af "$CLEAN" -c:a pcm_s24le "$OUT/SUV_dialogue_CLEANED_isolated.wav"
ffmpeg -v error -n -i "$SRC" -i "$OUT/SUV_dialogue_CLEANED_isolated.wav" -map 0:v -map 1:a \
  -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart "$OUT/SUV_CLEANED_dialogue.mp4"

# 3. Silent / text-bubble version: dialogue removed, speech shown as labelled bubbles.
ffmpeg -v error -n -i "$SRC" -f lavfi -t 10 -i anullsrc=r=48000:cl=stereo -map 0:v -map 1:a \
  -vf "ass=$ASS" -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 128k \
  -shortest -movflags +faststart "$OUT/SUV_SILENT_text_bubbles.mp4"

# 4. Music-under: cleaned dialogue over a music bed, bed ducked under speech (sidechain).
#    The bed is passed in; it is not remastered, only level-ducked.
#    alimiter looks ahead 5 ms (240 samples at 48 kHz); that delay is trimmed back out.
if [ -n "$BED" ]; then
  ffmpeg -v error -n -i "$OUT/SUV_dialogue_CLEANED_isolated.wav" -i "$BED" -filter_complex \
   "[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:10[bed];\
    [0:a]aresample=48000,aformat=channel_layouts=stereo,asplit[d][sc];\
    [bed][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[duck];\
    [duck][d]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.79:level=false:attack=5,atrim=start_sample=240,asetpts=PTS-STARTPTS,apad=pad_len=240[m]" \
   -map "[m]" -c:a pcm_s24le "$OUT/SUV_dialogue_MUSIC_UNDER.wav"
  ffmpeg -v error -n -i "$SRC" -i "$OUT/SUV_dialogue_MUSIC_UNDER.wav" -map 0:v -map 1:a \
    -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart "$OUT/SUV_MUSIC_UNDER_dialogue.mp4"
fi
echo SUV_DONE
