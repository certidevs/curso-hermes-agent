#!/bin/bash
cd ~/tienda || exit 1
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
python3 -m unittest 2>&1 | grep -E "^(FAIL|ERROR|AssertionError|Ran|OK)"
