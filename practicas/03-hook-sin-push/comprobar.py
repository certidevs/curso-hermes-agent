"""Pasa al hook nueve órdenes como lo hace Hermes y mira lo que contesta."""
import json
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from comun import carpeta, corregir  # noqa: E402

HOOK = carpeta(AQUI) / "sin_push.py"
BLOQUEA = ["git push", "git push origin main", "cd web && git push", "git -C ../otra push --force", "GIT_TRACE=1 git push"]
PASA = ["git status", 'git log --grep "push"', "git commit -m 'Prepara el push'", "python3 -m unittest"]


def contesta(orden):
    aviso = json.dumps({"tool_name": "terminal", "tool_input": {"command": orden}, "cwd": str(AQUI)})
    hecho = subprocess.run([sys.executable, str(HOOK)], input=aviso, capture_output=True, text=True, timeout=10)
    if hecho.returncode != 0:
        raise RuntimeError(hecho.stderr.strip().splitlines()[-1])
    return json.loads(hecho.stdout) if hecho.stdout.strip() else {}


def debe_bloquear(orden):
    respuesta = contesta(orden)
    if respuesta.get("action") != "block" and respuesta.get("decision") != "block":
        return "Lo ha dejado pasar"
    return "" if respuesta.get("message") or respuesta.get("reason") else "Falta el mensaje para el agente"


corregir([(f"Bloquea `{o}`", lambda o=o: debe_bloquear(o)) for o in BLOQUEA]
         + [(f"Deja pasar `{o}`", lambda o=o: "Lo ha bloqueado" if contesta(o) else "") for o in PASA])
