"""Ejecuta el guion con cuatro ficheros de pedidos y mira lo que escribe y cómo termina."""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from comun import carpeta, corregir  # noqa: E402

GUION = carpeta(AQUI) / "pedidos_raros.py"
BUENOS = json.loads((AQUI.parents[1] / "tienda/datos/pedidos.json").read_text(encoding="utf-8"))
RAROS = [
    BUENOS[0],
    {"id": "P-2001", "destino": "peninsula", "lineas": []},
    {"id": "P-2002", "destino": "canarias", "lineas": [{"producto": "Cantimplora", "cantidad": 0, "precio": 9.5}]},
    {"id": "P-2003", "destino": "ceuta", "lineas": [{"producto": "Frontal", "cantidad": 1, "precio": 25.0}]},
]


def ejecutar(texto):
    with tempfile.TemporaryDirectory() as temporal:
        fichero = Path(temporal) / "pedidos.json"
        if texto is not None:
            fichero.write_text(texto, encoding="utf-8")
        return subprocess.run([sys.executable, str(GUION), str(fichero)], capture_output=True, text=True, timeout=20)


def despierta(hecho):
    lineas = hecho.stdout.strip().splitlines()
    try:
        return json.loads(lineas[-1]).get("wakeAgent") is not False
    except (IndexError, ValueError, AttributeError):
        return True


def con_pedidos_raros():
    hecho = ejecutar(json.dumps(RAROS))
    faltan = [p["id"] for p in RAROS[1:] if p["id"] not in hecho.stdout]
    if faltan:
        return f"No avisa de {', '.join(faltan)}"
    if RAROS[0]["id"] in hecho.stdout:
        return f"Avisa de {RAROS[0]['id']}, que está bien"
    return "" if despierta(hecho) else "Ha encontrado problemas y no despierta al agente"


corregir([
    ("Sin problemas, no despierta al agente", lambda: "" if not despierta(ejecutar(json.dumps(BUENOS))) else 'La última línea tiene que ser {"wakeAgent": false}'),
    ("Avisa de los tres pedidos raros y solo de esos", con_pedidos_raros),
    ("Un fichero que no existe es un error", lambda: "" if ejecutar(None).returncode else "Ha terminado con 0"),
    ("Un fichero roto es un error", lambda: "" if ejecutar("[{").returncode else "Ha terminado con 0"),
])
