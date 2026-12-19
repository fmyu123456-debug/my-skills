#!/usr/bin/env bash
# Builds the draft-comparison preview: the site with the comparison page as index.html and the final homepage as home.html.
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${1:-$ROOT/dist/compare}"
rm -rf "$OUT"; mkdir -p "$OUT"
cp -r "$ROOT/site/." "$OUT/"
rm -rf "$OUT/drafts/characters" "$OUT/drafts/characters.html"
mv "$OUT/index.html" "$OUT/home.html"
sed -i 's/href="index.html"/href="home.html"/g' "$OUT/kids.html" "$OUT/order.html"
cp "$ROOT/compare/index.html" "$OUT/index.html"
cp -r "$ROOT/compare/caps" "$OUT/caps"
echo "$OUT"
