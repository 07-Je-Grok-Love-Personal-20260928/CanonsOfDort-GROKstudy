#!/bin/bash
# Rebuild all pages from crawled source JSON (src_*.json) + content files.
# Pass 1 collects mermaid diagrams, mmrender.py prerenders them to static SVG (dark+light), pass 2 inlines them.
set -e; cd "$(dirname "$0")"
rm -f mm_pending.json
run(){ for s in build_heads build_texts build_index build_history build_maps build_compare build_memory; do python3 $s.py; done; }
run; python3 mmrender.py; run
