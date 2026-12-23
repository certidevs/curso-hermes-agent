import unittest

from carrito import total_carrito


class PruebasCarrito(unittest.TestCase):
    def test_suma_las_lineas(self):
        self.assertEqual(total_carrito([(2, 10.0), (1, 5.5)]), 25.5)

    def test_aplica_el_descuento(self):
        self.assertEqual(total_carrito([(2, 10.0)], descuento=25), 15.0)


if __name__ == "__main__":
    unittest.main()
