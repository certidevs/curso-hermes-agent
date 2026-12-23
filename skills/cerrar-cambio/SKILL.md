---
name: cerrar-cambio
description: "Usar antes del commit: repasa el cambio y las pruebas"
---

# Cerrar un cambio

## Procedimiento

1. Mira qué ha cambiado: `git status --short` y `git diff HEAD`.
2. Comprueba que solo hay lo que se pidió. Un cambio de formato o un fichero suelto se separa.
3. Ejecuta las pruebas del proyecto. La orden está en `AGENTS.md` o en el README.
4. Busca la prueba del comportamiento nuevo. Si no hay ninguna, es lo primero que falta.
5. Comprueba que la documentación dice lo mismo que el código.
6. Busca restos: `print` de depuración, código comentado y claves.
7. Propón el mensaje del commit.

## Mensaje

La primera línea empieza por un verbo en imperativo y tiene 72 caracteres como mucho. Si hace falta contar por qué, deja una línea en blanco y explícalo en dos frases.

## Comprobación

Termina con el resultado de las pruebas copiado de la salida, no de memoria. No hagas el commit.
