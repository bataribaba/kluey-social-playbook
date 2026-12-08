#!/usr/bin/env bash
# Download videos to study (never to repost). Usage:
#   scripts/grab.sh <url | links.txt | "ytsearch20:query"> [--max N] [--cookies chrome]
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"; out="$root/library/videos"; mkdir -p "$out"
src="${1:?give a url, a links file, or ytsearchN:query}"; shift || true
max=""; cookies=()
while [ $# -gt 0 ]; do case "$1" in
  --max) max="--playlist-end $2"; shift 2;;
  --cookies) cookies=(--cookies-from-browser "$2"); shift 2;;
  *) shift;; esac; done
if [ -f "$src" ]; then input=(-a "$src"); else input=("$src"); fi
yt-dlp "${input[@]}" $max "${cookies[@]+"${cookies[@]}"}" \
  -f "bv*[height<=1920]+ba/b" --merge-output-format mp4 \
  --write-info-json --no-overwrites --ignore-errors \
  -o "$out/%(extractor_key)s-%(id)s.%(ext)s"
# views vs account median for everything downloaded
python3 - "$out" <<'PY'
import json, glob, os, statistics, sys, collections
rows = []
for f in glob.glob(os.path.join(sys.argv[1], "*.info.json")):
    d = json.load(open(f))
    rows.append((d.get("uploader") or d.get("channel") or "?", d.get("view_count") or 0, os.path.basename(f)[:-10], (d.get("title") or "")[:60]))
by = collections.defaultdict(list)
for u, v, *_ in rows: by[u].append(v)
print(f"{'ratio':>6} {'views':>10}  account / file / title")
for u, v, fid, t in sorted(rows, key=lambda r: -r[1]):
    med = statistics.median(by[u]) or 1
    tag = f"{v/med:5.1f}x" if len(by[u]) > 2 else "   n/a"
    print(f"{tag} {v:>10,}  {u} / {fid} / {t}")
print("Winners = 3x or more the account median. Study those first, and one flop from the same account.")
PY
