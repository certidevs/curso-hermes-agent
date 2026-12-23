# Cuando algo no va

Empieza siempre por `hermes doctor` y `hermes status`. Si no basta, los registros: `hermes logs agent -n 200` y `hermes logs gateway --level WARNING`.

| Lo que pasa | Mira |
|---|---|
| Mi skill no sale en la lista | `hermes skills trust`, si está en el repositorio |
| Mi hook no se ejecuta | `hermes hooks list`: tiene que estar aprobado |
| Mi hook no bloquea | `hermes hooks test`, línea `parsed`, y que tenga `fail_closed: true` |
| Mi plugin no carga | Va en `~/.hermes/plugins/`, y hay que activarlo con `hermes plugins enable` |
| Un servidor MCP sale desconectado | Su ruta tiene que ser absoluta. `hermes mcp test NOMBRE` |
| `hermes verify` no reconoce el proyecto | Falta `name` en `.hermes/environment.json` |
| La tarea programada no se ejecuta | `hermes gateway status`: sin pasarela no hay tareas. Después, `hermes cron doctor` |
| La tarea se ejecuta y no hace nada | `hermes cron runs`. Sin nadie que apruebe, lo peligroso se deniega |
| El bot no contesta a alguien | `hermes pairing list` y la lista de personas autorizadas |
| Ha olvidado algo que leyó | `/context`: se ha comprimido. Pídele que lo lea otra vez |
| Contesta raro desde hace días | `/personality none` y revisa la memoria |
| Ha estropeado un fichero | `git restore`, o `/rollback` si tenías puntos de control |
| Hay que pararlo todo ya | `hermes pause --reason "motivo"`. Vuelve con `hermes resume` |
