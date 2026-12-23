#!/usr/bin/env python3
"""Mide un agente: las mismas peticiones, varias veces, cada una sobre una copia limpia del proyecto.

    python3 evaluar.py casos.json --proyecto ~/tienda --vueltas 3 [--agente revisora] [--salida informe.json]

Cada caso lleva `nombre`, `peticion` y `comprobar`, una orden que termina en 0 si el resultado es bueno.
Se ejecuta dentro de la copia, y la respuesta del agente está en la variable RESPUESTA.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

GIT = ["git", "-c", "user.name=evaluar", "-c", "user.email=evaluar@example.com"]


def copia_limpia(proyecto, destino):
    """Una copia con su propio historial: `git diff` enseña justo lo que ha hecho el agente."""
    shutil.copytree(proyecto, destino, ignore=shutil.ignore_patterns(".git", "__pycache__", "node_modules", ".venv"))
    for orden in (["init", "-q"], ["add", "-A"], ["commit", "-qm", "Punto de partida"]):
        subprocess.run(GIT + orden, cwd=destino, check=True, capture_output=True)


def una_vuelta(caso, proyecto, agente, limite):
    with tempfile.TemporaryDirectory() as temporal:
        copia = Path(temporal) / Path(proyecto).name
        copia_limpia(proyecto, copia)
        orden = ["hermes", *(["-p", agente] if agente else []), "-z", caso["peticion"]]
        inicio = time.monotonic()
        try:
            hecho = subprocess.run(orden, cwd=copia, capture_output=True, text=True,
                                   stdin=subprocess.DEVNULL, timeout=limite)
        except subprocess.TimeoutExpired:
            return {"bien": False, "motivo": f"más de {limite} segundos", "segundos": limite}
        segundos = round(time.monotonic() - inicio)
        if hecho.returncode != 0:
            return {"bien": False, "motivo": f"hermes terminó con {hecho.returncode}", "segundos": segundos}
        prueba = subprocess.run(["bash", "-c", caso["comprobar"]], cwd=copia, capture_output=True, text=True,
                                env={**os.environ, "RESPUESTA": hecho.stdout})
        cambios = subprocess.run(GIT + ["status", "--short"], cwd=copia, capture_output=True, text=True).stdout
        return {
            "bien": prueba.returncode == 0,
            "motivo": "" if prueba.returncode == 0 else (prueba.stdout + prueba.stderr).strip()[-300:],
            "segundos": segundos,
            "cambios": cambios.split("\n")[:-1],
            "respuesta": hecho.stdout.strip(),
        }


def main():
    lector = argparse.ArgumentParser(description="Mide un agente con casos repetidos")
    lector.add_argument("casos", type=Path)
    lector.add_argument("--proyecto", type=Path, required=True)
    lector.add_argument("--vueltas", type=int, default=3)
    lector.add_argument("--agente", help="un agente con nombre, de `hermes profile list`")
    lector.add_argument("--limite", type=int, default=900, help="segundos por petición")
    lector.add_argument("--salida", type=Path, help="guarda aquí cada respuesta, en JSON")
    opciones = lector.parse_args()
    casos = json.loads(opciones.casos.read_text(encoding="utf-8"))
    proyecto = opciones.proyecto.expanduser().resolve()
    ancho = max(len(caso["nombre"]) for caso in casos)
    informe, aciertos = {}, 0
    print(f"{'caso':<{ancho}}  bien    segundos")
    for caso in casos:
        vueltas = [una_vuelta(caso, proyecto, opciones.agente, opciones.limite) for _ in range(opciones.vueltas)]
        bien = sum(v["bien"] for v in vueltas)
        aciertos += bien
        media = round(sum(v["segundos"] for v in vueltas) / len(vueltas))
        print(f"{caso['nombre']:<{ancho}}  {bien} de {opciones.vueltas}  {media}", flush=True)
        for motivo in sorted({v["motivo"] for v in vueltas if v["motivo"]}):
            print(f"{'':<{ancho}}  {motivo.splitlines()[-1]}")
        informe[caso["nombre"]] = vueltas
    if opciones.salida:
        opciones.salida.write_text(json.dumps(informe, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0 if aciertos == opciones.vueltas * len(casos) else 1


if __name__ == "__main__":
    sys.exit(main())
