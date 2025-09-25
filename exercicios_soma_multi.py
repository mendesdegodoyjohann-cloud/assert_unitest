import unittest

def soma(n1, n2):
    return n1 + n2

def multiplica(n1, n2):
    return n1 * n2

assert soma(10, 10) == 20
#assert soma(0, 1) == 0 retornaria false e interromperia o programa
assert soma(20, 80) == 100

print("Passou pelos testes de soma!")


class TesteMultiplicar(unittest.TestCase):
    def test_result(self):
        self.assertEqual(multiplica(4, 10), 40)

    def test_zero(self):
        self.assertEqual(multiplica(2,1), 2)

    def test_false(self):
        self.assertEqual(multiplica(10,10), 0)

if __name__ == '__main__':
    unittest.main()