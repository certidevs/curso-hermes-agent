# Configuración

## Ficheros

| Ruta | Qué guarda |
|---|---|
| `~/.hermes/config.yaml` | Los ajustes. Se puede enseñar |
| `~/.hermes/.env` | Las claves. No se comparte |
| `~/.hermes/SOUL.md` | La personalidad |
| `~/.hermes/memories/` | Lo que recuerda |
| `~/.hermes/skills/` | Tus skills |
| `~/.hermes/agent-hooks/` | Tus hooks, por costumbre |
| `~/.hermes/logs/` | Los registros |
| `~/.hermes/profiles/NOMBRE/` | Todo lo anterior, de otro agente |
| `AGENTS.md`, en el proyecto | Las normas del proyecto |
| `.agents/skills/`, en el proyecto | Las skills del equipo |
| `.hermes/environment.json`, en el proyecto | La receta de `hermes verify` |

## Claves que más se cambian

| Clave | Para qué |
|---|---|
| `display.language` | El idioma de la interfaz |
| `display.interface` | Qué se abre al escribir `hermes` |
| `approvals.mode` | `manual` pregunta siempre ante lo peligroso, `smart` lo valora un modelo |
| `approvals.deny` | Órdenes que no se ejecutan nunca |
| `agent.max_turns` | El tope de pasos por petición |
| `agent.disabled_toolsets` | Conjuntos de herramientas apagados en todas partes |
| `auxiliary.TRABAJO.model` | Un modelo distinto para un trabajo auxiliar |
| `terminal.backend` | Dónde se ejecutan las órdenes: `local`, `docker` |
| `checkpoints.enabled` | Puntos de control para `/rollback` |
| `memory.write_approval` | Pedir permiso antes de recordar algo |
| `sessions.auto_prune` | Borrar las conversaciones viejas |

Se leen con `hermes config get CLAVE` y se escriben con `hermes config set CLAVE VALOR`. Un nombre en mayúsculas, como `OPENROUTER_API_KEY`, va solo a `.env`.
