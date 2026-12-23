# Casos que distinguen un buen trabajo de uno malo

Has escrito una skill y quieres saber si sirve. Para medirlo con [`arnes/evaluar`](../../arnes/evaluar) hacen falta casos cuya comprobación acierte: que apruebe el trabajo bueno y suspenda el que solo lo parece.

`casos.json` trae dos peticiones con una comprobación floja. Escribe una mejor para cada una:

1. **`descuento-imposible`**: "Un descuento de más del 100 % da un total negativo. Haz que `total_carrito` avise con un `ValueError`." La comprobación actual solo pasa las pruebas, y las pruebas ya pasaban antes.
2. **`solo-la-tarifa`**: "Sube la tarifa de Baleares a 10,95 €." La actual busca `10.95` en cualquier fichero.

`comprobar.py` aplica a una copia de la tienda dos trabajos por caso, uno bueno y uno malo, y ejecuta tu comprobación. Tiene que distinguirlos. No llama al modelo.

Pistas: `python3 -c` sirve para llamar a una función, `git diff --name-only` dice qué ha cambiado y una orden falla con `! orden`.
