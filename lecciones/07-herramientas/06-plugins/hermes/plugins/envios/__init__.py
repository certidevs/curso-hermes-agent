"""Plugin de la Tienda Brújula: la tarifa de envío como herramienta."""
import json
import subprocess
from pathlib import Path

TIENDA = Path.home() / "tienda"  # cámbiala si la tienes en otra carpeta
PROGRAMA = ("import sys; from envios import coste_envio; "
            "print(coste_envio(float(sys.argv[1]), sys.argv[2]))")

ESQUEMA = {
    "name": "tarifa_envio",
    "description": "Dice cuántos euros cuesta enviar un pedido de la Tienda Brújula.",
    "parameters": {
        "type": "object",
        "properties": {
            "importe": {"type": "number", "description": "Importe del pedido en euros"},
            "destino": {"type": "string", "enum": ["peninsula", "baleares", "canarias"]},
        },
        "required": ["importe", "destino"],
    },
}


def tarifa(params, **kwargs):
    orden = ["python3", "-c", PROGRAMA, str(params["importe"]), params["destino"]]
    salida = subprocess.run(orden, cwd=TIENDA, capture_output=True, text=True)
    if salida.returncode != 0:
        return json.dumps({"error": salida.stderr[-500:]})
    return json.dumps({"envio": float(salida.stdout)})


def register(ctx):
    ctx.register_tool(name="tarifa_envio", toolset="envios", schema=ESQUEMA, handler=tarifa)
