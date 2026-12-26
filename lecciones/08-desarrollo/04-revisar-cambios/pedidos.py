"""Lee los pedidos del día e imprime el total de cada uno."""
import json
from datetime import date
from pathlib import Path

from carrito import total_carrito
from envios import coste_envio
from vales import aplicar_vale

FICHERO = Path(__file__).parent / "datos" / "pedidos.json"


def cargar(fichero=FICHERO):
    return json.loads(Path(fichero).read_text(encoding="utf-8"))


def total_pedido(pedido, hoy=None):
    """Importe de los productos, menos el vale, más el envío."""
    importe = total_carrito([(x["cantidad"], x["precio"]) for x in pedido["lineas"]], pedido.get("descuento", 0))
    if "vale" in pedido:
        importe, _ = aplicar_vale(importe, pedido["vale"], hoy or date.today())
    return round(importe + coste_envio(importe, pedido["destino"]), 2)


if __name__ == "__main__":
    for pedido in cargar():
        print(f"{pedido['id']}  {pedido['destino']:<10} {total_pedido(pedido):>8.2f} €")
