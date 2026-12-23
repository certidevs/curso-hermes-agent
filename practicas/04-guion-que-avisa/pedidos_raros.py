#!/usr/bin/env python3
"""Busca pedidos que alguien tiene que mirar."""
import json
import sys
from pathlib import Path

FICHERO = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("datos/pedidos.json")

try:
    pedidos = json.loads(FICHERO.read_text(encoding="utf-8"))
except Exception:
    pedidos = []

# Escribe aquí la búsqueda.
print("Sin novedades")
