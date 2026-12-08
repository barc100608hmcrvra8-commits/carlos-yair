import unittest
def p(c):
    if c<0:
        raise ValueError("cantidad negativa")
    return c*25
class PruebaPrecio(unittest.TestCase):
    def test_compra(self):
        self.assertEqual(p(3),75)
    def test_cantidad_negativa(self):
        with self.assertRaises(ValueError):
            p(-1)