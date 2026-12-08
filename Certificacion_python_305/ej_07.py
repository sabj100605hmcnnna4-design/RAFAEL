"""PRUEBA LOS LIMITES INCLUIDOS ---AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO--"""
import unittest

def validar_edad(edad):
    if not 0 <= edad <= 120:
        raise ValueError("La edad debe estar entre 0 y 120")
    return edad

class TestValidarEdad(unittest.TestCase):
    def test_edad_valida(self):
        self.assertEqual(validar_edad(20), 20)

    def test_edad_negativa(self):
        with self.assertRaises(ValueError):
            validar_edad(-1)

    def test_limites_incluidos(self):
        self.assertEqual(validar_edad(0), 0)
        self.assertEqual(validar_edad(120), 120)

if __name__ == "__main__":
    unittest.main(verbosity=2)
