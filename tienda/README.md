# Tienda Brújula

Cálculo de carritos, envíos y pedidos de una tienda de material de montaña. Solo usa la biblioteca estándar de Python.

## Reglas de negocio

- El descuento se aplica al subtotal y es un porcentaje.
- El envío a la península cuesta 4,95 €. A Baleares, 9,95 €. A Canarias, 14,95 €.
- El envío a la península es gratis desde 50 € de compra, incluidos los 50 €.
- Los importes se redondean a dos decimales.

## Órdenes

- Pruebas: `python3 -m unittest`
- Resumen de pedidos: `python3 pedidos.py`
- Web: `python3 -m http.server 8000 --directory web`
