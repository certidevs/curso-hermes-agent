"""Recibe el evento de una pull request e imprime lo que el revisor necesita leer."""
import json
import subprocess
import sys
from pathlib import Path

COPIA = Path.home() / "tienda"  # el clon que lee el revisor
evento = json.load(sys.stdin)
if evento["action"] not in ("opened", "synchronize"):
    sys.exit()  # sin salida, Hermes descarta el evento


def git(*orden):
    r = subprocess.run(["git", "-C", str(COPIA), *orden], capture_output=True, text=True, check=True)
    return r.stdout


pr = evento["pull_request"]
rama = f"refs/pull/{int(pr['number'])}/head"
git("fetch", "--quiet", "origin", "main", f"+{rama}:{rama}")
print("== Descripción", pr["title"], pr["body"] or "", sep="\n")
print("== Reglas del negocio (README.md)", git("show", "origin/main:README.md"), sep="\n")
print("== Diff", git("diff", f"origin/main...{rama}"), sep="\n")
