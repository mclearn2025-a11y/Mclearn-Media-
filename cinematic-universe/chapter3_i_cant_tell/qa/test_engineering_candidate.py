#!/usr/bin/env python3
"""Independent synthetic test of the Option B v3 *Engineering Candidate* (MKV/PCM path).
Written by Claude for the 2026-12-24 QA transfer. Uses a temp folder only; never touches real assets.
Checks: dry-run, refusals, 7313 frames, 16 cuts on the right frame, song kept sample-for-sample
(16-bit WAV vs 24-bit master), song placement 12.000-233.880 s, SRT track in the MKV, export to MP4,
captions in the MP4, checksum ledger, and refusal to overwrite."""
import array, hashlib, json, math, pathlib, subprocess, sys, tempfile, wave, os
E = pathlib.Path(sys.argv[1]).resolve()          # folder with build_extended.py / export_delivery.py / manifest
M = json.loads((E / "I_Cant_Tell_Option_B_Manifest.json").read_text()); F = M["frame_counts"]
fails = 0
def ok(n, g, info=""):
    global fails; fails += not g; print(("PASS " if g else "FAIL ") + n, info, flush=True)
def py(s, *a): return subprocess.run([sys.executable, str(E / s), *map(str, a)], capture_output=True, text=True)
def raw(*a): return subprocess.run(["ffmpeg", "-v", "error", *map(str, a), "-"], capture_output=True).stdout
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def refused(n, r): ok("refuses " + n, r.returncode != 0 and "Traceback" not in r.stderr, r.stderr.strip()[-120:])
with tempfile.TemporaryDirectory(dir=os.environ.get("MCLEARN_TMP") or None) as t:
    t = pathlib.Path(t)
    def slates(d, size, less=0):
        (t / d).mkdir()
        for i, n in enumerate(F):
            k = n - 1 if less and i == 0 else n + 15
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", f"color=c=0x{(16 + 14 * i) * 0x10101:06x}:s={size}:r=30",
                            "-frames:v", str(k), "-c:v", "libx264", "-preset", "ultrafast", str(t / d / f"scene_{i:02d}.mp4")], check=True)
    slates("wide", "1920x1080"); slates("tall", "1080x1920"); slates("wide_small", "640x360")
    n = 10650240        # 221.88 s at 48 kHz
    s = array.array("h", (int((26000 if i < 4800 or i >= n - 4800 else 1600) * math.sin(i * .1309)) for i in range(n) for _ in (0, 1)))
    with wave.open(str(t / "song.wav"), "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000); w.writeframes(s.tobytes())
    srt = "1\n00:00:01,000 --> 00:00:03,000\nPrelude slate\n\n2\n00:00:12,500 --> 00:00:14,000\nSong slate\n\n3\n00:03:51,000 --> 00:03:53,880\nLast slate\n\n4\n00:03:53,880 --> 00:04:02,880\nTeaser slate\n"
    (t / "all.srt").write_text(srt)
    def build(d, asp, out, *x): return py("build_extended.py", "--assets", t / d, "--wav", t / "song.wav", "--aspect", asp, "--srt", t / "all.srt", "--out", t / out, *x)
    r = build("wide", "16x9", "dry.mkv", "--dry-run"); ok("dry-run", r.returncode == 0, r.stdout.strip()[-80:] + r.stderr[-200:])
    refused("non-native 640x360 clips", build("wide_small", "16x9", "x.mkv"))
    refused("widescreen clips for vertical", build("wide", "9x16", "y.mkv"))
    (t / "m").mkdir(); before = sha(t / "song.wav")
    for d, asp in (("wide", "16x9"), ("tall", "9x16")):
        r = build(d, asp, f"m/I_Cant_Tell_Extended_{asp}_Master.mkv")
        ok(f"{asp} master built, WAV unchanged", r.returncode == 0 and sha(t / "song.wav") == before, r.stderr[-300:])
    refused("overwriting a master", build("wide", "16x9", "m/I_Cant_Tell_Extended_16x9_Master.mkv"))
    mk = t / "m/I_Cant_Tell_Extended_16x9_Master.mkv"
    if mk.is_file():
        pr = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(mk)]))
        ok("master audio is PCM", any(x.get("codec_name", "").startswith("pcm_") for x in pr["streams"]), [x.get("codec_name") for x in pr["streams"]])
        a = raw("-i", mk, "-map", "0:a", "-c:a", "pcm_s16le", "-f", "s16le")          # 24-bit -> 16-bit is exact for 16-bit-origin samples
        ok("song in master is sample-for-sample the WAV", a[576000 * 4:576000 * 4 + len(s) * 2] == s.tobytes(), f"audio bytes {len(a)}")
        g = raw("-i", mk, "-vf", "scale=2:2,format=gray", "-f", "rawvideo")[::4]
        cuts = [i for i in range(1, len(g)) if abs(g[i] - g[i - 1]) > 5]
        ok("master 7313 frames, 16 cuts on the right frame", len(g) == 7313 and cuts == [sum(F[:i]) for i in range(1, 17)], f"{len(g)} frames")
        sub = raw("-i", mk, "-map", "0:s:0", "-f", "srt").decode().replace("\r", "")
        ok("captions in the MKV match the SRT", sub.strip() == srt.strip())
    r = py("export_delivery.py", "--input-dir", t / "m", "--output-dir", t / "d"); ok("export", r.returncode == 0, r.stderr[-300:])
    led = [x.split() for p in (t / "d").glob("*.txt") for x in p.read_text().splitlines()]
    ok("checksum list matches both files", len(led) == 2 and all(sha(t / "d" / x[1]) == x[0] for x in led))
    for asp in ("16x9", "9x16"):
        f = t / "d" / f"I_Cant_Tell_Extended_{asp}_Final.mp4"
        if not f.is_file(): ok(f"{asp} final exists", False); continue
        g = raw("-i", f, "-vf", "scale=2:2,format=gray", "-f", "rawvideo")[::4]
        cuts = [i for i in range(1, len(g)) if abs(g[i] - g[i - 1]) > 5]
        ok(f"{asp} final 7313 frames, 16 cuts", len(g) == 7313 and cuts == [sum(F[:i]) for i in range(1, 17)], len(g))
        b = array.array("h", raw("-i", f, "-map", "0:a", "-ac", "1", "-ar", "48000", "-f", "s16le")); loud = [i for i in range(len(b)) if abs(b[i]) > 12000]
        ok(f"{asp} song runs 12.000 to 233.880 s in AAC", bool(loud) and abs(loud[0] / 48000 - 12) < .003 and abs(loud[-1] / 48000 - 233.88) < .003,
           f"{loud[0] / 48000:.4f} {loud[-1] / 48000:.4f}" if loud else "silent")
        sub = raw("-i", f, "-map", "0:s:0", "-f", "srt").decode().replace("\r", ""); ok(f"{asp} captions in the MP4 match", sub.strip() == srt.strip())
    for f in (t / "d").glob("*.mp4"): f.unlink()
    refused("overwriting the checksum list", py("export_delivery.py", "--input-dir", t / "m", "--output-dir", t / "d"))
print("ALL PASSED" if not fails else f"{fails} FAILED")
