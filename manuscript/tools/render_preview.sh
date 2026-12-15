#!/usr/bin/env bash
# PDF preview of the Markdown working draft (NOT the ACM submission format).
#   tools/render_preview.sh [out.pdf]      (default: /tmp preview, never committed)
# Needs pandoc >= 3 (e.g. `conda create -p <dir> -c conda-forge pandoc`) and a
# TeX Live with lualatex (on Setonix prepend
# /software/pawsey/binary/TexLive/2026/bin/x86_64-linux to PATH).
set -euo pipefail
cd "$(dirname "$0")/.."
out=${1:-${TMPDIR:-/tmp}/lhasa_main_preview.pdf}
python3 -I tools/assemble.py
pandoc main.md --citeproc --pdf-engine=lualatex --resource-path=.:../evidence/derived \
  -V mainfont="DejaVu Serif" -V monofont="DejaVu Sans Mono" \
  -V geometry:margin=2.2cm -V fontsize=10pt -V colorlinks -o "$out"
echo "preview: $out"
