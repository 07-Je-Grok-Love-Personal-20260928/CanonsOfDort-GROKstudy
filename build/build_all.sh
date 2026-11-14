#!/bin/bash
# Pass 1 collects mermaid, mmrender prerenders SVG, pass 2 inlines them.
# render_assets.py writes 2x WebP for mermaid + schematics; pass 3 swaps them into <img>.
set -e
cd "$(dirname "$0")"
rm -f mm_pending.json
run(){ for s in build_heads build_texts build_index build_history build_maps build_compare build_memory; do python3 $s.py; done; }
run
python3 mmrender.py
run
ORIGIN="${RENDER_ORIGIN:-http://127.0.0.1:8103}"
if curl -fsS -o /dev/null --max-time 2 "$ORIGIN/maps.html"; then
  python3 render_assets.py "$ORIGIN"
  run
else
  echo "skip render_assets (no server at $ORIGIN); run it later then rebuild"
fi
