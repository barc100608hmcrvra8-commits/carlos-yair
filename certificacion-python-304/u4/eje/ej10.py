""""convertir grados"""
import unittest
def caf(c):
    return c*9/5+32
class PruebaTemperatura(unittest.TestCase):
    def test_a(self):
        self.assertEqual(caf(0),32)
    def test_c(self):
        self.assertAlmostEqual(caf(37.2),98.96)