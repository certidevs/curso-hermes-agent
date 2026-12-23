# /// script
# requires-python = ">=3.11"
# dependencies = ["mcp"]
# ///
"""Servidor MCP con los pedidos de la Tienda Brújula."""
import json
from pathlib import Path

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError

FICHERO = Path(__file__).parent / "datos" / "pedidos.json"
servidor = MCPServer("pedidos")


def leer():
    return json.loads(FICHERO.read_text(encoding="utf-8"))


@servidor.tool()
def buscar_pedido(id: str) -> dict:
    """Devuelve un pedido por su identificador, por ejemplo P-1043."""
    for pedido in leer():
        if pedido["id"] == id:
            return pedido
    raise ToolError(f"No existe el pedido {id}")


@servidor.tool()
def pedidos_por_destino(destino: str) -> list[dict]:
    """Devuelve los pedidos de un destino: peninsula, baleares o canarias."""
    return [pedido for pedido in leer() if pedido["destino"] == destino]


@servidor.tool()
def anular_pedido(id: str) -> str:
    """Borra un pedido del fichero. No se puede deshacer."""
    pedidos = leer()
    quedan = [pedido for pedido in pedidos if pedido["id"] != id]
    if len(quedan) == len(pedidos):
        raise ToolError(f"No existe el pedido {id}")
    FICHERO.write_text(json.dumps(quedan, ensure_ascii=False, indent=2), encoding="utf-8")
    return f"Pedido {id} anulado"


if __name__ == "__main__":
    servidor.run()
