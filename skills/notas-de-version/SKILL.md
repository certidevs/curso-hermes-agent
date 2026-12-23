---
name: notas-de-version
description: "Usar al preparar una versión: resume los cambios"
---

# Notas de versión

## Procedimiento

1. Localiza la versión anterior: `git describe --tags --abbrev=0`. Si no hay etiquetas, pregunta desde qué commit.
2. Reúne los cambios: `git log <anterior>..HEAD --format="%h %s"`.
3. Lee el diff de los commits cuyo mensaje no diga qué cambia para quien usa el programa.
4. Agrupa en tres apartados: **Nuevo**, **Corregido** y **Hay que hacer algo**. Quita los que queden vacíos.
5. Escribe una línea por cambio, contado desde fuera: qué puede hacer ahora quien lo usa.

## Límites

- Los cambios internos no salen, salvo que obliguen a hacer algo.
- **Hay que hacer algo** va el primero cuando existe, con la orden exacta.
- No inventes el número de la versión.

## Comprobación

Cada línea termina con el identificador corto de su commit entre paréntesis. Si no puedes ponerlo, la línea sobra.
