#!/usr/bin/env python3
"""Impide que el agente escriba en unas rutas del proyecto.

    proteger_rutas.py <proyecto> <ruta> [<ruta>...]

Para `pre_tool_call` con matcher "write_file|patch" y `fail_closed: true`.
"""
import json
import os
import re
import sys
from pathlib import Path


def rutas_que_toca(datos):
    """`write_file` trae la ruta en `path`. Un parche la lleva en sus cabeceras."""
    rutas = [datos.get("path") or ""]
    for linea in re.findall(r"\*\*\*\s*\w+\s+File:(.+)", datos.get("patch") or ""):
        rutas += linea.split("->")  # al mover un fichero vienen el origen y el destino
    return [ruta.strip() for ruta in rutas if ruta.strip()]


def protegida(ruta, proyecto, prohibidas):
    destino = str((proyecto / os.path.expanduser(ruta)).resolve()).casefold()
    for prohibida in prohibidas:
        limite = str((proyecto / prohibida).resolve()).casefold()
        if destino == limite or destino.startswith(limite + os.sep):
            return prohibida
    return None


def main():
    proyecto = Path(sys.argv[1]).expanduser().resolve()
    aviso = json.load(sys.stdin)
    for ruta in rutas_que_toca(aviso["tool_input"] or {}):
        if (cual := protegida(ruta, proyecto, sys.argv[2:])):
            print(json.dumps({
                "action": "block",
                "message": f"{cual} solo se cambia a mano. Escribe el cambio en el chat, sin aplicarlo.",
            }))
            return


if __name__ == "__main__":
    main()
