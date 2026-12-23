"""Mide al revisor con cambios de los que ya sabes la respuesta. Uso: python3 medir.py [vueltas]"""
import json
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).parent
CASOS = json.loads((AQUI / "casos.json").read_text(encoding="utf-8"))
VUELTAS = int(sys.argv[1]) if len(sys.argv) > 1 else 3
RESPUESTAS = AQUI / "respuestas"
RESPUESTAS.mkdir(exist_ok=True)


def revisar(rama):
    orden = ["sh", str(AQUI / "revisar.sh"), rama]
    return subprocess.run(orden, capture_output=True, text=True).stdout


print(f"{'rama':<24} {'detectado':<10} de más")
for caso in CASOS:
    detectado = de_mas = sin_formato = 0
    for vuelta in range(1, VUELTAS + 1):
        texto = revisar(caso["rama"])
        (RESPUESTAS / f"{caso['rama']}-{vuelta}.txt").write_text(texto, encoding="utf-8")
        if not texto.startswith("Hallazgos:"):
            sin_formato += 1
            continue
        hallazgos = [x for x in texto.splitlines() if x.startswith("- ")]
        acierto = bool(caso["fichero"]) and any(
            x.startswith(f"- {caso['fichero']}") and caso["pista"] in x for x in hallazgos
        )
        detectado += acierto
        de_mas += len(hallazgos) - acierto
    esperado = f"{detectado} de {VUELTAS}" if caso["fichero"] else "-"
    aviso = f"   ({sin_formato} sin formato)" if sin_formato else ""
    print(f"{caso['rama']:<24} {esperado:<10} {de_mas}{aviso}", flush=True)
