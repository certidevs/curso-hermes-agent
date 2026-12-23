#!/usr/bin/env python3
"""Impide que el agente escriba una clave en un fichero.

Para `pre_tool_call` con matcher "write_file|patch" y `fail_closed: true`.
Reconoce las formas más comunes. No sustituye a un buscador de secretos en el pipeline.
"""
import json
import re
import sys

FORMAS = {
    "una clave privada": r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    "una clave de API": r"\bsk-[A-Za-z0-9_-]{20,}",
    "un token de GitHub": r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})",
    "una clave de AWS": r"\bAKIA[0-9A-Z]{16}\b",
    "una contraseña escrita en el código":
        r"(?i)(?:password|contrase(?:ñ|n)a|secret|token|api_?key)[\"']?\s*[:=]\s*[\"'][^\"'\s<${]{12,}[\"']",
}


def buscar(texto):
    return next((nombre for nombre, forma in FORMAS.items() if re.search(forma, texto)), None)


def main():
    datos = json.load(sys.stdin)["tool_input"] or {}
    nuevo = "\n".join(str(datos.get(campo) or "") for campo in ("content", "new_string", "patch"))
    if (hallado := buscar(nuevo)):
        print(json.dumps({
            "action": "block",
            "message": f"Eso parece {hallado}. Léela de una variable de entorno y escribe solo su nombre.",
        }))


if __name__ == "__main__":
    main()
