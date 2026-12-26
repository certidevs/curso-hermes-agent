"""Vales de descuento."""
from datetime import date

VALES = {"MONTE10": {"importe": 10.0, "minimo": 50.0, "ultimo_dia": date(2030, 6, 30)}}


def aplicar_vale(importe, codigo, hoy):
    """Devuelve el importe final y el motivo si el vale no se aplica."""
    vale = VALES.get(codigo)
    if vale is None:
        return importe, "no existe"
    if hoy >= vale["ultimo_dia"]:
        return importe, "caducado"
    if importe < vale["minimo"]:
        return importe, f"compra mínima de {vale['minimo']:.2f} €"
    return round(importe - vale["importe"], 2), None
