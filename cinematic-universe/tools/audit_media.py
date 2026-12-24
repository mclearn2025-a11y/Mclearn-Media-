#!/usr/bin/env python3
"""Non-destructive inventory of local McLearn Media video masters.
Usage: python3 audit_media.py /path/to/McLearn/archive --output /path/to/manifest.csv
Requires ffprobe in PATH. Never edits media or makes network calls.
"""
import argparse, csv, hashlib, json, pathlib, subprocess, sys

EXTENSIONS = {".mp4", ".mov", ".m4v", ".mkv", ".wav", ".mp3", ".srt", ".png", ".jpg", ".jpeg", ".zip"}
HEADERS = ["file", "bytes", "sha256", "duration_sec", "width", "height", "video_codec", "audio_codec", "status"]

def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def probe(path):
    cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,codec_name,width,height", "-of", "json", str(path)]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, timeout=45, check=True)
        data = json.loads(p.stdout)
    except (OSError, subprocess.CalledProcessError, subprocess.TimeoutExpired, ValueError) as exc:
        return {"status": "probe_unavailable_or_failed: " + str(exc)[:100]}
    out = {"status": "probed"}
    if data.get("format", {}).get("duration"):
        out["duration_sec"] = data["format"]["duration"]
    for stream in data.get("streams", []):
        if stream.get("codec_type") == "video" and "video_codec" not in out:
            out.update(width=stream.get("width", ""), height=stream.get("height", ""), video_codec=stream.get("codec_name", ""))
        if stream.get("codec_type") == "audio" and "audio_codec" not in out:
            out["audio_codec"] = stream.get("codec_name", "")
    return out

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=pathlib.Path)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    args = parser.parse_args()
    root = args.archive.expanduser().resolve()
    if not root.is_dir():
        parser.error("archive must be an existing directory")
    dest = args.output.expanduser().resolve()
    if dest == root or (root in dest.parents and dest.suffix.lower() in EXTENSIONS):
        parser.error("output must not overwrite a media file")
    files = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in EXTENSIONS and p.resolve() != dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=HEADERS)
        writer.writeheader()
        for p in files:
            row = {"file": p.relative_to(root).as_posix(), "bytes": p.stat().st_size, "sha256": sha256(p)}
            if p.suffix.lower() in {".mp4", ".mov", ".m4v", ".mkv", ".wav", ".mp3"}:
                row.update(probe(p))
            else:
                row["status"] = "non-media-or-image"
            writer.writerow({k: row.get(k, "") for k in HEADERS})
            print(row["file"], file=sys.stderr)
    print(f"Audited {len(files)} files; wrote {dest}")

if __name__ == "__main__":
    main()
