# Scene 00 Build Kit — QA (Claude, 2026-12-25)
Kit tested: `McLearn_Scene00_Build_Kit.zip`, SHA-256 of `build_scene00.py` in the table below.
Test plates: synthetic 60 px grid images (not real composites); no approved Michael/MP composite exists in this session.

## Results (tests actually run)
| Check | Original kit (v1) | v2 (this folder) |
|---|---|---|
| Builds 16:9 and 9:16, 360 frames, 30 fps, native size | PASS | PASS |
| Refuses overwrite / missing plate / wrong-size plate | PASS / PASS / PASS (v2 tested) | PASS / PASS / PASS |
| Bubble timing MICHAEL 3.2–6.2 s, MP 6.6–9.8 s (both shapes) | PASS (frame-exact) | PASS (frame-exact) |
| Zoom smoothness, error vs ideal centred zoom | **max 1.93–1.95 px, jerks up to 1.93 px** (zoompan moves in whole-pixel steps) | **max 0.26–0.30 px, jerks ≤0.50 px** |

## Defects
1. Visible stair-step judder in the slow zoom (v1): ffmpeg `zoompan` rounds the crop position to whole pixels of a
   source enlarged only 1.08×. Fixed in v2 by rendering each frame with sub-pixel resampling (same framing, same
   1.000→1.054 zoom).
2. Timing mismatch with the Chapter Three prelude captions: the bubbles show at 3.2–6.2 s and 6.6–9.8 s, but the
   prelude SRT cues run 0–6 s (Michael) and 6–12 s (MP). If both are shown, the caption appears before its bubble.
   Decision needed: align the SRT to the bubbles, or leave the prelude lines as bubbles only.
3. Bubble font was DejaVu Sans (off-brand); v2 uses Inter SemiBold when installed (falls back to DejaVu).
4. Bubble placement is fixed (16:9: Michael left, MP right; 9:16: Michael top, MP bottom). It must be checked against
   where Michael and MP actually sit in the approved composites.

## Not run
- Any test with real approved composite plates (none supplied).
- Audio: the kit makes silent plates by design; the WAV must start at 12.000 s in the final composition.

## Update v2.1 (ChatGPT audit point)
- Confirmed: the original kit, run with `--mode both` and the 9:16 plate missing, renders and leaves the 16:9 MP4 behind,
  then fails (half-finished build).
- v2.1 adds a preflight that checks every plate size, every output name and every bubble fit before rendering anything.
  Tested: with the 9:16 plate missing it stops with "preflight failed, nothing rendered" and 0 files written.
