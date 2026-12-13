#!/usr/bin/env bash
# Build Word (and PDF, if LibreOffice is available) versions of every Markdown
# document in the numbered folders. Output goes to dist/, mirroring the folders.
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$ROOT/dist"

command -v pandoc >/dev/null || { echo "pandoc is required: https://pandoc.org/installing.html" >&2; exit 1; }
SOFFICE="$(command -v soffice || command -v libreoffice || true)"

find "$ROOT" -path "$ROOT/dist" -prune -o -path "$ROOT/[0-9][0-9]-*/*.md" -print \
  | grep -v '/README.md$' | sort | while read -r md; do
  rel="${md#"$ROOT"/}"
  dir="$OUT/$(dirname "$rel")"
  name="$(basename "$md" .md)"
  mkdir -p "$dir"
  pandoc "$md" --resource-path="$(dirname "$md")" -o "$dir/$name.docx"
  echo "built dist/$(dirname "$rel")/$name.docx"
  if [ -n "$SOFFICE" ]; then
    "$SOFFICE" --headless --convert-to pdf --outdir "$dir" "$dir/$name.docx" >/dev/null 2>&1 \
      && echo "built dist/$(dirname "$rel")/$name.pdf"
  fi
done
