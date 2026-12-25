#!/bin/sh
# Scene-filled 16:9 release from the 9:16 master. The full vertical picture (608x1080) stays centred,
# never cropped or stretched. Each side is filled by extending the picture's own edge outward
# (stretched edge colour blended with a soft mirror of the nearby scene), shaded toward the outer
# edge, and joined to the picture with a 28 px feather so there is no visible seam.
# Usage: make_16x9_scenefill.sh IN_9x16.mp4 OUT_16x9.mp4 [ASSET_DIR] [extra ffmpeg args e.g. -ss 30 -t 6]
set -e
IN="$1"; OUT="$2"; A="${3:-$(dirname "$0")/wide_assets}"; shift 3 2>/dev/null || shift $#
[ "$IN" = "$OUT" ] && { echo "refusing to overwrite input"; exit 1; }
[ -e "$OUT" ] && { echo "refusing to overwrite: $OUT"; exit 1; }
ffmpeg -n -nostdin -v error -stats "$@" -i "$IN" \
 -loop 1 -i "$A/shade_left.png" -loop 1 -i "$A/shade_right.png" -loop 1 -i "$A/feather.png" -filter_complex "\
[0:v]scale=608:1080,setsar=1,format=gbrp,split=5[fg][le][re][lm][rm];\
[le]crop=12:1080:0:0,scale=170:270,gblur=sigma=0.6:sigmaV=10,scale=680:1080[les];\
[lm]crop=304:1080:0:0,hflip,scale=170:270,gblur=sigma=12:steps=3,scale=680:1080[lms];\
[les][lms]blend=all_expr='A*0.6+B*0.4'[lb];\
[re]crop=12:1080:596:0,scale=170:270,gblur=sigma=0.6:sigmaV=10,scale=680:1080[res];\
[rm]crop=304:1080:304:0,hflip,scale=170:270,gblur=sigma=12:steps=3,scale=680:1080[rms];\
[res][rms]blend=all_expr='A*0.6+B*0.4'[rb];\
[lb]format=yuv420p[lb2];[rb]format=yuv420p[rb2];\
[lb2][1:v]overlay=0:0:shortest=1[ls];[rb2][2:v]overlay=0:0:shortest=1[rs];\
[fg]format=yuv420p[fg2];[3:v]format=gray[fm];[fg2][fm]alphamerge[fga];\
color=black:s=1920x1080:r=30[bg];\
[bg][ls]overlay=0:0:shortest=1[c1];[c1][rs]overlay=1240:0:shortest=1[c2];[c2][fga]overlay=656:0:shortest=1,format=yuv420p[v]" \
 -map "[v]" -map 0:a? -c:a copy -c:v libx264 -preset medium -crf 18 -maxrate 10M -bufsize 20M \
 -movflags +faststart "$OUT"
