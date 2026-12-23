# Contexto: qué lee el agente antes de contestar

El modelo solo sabe lo que viaja en cada petición. Preparar ese contexto, lo que en inglés se llama *context engineering*, consiste en decidir qué entra, dónde se escribe y qué se queda fuera.

## Dónde va cada cosa

| Lo que quieres que sepa | Dónde | Cuándo se lee |
|---|---|---|
| Cómo se prueba el proyecto y qué no se toca | `AGENTS.md`, en la raíz del repositorio | En cada petición |
| Cómo habla y cuál es su papel | `~/.hermes/SOUL.md` | En cada petición |
| Un dato estable sobre ti o sobre tu equipo | Memoria: `~/.hermes/memories/` | En cada petición |
| Un procedimiento de varios pasos | Una skill | Su descripción siempre, y el resto al usarla |
| Un fichero que hace falta para esta tarea | `@file:ruta` en tu mensaje | Desde ese mensaje |
| Las reglas de negocio | `README.md` o `docs/`, nombrado en `AGENTS.md` | Cuando el agente lo abre |
| Una prohibición que se tiene que cumplir | Un hook, no un texto | Antes de cada herramienta |

Una pregunta suele bastar para decidir: **¿hace falta en todas las conversaciones?** Si la respuesta es no, no va en un fichero que se lee siempre.

## Un AGENTS.md que se cumple

1. Abre la conversación sin `AGENTS.md`, pide un cambio típico y apunta qué supone mal.
2. Escribe una línea por cada suposición equivocada. Nada más.
3. Pide lo mismo otra vez, desde el mismo punto de partida, y compara los dos diffs.
4. Borra las líneas que no han cambiado nada.

En [`plantillas/`](plantillas) tienes tres puntos de partida (Python, web y API) y dos personalidades. Cambia lo que va entre `<` y `>` y borra lo que no uses.

## Revisarlo con un programa

`revisar_agents.py` busca lo que suele fallar: rutas que ya no existen, órdenes que no están instaladas, frases que no dicen nada y ficheros demasiado largos.

```bash
python3 contexto/revisar_agents.py ~/tienda/AGENTS.md
```

Termina con 0 si no hay nada que corregir y con 1 si lo hay, así que sirve en un pipeline.

## Medir lo que ocupa

| Orden | Qué enseña |
|---|---|
| `hermes prompt-size` | Lo que viaja antes de escribir nada: instrucciones, skills, memoria y herramientas |
| `/context` | El reparto de la ventana en esta conversación |
| `/context all`, en `hermes --tui` | El detalle por skill y por conjunto de herramientas |
| `/usage` | Los tokens de la sesión |
| `hermes insights --days 7` | El consumo de la semana |

Cuatro formas de gastar menos, de más a menos efecto:

1. Desactiva los conjuntos de herramientas que esta tarea no necesita: `hermes tools disable browser web`.
2. Empieza una conversación nueva con cada tarea nueva: `/new`.
3. Adjunta un trozo del fichero y no el fichero entero: `@file:datos/pagos.log:150-160`.
4. Comprime con un tema antes de llenar la ventana: `/compress pagos rechazados`.
