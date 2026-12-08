#!/usr/bin/env bash
# Re-record every demo GIF in demos/.
# Needs: vhs (brew install vhs), ffmpeg, uv, Google Chrome.
set -euo pipefail
cd "$(dirname "$0")/.."
TMP=$(mktemp -d)

# 1. Normal builds, plus builds with a pinned RNG seed so the scripted
#    Snake / Bingo / 3-in-1 runs play out identically every time.
make
mkdir -p build/demo
for g in snake:Snake-O-Mania/Snake.c++ bingo:Bingo/Bingo.cpp 3in1:3in1Game.c++; do
  c++ -w -std=c++11 -Icompat -include compat/prelude.h -ftrivial-auto-var-init=zero \
      -DDEMO_SEED=7 -x c++ "${g#*:}" -o "build/demo/${g%%:*}"
done

# 2. Terminal games, typed by VHS.
for tape in demos/tapes/*.tape; do vhs "$tape"; done

# 3. Space Invaders, headless pygame with an autopilot.
uv run -q --python 3.12 --with pygame demos/record_space_invaders.py "$TMP/si"
ffmpeg -loglevel error -y -framerate 33 -i "$TMP/si/%05d.png" \
  -vf "scale=560:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" \
  demos/space-invaders.gif

# 4. JS Clock, screenshots from headless Chrome.
uv run -q --with playwright demos/record_js_clock.py "$TMP/clock"
ffmpeg -loglevel error -y -framerate 5 -i "$TMP/clock/%05d.png" \
  -vf "crop=680:730:0:0,scale=340:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=64[p];[b][p]paletteuse" \
  demos/js-clock.gif

rm -rf "$TMP"
ls -lh demos/*.gif
