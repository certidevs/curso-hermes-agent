from run_agent import AIAgent

agente = AIAgent(
    model="qwen/qwen3-coder",
    provider="openrouter",
    base_url="https://openrouter.ai/api/v1",
    api_key="clave-caducada",
    quiet_mode=True,
)
r = agente.run_conversation(user_message="Hola")
print("Respuesta:", r["final_response"])
print("Terminada:", r["completed"])
print("Error:", r["error"])
