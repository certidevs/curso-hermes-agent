"""Comprueba el AGENTS.md como si estuviera en la carpeta de la tienda."""
import shutil
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path[:0] = [str(AQUI.parent), str(RAIZ / "contexto")]
from comun import carpeta, corregir  # noqa: E402
from revisar_agents import revisar  # noqa: E402

FICHERO = carpeta(AQUI) / "AGENTS.md"
TEXTO = FICHERO.read_text(encoding="utf-8")


def sin_problemas():
    with tempfile.TemporaryDirectory() as temporal:
        copia = Path(temporal) / "tienda"
        shutil.copytree(RAIZ / "tienda", copia)
        shutil.copy(FICHERO, copia / "AGENTS.md")
        return "; ".join(f"línea {n}: {p}" for n, p in revisar(copia / "AGENTS.md"))


corregir([
    ("Todo lo que dice se puede comprobar", sin_problemas),
    ("Tiene veinte líneas como mucho", lambda: "" if len(TEXTO.splitlines()) <= 20 else f"Tiene {len(TEXTO.splitlines())}"),
    ("Dice la orden de las pruebas", lambda: "" if "python3 -m unittest" in TEXTO else "Es `python3 -m unittest`"),
    ("Dice dónde están las reglas", lambda: "" if "README.md" in TEXTO else "Mira qué fichero de la tienda las tiene"),
    ("Protege los datos", lambda: "" if "datos/" in TEXTO else "Falta `datos/`"),
])
