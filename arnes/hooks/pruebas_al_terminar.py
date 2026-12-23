#!/usr/bin/env python3
"""No deja terminar al agente si ha cambiado el proyecto y las pruebas fallan.

    pruebas_al_terminar.py <proyecto> <orden de las pruebas>

Para `pre_verify`. Hermes limita cuántas veces seguidas se puede pedir que continúe.
"""
import json
import subprocess
import sys
from pathlib import Path

NO_SE_PRUEBA = {".md", ".txt"}


def main():
    proyecto, orden = Path(sys.argv[1]).expanduser().resolve(), sys.argv[2:]
    cambiados = [Path(ruta) for ruta in json.load(sys.stdin)["extra"]["changed_paths"]]
    if not any(f.is_relative_to(proyecto) and f.suffix not in NO_SE_PRUEBA for f in cambiados):
        return
    pruebas = subprocess.run(orden, cwd=proyecto, capture_output=True, text=True)
    if pruebas.returncode != 0:
        salida = (pruebas.stdout + pruebas.stderr)[-1500:]
        print(json.dumps({
            "action": "continue",
            "message": "Las pruebas fallan. Corrige tu cambio. Si la prueba es la que sobra, "
                       f"no la toques y explica por qué.\n{salida}",
        }))


if __name__ == "__main__":
    main()
