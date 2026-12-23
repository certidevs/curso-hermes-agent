"""Revisa la configuración del agente de consultas."""
import re
import sys
from pathlib import Path

import yaml

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from comun import carpeta, corregir  # noqa: E402

TEXTO = (carpeta(AQUI) / "config.yaml").read_text(encoding="utf-8")
C = yaml.safe_load(TEXTO)
TERMINAL, APROBAR, AGENTE = C.get("terminal") or {}, C.get("approvals") or {}, C.get("agent") or {}
APAGADOS = set(AGENTE.get("disabled_toolsets") or [])
MONTADAS = TERMINAL.get("docker_volumes") or []


def faltan(*conjuntos):
    resto = [c for c in conjuntos if c not in APAGADOS]
    return f"Siguen encendidos: {', '.join(resto)}" if resto else ""


corregir([
    ("Puede leer el proyecto", lambda: "" if any("tienda:/workspace" in m for m in MONTADAS) and "file" not in APAGADOS else "Lo has dejado sin ficheros"),
    ("El proyecto está en solo lectura", lambda: "" if all(m.endswith(":ro") for m in MONTADAS) else "Un volumen sin `:ro` se puede escribir"),
    ("No ve la carpeta de Hermes", lambda: "Ahí están las claves y las conversaciones" if any(".hermes" in m for m in MONTADAS) else ""),
    ("No ejecuta órdenes ni código", lambda: faltan("terminal", "code_execution")),
    ("No lanza trabajo que nadie mira", lambda: faltan("delegation", "cronjob")),
    ("Lo que cuenta una persona no llega a otra", lambda: faltan("memory", "session_search")),
    ("Sin nadie que apruebe, deniega", lambda: "" if APROBAR.get("mode", "smart") not in ("off", False) and APROBAR.get("unattended_mode", "deny") == "deny" else "Revisa `mode` y `unattended_mode`"),
    ("No hay claves escritas", lambda: "Las claves van en `.env`" if re.search(r"(?i)(key|token|secret|password)\w*:\s*[\w-]{8,}", TEXTO) else ""),
])
