# Curso de Hermes Agent: código, plantillas y prácticas

Material de trabajo del curso [Hermes Agent](https://certidevs.com/cursos/hermes-agent/) de CertiDevs. Está el proyecto con el que se practica, los ficheros de cada lección y piezas para montar tu propio agente: instrucciones, skills, hooks, configuraciones, un programa que mide si tu agente mejora y seis prácticas con corrección.

## Empezar

Necesitas [Hermes Agent](https://hermesagent.com/docs/) con un modelo configurado, Git y Python.

```bash
git clone https://github.com/certidevs/curso-hermes-agent
cp -r curso-hermes-agent/tienda ~/tienda
cd ~/tienda
git init && git add . && git commit -m "Tienda de práctica"
hermes chat -q "¿Qué hace carrito.py?" --oneshot
```

La Tienda Brújula vende material de montaña y solo usa la biblioteca estándar. Tiene un fallo a propósito: a ver si tu agente lo encuentra.

## Qué hay

| Carpeta | Qué es |
|---|---|
| [`tienda`](tienda) | El proyecto de práctica. Cópialo fuera del repositorio para que tenga su propio historial |
| [`pruebas-rotas`](pruebas-rotas) | La misma tienda con tres fallos, para dejar trabajando al agente |
| [`lecciones`](lecciones) | Los ficheros que se escriben en cada lección |
| [`contexto`](contexto) | Qué escribir, dónde y cuánto ocupa. Plantillas de `AGENTS.md` y `SOUL.md`, y un revisor |
| [`arnes`](arnes) | Hooks, configuraciones, recetas de comprobación y `evaluar.py`, para medir un agente |
| [`skills`](skills) | Cinco skills de desarrollo listas para instalar |
| [`revisor`](revisor) | Un revisor de pull requests, con su medición y su webhook |
| [`integracion-continua`](integracion-continua) | El revisor en GitHub Actions y en GitLab |
| [`servidor-api`](servidor-api), [`biblioteca-python`](biblioteca-python) | Hermes desde tus programas |
| [`practicas`](practicas) | Seis encargos con punto de partida, corrección y solución |
| [`chuletas`](chuletas) | Órdenes, atajos, proveedores, claves y averías |
| [`recursos.md`](recursos.md) | Documentación y lecturas |

## Por dónde seguir

| Quieres | Empieza por |
|---|---|
| Que el agente entienda tu proyecto | [`contexto/README.md`](contexto/README.md) |
| Que deje de repetir un error | [`arnes/README.md`](arnes/README.md) |
| Saber si un cambio ha servido | [`arnes/evaluar/README.md`](arnes/evaluar/README.md) |
| Que revise las pull requests | [`revisor/README.md`](revisor/README.md) |
| Montar un agente para un equipo | La práctica [06](practicas/06-agente-de-consultas) y [`lecciones/12-seguridad`](lecciones/12-seguridad) |

## Lo que gasta y lo que no

Las prácticas y las pruebas de este repositorio no llaman a ningún modelo. Sí lo hacen `arnes/evaluar/evaluar.py`, `revisor/medir.py` y los programas de `biblioteca-python` y `servidor-api`. Con un modelo local no cuestan dinero. Con uno de pago, empieza con una vuelta y mira el consumo.

## Antes de fiarte

Las skills son instrucciones y los hooks son programas que se ejecutan con tus permisos. Léelos antes de instalarlos, también los de aquí. Y no pongas claves en ningún fichero que guardes en Git: van en `~/.hermes/.env`.

## Comprobar el repositorio

```bash
uv run --with pyyaml python -m unittest discover -s pruebas
```

## Licencia

MIT. Úsalo en tus proyectos y en los de tu empresa.
