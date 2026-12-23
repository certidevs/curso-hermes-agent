# Aplicación de escritorio

En Windows y Linux, `Ctrl` en lugar de `Cmd`.

| Atajo | Qué hace |
|---|---|
| `Cmd+K` | Busca chats, ajustes y acciones |
| `Cmd+J` | Enseña o esconde el panel derecho |
| `Cmd+G` | Panel de revisión de cambios |
| `Cmd+Shift+B` | Crea un worktree |

## Dónde está cada cosa

| Quieres | Ve a |
|---|---|
| Cambiar la personalidad | *Agentes*, tu agente, *Instrucciones* |
| Cambiar el modelo o los auxiliares | *Configuración*, *Modelos y respaldos* |
| Guardar una clave | *Configuración*, *Proveedores y claves* |
| Conectar un servidor MCP o un servicio | *Conexiones* |
| Ver y crear tareas programadas | *Rutinas* |
| Medir el contexto | Clic derecho en la barra de estado, *Medidor de contexto* |

## Antes de pedir un cambio

1. Mira la carpeta en la barra de estado. Pedir un cambio con otra carpeta puesta es el error más común.
2. Comprueba la rama.
3. Después, revisa el diff en el panel y no en la respuesta.

## La misma aplicación en el navegador

`hermes webapp` sirve la misma interfaz. `--no-open` no abre el navegador, `--status` dice si está en marcha y `--host 0.0.0.0` la abre a la red, siempre con inicio de sesión: quien entra puede ejecutar órdenes en tu máquina.
