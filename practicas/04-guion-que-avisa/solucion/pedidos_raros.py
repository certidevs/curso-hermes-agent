#!/usr/bin/env python3
"""Busca pedidos que alguien tiene que mirar."""
import json
import sys
from pathlib import Path

DESTINOS = {"peninsula", "baleares", "canarias"}
FICHERO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("datos/pedidos.json")


def problemas(pedido):
    if not pedido.get("lineas"):
        yield "no tiene líneas"
    for linea in pedido.get("lineas") or []:
        if linea.get("cantidad", 0) <= 0:
            yield f"{linea.get('producto', 'una línea')}: cantidad {linea.get('cantidad')}"
    if pedido.get("destino") not in DESTINOS:
        yield f"destino desconocido: {pedido.get('destino')}"


# Sin `try`: si el fichero falta o está roto, el guion termina con error y la tarea lo dice.
hallados = [f"{p['id']}: {motivo}" for p in json.loads(FICHERO.read_text(encoding="utf-8")) for motivo in problemas(p)]
print("\n".join(hallados) if hallados else json.dumps({"wakeAgent": False}))
