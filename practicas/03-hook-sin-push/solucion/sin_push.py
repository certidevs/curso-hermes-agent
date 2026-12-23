#!/usr/bin/env python3
"""Impide que el agente publique con `git push`."""
import json
import re
import shlex
import sys

MENSAJE = "Publicar es cosa mía. Deja el commit hecho y dime el nombre de la rama."
CON_VALOR = {"-C", "-c", "--git-dir", "--work-tree", "--namespace"}


def es_push(trozo):
    """`git`, sus opciones generales y, después, `push` como suborden."""
    try:
        palabras = shlex.split(trozo)
    except ValueError:  # comillas sin cerrar: mejor pasarse que quedarse corto
        return "push" in trozo and "git" in trozo
    while palabras and (re.match(r"^\w+=", palabras[0]) or palabras[0] in {"sudo", "env", "command", "time"}):
        palabras.pop(0)
    if not palabras or palabras.pop(0).split("/")[-1] != "git":
        return False
    while palabras and palabras[0].startswith("-"):
        opcion = palabras.pop(0)
        if opcion in CON_VALOR and palabras:
            palabras.pop(0)
    return bool(palabras) and palabras[0] == "push"


orden = (json.load(sys.stdin)["tool_input"] or {}).get("command") or ""
# Cada orden de la línea por separado: `cd web && git push` son dos.
if any(es_push(trozo.strip(" ()")) for trozo in re.split(r"&&|\|\||[;|&\n]", orden)):
    print(json.dumps({"action": "block", "message": MENSAJE}))
