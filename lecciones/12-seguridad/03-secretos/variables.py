import os

for nombre in ("MISTRAL_API_KEY", "TIENDA_API_KEY", "PEDIDOS_DB"):
    print(nombre, "->", "visible" if nombre in os.environ else "no llega")
