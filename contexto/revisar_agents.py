#!/usr/bin/env python3
"""Busca en un AGENTS.md lo que suele hacer que no se cumpla.

    python3 revisar_agents.py [ruta/AGENTS.md]
"""
import re
import shutil
import sys
from pathlib import Path

MAXIMO_LINEAS = 60
VACIAS = {
    "código limpio": "di qué regla concreta se incumple",
    "buenas prácticas": "di cuáles",
    "de forma eficiente": "di qué hay que medir",
    "ten cuidado": "di qué no se puede hacer",
    "clean code": "di qué regla concreta se incumple",
    "best practices": "di cuáles",
}
# Órdenes de la shell que `which` no encuentra porque no son programas.
INTERNAS = {"cd", "export", "source", "set", "alias"}
RUTA = re.compile(r"^[\w.@-]+(/[\w.@-]+)*/?$")
EXTENSION = re.compile(r"\.(md|py|js|ts|tsx|json|ya?ml|toml|sh|html|css|sql|txt|env|example)$")


def revisar(fichero):
    """Devuelve una lista de (línea, problema)."""
    raiz = fichero.resolve().parent
    lineas = fichero.read_text(encoding="utf-8").splitlines()
    problemas = []
    if len(lineas) > MAXIMO_LINEAS:
        problemas.append((len(lineas), f"tiene {len(lineas)} líneas: pasa a una skill lo que no haga falta siempre"))
    vistas = {}
    for numero, linea in enumerate(lineas, 1):
        for frase, consejo in VACIAS.items():
            if frase in linea.lower():
                problemas.append((numero, f'"{frase}" no se puede comprobar: {consejo}'))
        if re.search(r"<[^>]+>", linea) and "http" not in linea:
            problemas.append((numero, "queda un hueco de la plantilla sin rellenar"))
        clave = linea.strip().lower()
        if clave.startswith("-"):
            if clave in vistas:
                problemas.append((numero, f"repite la línea {vistas[clave]}"))
            vistas.setdefault(clave, numero)
        for trozo in re.findall(r"`([^`]+)`", linea):
            problemas += [(numero, p) for p in revisar_trozo(trozo.strip(), raiz)]
    if not any("`" in linea and re.search(r"prueba|test", linea.lower()) for linea in lineas):
        problemas.append((1, "no dice con qué orden se pasan las pruebas"))
    return problemas


def revisar_trozo(trozo, raiz):
    """Una ruta tiene que existir y una orden tiene que estar instalada."""
    if trozo == ".env":  # no se guarda en Git: es normal que falte
        return []
    if "<" in trozo or "*" in trozo or trozo.startswith(("~", "/", "http", "$")):
        return []
    palabras = trozo.split()
    es_ruta = len(palabras) == 1 and RUTA.match(trozo) and ("/" in trozo or EXTENSION.search(trozo))
    if es_ruta:
        return [] if (raiz / trozo).exists() else [f"`{trozo}` no existe"]
    if len(palabras) > 1 and re.match(r"^[a-z][\w.-]*$", palabras[0]):
        programa = palabras[0]
        if programa not in INTERNAS and not shutil.which(programa):
            return [f"`{programa}` no está instalado en este equipo"]
    return []


def main():
    fichero = Path(sys.argv[1] if len(sys.argv) > 1 else "AGENTS.md")
    if not fichero.is_file():
        sys.exit(f"No encuentro {fichero}")
    problemas = revisar(fichero)
    for numero, problema in problemas:
        print(f"{fichero.name}:{numero}: {problema}")
    print(f"{len(problemas)} por corregir" if problemas else "Nada que corregir")
    return bool(problemas)


if __name__ == "__main__":
    sys.exit(main())
