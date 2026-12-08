#!/usr/bin/env bash
# One-command breakdown evidence for a downloaded video: scripts/study.sh library/videos/<file>.mp4 [url]
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
vid="${1:?path to mp4}"; url="${2:-}"
id="$(basename "${vid%.*}")"; run="$root/library/runs/$id"
info="${vid%.*}.info.json"
if [ -z "$url" ] && [ -f "$info" ]; then url="$(python3 -c 'import json,sys;print(json.load(open(sys.argv[1])).get("webpage_url",""))' "$info")"; fi
if [ -n "$url" ]; then
  "$root/skills/viral-video-study/scripts/analyze.sh" "$url" --video "$vid" --out "$run"
else
  "$root/skills/viral-video-study/scripts/analyze.sh" "$vid" --out "$run"
fi
echo "Evidence in $run. Now fill library/breakdowns/$id.md with the template in skills/viral-video-study/SKILL.md."
