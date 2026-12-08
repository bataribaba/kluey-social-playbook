#!/usr/bin/env bash
# Link every skill in this repo into ~/.claude/skills so Claude Code can use them.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"; dest="$HOME/.claude/skills"; mkdir -p "$dest"
for s in "$root"/skills/*/; do n="$(basename "$s")"
  if [ -e "$dest/$n" ] && [ ! -L "$dest/$n" ]; then echo "skip $n (a non-link folder already exists)"; continue; fi
  ln -sfn "$s" "$dest/$n"; echo "linked $n"; done
for t in yt-dlp ffmpeg whisper-cli node python3; do command -v $t >/dev/null || echo "missing: $t (brew install ${t/whisper-cli/whisper-cpp})"; done
