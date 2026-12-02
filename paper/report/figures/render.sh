#!/usr/bin/env bash
set -euo pipefail

mmdc='@mermaid-js/mermaid-cli@11.12.0'
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

for file in "$here"/*.mermaid; do
    name="$(basename "$file" .mermaid)"
    echo "Rendering $name.mermaid -> $name.pdf"
    npx -y "$mmdc" -i "$file" -o "$here/$name.pdf" -c "$here/mermaid.config.json" -b white --pdfFit -q
done
