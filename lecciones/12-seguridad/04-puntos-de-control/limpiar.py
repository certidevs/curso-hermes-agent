"""Vacía los pedidos ya servidos."""
from pathlib import Path

Path("datos/pedidos.json").write_text("[]\n", encoding="utf-8")
