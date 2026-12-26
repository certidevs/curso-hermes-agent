import unittest
from datetime import date

from vales import aplicar_vale


class PruebasVales(unittest.TestCase):
    def test_se_aplica(self):
        self.assertEqual(aplicar_vale(60, "MONTE10", date(2030, 6, 1)), (50.0, None))

    def test_caducado(self):
        self.assertEqual(aplicar_vale(60, "MONTE10", date(2030, 7, 1)), (60, "caducado"))

    def test_compra_minima(self):
        self.assertEqual(aplicar_vale(49.99, "MONTE10", date(2030, 6, 1))[0], 49.99)


if __name__ == "__main__":
    unittest.main()
