nome = input ("Qual é o seu nome?")
ano_nascimento = int(input("Qual é a seu ano de nascimento?"))

idade = 2026 - ano_nascimento

print(f"Olá {nome}. Você tem {idade} em 2026")

''' ou '''

from datetime import datetime
nome = input('Qual seu nome? ')
ano_nascimento = int(input('Qual ano você nasceu? '))
ano_atual = datetime.now().year
idade = ano_atual - ano_nascimento

print(f'Olá {nome}! Você tem {idade} anos em 2026')