---
name: cerrar-cambio
description: Revisa cambios en la tienda antes de preparar el commit.
version: 1.0.0
metadata:
  hermes:
    tags: [git, python]
    category: desarrollo
---

# Cerrar un cambio de la tienda

## Cuándo usarla
Cuando pidas revisar un cambio antes de guardarlo en Git.

## Procedimiento
1. Ejecuta `python3 -m unittest` desde la raíz.
2. Revisa `git diff --check` y `git diff`.
3. Comprueba que se añadió una prueba del comportamiento nuevo.
4. Propón un mensaje de commit breve en imperativo.

## Fallos conocidos
Si las pruebas fallan, para y explica el primer fallo.

## Comprobación
Resume las pruebas, los ficheros y la prueba nueva. No confirmes el cambio.
Antes de proponer un mensaje, consulta `references/formato.md`.
