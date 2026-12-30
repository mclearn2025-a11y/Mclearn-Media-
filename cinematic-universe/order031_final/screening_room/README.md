# McLearn Media Screening Room (private review build)
Plain HTML/JS. No build step, no outside services.

## Run
Serve this folder with any web server that supports byte-range requests, which video seeking needs. For example: `python3 -m pip install rangehttpserver && python3 -m RangeHTTPServer 8080`. Then open http://localhost:8080. Opening index.html as a local file won't work, because the browser blocks loading chapters.json that way.

## Add or update a chapter
Edit `chapters.json` only:
- `status`: available | in-production | hidden
- `sources`: wide, vertical, wideSmall, verticalSmall
- `captions`: VTT tracks
- `burnedInLyrics`: true keeps captions off by default
- `transitionAfter`: `{to, wide, vertical}` plays between two available chapters

Put the video files in `media/`.

## Features
- Play All with transitions, and auto-next with a countdown that can be cancelled.
- Fullscreen; iPhone Safari uses the native player.
- Resume per chapter (stored in this browser only).
- Captions toggle.
- Shape: Auto, Widescreen or Vertical. Data saver picks the small copies.
- Keyboard: space play, f fullscreen, c captions, n next.

## Tests
- `node tests/core.test.js`: logic, 20 checks.
- `python3 tests/browser.test.py`: real Chrome, desktop and phone, 21 checks. Needs Playwright, Chrome and rangehttpserver.

Media files are not included in the code zip. Copy the delivered MP4s into `media/`.
