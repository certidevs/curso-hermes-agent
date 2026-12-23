from run_agent import AIAgent  # antes que hermes_cli: prepara el entorno de Hermes
from hermes_cli.runtime_provider import resolve_runtime_provider

conexion = resolve_runtime_provider()  # el proveedor y el modelo de tu terminal
agente = AIAgent(
    model=conexion["model"],
    provider=conexion["provider"],
    base_url=conexion["base_url"],
    api_key=conexion["api_key"],
    enabled_toolsets=["file"],
    quiet_mode=True,
)

r = agente.run_conversation(user_message="¿Cuántos pedidos hay en datos/pedidos.json?")
print("Respuesta:", r["final_response"])
print("Terminada:", r["completed"])
print("Mensajes:", [m["role"] for m in r["messages"]])

r = agente.run_conversation(
    user_message="¿Y cuál va a Canarias? Solo el identificador.",
    conversation_history=r["messages"],
)
print("Respuesta:", r["final_response"])
