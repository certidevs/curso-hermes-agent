"""Comprueba la forma de la skill y que su procedimiento nombra lo que hay que tocar."""
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from comun import carpeta, corregir  # noqa: E402

TEXTO = (carpeta(AQUI) / "anadir-destino/SKILL.md").read_text(encoding="utf-8")
ENCABEZADO = TEXTO.split("---")[1] if TEXTO.startswith("---") else ""


def campo(nombre):
    hallado = re.search(rf"^{nombre}:\s*(.+)$", ENCABEZADO, re.M)
    return hallado.group(1).strip().strip("\"'") if hallado else ""


def apartado(titulo):
    hallado = re.search(rf"^## {titulo}\n(.*?)(?=^## |\Z)", TEXTO, re.M | re.S)
    return hallado.group(1).strip() if hallado else ""


def nombra_los_tres():
    faltan = [f for f in ("envios.py", "test_envios.py", "README.md") if not re.search(rf"(?<![\w]){re.escape(f)}", apartado("Procedimiento"))]
    return f"No nombra {', '.join(faltan)}" if faltan else ""


corregir([
    ("El nombre es el de su carpeta", lambda: "" if campo("name") == "anadir-destino" else f"Ahora es `{campo('name')}`"),
    ("La descripción cabe en el índice", lambda: "" if 0 < len(campo("description")) <= 60 else f"Tiene {len(campo('description'))} caracteres y el límite es 60"),
    ("El procedimiento nombra los tres ficheros", nombra_los_tres),
    ("El procedimiento son pasos numerados", lambda: "" if len(re.findall(r"^\d+\. ", apartado("Procedimiento"), re.M)) >= 3 else "Escribe al menos tres"),
    ("Cuenta algún fallo conocido", lambda: "" if apartado("Fallos conocidos") else "Falta el apartado `## Fallos conocidos`"),
    ("La comprobación se puede ejecutar", lambda: "" if "python3 -m unittest" in apartado("Comprobación") else "Incluye la orden de las pruebas en `## Comprobación`"),
])
