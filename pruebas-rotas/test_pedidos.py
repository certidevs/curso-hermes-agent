import unittest

from pedidos import total_pedido


class PruebasPedidos(unittest.TestCase):
    def test_suma_el_envio(self):
        pedido = {"destino": "baleares", "lineas": [{"cantidad": 1, "precio": 34.95}]}
        self.assertEqual(total_pedido(pedido), 44.9)

    def test_sin_coste_de_envio_en_pedidos_grandes(self):
        pedido = {"destino": "peninsula", "lineas": [{"cantidad": 1, "precio": 129.0}]}
        self.assertEqual(total_pedido(pedido), 129.0)


if __name__ == "__main__":
    unittest.main()
