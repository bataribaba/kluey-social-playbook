#!/usr/bin/env python3
"""Reverse-engineer how a video was edited.

Usage:
  analyze.py <youtube-url-or-local-file> [--out DIR] [--video FILE] [--sample 2]
             [--whisper small.en] [--no-transcript]

Every frame is scored for scene change; frames are sampled for visual review;
audio is measured for silences and loudness; speech is transcribed with word
timestamps. Output is evidence (JSON + contact sheets) for an agent to read.
"""
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path


def run(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def fmt(t):
    m, s = divmod(t, 60)
    return f"{int(m):02d}:{s:05.2f}"


def fetch(url, out):
    """Metadata, captions and (if needed) the video itself via yt-dlp."""
    base = str(out / "src")
    run(["yt-dlp", "--skip-download", "--ignore-errors", "--write-info-json",
         "-o", base, url])
    # Captions are often blocked (429 / PO token). Try once; transcript falls back to whisper.
    run(["yt-dlp", "--skip-download", "--ignore-errors", "--write-subs", "--write-auto-subs",
         "--sub-langs", "en-orig,en", "--sub-format", "json3", "-o", base, url])
    vids = list(out.glob("src.mp4"))
    if not vids:
        r = run(["yt-dlp", "-f", "bv*[height<=720][ext=mp4]+ba[ext=m4a]/b[height<=720]/b",
                 "--merge-output-format", "mp4", "-o", base + ".%(ext)s", url])
        vids = list(out.glob("src.mp4"))
        if not vids:
            sys.exit("Video download failed. Pass --video with a local copy.\n" + r.stderr[-800:])
    return vids[0]


def probe(video):
    r = run(["ffprobe", "-v", "error", "-show_entries",
             "format=duration:stream=codec_type,width,height,r_frame_rate",
             "-of", "json", str(video)])
    d = json.loads(r.stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    n, den = v["r_frame_rate"].split("/")
    return {"duration": float(d["format"]["duration"]), "width": v["width"],
            "height": v["height"], "fps": round(int(n) / int(den), 3)}


def scene_scores(video, out):
    """Scene-change score for every frame (ffmpeg scdet)."""
    f = out / "scdet.txt"
    run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-an", "-vf",
         f"scale=320:-2,scdet=threshold=1:sc_pass=0,metadata=print:file={f.name}",
         "-f", "null", "-"], cwd=out)
    rows, pts = [], None
    for line in open(f):
        m = re.search(r"pts_time:([\d.]+)", line)
        if m:
            pts = float(m.group(1))
        m = re.search(r"lavfi\.scd\.score=([\d.]+)", line)
        if m:
            rows.append((pts, float(m.group(1))))
    return rows


def classify_cuts(scores, min_gap=0.25):
    """Peaks above 1.5 → cut candidates. ≥8 hard cut, 3–8 cut/punch-in, 1.5–3 subtle."""
    cuts = []
    for t, s in scores:
        if s < 1.5:
            continue
        if cuts and t - cuts[-1]["t"] < min_gap:
            if s > cuts[-1]["score"]:
                cuts[-1].update(t=t, score=s)
            continue
        cuts.append({"t": t, "score": s})
    for c in cuts:
        c["kind"] = "hard" if c["score"] >= 8 else "cut" if c["score"] >= 3 else "subtle"
        c["ts"] = fmt(c["t"])
    return cuts


def shots_from(cuts, duration, kinds=("hard", "cut")):
    edges = [0.0] + [c["t"] for c in cuts if c["kind"] in kinds] + [duration]
    return [{"start": a, "end": b, "len": round(b - a, 2), "ts": fmt(a)}
            for a, b in zip(edges, edges[1:]) if b - a > 0.05]


def audio_stats(video, out):
    r = run(["ffmpeg", "-hide_banner", "-i", str(video), "-vn", "-af",
             "silencedetect=noise=-35dB:d=0.35,ebur128=peak=true", "-f", "null", "-"])
    err = r.stderr
    silences, start = [], None
    for line in err.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", line)
        if m:
            start = float(m.group(1))
        m = re.search(r"silence_end: ([\d.]+) \| silence_duration: ([\d.]+)", line)
        if m and start is not None:
            silences.append({"start": start, "end": float(m.group(1)), "dur": float(m.group(2))})
            start = None
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    lra = re.findall(r"LRA:\s+([\d.]+) LU", err)
    peak = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    return {"integrated_lufs": float(lufs[-1]) if lufs else None,
            "lra": float(lra[-1]) if lra else None,
            "true_peak_dbfs": float(peak[-1]) if peak else None,
            "silences": silences}


def captions_from_json3(out):
    for name in ("src.en-orig.json3", "src.en.json3"):
        p = out / name
        if p.exists():
            d = json.load(open(p))
            words = []
            for ev in d.get("events", []):
                t0 = ev.get("tStartMs", 0) / 1000
                for seg in ev.get("segs") or []:
                    w = seg.get("utf8", "").strip()
                    if w:
                        words.append({"t": t0 + seg.get("tOffsetMs", 0) / 1000, "w": w})
            if words:
                return {"source": "youtube-captions", "words": words}
    return None


def whisper(video, out, model):
    # Decode with ffmpeg ourselves: faster-whisper's PyAV decoder breaks across av versions.
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    from faster_whisper import WhisperModel
    m = WhisperModel(model, device="cpu", compute_type="int8")
    segs, _ = m.transcribe(audio, word_timestamps=True, vad_filter=False)
    segments, words = [], []
    for s in segs:
        segments.append({"start": s.start, "end": s.end, "text": s.text.strip()})
        for w in s.words or []:
            words.append({"t": w.start, "end": w.end, "w": w.word.strip()})
    return {"source": f"faster-whisper:{model}", "segments": segments, "words": words}


def frames_and_sheets(video, out, info, sample, cols=6, rows=5):
    """One frame every `sample` s, tiled into timestamped contact sheets."""
    fdir = out / "frames"
    shutil.rmtree(fdir, ignore_errors=True)
    fdir.mkdir()
    run(["ffmpeg", "-hide_banner", "-i", str(video), "-vf",
         f"fps=1/{sample},scale=384:-2", "-q:v", "4", str(fdir / "f%05d.jpg")])
    from PIL import Image, ImageDraw
    files = sorted(fdir.glob("f*.jpg"))
    sdir = out / "sheets"
    shutil.rmtree(sdir, ignore_errors=True)
    sdir.mkdir()
    per = cols * rows
    sheets = []
    for i in range(0, len(files), per):
        batch = files[i:i + per]
        w, h = Image.open(batch[0]).size
        sheet = Image.new("RGB", (cols * w, rows * h), "black")
        d = ImageDraw.Draw(sheet)
        for j, f in enumerate(batch):
            x, y = (j % cols) * w, (j // cols) * h
            sheet.paste(Image.open(f), (x, y))
            t = (i + j) * sample
            d.rectangle([x, y, x + 62, y + 16], fill="black")
            d.text((x + 3, y + 2), fmt(t)[:-3], fill="yellow")
        p = sdir / f"sheet_{len(sheets):03d}_{fmt(i * sample)[:-3].replace(':', 'm')}s.jpg"
        sheet.save(p, quality=82)
        sheets.append(str(p.relative_to(out)))
    return sheets


def cut_pairs(video, out, cuts, limit=80):
    """Before/after stills around the strongest cuts, for transition review."""
    pdir = out / "cuts"
    shutil.rmtree(pdir, ignore_errors=True)
    pdir.mkdir()
    from PIL import Image
    top = sorted([c for c in cuts if c["kind"] != "subtle"], key=lambda c: -c["score"])[:limit]
    for c in sorted(top, key=lambda c: c["t"]):
        a, b = pdir / "a.jpg", pdir / "b.jpg"
        for t, p in ((max(c["t"] - 0.1, 0), a), (c["t"] + 0.05, b)):
            run(["ffmpeg", "-y", "-ss", f"{t:.3f}", "-i", str(video), "-frames:v", "1",
                 "-vf", "scale=384:-2", str(p)])
        if a.exists() and b.exists():
            A, B = Image.open(a), Image.open(b)
            im = Image.new("RGB", (A.width + B.width + 6, A.height), "red")
            im.paste(A, (0, 0)); im.paste(B, (A.width + 6, 0))
            name = f"cut_{c['ts'].replace(':', 'm')}.jpg"
            im.save(pdir / name, quality=80)
            c["pair"] = f"cuts/{name}"
    for p in (pdir / "a.jpg", pdir / "b.jpg"):
        p.unlink(missing_ok=True)


def pacing(shots, words, duration):
    lens = sorted(s["len"] for s in shots)
    med = lens[len(lens) // 2] if lens else 0
    wpm = len(words) / (duration / 60) if words else None
    per_min = [0] * (int(duration // 60) + 1)
    for s in shots[1:]:
        per_min[int(s["start"] // 60)] += 1
    return {"shot_count": len(shots), "median_shot_s": med,
            "mean_shot_s": round(sum(lens) / len(lens), 2) if lens else 0,
            "cuts_per_minute": per_min, "words_per_minute": round(wpm, 1) if wpm else None}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("--out")
    ap.add_argument("--video", help="local copy to use instead of downloading")
    ap.add_argument("--sample", type=float, default=2.0)
    ap.add_argument("--whisper", default="small.en")
    ap.add_argument("--no-transcript", action="store_true")
    a = ap.parse_args()

    is_url = a.source.startswith("http")
    vid_id = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", a.source) if is_url else None
    out = Path(a.out or f"runs/{vid_id.group(1) if vid_id else Path(a.source).stem}").resolve()
    out.mkdir(parents=True, exist_ok=True)

    meta = {}
    if is_url:
        if a.video:  # local copy supplied: still pull metadata + captions from the URL
            video = Path(a.video).resolve()
            for extra in (["--write-info-json"], ["--write-subs", "--write-auto-subs",
                          "--sub-langs", "en-orig,en", "--sub-format", "json3"]):
                run(["yt-dlp", "--skip-download", "--ignore-errors", *extra,
                     "-o", str(out / "src"), a.source])
        else:
            video = fetch(a.source, out)
        ij = out / "src.info.json"
        if ij.exists():
            d = json.load(open(ij))
            meta = {k: d.get(k) for k in ("title", "channel", "upload_date", "view_count",
                                          "like_count", "duration", "description", "tags")}
            meta["chapters"] = d.get("chapters")
            meta["heatmap"] = d.get("heatmap")  # YouTube "most replayed" curve, if present
    else:
        video = Path(a.source).resolve()

    print("probe…", file=sys.stderr)
    info = probe(video)
    print("scene scores (every frame)…", file=sys.stderr)
    scores = scene_scores(video, out)
    cuts = classify_cuts(scores)
    shots = shots_from(cuts, info["duration"])
    print("audio…", file=sys.stderr)
    audio = audio_stats(video, out)
    transcript = None
    if not a.no_transcript:
        transcript = captions_from_json3(out)
        if not transcript:
            print(f"transcribing ({a.whisper})…", file=sys.stderr)
            transcript = whisper(video, out, a.whisper)
    print("frames + contact sheets…", file=sys.stderr)
    sheets = frames_and_sheets(video, out, info, a.sample)
    print("cut pairs…", file=sys.stderr)
    cut_pairs(video, out, cuts)

    words = transcript["words"] if transcript else []
    report = {"source": a.source, "video": str(video), "meta": meta, "info": info,
              "frames_scored": len(scores), "pacing": pacing(shots, words, info["duration"]),
              "audio": audio, "cuts": cuts, "shots": shots, "sheets": sheets,
              "sheet_seconds": a.sample * 30, "transcript": transcript}
    json.dump(report, open(out / "report.json", "w"), indent=1)
    if transcript:
        with open(out / "transcript.txt", "w") as f:
            if transcript.get("segments"):
                for s in transcript["segments"]:
                    f.write(f"[{fmt(s['start'])}] {s['text']}\n")
            else:  # caption words → ~8 s lines
                line, t0 = [], 0.0
                for x in words:
                    if not line:
                        t0 = x["t"]
                    line.append(x["w"])
                    if x["t"] - t0 > 8:
                        f.write(f"[{fmt(t0)}] {' '.join(line)}\n")
                        line = []
                if line:
                    f.write(f"[{fmt(t0)}] {' '.join(line)}\n")
    print(json.dumps({"out": str(out), "frames_scored": len(scores), "shots": len(shots),
                      "cuts": {k: sum(c["kind"] == k for c in cuts) for k in ("hard", "cut", "subtle")},
                      "sheets": len(sheets), "pacing": report["pacing"],
                      "lufs": audio["integrated_lufs"],
                      "transcript": transcript["source"] if transcript else None}, indent=1))


if __name__ == "__main__":
    main()
