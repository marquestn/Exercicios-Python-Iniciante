### ALGORITIMO QUE LE O VALOR DO PRODUTO E CALCULA COM 5% DE DESCONTO###

preço = float(input('Qual é o preço do produto? R$'))
desconto = preço - (preço * 5 / 100)
print(f'O valor do produto com o desconto aplicado fica no total de R${desconto:.2f}')