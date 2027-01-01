# Order 032-C / 032-D / 034 — Claude engineering notes (non-sensitive)

No media, lyrics, captions, photographs or character files are in this folder. The private package `Order032_Claude/` went to the owner separately.

## Defect found and fixed: noise filter delays audio by 25 ms
ffmpeg `afftdn` outputs audio 1,200 samples late at 48 kHz (25.0 ms, measured by cross-correlation). The Order 031 Chapter One dialogue cleanup, and the first SUV cleanup, did not remove this delay. As a result the cleaned speech was 25 ms behind the picture and doubled at the 15.7 s crossfade.
- `tools/ch1_dewhistle_v2.py` measures the delay and removes it. It refuses to overwrite and trims gain instead of clipping. Result: 0-sample sync against the exact source; see `qa/ch1_opening_v1_vs_v2.txt`.
- `tools/suv_dialogue_versions.sh` removes the 1,200-sample afftdn delay and the 240-sample alimiter look-ahead. Outputs: original, cleaned/isolated, silent text-bubble, and music-under. It refuses up front if any output already exists, because this ffmpeg build exits 0 when `-n` refuses.

## Tools
- `tools/rejoin_by_hash.py` rejoins split files by choosing each part by its SHA-256, so part names are not trusted. Test: 17 shuffled parts → PASS; an existing output is refused (`qa/rejoin_test.log`).
- `tools/verify_media.py` records bytes, SHA-256, streams, counted frames and the full-decode result (`ffmpeg -xerror -f null`).

## Evidence
- `qa/ch4_waveform_vs_versionA.txt`: Claude's Chapter Four renders vs Version A, 0.0 ms, r ≥ 0.9999 at six points.
- `qa/chatgpt_r2_validator.log`: ChatGPT R2 validator, 22/22 tests PASS. The validator checks schema and hashes only; it is not release approval.

Public release: HOLD. No merge, force-push or deploy.

## Final Finishing Directive additions
- `tools/validate_tracker_032.py`: corrected tracker validator. Requires exact `true`/`false` Booleans, a real deliverable file with a matching SHA-256, an independent reviewer who is not the producer, and an owner approval reference on APPROVED rows. The release gate opens only with an owner release record that signs this tracker's exact SHA-256. Tests: `tests/test_validate_tracker_032.py` (21/21 PASS, 13 deliberately defective cases).
- `tools/ch2_prereveal_face_scan.py`: scans every pre-reveal frame with the official OpenCV Haar frontal and profile models and writes a contact sheet of every hit for a human look.
- `tools/build_closing_credits.py`: editable end credits, 16x9 and 9x16. Before rendering, it renders the text layer through libass and refuses if any glyph enters the outer 5% of the frame.
