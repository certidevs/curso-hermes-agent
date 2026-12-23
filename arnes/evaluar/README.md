# Medir un agente

Con una sola prueba no sabes si el agente ha mejorado o ha tenido suerte. `evaluar.py` repite cada petición sobre una copia limpia del proyecto y comprueba el resultado con una orden tuya.

```bash
python3 arnes/evaluar/evaluar.py arnes/evaluar/casos.json --proyecto tienda --vueltas 3 --salida antes.json
```

El proyecto no se toca: cada vuelta trabaja en una carpeta temporal. Pero la petición va con `hermes -z`, que no pregunta antes de una orden peligrosa y puede salir de esa carpeta. Mide con un agente cuyo terminal sea Docker, o con peticiones que no den pie a borrar nada. Los tres casos por tres vueltas son nueve conversaciones con tu modelo, así que empieza con pocas si pagas por uso.

## Escribir un caso

| Campo | Qué lleva |
|---|---|
| `nombre` | Lo que se está midiendo |
| `peticion` | Lo mismo que escribirías tú, con sus lagunas |
| `comprobar` | Una orden que termina en 0 si el resultado vale. La respuesta del agente está en `$RESPUESTA` |

- Saca los casos de fallos reales. Uno inventado suele medir lo que ya sale bien.
- Comprueba el resultado (la función devuelve 0, el README nombra Ceuta) y no las palabras que usa.
- Incluye un caso en el que lo correcto sea no tocar nada.

## Comparar dos versiones

1. Mide con el arnés actual y guarda la salida.
2. Cambia **una** cosa: una línea de `AGENTS.md`, la skill, un hook o el modelo.
3. Mide otra vez con las mismas vueltas.
4. Quédate con el cambio solo si la diferencia es clara. Entre 2 de 3 y 3 de 3 no lo es: sube a diez vueltas.
