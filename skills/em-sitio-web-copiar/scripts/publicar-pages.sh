#!/usr/bin/env bash
# Construye un sitio Astro y lo publica en una carpeta del repo servida por GitHub Pages.
# uso: publicar-pages.sh <dir-proyecto> <carpeta-publica> <base-url> "<mensaje de commit>"
# Ejemplo: publicar-pages.sh cliente-web cliente /mi-repo/cliente/ "Cliente: actualiza sitio"
# Solo publica si Enzo pidió publicar. No sube un build incompleto.
set -euo pipefail
[ $# -eq 4 ] || { grep '^# ' "$0"; exit 2; }
PROY="$1"; DEST="$2"; BASE="$3"; MSJ="$4"
RAIZ="$(git -C "$PROY" rev-parse --show-toplevel)"; PROY="$(cd "$PROY" && pwd)"
[[ "$DEST" =~ ^[A-Za-z0-9_-]+$ ]] || { echo "carpeta pública no válida: $DEST"; exit 1; }
[ "$PROY" != "$RAIZ/$DEST" ] || { echo "la carpeta pública no puede ser el proyecto"; exit 1; }
[ ! -e "$RAIZ/$DEST" ] || [ -f "$RAIZ/$DEST/index.html" ] || { echo "$DEST existe y no es un build: no la piso"; exit 1; }
[[ "$BASE" == /*/ ]] || { echo "la base debe empezar y terminar con /"; exit 1; }
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
cd "$PROY"
BASE="$BASE" npx astro build --outDir "$TMP/build" >/dev/null
[ -f "$TMP/build/index.html" ] && [ -d "$TMP/build/_astro" ] || { echo "build sin index.html o _astro: no publico"; exit 1; }
npx astro check >"$TMP/check.txt" 2>&1 || { tail -20 "$TMP/check.txt"; echo "astro check con errores: no publico"; exit 1; }
rm -rf "${RAIZ:?}/$DEST"; mkdir -p "$RAIZ/$DEST"; cp -r "$TMP/build/." "$RAIZ/$DEST/"; touch "$RAIZ/$DEST/.nojekyll"
cd "$RAIZ"; git add -A -- "$DEST"
if git diff --cached --quiet; then echo "sin cambios que publicar"; exit 0; fi
git commit -qm "$MSJ"; git push -q
echo "subido. Espera el build de Pages y comprueba la URL en vivo con revisar-responsive.mjs."
