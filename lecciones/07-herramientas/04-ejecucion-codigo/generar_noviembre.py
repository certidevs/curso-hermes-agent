"""Crea en datos/noviembre/ un fichero de pedidos por día."""
import json
import random
from pathlib import Path

random.seed(11)
PRODUCTOS = {"Botas Aneto": 129.0, "Mochila Ordesa 30": 89.9,
             "Frontal": 34.95, "Cantimplora": 25.0}
DESTINOS = ["peninsula", "peninsula", "peninsula", "baleares", "canarias"]
carpeta = Path("datos/noviembre")
carpeta.mkdir(parents=True, exist_ok=True)

numero = 2000
for dia in range(1, 31):
    pedidos = []
    for _ in range(random.randint(8, 20)):
        numero += 1
        producto = random.choice(list(PRODUCTOS))
        cantidad = random.randint(1, 3)
        linea = {"producto": producto, "cantidad": cantidad, "precio": PRODUCTOS[producto]}
        destino = random.choice(DESTINOS)
        pedidos.append({"id": f"P-{numero}", "destino": destino, "lineas": [linea]})
    texto = json.dumps(pedidos, ensure_ascii=False, indent=1)
    (carpeta / f"{dia:02}.json").write_text(texto, encoding="utf-8")
