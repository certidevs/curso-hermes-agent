"""Pregunta a Hermes por los pedidos. Uso: uv run --with openai cliente.py"""
import os

from openai import OpenAI

hermes = OpenAI(
    base_url=os.environ["HERMES_URL"],
    api_key=os.environ["HERMES_KEY"],
    timeout=300,
    max_retries=0,
)


def preguntar(texto, conversacion):
    r = hermes.chat.completions.create(
        model="consultas",
        messages=[{"role": "user", "content": texto}],
        extra_headers={"X-Hermes-Session-Id": conversacion},
    )
    respuesta = r.choices[0]
    if respuesta.finish_reason != "stop":
        raise RuntimeError(f"Hermes no ha terminado ({respuesta.finish_reason})")
    return respuesta.message.content


if __name__ == "__main__":
    print(preguntar("¿Qué pedido va a Canarias? Solo el identificador.", "ana-1"))
    print(preguntar("¿Qué producto lleva? Solo el nombre.", "ana-1"))
