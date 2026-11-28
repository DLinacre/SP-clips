#!/usr/bin/env bash
# Recreate the local production toolchain; no copyrighted show media is fetched.
set -euo pipefail
cd "$(dirname "$0")/.."
CACHE="$PWD/.cache/episode-001"
mkdir -p "$CACHE/node" "$CACHE/python" "$CACHE/model/onnx"
python3 -m pip install --target "$CACHE/python" --upgrade --disable-pip-version-check \
  'imageio-ffmpeg==0.6.0' 'Pillow==12.3.0' 'numpy==2.4.6' 'av==15.1.0'
cp production/episode-001/editing/toolchain/package{,-lock}.json "$CACHE/node/"
npm ci --prefix "$CACHE/node" --ignore-scripts --no-audit --no-fund
# kokoro-js bundles voice presets independently of the ONNX model weights.
printf '%s  %s\n' \
  '669fe0647f9dd04fcab92f1439a40eeb4c8b4ab1f82e4996fe3d918ce4a63b73' \
  "$CACHE/node/node_modules/kokoro-js/voices/bf_emma.bin" | sha256sum --check
cat "$CACHE"/node/node_modules/kokoro-q8-shards/kokoro-q8.part{0,1,2,3,4,5}.bin \
  > "$CACHE/model/onnx/model_quantized.onnx"
printf '%s  %s\n' \
  'fbae9257e1e05ffc727e951ef9b9c98418e6d79f1c9b6b13bd59f5c9028a1478' \
  "$CACHE/model/onnx/model_quantized.onnx" | sha256sum --check
# The small, public tokenizer mirror can be fetched without credentials.
python3 - "$CACHE/model/tokenizer.json" <<'PY'
import base64, json, pathlib, sys, urllib.request
url = 'https://api.github.com/repos/clowerweb/tts-studio/git/blobs/4280f55fc1c32211bc9bb4d55545759a00054ecd'
req = urllib.request.Request(url, headers={'Accept':'application/vnd.github+json', 'User-Agent':'lin4cre-episode-001'})
with urllib.request.urlopen(req, timeout=30) as response:
    blob = json.load(response)
pathlib.Path(sys.argv[1]).write_bytes(base64.b64decode(blob['content']))
PY
printf '%s  %s\n' \
  '77a02c8e164413299b4b4c403b14f8e0e1c1b727db4d46a09d6327b861060a34' \
  "$CACHE/model/tokenizer.json" | sha256sum --check
# Transformer companion files mirror the original published model configuration.
printf '%s\n' '{"model_type":"style_text_to_speech_2"}' > "$CACHE/model/config.json"
printf '%s\n' '{"model_max_length":512,"pad_token":"$","tokenizer_class":"PreTrainedTokenizer","unk_token":"$"}' \
  > "$CACHE/model/tokenizer_config.json"
printf '\nToolchain ready. Models and dependencies are ignored under %s\n' "$CACHE"
