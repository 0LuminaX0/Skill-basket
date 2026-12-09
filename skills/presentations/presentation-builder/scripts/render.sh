#!/usr/bin/env bash
# Render a .pptx to one PNG per slide plus a contact sheet, for visual QA.
# Usage: render.sh deck.pptx [out_dir=render] [dpi=96] [cols=3]
# Output: out_dir/s-01.png ... and out_dir/montage.png
set -euo pipefail
PPTX="$(realpath "$1")"; OUT="${2:-render}"; DPI="${3:-96}"; COLS="${4:-3}"
rm -rf "$OUT"; mkdir -p "$OUT"; cd "$OUT"
timeout 240 soffice --headless --convert-to pdf "$PPTX" >/dev/null 2>&1 || { echo "soffice failed"; exit 1; }
PDF="$(ls *.pdf | head -1)"
pdftoppm -r "$DPI" -png "$PDF" s
python3 - "$COLS" <<'EOF'
import glob, sys
from PIL import Image
cols = int(sys.argv[1])
fs = sorted(glob.glob('s-*.png')); ims = [Image.open(f) for f in fs]; w, h = ims[0].size
rows = (len(ims) + cols - 1) // cols; g = 8
m = Image.new('RGB', (w * cols + g * (cols - 1), h * rows + g * (rows - 1)), 'white')
for i, im in enumerate(ims): m.paste(im, ((i % cols) * (w + g), (i // cols) * (h + g)))
m.thumbnail((2400, 4000)); m.save('montage.png')
print(f"{len(ims)} slides rendered at {w}x{h} -> {sys.argv[0] and 'montage.png'}")
EOF
