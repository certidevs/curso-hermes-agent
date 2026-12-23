# Arnés: lo que rodea al modelo

El arnés (*harness*) es todo lo que hay alrededor del modelo: herramientas, permisos, comprobaciones, aislamiento y registro. Cuando el agente falla dos veces en lo mismo, casi nunca se arregla con otra frase en la petición. Se arregla cambiando una pieza del arnés.

## Del fallo a la pieza

| Lo que ves | Qué añadir | Dónde está |
|---|---|---|
| Da por terminado un cambio que no pasa las pruebas | Un hook `pre_verify` que ejecuta las pruebas | `hooks/pruebas_al_terminar.py` |
| Escribe donde no debe | Un hook `pre_tool_call` sobre las herramientas de ficheros | `hooks/proteger_rutas.py` |
| Deja una clave escrita en el código | Un hook que mira lo que va a escribir | `hooks/sin_secretos.py` |
| No sabe cómo se prueba el proyecto | Una receta para `hermes verify` | `environment/` |
| Repite mal un procedimiento | Una skill con su apartado de comprobación | [`../skills/`](../skills) |
| Estropea ficheros que no estaban en Git | Puntos de control y `/rollback` | `config/desarrollo.yaml` |
| Dos tareas se pisan | Un worktree por tarea: `hermes -w` | Lección de trabajo en paralelo |
| Nadie puede aprobar porque no hay nadie | Denegar por defecto, quitar herramientas y aislar | `config/desatendido.yaml` |
| No sabes si el último cambio ha mejorado algo | Medir con casos | [`evaluar/`](evaluar) |

## Los tres hooks

Copia los que quieras a `~/.hermes/agent-hooks/`, dales permiso de ejecución y decláralos en `~/.hermes/config.yaml`. Todos reciben por argumentos el proyecto al que se aplican:

```yaml
hooks:
  pre_tool_call:
    - matcher: "write_file|patch"
      command: "~/.hermes/agent-hooks/proteger_rutas.py ~/tienda datos .env"
      timeout: 10
      fail_closed: true
    - matcher: "write_file|patch"
      command: "~/.hermes/agent-hooks/sin_secretos.py"
      timeout: 10
      fail_closed: true
  pre_verify:
    - command: "~/.hermes/agent-hooks/pruebas_al_terminar.py ~/tienda python3 -m unittest"
      timeout: 25
```

Antes de fiarte, pruébalos sin gastar una petición:

```bash
hermes hooks test pre_tool_call --for-tool write_file --payload-file arnes/hooks/ejemplo.json
hermes hooks list
```

Un hook que no sea `pre_tool_call` se abandona a los 30 segundos aunque su `timeout` diga más. Si tus pruebas tardan más, sube `plugins.hook_callback_timeout` o ejecuta en el hook solo las rápidas.

La línea `parsed` dice qué ha entendido Hermes. La primera vez que un hook se vaya a usar en una sesión, te pregunta si lo permites.

**Lo que no cubren.** Miran las herramientas de ficheros, no la terminal: una orden `sed -i` escribe igual. Si un fichero no se puede tocar nunca, no lo pongas al alcance del agente: monta el proyecto en solo lectura con el backend de Docker.

## Configuraciones de partida

| Fichero | Para qué agente |
|---|---|
| `config/desarrollo.yaml` | El que usas tú, con alguien delante para aprobar |
| `config/consultas.yaml` | El que responde preguntas de otras personas y solo lee |
| `config/desatendido.yaml` | El que trabaja por horario o en un pipeline |

No sustituyas tu `config.yaml`: copia las claves que te interesen con `hermes config edit`.

## Medir antes de cambiar

`evaluar/evaluar.py` pasa las mismas peticiones varias veces, cada una sobre una copia limpia del proyecto, y comprueba el resultado con una orden. Cambia una sola cosa entre dos mediciones: el `AGENTS.md`, la skill, un hook o el modelo.

```bash
python3 arnes/evaluar/evaluar.py arnes/evaluar/casos.json --proyecto tienda --vueltas 3
```
