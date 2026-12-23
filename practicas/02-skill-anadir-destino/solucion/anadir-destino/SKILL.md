---
name: anadir-destino
description: "Usar al añadir o cambiar un destino de envío de la tienda"
---

# Añadir un destino de envío

## Procedimiento

1. Confirma el nombre y la tarifa. Si falta uno de los dos, pregúntalo.
2. Añade una prueba en `test_envios.py` que espere la tarifa nueva y ejecuta `python3 -m unittest test_envios`. Tiene que fallar.
3. Añade el destino a `TARIFAS`, en `envios.py`, en minúsculas y sin tildes.
4. Actualiza la lista de tarifas de `README.md`, con coma decimal.

## Fallos conocidos

- El envío gratis solo existe en la península. No lo amplíes al destino nuevo.
- Un destino con mayúsculas da `KeyError` al calcular el pedido.

## Comprobación

1. `python3 -m unittest` pasa entero.
2. `git diff --stat` enseña tres ficheros y ninguno más.
