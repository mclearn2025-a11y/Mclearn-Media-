# The Screening Room: integration guide
One page (`index.html`) plus one list (`library.json`). The page never needs to change when chapters change.

## What it does (tested in Chrome, see tests/out)
- Lists every chapter. A viewer can pick any playable one; coming-soon chapters show their preview card.
- Continuous playback: when a chapter ends, an "Up next" countdown (`autoAdvanceSeconds`) starts the next one. When the next one isn't ready, its coming-soon card shows instead. Continuous play can be switched off.
- Picks the native file for the screen shape: vertical on phones and portrait tablets, widescreen on desktops and landscape. It never stretches one into the other. The view button forces either one, and turning the device swaps files at the same moment.
- Remembers where each chapter was stopped on that device and offers to resume.
- Lyrics/captions from WebVTT files. Chapters with `"lyricsInPicture": true` keep captions off so lyrics never appear twice; the viewer can still turn them on.
- A clear message if a video file is missing. Keyboard: Space = play/pause, Shift+→/← = next/previous chapter.
- Works on phone, tablet and desktop; safe-area aware; no outside fonts or scripts; works offline from any static host.

## Add a chapter (no rebuild)
Add an entry to `chapters` in library.json:
```json
{ "id": "ch2-who-am-i", "number": 2, "title": "Who Am I? (Remastered)", "artist": "MP",
  "status": "approved",                       // approved | internal_test | coming_soon
  "duration": 199,                            // seconds (for the progress bar)
  "lyricsInPicture": false,
  "sources":  { "wide": "media/ch2/ch2_wide.mp4", "vertical": "media/ch2/ch2_vertical.mp4" },
  "captions": { "wide": "captions/ch2.vtt", "vertical": "captions/ch2.vtt" },
  "teaser": "Shown while status is coming_soon." }
```
Order in the list = playback order. To switch on a coming-soon chapter, change its status and add its sources.

## Hosting
Any static host that serves byte ranges (Cloudflare Pages/R2, Netlify, GitHub Pages, a normal web server) works. Byte ranges are needed for seeking and resume; every common host supports them. Opening index.html straight from a folder won't load library.json (browser rule), so use a host or run a local server:
`python3 -m http.server` in this folder, then open http://localhost:8000.
Videos should be H.264/AAC MP4 with `+faststart` (all McLearn renders are).
**Nothing has been deployed.** Release is on HOLD.

## Tests
`python3 tests/test_screening_room.py cycleN`: needs Python Playwright and Google Chrome. It starts its own server with byte ranges and runs 29 checks on desktop 1440×900, phone 390×844 and tablet 820×1180 in both orientations, using the fixture library plus the real Chapter One files. Results: tests/out/results_cycleN.json, plus screenshots.
