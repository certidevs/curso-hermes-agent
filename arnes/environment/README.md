# Recetas para `hermes verify`

Copia la que se parezca a tu proyecto en `.hermes/environment.json`, dentro del repositorio, y guárdala en Git. `hermes verify` ejecuta las pruebas, arranca el programa, espera a que conteste y lo apaga.

El campo `name` es obligatorio: si falta, Hermes descarta la receta entera sin decir por qué. Si el proyecto ya tiene `package.json`, `pyproject.toml` o un `Makefile`, mira antes lo que propone Hermes con `hermes verify --detect-only`.
