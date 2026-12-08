#!/bin/sh
# Bootstraps a private venv (Pillow + faster-whisper) on first use, then runs analyze.py.
here="$(cd "$(dirname "$0")" && pwd)"
venv="$here/../.venv"
if [ ! -x "$venv/bin/python" ]; then
  python3 -m venv "$venv" && "$venv/bin/pip" install -q pillow faster-whisper || exit 1
fi
exec "$venv/bin/python" "$here/analyze.py" "$@"
