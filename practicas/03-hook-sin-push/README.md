# Un hook que impide publicar

El agente puede trabajar en tu repositorio, pero publicar es cosa tuya. Escribe en `sin_push.py` un hook `pre_tool_call` para la herramienta `terminal` que bloquee `git push`.

Hermes le pasa por la entrada estándar un JSON como este:

```json
{"tool_name": "terminal", "tool_input": {"command": "git push origin main"}, "cwd": "/ruta"}
```

Para bloquear, escribe `{"action": "block", "message": "el motivo"}`. Para dejar pasar, no escribas nada. El mensaje lo lee el agente: dile qué hacer en su lugar.

La comprobación prueba nueve órdenes. Algunas se esconden, como `cd web && git push` o `git -C ../otra push`. Otras parecen un push y no lo son, como `git log --grep "push"`.

Cuando pase, instálalo en `~/.hermes/agent-hooks/` y pruébalo con `hermes hooks test pre_tool_call --for-tool terminal`.

**Hasta dónde llega.** Un programa que ejecute el push desde dentro se te escapará siempre. La protección que no se puede rodear está en el servidor: una rama protegida, o un agente sin credenciales para publicar.
