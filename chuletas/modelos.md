# Modelos y proveedores

Hermes necesita un modelo que sepa **llamar a herramientas** y una ventana de **64.000 tokens** como mínimo.

| Proveedor | Cómo se pone | Dirección |
|---|---|---|
| Con clave o suscripción | `hermes model` | La conoce Hermes |
| OpenRouter | `hermes auth add openrouter` y `hermes model` | La conoce Hermes |
| Ollama | `hermes model`, *Custom endpoint* | `http://127.0.0.1:11434/v1` |
| LM Studio | `hermes model`, *LM Studio* | `http://127.0.0.1:1234/v1` |
| llama.cpp | *Custom endpoint*, arrancado con `--jinja` | `http://127.0.0.1:8080/v1` |
| vLLM | *Custom endpoint*, con `--enable-auto-tool-choice` y `--tool-call-parser` | `http://127.0.0.1:8000/v1` |

## La ventana en un modelo local

| Servidor | Cómo se amplía | Cómo se comprueba |
|---|---|---|
| Ollama | `OLLAMA_CONTEXT_LENGTH=64000 ollama serve` | `ollama ps` |
| LM Studio | `lms load MODELO --context-length 64000` | `lms ps` |
| llama.cpp | `-c 64000` | Su registro de arranque |
| vLLM | `--max-model-len 64000` | Su registro de arranque |

## Fallos típicos

| Lo que ves | Causa | Arreglo |
|---|---|---|
| Describe lo que haría y no lo hace | No admite herramientas, o la ventana recorta la petición | Cambia de modelo o amplía la ventana |
| "La conversación es demasiado larga" en el primer mensaje | La ventana cargada es pequeña | Vuelve a cargarlo con 64.000 |
| Contesta un modelo que no has pedido | LM Studio responde con el que tiene cargado | Mira el campo `model` de la respuesta |
| `HTTP 401` | La clave está mal copiada | `hermes auth list` y guárdala otra vez |
| Falla y no dice por qué | Falta la clave del proveedor puesto | `hermes doctor` |
