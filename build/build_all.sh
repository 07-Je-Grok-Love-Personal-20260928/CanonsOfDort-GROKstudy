#!/bin/bash
# Pass 1 collects mermaid, mmrender prerenders SVG, pass 2 inlines them.
# render_assets.py writes 2x WebP for mermaid + schematics; pass 3 swaps them into <img>.
set -e
cd "$(dirname "$0")"
rm -f mm_pending.json
run(){ for s in build_heads build_texts build_index build_analysis build_history build_maps build_compare build_memory build_topics build_glossary; do python3 $s.py; done; }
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
# Prefetch cited RCUV 2010 verses into data/bible-rcuv.json
python3 -c "from bible import collect_from_tree, write_json; keys=list(dict.fromkeys(collect_from_tree())); out=write_json(keys); print('bible-rcuv', out['meta'], 'failed', out['failed'])"
python3 -c "from bible import write_per_page; print(write_per_page())"

python3 search_index.py

python3 dort_marks.py
