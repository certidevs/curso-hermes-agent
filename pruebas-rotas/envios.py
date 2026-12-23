"""Coste de envío según el destino."""

TARIFAS = {"peninsula": 4.95, "baleares": 9.95, "canarias": 12.95}
ENVIO_GRATIS = 50


def coste_envio(importe, destino="peninsula"):
    """Devuelve lo que cuesta enviar un pedido de ese importe."""
    if destino == "peninsula" and importe >= ENVIO_GRATIS:
        return 0.0
    return TARIFAS[destino]
