def cadastrarAluno(nome, idade, nota):
    if nome == "":
        return "Erro! insira um nome valido"
    
    if idade < 18:
        return "Erro! Idade insuficiente"
    
    if nota < 0 or nota > 10:
        return "Erro! Nota invalida!"
    
    if nota >= 6:
        return "Aluno aprovado!"
    
    else:
        return "Aluno reprovado!"
    
cadastrarAluno("Johann", 23, 10)