import unittest 
from calculadora import soma, subtrai, multiplica, divisao

class TesteCalculadora(unittest.TestCase):
    def test_somar(self):
        self.assertEqual(soma(2, 3), 5)

    def test_subtrair(self):
        self.assertEqual(subtrai(10, 5), 5)
    
    def test_multiplicar(self):
        self.assertEqual(multiplica(40, 10), 400)
    
    def test_divisao(self):
        self.assertEqual(divisao(30, 2), 15)

if __name__ == '__main__':
    unittest.main()