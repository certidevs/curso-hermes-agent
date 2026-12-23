# /// script
# requires-python = ">=3.11"
# dependencies = ["fpdf2"]
# ///
"""Crea un albarán en PDF para probar la lectura de documentos."""
from fpdf import FPDF

ALBARAN = """ALBARÁN 2026-114
Proveedor: Refugio Norte
Fecha: 3 de noviembre

Cantimplora   40 uds   14,20 EUR
Frontal       25 uds   21,50 EUR

Total sin IVA: 1.105,50 EUR"""

pdf = FPDF()
pdf.add_page()
pdf.set_font("Courier", size=12)
pdf.multi_cell(0, 8, ALBARAN)
pdf.output("datos/albaran.pdf")
