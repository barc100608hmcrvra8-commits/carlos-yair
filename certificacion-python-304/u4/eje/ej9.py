""""calcular el area de un rectangulo"""
import unittest
def a(b,h):
    return b*h
class PruebaArea(unittest.TestCase):
    def test_a(self):
        self.assertEqual(a(6,7),42)
    def test_c(self):
        self.assertEqual(a(10,0),0)