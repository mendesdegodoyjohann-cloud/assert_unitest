import unittest

def multiplica(a,b):
    return a * b

class TesteMultiplicacao(unittest.TestCase):
    def test_zero(self):
        self.assertEqual(multiplica(0, 5), 0)

if __name__ == '__main__': unittest.main()