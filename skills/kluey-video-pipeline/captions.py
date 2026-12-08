#!/usr/bin/env python3
"""Word-by-word captions in the Kluey look, as an .ass subtitle file for ffmpeg.

Usage:
  python3 captions.py voice.wav --terms "Prophase,Metaphase" --out captions.ass
  python3 captions.py voice.wav --model ~/models/ggml-small.en.bin --words 2

Needs whisper-cpp (brew install whisper-cpp) and a ggml model.
Download a model once: https://huggingface.co/ggerganov/whisper.cpp (ggml-small.en.bin).
"""
import argparse, json, os, re, subprocess, sys, tempfile

YELLOW, GREEN, RED, WHITE = "&H004AD8FF&", "&H0066E07A&", "&H004444FF&", "&H00FFFFFF&"

HEADER = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Kluey,{font},{size},&H00FFFFFF,&H00FFFFFF,&H00202020,&H80000000,-1,0,0,0,100,100,0,0,1,7,3,2,80,80,{marginv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""


def ts(sec):
    h, rem = divmod(max(sec, 0), 3600)
    m, s = divmod(rem, 60)
    return f"{int(h)}:{int(m):02d}:{s:05.2f}"


def find_model(path):
    cands = [path] if path else []
    cands += [os.path.expanduser(p) for p in (
        "~/models/ggml-small.en.bin", "~/.cache/whisper/ggml-small.en.bin",
        "/opt/homebrew/share/whisper-cpp/ggml-small.en.bin")]
    for c in cands:
        if c and os.path.exists(c):
            return c
    sys.exit("No whisper model found. Pass --model /path/to/ggml-small.en.bin")


def words(audio, model):
    tmp = tempfile.mkdtemp()
    wav = os.path.join(tmp, "a.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", audio, "-ac", "1", "-ar", "16000", wav], check=True)
    base = os.path.join(tmp, "w")
    cmd = ["whisper-cli", "-m", model, "-f", wav, "-ml", "1", "-oj", "-of", base, "-np"]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:  # some Macs crash on the GPU path
        subprocess.run(cmd + ["-ng"], check=True, capture_output=True)
    data = json.load(open(base + ".json"))
    out = []
    for seg in data["transcription"]:
        raw = seg["text"].replace('"', "")
        t = raw.strip()
        if not t or t.startswith("["):
            continue
        a, b = seg["offsets"]["from"] / 1000, seg["offsets"]["to"] / 1000
        # whisper splits words into tokens; a token without a leading space continues the last word
        if out and not raw.startswith(" "):
            out[-1][2] += t
            out[-1][1] = b
            continue
        out.append([a, b, t])
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("audio")
    p.add_argument("--out", default="captions.ass")
    p.add_argument("--model")
    p.add_argument("--terms", default="", help="comma list shown in yellow")
    p.add_argument("--names", default="", help="comma list shown in green")
    p.add_argument("--bad", default="", help="comma list shown in red")
    p.add_argument("--words", type=int, default=1, help="words per caption")
    p.add_argument("--font", default="Arial Rounded MT Bold")
    p.add_argument("--size", type=int, default=104)
    p.add_argument("--marginv", type=int, default=560, help="px from bottom")
    a = p.parse_args()

    sets = {k: {w.strip().lower() for w in v.split(",") if w.strip()}
            for k, v in (("t", a.terms), ("n", a.names), ("b", a.bad))}
    ws = words(a.audio, find_model(a.model))
    lines = [HEADER.format(font=a.font, size=a.size, marginv=a.marginv)]
    for i in range(0, len(ws), a.words):
        group = ws[i:i + a.words]
        start, end = group[0][0], group[-1][1]
        if i + a.words < len(ws):
            end = max(end, ws[i + a.words][0])  # no flicker between words
        parts = []
        for _, _, w in group:
            key = re.sub(r"[^a-z0-9']", "", w.lower())
            col = YELLOW if key in sets["t"] else GREEN if key in sets["n"] else RED if key in sets["b"] else WHITE
            parts.append("{\\c" + col + "}" + w)
        pop = "{\\fscx115\\fscy115\\t(0,90,\\fscx100\\fscy100)}"
        lines.append(f"Dialogue: 0,{ts(start)},{ts(end)},Kluey,,0,0,0,,{pop}{' '.join(parts)}\n")
    open(a.out, "w").writelines(lines)
    # plain .srt too, for editors (CapCut, Premiere, DaVinci) and ffmpeg builds without libass
    srt = os.path.splitext(a.out)[0] + ".srt"
    with open(srt, "w") as f:
        for n, i in enumerate(range(0, len(ws), a.words), 1):
            g = ws[i:i + a.words]
            st = lambda x: ts(x).replace(".", ",").rjust(11, "0") + "0"
            f.write(f"{n}\n{st(g[0][0])} --> {st(g[-1][1])}\n{' '.join(w for *_, w in g)}\n\n")
    print(f"wrote {a.out}: {len(ws)} words. Read it and fix misheard terms before burning in.")


if __name__ == "__main__":
    main()
