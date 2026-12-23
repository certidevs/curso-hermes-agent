#!/bin/sh
# Se ejecuta dentro de la imagen de Hermes. Uso: sh revision/revisar_ci.sh origin/main
set -eu
base=$1
mkdir -p salida
git config --global --add safe.directory "$PWD"
export HERMES_HOME="$(mktemp -d)"
cp -R revision/hermes/. "$HERMES_HOME"

{
    echo "Revisa este cambio."
    echo "== Descripción"
    echo "${TITULO:-Sin título}"
    echo "${CUERPO:-}"
    echo "== Reglas del negocio (README.md)"
    git show "$base:README.md"
    echo "== Diff"
    git diff "$base...HEAD"
} > salida/peticion.txt

if [ "$(wc -c < salida/peticion.txt)" -gt 100000 ]; then
    echo "Cambio demasiado grande para la revisión automática." > salida/informe.md
    exit 0
fi

chown -R hermes "$HERMES_HOME"
codigo=0
timeout 600 hermes -z "$(cat salida/peticion.txt)" --skills revisor-tienda --toolsets todo \
    --usage-file "$HERMES_HOME/uso.json" > salida/informe.md || codigo=$?
cp "$HERMES_HOME/uso.json" salida/ || true
exit "$codigo"
