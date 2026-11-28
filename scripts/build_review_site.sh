#!/usr/bin/env bash
# Build a web-specific review from committed material; the rendered MP4 stays out of Git.
set -euo pipefail
cd "$(dirname "$0")/.."
DEPS="$PWD/.cache/review-site-python"
if ! PYTHONPATH="$DEPS${PYTHONPATH:+:$PYTHONPATH}" python3 -c 'import imageio_ffmpeg; assert imageio_ffmpeg.__version__ == "0.6.0"' 2>/dev/null; then
  mkdir -p "$DEPS"
  python3 -m pip install --disable-pip-version-check --no-cache-dir --target "$DEPS" 'imageio-ffmpeg==0.6.0'
fi
export PYTHONPATH="$DEPS${PYTHONPATH:+:$PYTHONPATH}"
python3 scripts/build_review_site.py "$@"
