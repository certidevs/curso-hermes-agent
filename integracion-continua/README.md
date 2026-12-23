# Revisión en integración continua

Copia el contenido de esta carpeta en la raíz de tu repositorio, en `main`.

| Fichero | Para qué |
|---|---|
| `revision/revisar_ci.sh` | Prepara la petición y lanza Hermes. Se ejecuta dentro de la imagen oficial |
| `revision/en_local.sh` | Lo mismo en tu equipo, con Docker |
| `revision/hermes/` | La configuración y la skill que usa el pipeline. Sin claves |
| `.github/workflows/revision.yml` | GitHub Actions |
| `gitlab-ci.yml` | El trabajo equivalente para `.gitlab-ci.yml` |

La clave del proveedor va en un secreto llamado `OPENROUTER_API_KEY`.
