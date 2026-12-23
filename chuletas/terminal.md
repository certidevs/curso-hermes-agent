# Terminal

## Abrir y preguntar

| Orden | Qué hace |
|---|---|
| `hermes` | Abre una conversación en esta carpeta |
| `hermes -c` | Sigue la última |
| `hermes --resume ID` | Sigue una concreta |
| `hermes --tui` | La interfaz a pantalla completa |
| `hermes -w` | Trabaja en un worktree nuevo |
| `hermes -z "petición"` | Contesta una vez, solo el texto. Para guiones. **Ejecuta lo peligroso sin preguntar** |
| `hermes -z "petición" --toolsets todo` | Lo mismo, sin terminal ni ficheros |
| `hermes chat -q "petición" --oneshot` | Contesta una vez y enseña lo que hace |
| `orden \| hermes chat -Q --query-file -` | Lee la petición de la entrada estándar |
| `hermes -p AGENTE` | Usa otro agente |

## Dentro de la conversación

| Tecla u orden | Qué hace |
|---|---|
| `Ctrl+J` | Línea nueva sin enviar |
| `Tab` con texto | Deja el mensaje para cuando termine |
| `Ctrl+C` | Borra el borrador o interrumpe |
| `Ctrl+S` | Aparca el borrador y lo recupera |
| `Ctrl+P` | Paleta de órdenes |
| `Esc` `Esc` | Vuelve a una petición anterior |
| `!orden` | Ejecuta una orden tuya |
| `@file:ruta:10-40` | Adjunta un trozo de un fichero |

| Trabajo | Órdenes |
|---|---|
| Planificar y cerrar | `/plan`, `/goal`, `/review`, `/diff` |
| Corregir el rumbo | `/steer`, `/queue`, `/btw`, `/stop` |
| Contexto | `/context`, `/compress`, `/new`, `/usage` |
| Volver atrás | `/rewind`, `/undo`, `/rollback` |
| Conversaciones | `/title`, `/resume`, `/branch`, `/save` |
| Memoria y skills | `/memory`, `/skills`, `/learn`, `/init` |
| Ajustes | `/model`, `/reasoning`, `/tools`, `/approvals`, `/personality` |

`/help` las enseña todas y `/help texto` busca.

## Administrar

| Tema | Órdenes |
|---|---|
| Estado | `hermes status`, `hermes doctor`, `hermes --version` |
| Modelo | `hermes model`, `hermes auth list`, `hermes fallback list` |
| Ajustes | `hermes config get CLAVE`, `hermes config set CLAVE VALOR`, `hermes config edit` |
| Conversaciones | `hermes sessions list`, `hermes sessions export`, `hermes sessions prune --dry-run` |
| Coste | `hermes prompt-size`, `hermes insights --days 7` |
| Agentes | `hermes profile list`, `hermes profile create NOMBRE`, `hermes profile export NOMBRE` |
| Skills | `hermes skills list`, `hermes skills trust`, `hermes skills install ID`, `hermes curator status` |
| Herramientas | `hermes tools list`, `hermes mcp list`, `hermes hooks list`, `hermes plugins list` |
| Proyecto | `hermes verify`, `hermes worktree list`, `hermes checkpoints` |
| Automatización | `hermes cron list`, `hermes cron run NOMBRE`, `hermes kanban list` |
| Pasarela | `hermes gateway status`, `hermes gateway restart`, `hermes logs gateway`, `hermes pairing list` |
| Seguridad | `hermes security audit`, `hermes backup -o copia.zip`, `hermes pause`, `hermes resume` |
