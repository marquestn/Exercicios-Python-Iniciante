###Professor quer sorteia um dos seus quatros alunos para apagar o quadro.
##Faça um programa que ajude ele,
#lendo o nome deles e escrevendo o nome do escolhido.

import random
aluno1 = str(input('Primeiro aluno: '))
aluno2 = str(input('Segundo aluno: '))
aluno3 = str(input('Terceiro aluno: '))
aluno4 = str(input('Quarto aluno: '))
lista = [aluno1, aluno2, aluno3, aluno4]
escolhido = random.choice(lista)
print(f'O aluno sorteado foi {escolhido}!')

#ou

from random import choice
n1 = str(input('Primeiro aluno: '))
n2 = str(input('Segundo aluno: '))
n3 = str(input('Terceiro aluno: '))
n4 = str(input('Quarto aluno: '))
lista = [n1, n2, n3, n4]
escolhido = choice(lista)
print(f'O aluno escolhido foi {escolhido}')


### AGORA QUERO SORTEIA UMA DAS QUATRO PESSOAS PARA REALIZAR UM APRESENTAÇÃO
#O PROGRAMA DEVE ESOLHER A ORDEM NA QUAL SERA APRESENTADO

from random import shuffle
n1 = str(input('Primeiro aluno: '))
n2 = str(input('Segundo aluno:'))
n3 = str(input('Terceiro aluno: '))
n4 = str(input('Quarto aluno: '))
lista = [n1, n2, n3, n4]
shuffle (lista)
print(f'A sequencia sera realizada da seguinte forma:')
print(lista)