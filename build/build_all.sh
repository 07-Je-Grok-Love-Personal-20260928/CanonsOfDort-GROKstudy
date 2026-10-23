#!/bin/bash
# Rebuild all pages from crawled source JSON (src_*.json) + content files
set -e; cd "$(dirname "$0")"
for s in build_heads build_texts build_index build_history build_compare build_memory; do python3 $s.py; done
