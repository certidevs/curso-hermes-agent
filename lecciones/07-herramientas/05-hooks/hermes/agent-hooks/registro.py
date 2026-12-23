#!/usr/bin/env python3
"""Apunta cada herramienta que usa el agente."""
import json
import sys
from datetime import datetime
from pathlib import Path

aviso = json.load(sys.stdin)
datos = aviso["tool_input"] or {}
detalle = datos.get("path") or datos.get("command") or ""
fichero = Path.home() / ".hermes/logs/herramientas.log"
with fichero.open("a", encoding="utf-8") as registro:
    registro.write(f"{datetime.now():%H:%M:%S} {aviso['tool_name']} {detalle}\n")
