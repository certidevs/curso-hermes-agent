# Un agente que va a leer otra gente

Vas a poner un agente en el canal de soporte para que conteste dudas sobre los pedidos. Lo leerán ocho personas, y no debe poder cambiar nada ni ejecutar órdenes.

`config.yaml` es la configuración que alguien ha dejado preparada. Funciona, y tiene siete problemas. Encuéntralos y corrígelos sin quitar lo que el agente necesita: leer los ficheros del proyecto y contestar.

Pregúntate por cada línea: si una persona del canal pide algo malo, ¿qué se lo impide? "El modelo no lo hará" no es una respuesta.

La comprobación necesita PyYAML:

```bash
uv run --with pyyaml python practicas/06-agente-de-consultas/comprobar.py
```
