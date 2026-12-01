#!/usr/bin/env bash
# Varre os arquivos versionados (ou os caminhos passados) e lista metadados sensíveis.
# Uso: tools/varrer-metadados.sh [arquivo-ou-pasta ...]   (sem argumentos: todo o repositório)
# Saída 0 = nada sensível; 1 = achados; 2 = erro de configuração. Não altera nenhum arquivo.
set -u
RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
BIN="$RAIZ/tools/metadata-toolkit/bin"
[ -d "$RAIZ/tools/metadata-toolkit/node_modules" ] || { echo "Falta instalar: (cd tools/metadata-toolkit && npm ci --ignore-scripts)" >&2; exit 2; }
cd "$RAIZ"
if [ $# -gt 0 ]; then LISTA=$(find "$@" -type f 2>/dev/null); else LISTA=$(git ls-files); fi
achados=0; total=0
while IFS= read -r f; do
  case "${f,,}" in
    *.pdf)  cmd=pdf-metadata-view ;;
    *.docx) cmd=docx-metadata-view ;;
    *.jpg|*.jpeg|*.png|*.webp) cmd=metadata-view ;;
    *.mp3)  cmd=mp3-metadata-view ;;
    *.mp4|*.mov|*.webm) cmd=video-metadata-view ;;
    *) continue ;;
  esac
  total=$((total+1))
  saida=$(node "$BIN/$cmd.js" "$f" 2>&1 | grep -E '^\s+- \[(high|medium)\]' | grep -viE 'Producer|Application|App Version|Pages|Words|Total Time|Doc Security|Scale Crop|Heading Pairs|Links Up To Date|Shared Doc|Hyperlinks Changed|Template|Revision number')
  if [ -n "$saida" ]; then achados=$((achados+1)); echo "== $f"; echo "$saida"; fi
done <<< "$LISTA"
echo "Verificados: $total arquivo(s); com achados: $achados."
[ "$achados" -eq 0 ]
