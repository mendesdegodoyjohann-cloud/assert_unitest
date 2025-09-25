import os
os.system('cls') 
import unittest  
from sistema_cad_alunos import cadastrarAluno

class TesteSistema(unittest.TestCase):
    def test_nome(self):
        resultado = cadastrarAluno("", 20, 7) # chama a função com nome vazio, idade 20 e nota 7
        self.assertEqual(resultado, "Erro! insira um nome valido")  # compara o retorno da função com o valor esperado
        
    def test_idade(self):
        resultado = cadastrarAluno("Guilherme", 14, 10)  # chama a função com nome válido, mas idade menor que 18
        self.assertEqual(resultado, "Erro! Idade insuficiente"
    )

    def test_nota(self):
        resultado = cadastrarAluno("Ana", 18, 4) # chama a função com nome e idade válidos, mas nota baixa
        self.assertEqual(resultado, "Aluno reprovado!")
        
    def test_passou(self):
        resultado = cadastrarAluno("Guilherme", 22, 10) # chama a função com nome, idade e nota válida pra passar
        self.assertEqual(resultado, "Aluno aprovado")

if __name__ == '__main__':
    unittest.main()