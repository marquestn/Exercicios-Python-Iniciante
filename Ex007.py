'''programa que leia dois valores e calcule as expressões aritmeticas'''

#####ORDEM DE PRECEDENCIA EM EXPRESSÃO ARITMETICA: 1 () 2 ** 3 * / // % 4 + - ######

n1 = int(input('Digite o primeiro valor: '))
n2 = int(input('Digite o segundo valor: '))
soma = n1 + n2 
sub = n1 - n2 
mult = n1 * n2 
divisao = n1 / n2
di = n1 // n2 
elev = n1 ** n2

print(f'''A soma entre {n1} e {n2} é equivalente à {soma} sendo a 
subtraçao {sub} e a multiplicação no total de {mult}.
A divisão equivale a {divisao:.2f}, a  divisão inteira é {di} e o numero elevado {elev:.2f}. Obrigado!''')
