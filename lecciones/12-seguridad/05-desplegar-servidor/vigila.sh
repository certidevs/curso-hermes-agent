#!/bin/sh
# Escribe si el agente está en marcha y termina con error si no lo está.
estado=$(docker exec cac-hermes-servidor hermes gateway status 2>&1)
if echo "$estado" | grep -q "Gateway is running"; then
  echo "$(date '+%F %T') en marcha"
else
  echo "$(date '+%F %T') CAÍDO"
  exit 1
fi
