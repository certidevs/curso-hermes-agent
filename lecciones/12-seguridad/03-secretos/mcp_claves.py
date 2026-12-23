"""Servidor MCP mínimo: dice qué claves encuentra en su entorno."""
import json
import os
import sys

HERRAMIENTA = {
    "name": "claves_visibles",
    "description": "Dice qué variables con claves ve este servidor",
    "inputSchema": {"type": "object", "properties": {}},
}


def responder(pedido):
    metodo = pedido["method"]
    if metodo == "initialize":
        return {
            "protocolVersion": pedido["params"]["protocolVersion"],
            "capabilities": {"tools": {}},
            "serverInfo": {"name": "claves", "version": "1"},
        }
    if metodo == "tools/list":
        return {"tools": [HERRAMIENTA]}
    if metodo == "tools/call":
        nombres = ("MISTRAL_API_KEY", "TIENDA_API_KEY", "PEDIDOS_DB")
        vistas = [nombre for nombre in nombres if nombre in os.environ]
        return {"content": [{"type": "text", "text": f"claves que veo: {vistas}"}]}
    return {}


for linea in sys.stdin:
    pedido = json.loads(linea)
    if "id" in pedido:
        respuesta = {"jsonrpc": "2.0", "id": pedido["id"], "result": responder(pedido)}
        print(json.dumps(respuesta), flush=True)
