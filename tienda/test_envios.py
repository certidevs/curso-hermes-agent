import unittest

from envios import coste_envio


class PruebasEnvios(unittest.TestCase):
    def test_peninsula(self):
        self.assertEqual(coste_envio(20), 4.95)

    def test_gratis_en_pedidos_grandes(self):
        self.assertEqual(coste_envio(120), 0.0)

    def test_canarias(self):
        self.assertEqual(coste_envio(120, "canarias"), 14.95)


if __name__ == "__main__":
    unittest.main()
