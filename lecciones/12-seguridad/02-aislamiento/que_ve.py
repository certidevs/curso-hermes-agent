"""Qué alcanza una orden: se ejecuta igual en tu equipo y en un contenedor."""
import os
import platform
from pathlib import Path

print("sistema:", platform.system(), "- usuario:", os.getuid())
print("carpeta:", os.getcwd())
print("fichero de fuera (../privado.txt):", Path("../privado.txt").exists())
print("claves de Hermes:", (Path.home() / ".hermes" / ".env").exists())
print("TIENDA_API_KEY:", os.environ.get("TIENDA_API_KEY"))
