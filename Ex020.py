###crie um programa que leia um numero real qual pelo teclado 
#e mostre na tela a sua porçao inteira

from math import trunc 
num = float(input('Digite um valor: '))
print(f'O valor digitado foi {num} e sua parte inteira é {trunc(num)}.')

#ou 

num = float(input('Digite um valor: '))
print(f'O valor digitado foi {num} e sua parte inteira é {int(num)}.')