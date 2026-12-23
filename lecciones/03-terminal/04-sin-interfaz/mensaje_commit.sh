#!/bin/sh
# Redacta el mensaje de commit de lo preparado con git add.
if git diff --staged --quiet; then
    echo "No hay nada preparado: haz git add antes." >&2
    exit 1
fi

mensaje=$(hermes -z "Escribe el mensaje de commit de este diff: una sola línea en español,
de menos de 70 caracteres, sin comillas ni explicación.

$(git diff --staged)" --toolsets todo)
codigo=$?

if [ "$codigo" -ne 0 ]; then
    echo "Hermes no ha podido redactarlo (código $codigo): $mensaje" >&2
    exit "$codigo"
fi

printf '%s\n' "$mensaje"
