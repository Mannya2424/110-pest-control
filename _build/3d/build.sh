#!/bin/sh
# Rebuilds js/stage.js and the still renders. Needs Node. Run from the repo root: sh _build/3d/build.sh
set -e
W=${W:-/tmp/110-3d}; mkdir -p "$W"; [ -d "$W/node_modules/three" ] || (cd "$W" && npm init -y >/dev/null && npm i -s three@0.170.0 esbuild@0.24.0)
export NODE_PATH="$W/node_modules"
"$W/node_modules/.bin/esbuild" _build/3d/stage.js --bundle --minify --format=esm --target=es2020 --legal-comments=eof --outfile=js/stage.js
"$W/node_modules/.bin/esbuild" _build/3d/stills.js --bundle --minify --outfile="$W/stills.js"
