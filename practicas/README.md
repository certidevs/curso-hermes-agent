# Prácticas

Seis encargos de media hora. Cada uno trae su punto de partida y un `comprobar.py` que falla hasta que lo resuelves. Ninguno gasta: las comprobaciones no llaman al modelo.

| Práctica | Qué haces | Después de |
|---|---|---|
| [01](01-agents-que-se-cumple) | Arreglas un `AGENTS.md` que nadie cumple | Memoria e instrucciones |
| [02](02-skill-anadir-destino) | Escribes una skill con un procedimiento que se puede ejecutar | Skills |
| [03](03-hook-sin-push) | Escribes un hook que impide publicar desde el agente | Herramientas |
| [04](04-guion-que-avisa) | Escribes el guion de una tarea programada que calla cuando no hay nada | Automatización |
| [05](05-casos-de-medida) | Escribes casos para saber si un cambio en el agente ha servido | Desarrollo |
| [06](06-agente-de-consultas) | Cierras un agente que va a leer otra gente | Seguridad |

Trabaja sobre los ficheros de la carpeta y comprueba desde la raíz del repositorio:

```bash
python3 practicas/01-agents-que-se-cumple/comprobar.py
```

Puedes pedir ayuda a Hermes, pero escribe tú la primera versión. En `solucion/` hay una forma de resolver cada una. Para ver que pasa, añade la carpeta a la orden:

```bash
python3 practicas/01-agents-que-se-cumple/comprobar.py practicas/01-agents-que-se-cumple/solucion
```
