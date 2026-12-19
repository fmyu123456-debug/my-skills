#!/usr/bin/env bash
# Bundles site/ into dist/acto-site.zip for Cloudflare Pages, only if all tests pass.
set -euo pipefail
cd "$(dirname "$0")/.."
npm test
npm run e2e
mkdir -p dist
rm -f dist/acto-site.zip
(cd site && zip -qr ../dist/acto-site.zip . -x 'drafts/*' '*.DS_Store')
ls -lh dist/acto-site.zip | awk '{print "dist/acto-site.zip", $5}'
