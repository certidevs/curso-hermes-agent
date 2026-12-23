# Skills para llevarte

Cinco procedimientos de desarrollo que no dependen de la tienda. Léelos antes de instalarlos: son instrucciones que tu agente va a seguir.

| Skill | Para qué |
|---|---|
| `incidencia-a-plan` | Convierte un aviso confuso en un plan con pruebas, sin escribir código |
| `cerrar-cambio` | Repasa lo que has cambiado antes del commit |
| `explicar-fallo` | Encuentra la causa de un error y la demuestra antes de arreglar nada |
| `notas-de-version` | Resume los cambios entre dos versiones para quien usa el programa |
| `informe-de-novedades` | Resume el último día de un repositorio, con un guion que reúne los datos |

Para todos tus proyectos:

```bash
cp -R skills/cerrar-cambio ~/.hermes/skills/
hermes skills list
```

Para un proyecto y todo su equipo, cópiala en `.agents/skills/` dentro del repositorio y ejecuta allí `hermes skills trust`.

En una conversación se cargan con su nombre: `/cerrar-cambio`.

## Escribir la tuya

- `name` y `description` son obligatorios. La descripción es lo único que el agente lee antes de decidir si la abre, y por defecto solo ve los primeros 60 caracteres (`skills.index_desc_limit`). Empieza por cuándo usarla.
- El procedimiento son pasos con órdenes que has ejecutado tú, no una lista de buenas intenciones.
- Termina con una comprobación que se pueda hacer.
- Lo largo va en `references/` y lo que se puede calcular, en `scripts/`.
- Mide antes y después con [`arnes/evaluar`](../arnes/evaluar).
