import os

print("TIENDA_PAGOS_KEY ->", "visible" if "TIENDA_PAGOS_KEY" in os.environ else "no llega")
