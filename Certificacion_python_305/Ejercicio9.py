"""Calcular el area de ub rectangulo"""
import unittest
def area_rectangulo(base,altura):
    """Devuelve el area de un rectangulo"""
    return base*altura
class PruebaArea(unittest.TestCase):
    def test_area_rectangulo(self):
        self.assertEqual(area_rectangulo(5,3),15)
    def test_altura_cero(self):
        self.assertEqual(area_rectangulo(5,0),3)

        def test_area_negativa(self):
            with self.asserRaises(ValueError):
                area_rectangulo(-1, 3)

            with self.assertRaises(ValueError):
                area_rectangulo(5, -1)