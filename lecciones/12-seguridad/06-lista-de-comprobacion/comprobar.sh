#!/bin/bash
# Comprueba un agente: bash comprobar.sh soporte
AGENTE=${1:-soporte}
DIR="$HOME/.hermes/profiles/$AGENTE"
PRINCIPAL="$HOME/.hermes/.env"
PATH="$PATH:/usr/sbin"
FALLOS=0

comprueba() {
  texto=$1
  shift
  if "$@" >/dev/null 2>&1; then
    echo "ok     $texto"
  else
    echo "FALLA  $texto"
    FALLOS=$((FALLOS + 1))
  fi
}
ajuste() { test "$(hermes -p "$AGENTE" config get "$1")" = "$2"; }
apagado() { hermes -p "$AGENTE" config get agent.disabled_toolsets | grep -q -- "- $1\$"; }

nadie_abierto() { ! grep -qiE '^[A-Z_]*ALLOW_ALL_USERS=(true|1|yes)' "$PRINCIPAL" "$DIR/.env"; }
sin_puertos() {
  pid=$(hermes gateway status | sed -n 's/.*PID: \([0-9]*\).*/\1/p')
  test -n "$pid" &&
    ! lsof -nP -a -p "$pid" -iTCP -sTCP:LISTEN | grep LISTEN | grep -qvE '127\.0\.0\.1:|\[::1\]:'
}
sin_ordenes() { apagado terminal && apagado code_execution; }
privado() { test "$(ls -l "$DIR/.env" | cut -c1-10)" = "-rw-------"; }
claves_propias() {
  ! grep -E '^[A-Z0-9_]*(KEY|TOKEN|SECRET|PASSWORD)=' "$PRINCIPAL" | grep -qxFf - "$DIR/.env"
}
tope() { hermes -p "$AGENTE" config get agent.max_turns | grep -qE '^[1-9][0-9]*$'; }
en_marcha() { hermes gateway status | grep -q "Gateway is running"; }
copia_reciente() { find "$HOME/copias" -name '*.zip' -mtime -7 | grep -q .; }

comprueba " 1 Nadie ha abierto la puerta a todos" nadie_abierto
comprueba " 2 Ningún puerto abierto a la red" sin_puertos
comprueba " 3 No ejecuta órdenes ni código" sin_ordenes
comprueba " 4 Pregunta antes de lo peligroso" ajuste approvals.mode manual
comprueba " 5 Sin nadie delante, deniega" ajuste approvals.cron_mode deny
comprueba " 6 No lee ni escribe ficheros" apagado file
comprueba " 7 Solo tú lees su .env" privado
comprueba " 8 Usa claves propias" claves_propias
comprueba " 9 No recuerda nada sin tu permiso" ajuste memory.write_approval true
comprueba "10 Las conversaciones viejas se borran" ajuste sessions.auto_prune true
comprueba "11 Tiene un tope de pasos" tope
echo "a mano 12 El proveedor limita el gasto"
comprueba "13 La pasarela responde" en_marcha
comprueba "14 Sin vulnerabilidades críticas" hermes security audit
comprueba "15 Hay una copia de esta semana" copia_reciente

echo "Fallos: $FALLOS"
test "$FALLOS" -eq 0
