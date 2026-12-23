---
name: explicar-fallo
description: "Usar ante un error: busca la causa y la demuestra"
---

# Explicar un fallo

## Procedimiento

1. Reproduce el fallo y copia el mensaje completo.
2. Reduce el caso: el mínimo de datos con el que sigue fallando.
3. Escribe dos causas posibles como mucho y, para cada una, una orden que la descarte.
4. Ejecuta esas órdenes. No cambies el código para probar suerte.
5. Señala la línea que causa el fallo y explica con qué valores se rompe.

## Respuesta

- **Causa**: fichero, línea y una frase.
- **Demostración**: la orden y su salida.
- **Arreglo propuesto**: el más pequeño, sin aplicarlo.
- **Dónde más pasa**: otros sitios con el mismo error, si los hay.

## Fallos conocidos

- El mensaje señala dónde se nota el error, que no siempre es donde nace.
- Si al repetirlo sale distinto, busca antes el orden de las pruebas, la hora o un fichero que se queda de la vez anterior.
