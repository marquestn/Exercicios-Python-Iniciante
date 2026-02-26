### programa que leia o comprimento do cateto oposto e do cateto adjacente
# de um triangulo retangulo, calcule e mostre o comprimento da hipotenusa

comp = float(input('Comprimento do cateto oposto: '))
cateto = float(input('Comprimento do cateto adjacente: '))
hipo = (comp ** 2 + cateto ** 2) ** (1/2)
print(f'A hipotenusa vai medir {hipo:.2f}')

#ou 

import math 
comp = float(input('Comprimento do cateto oposto: '))
cateto = float(input('Comprimento do cateto adjacente: '))
hipo = math.hypot(comp + cateto)
print(f'A hipotenusa vai medir {hipo}')

# ou 

from math import hypot
comp = float(input('Comprimento do cateto oposto: '))
cateto = float(input('Comprimento do cateto adjacente: '))
hipo = hypot(comp + cateto)
print(f'A hipotenusa vai medir {hipo}')
