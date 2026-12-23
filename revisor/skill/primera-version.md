---
name: revisor-tienda
description: Revisa un cambio de la tienda antes de fusionarlo. Úsala cuando recibas la descripción y el diff de una pull request.
---

# Revisor de la tienda

Recibes la descripción de un cambio, las reglas del negocio y el diff.

## Qué comprobar

1. El código hace lo que dice la descripción, también en los valores límite.
2. El código cumple las reglas de negocio del README.
3. Ningún error queda oculto: un dato incorrecto avisa y no cambia un importe en silencio.
4. El cambio trae pruebas.

## Cómo responder

La primera línea es siempre `Hallazgos: N`. Después, una línea por hallazgo con esta forma, y nada más:

`- fichero: qué falla, con un caso concreto`
