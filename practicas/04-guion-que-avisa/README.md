# Un guion que solo avisa cuando hay algo

Una tarea programada puede llevar un guion con `--script`. Su salida llega al agente como datos, y si la última línea es `{"wakeAgent": false}` el agente no se despierta y no gastas nada.

Escribe `pedidos_raros.py`. Recibe la ruta de un fichero de pedidos con el formato de [`tienda/datos/pedidos.json`](../../tienda/datos/pedidos.json) y busca tres cosas:

- Un pedido sin líneas.
- Una línea con cantidad cero o negativa.
- Un destino que no está entre `peninsula`, `baleares` y `canarias`.

Si encuentra algo, escribe una línea por problema con el identificador del pedido. Si no, escribe solo `{"wakeAgent": false}`. Si el fichero no existe o no es JSON, termina con error: un fallo no es lo mismo que "sin novedades".

Cuando pase, cópialo en `~/.hermes/scripts/` y crea la tarea:

```bash
hermes cron create "0 8 * * 1-5" "Cuenta en tres líneas qué pedidos hay que mirar y por qué." \
  --name pedidos-raros --script pedidos_raros.py --workdir ~/tienda --deliver local
```
