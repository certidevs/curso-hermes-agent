#!/usr/bin/env python3
"""No deja terminar al agente si ha tocado un .py de la tienda y las pruebas fallan."""
import json
import subprocess
import sys
from pathlib import Path

TIENDA = (Path.home() / "tienda").resolve()  # cámbiala si la tienes en otra carpeta

aviso = json.load(sys.stdin)
cambiados = [Path(ruta) for ruta in aviso["extra"]["changed_paths"]]
if any(f.suffix == ".py" and f.is_relative_to(TIENDA) for f in cambiados):
    pruebas = subprocess.run(["python3", "-m", "unittest"],
                             cwd=TIENDA, capture_output=True, text=True)
    if pruebas.returncode != 0:
        mensaje = ("Las pruebas fallan. Corrige tu cambio. "
                   "Si la prueba es la que sobra, no la toques y explica por qué.\n")
        aviso_final = mensaje + pruebas.stderr[-1500:]
        print(json.dumps({"action": "continue", "message": aviso_final}))
