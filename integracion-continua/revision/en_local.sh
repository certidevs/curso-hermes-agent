#!/bin/sh
# Lo mismo que hará el pipeline, en tu equipo. Uso: sh revision/en_local.sh main
docker run --rm --entrypoint sh -v "$PWD:/tienda" -w /tienda \
    -e OPENROUTER_API_KEY -e TITULO -e CUERPO \
    nousresearch/hermes-agent:v1.0.8 revision/revisar_ci.sh "$1"
