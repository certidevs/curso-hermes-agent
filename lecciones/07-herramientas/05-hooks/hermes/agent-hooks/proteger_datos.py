#!/usr/bin/env python3
"""Impide que el agente escriba en datos/."""
import json
import os
import re
import sys
from pathlib import Path

TIENDA = (Path.home() / "tienda").resolve()  # cámbiala si la tienes en otra carpeta
MENSAJE = "datos/ solo se cambia a mano. Escribe el cambio en el chat, sin aplicarlo."

aviso = json.load(sys.stdin)
datos = aviso["tool_input"] or {}
rutas = [datos.get("path") or ""]
for linea in re.findall(r"\*\*\*\s*\w+\s+File:(.+)", datos.get("patch") or ""):
    rutas += linea.split("->")  # al mover un fichero vienen el origen y el destino

for ruta in rutas:
    destino = (TIENDA / os.path.expanduser(ruta.strip())).resolve()
    # macOS y Windows no distinguen mayúsculas: Datos/ es la misma carpeta que datos/
    if str(destino).casefold().startswith(str(TIENDA / "datos").casefold() + os.sep):
        print(json.dumps({"action": "block", "message": MENSAJE}))
        break
