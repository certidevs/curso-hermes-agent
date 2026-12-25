"""Plugin de la Tienda Brújula: la tarifa de envío como herramienta."""
import subprocess
from pathlib import Path
from typing import Literal

from hermes_sdk import Plugin, ToolError

TIENDA = Path.home() / "tienda"  # cámbiala si la tienes en otra carpeta
PROGRAMA = ("import sys; from envios import coste_envio; "
            "print(coste_envio(float(sys.argv[1]), sys.argv[2]))")

plugin = Plugin()


@plugin.tool
def tarifa_envio(importe: float,
                 destino: Literal["peninsula", "baleares", "canarias", "ceuta"]):
    """Dice cuántos euros cuesta enviar un pedido de la Tienda Brújula, según su importe en euros."""
    orden = ["python3", "-c", PROGRAMA, str(importe), destino]
    salida = subprocess.run(orden, cwd=TIENDA, capture_output=True, text=True)
    if salida.returncode != 0:
        return ToolError(salida.stderr[-500:])
    return {"envio": float(salida.stdout)}
