import random
import string

def gerar_senha(tamanho=12):
    letras = string.ascii_letters
    # Dígitos de 0 a 9
    numeros = string.digits
    # Símbolos especiais
    simbolos = string.punctuation
    
    # Junta tudo
    todos = letras + numeros + simbolos
    
    # Garante que a senha tenha pelo menos 1 letra, 1 número e 1 símbolo
    senha = random.choice(letras) + random.choice(numeros) + random.choice(simbolos)
    senha += ''.join(random.choice(todos) for _ in range(tamanho - 3))
    
    # Embaralha os caracteres para não ficar previsível
    senha = ''.join(random.sample(senha, len(senha)))
    
    return senha
print(gerar_senha(8))  
