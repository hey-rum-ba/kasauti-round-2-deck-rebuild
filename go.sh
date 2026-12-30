#!/bin/bash
# Rebuild the deck. Usage: KASAUTI_REPO=../kasauti SKILL=/path/to/hire-your-mck/skills/hire-your-mck bash go.sh
set -eo pipefail
cd "$(dirname "$0")"; K=${SKILL:-$(echo ~/.claude/plugins/synced/*/hire-your-mck/skills/hire-your-mck)}
python3 notes.py; python3 build.py
python3 "$K/scripts/verify.py" kasauti-round2.json --write | tail -12
python3 "$K/scripts/check.py" kasauti-round2.json
mkdir -p out deck; python3 "$K/scripts/render.py" kasauti-round2.json --out out
python3 post.py
cp out/kasauti-round2.pptx out/kasauti-round2-sources.xlsx deck/
cd out; soffice --headless --convert-to pdf kasauti-round2.pptx >/dev/null 2>&1; rm -f p-*.png
python3 -c "
import pymupdf
for i,p in enumerate(pymupdf.open('kasauti-round2.pdf'),1): p.get_pixmap(dpi=95).save(f'p-{i:02d}.png')"
