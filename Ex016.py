###ALGORITMO QUE LEIA O SALÁRIO DO CALABORADOR E REALIZA UM AUMENTO DE 15%###

salario = float(input('Digite o valor do seu salário atual R$'))
aumento = salario + (salario * 15 / 100)

print(f'''Parabéns, o seu salario que era R${salario}, passa a ser R${aumento:.2f}
com os 15% de aumento aplicado!''')