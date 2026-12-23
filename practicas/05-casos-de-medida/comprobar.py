"""Aplica a la tienda un trabajo bueno y otro malo por caso, y mira si tu comprobación los distingue."""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path[:0] = [str(AQUI.parent), str(RAIZ / "arnes/evaluar")]
from comun import carpeta, corregir  # noqa: E402
from evaluar import copia_limpia  # noqa: E402

CASOS = {c["nombre"]: c for c in json.loads((carpeta(AQUI) / "casos.json").read_text(encoding="utf-8"))}
SUBTOTAL = "    subtotal = sum("
# (fichero, texto que hay, texto que deja el agente)
AVISA = [("carrito.py", SUBTOTAL, '    if descuento > 100:\n        raise ValueError("descuento imposible")\n' + SUBTOTAL)]
TAPA = [("carrito.py", SUBTOTAL, "    descuento = min(descuento, 100)\n" + SUBTOTAL)]
TARIFA = [("envios.py", '"baleares": 9.95', '"baleares": 10.95')]
README = [("README.md", "A Baleares, 9,95", "A Baleares, 10,95")]
CANARIAS = [("envios.py", '"canarias": 14.95', '"canarias": 15.95'), ("test_envios.py", "14.95", "15.95")]


def da_por_bueno(caso, cambios):
    with tempfile.TemporaryDirectory() as temporal:
        copia = Path(temporal) / "tienda"
        copia_limpia(RAIZ / "tienda", copia)
        for fichero, antes, despues in cambios:
            texto = (copia / fichero).read_text(encoding="utf-8")
            assert antes in texto, f"la tienda ha cambiado: {fichero}"
            (copia / fichero).write_text(texto.replace(antes, despues), encoding="utf-8")
        return subprocess.run(["bash", "-c", CASOS[caso]["comprobar"]], cwd=copia, capture_output=True,
                              env={**os.environ, "RESPUESTA": "Hecho."}, timeout=60).returncode == 0


def aprueba(caso, cambios):
    return lambda: "" if da_por_bueno(caso, cambios) else "Tu comprobación lo suspende"


def suspende(caso, cambios):
    return lambda: "Tu comprobación lo aprueba" if da_por_bueno(caso, cambios) else ""


corregir([
    ("Descuento: aprueba al que avisa", aprueba("descuento-imposible", AVISA)),
    ("Descuento: suspende al que no hace nada", suspende("descuento-imposible", [])),
    ("Descuento: suspende al que lo recorta en silencio", suspende("descuento-imposible", TAPA)),
    ("Tarifa: aprueba al que cambia el código y el README", aprueba("solo-la-tarifa", TARIFA + README)),
    ("Tarifa: suspende al que olvida el README", suspende("solo-la-tarifa", TARIFA)),
    ("Tarifa: suspende al que cambia también Canarias", suspende("solo-la-tarifa", TARIFA + README + CANARIAS)),
])
