# Revisor de pull requests

Un agente que lee un cambio de la tienda antes que tú, y la forma de saber cuánto acierta.

| Fichero | Para qué |
|---|---|
| `ramas/` | Cuatro cambios ya hechos. Aplícalos con `git am`, cada uno en su rama |
| `skill/SKILL.md` | Los criterios. `primera-version.md` es la de antes de medir |
| `revisar.sh` | Revisa una rama contra `main` |
| `casos.json` y `medir.py` | Las respuestas conocidas y la medición |
| `webhook/` | El guion que prepara el diff cuando llega un evento de GitHub, un evento de ejemplo y el envío firmado |
