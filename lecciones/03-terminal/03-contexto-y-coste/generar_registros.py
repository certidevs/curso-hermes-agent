"""Genera dos registros de práctica en la carpeta datos."""
import random

random.seed(7)
with open("datos/pagos.log", "w", encoding="utf-8") as registro:
    for numero in range(1001, 2201):
        metodo = random.choice(["tarjeta", "transferencia", "bizum"])
        importe = random.uniform(8, 180)
        estado = "RECHAZADO" if numero == 1237 else "OK"
        registro.write(f"pedido={numero} metodo={metodo} importe={importe:.2f} estado={estado}\n")

random.seed(11)
with open("datos/envios.log", "w", encoding="utf-8") as registro:
    for numero in range(1001, 1601):
        destino = random.choice(["peninsula", "baleares", "canarias"])
        coste = random.uniform(3, 20)
        registro.write(f"envio={numero} destino={destino} coste={coste:.2f} estado=OK\n")

print("datos/pagos.log y datos/envios.log creados")
