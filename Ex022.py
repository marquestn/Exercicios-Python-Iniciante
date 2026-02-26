###programa que leia um angulo qualquer e mostre na tela o valor do seno, cosseno e tangente desse angulo

import math 
angulo = float(input('Digite o angulo que você deseja: '))
seno = math.sin(math.radians(angulo))
print(f'O ângulo de {angulo} tem o SENO de {seno:.2f}')
cosseno = math.cos(math.radians(angulo))
print(f'O ângulo de {angulo} tem o COSSENO de {cosseno:.2f}')
tangente = math.tan(math.radians(angulo))
print(f'O ângulo de {angulo} tem o TANGENTE de {tangente:.2f}')
