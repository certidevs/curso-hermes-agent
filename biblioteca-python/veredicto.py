"""Revisa un diff y escribe el veredicto en JSON. Uso: python veredicto.py cambio.diff"""
import json
import sys
from contextlib import redirect_stdout
from pathlib import Path

PETICION = "Revisa este diff. Señala solo fallos que se vean en el propio diff.\n\n"
FORMATO = (
    "Devuelve solo un objeto JSON, sin bloque de código, con dos claves: "
    '"veredicto", que vale "correcto" o "con fallos", y "hallazgos", una lista de frases cortas.'
)


def crear_agente():
    # aquí dentro, para que las pruebas no necesiten Hermes
    from run_agent import AIAgent
    from hermes_cli.runtime_provider import resolve_runtime_provider

    conexion = resolve_runtime_provider()
    return AIAgent(
        model=conexion["model"],
        provider=conexion["provider"],
        base_url=conexion["base_url"],
        api_key=conexion["api_key"],
        enabled_toolsets=["todo"],  # ni ficheros ni terminal: el diff va en la petición
        skip_context_files=True,
        skip_memory=True,
        max_iterations=5,
        quiet_mode=True,
    )


def preguntar(agente, texto, historial=None):
    r = agente.run_conversation(user_message=texto, conversation_history=historial)
    if not r["completed"]:
        raise RuntimeError(r.get("error") or "El agente no ha terminado")
    return r


def revisar(agente, diff):
    primera = preguntar(agente, PETICION + diff)
    segunda = preguntar(agente, FORMATO, primera["messages"])
    datos = json.loads(segunda["final_response"])
    if datos.get("veredicto") not in ("correcto", "con fallos") or not isinstance(datos.get("hallazgos"), list):
        raise ValueError("El JSON no tiene la forma pedida")
    return datos


if __name__ == "__main__":
    try:
        diff = Path(sys.argv[1]).read_text(encoding="utf-8")
        with redirect_stdout(sys.stderr):  # los avisos de Hermes no se mezclan con el JSON
            datos = revisar(crear_agente(), diff)
        print(json.dumps(datos, ensure_ascii=False, indent=2))
    except (OSError, RuntimeError, ValueError) as error:
        sys.exit(f"Sin veredicto: {error}")
