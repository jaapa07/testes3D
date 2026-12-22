#!/bin/sh
# refaz web/data/soldados.* : BASE=<mpfb2> ASSETS=<ara3d> MOD=<meshoptimizer> PY=<python> sh soldados.sh <pasta de trabalho>
set -e; A=$(cd "$(dirname "$0")" && pwd); W=$1; mkdir -p "$W"; cd "$A/../../praia/build"
"$PY" gente.py "$BASE" "$ASSETS" "$W" "$A/soldados.py"; LIB="$A/../web/lib" node gente.mjs "$W" "$W"; node "$A/soldados.mjs" "$W" "$A/../web/data"
"$PY" - "$W" "$A/../web/data" <<'F'
import sys,json; from PIL import Image
I,O=sys.argv[1:]
for c in json.load(open(O+'/soldados.json'))['cast']:
    Image.open(f"{I}/hair{c['id']}.png").crop((0,1020,1024,1360)).resize((512,170),Image.LANCZOS).save(f"{O}/olhos{c['id']}.webp",quality=90,exact=True)
    Image.open(f"{I}/skin_{c['skin']}.webp").resize((1024,1024),Image.LANCZOS).save(f"{O}/pele{c['id']}.webp",quality=86)   # só rosto e mãos aparecem
F
