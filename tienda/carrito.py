"""Total de un carrito de la compra."""


def total_carrito(lineas, descuento=0):
    """Suma el importe de las líneas y aplica un descuento en porcentaje."""
    subtotal = sum(cantidad * precio for cantidad, precio in lineas)
    return round(subtotal * (1 - descuento / 100), 2)
