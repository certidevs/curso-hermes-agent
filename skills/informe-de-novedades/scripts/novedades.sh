#!/bin/bash
# Reúne lo que ha pasado en un repositorio en las últimas 24 horas.
#   novedades.sh [carpeta del repositorio] [orden de las pruebas]
# Como guion de una tarea programada: si no hay nada que contar, no despierta al agente.
cd "${1:-$HOME/tienda}" || exit 1
pruebas=${2:-python3 -m unittest}
commits=$(git log --since="24 hours ago" --format="%h %s")
sueltos=$(git status --short)
if [ -z "$commits$sueltos" ]; then
  echo '{"wakeAgent": false}'
  exit 0
fi
echo "== Commits de las últimas 24 horas"
echo "${commits:-ninguno}"
echo "== Cambios sin commit"
echo "${sueltos:-ninguno}"
echo "== Pruebas"
bash -c "$pruebas" 2>&1 | tail -n 12
