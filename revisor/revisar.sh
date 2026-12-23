#!/bin/sh
# Revisa una rama contra main. Uso: sh revisar.sh nombre-de-la-rama
rama=$1
{
    echo "Revisa este cambio."
    echo "== Descripción"
    git log -1 --format=%B "$rama"
    echo "== Reglas del negocio (README.md)"
    git show main:README.md
    echo "== Diff"
    git diff "main...$rama"
} | hermes chat -Q --query-file - --skills revisor-tienda --toolsets todo 2>/dev/null
