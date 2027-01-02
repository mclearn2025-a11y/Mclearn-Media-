# Operation 100-C / C2 / C3: engineering notes (public-safe)

No media, lyrics, dialogue script, photographs or character files are in this folder. The private package went to the owner.

- `code/assemble_movie.py` is the modular movie assembler. The timeline has chapters plus slots SEQ01–SEQ09; each slot is a 1 s placeholder until its clip is set. Segments are cached by recipe hash. Frame timestamps are rebuilt from the frame number; each segment is an exact number of frames with exact audio samples (1,600 per frame); audio stays PCM until a single final AAC encode. No stretching (fit and pad, or blurred fill), and any upscale is recorded. Outputs are never overwritten.
- Defect caught by the assembler's own length check: the blurred-fill overlay dropped Chapter One's last frame (9,574 of 9,575) because of uneven source timestamps. Fixed (`fps` then `setpts=N/30/TB` before fitting); frame-clone padding removed so a shortfall always stops the build.
- `code/qa_movie.py` runs QA on an assembled edition: ffprobe JSON, SHA-256, full decode, exact frames and samples, per-chapter audio against the source at 48 kHz (lag in samples, r after lag), joint clicks, black and freeze spans (allowed only in placeholder slots or where the source itself holds the picture), Chapter Two reveal-gate frames, and caption bounds.
- `code/apply_gain_trims.py`: Pass 2 balance. Plain gain only (Chapter Four −1.3 dB: −14.3 → −15.6 LUFS, true peak −0.4 → −1.7 dBTP); video copied bit-for-bit. Results are in `qa/loudness_*.txt`.
- `code/captions_merge.py` builds one SRT/VTT per edition from each chapter's own caption file, shifted to the chapter's start; cue text is copied exactly.
- `code/export_scene_clips.py` exports per-scene MP4s (video copied) and review copies under a size cap.
- `code/scene_common.py` and `code/render_seq.py`: Blender 5.3.1 (pip `bpy`, CPU Cycles) procedural night street, McLearn Studios building and an unbranded SUV with wheel spin, suspension and brake lights, for seq01 and seq03. Blocked for production: no licensed vehicle model, no approved character rigs, no GPU (about 80 s per frame at half resolution).

QA results: widescreen and vertical v3 pass decode, length, 13/13 joins, black/freeze and captions; vertical passes 12/12 sync points. Widescreen has one sync reading at r 0.9973 (Chapter Two, a quiet passage). Diagnosed as the AAC encode: the lossless WAV master matches the source at r 0.9996, and the 0.04 ms lag is common to both. Recorded as flagged, not hidden.

Public release: HOLD. No merge, force-push or deployment.
