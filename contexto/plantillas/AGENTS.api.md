# <Nombre del servicio>

<Una frase: qué datos sirve y qué otros programas dependen de él.>

## Órdenes

- Arrancar con su base de datos: `docker compose up -d`
- Pruebas: `<orden>`
- Crear una migración: `<orden>`

## Normas

- El contrato está en `<openapi.yaml>`. Cámbialo antes que el código.
- Un campo publicado no se borra ni cambia de tipo. Se añade otro.
- Los errores llevan `<forma del error>` y nunca el mensaje de la excepción.
- Cada endpoint nuevo tiene una prueba del caso bueno y otra sin permiso.

## Límites

- No ejecutes migraciones contra una base de datos que no sea la local.
- No leas `.env`. Los nombres de las variables están en `.env.example`.
