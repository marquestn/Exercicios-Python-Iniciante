###PROGRMA QUE LEIA QUANTO DINHEIRO UMA PESSOA TEM NA CARTEIRA E MOSTRE QUANTOS DOLARES ELA PODE COMPRAR
#CONSIDERAR: U$D 1 = R$5,17

real = float(input('Quanto dinheiro em reais você tem na carteira: R$'))
print(f'O valor em R${real} convertido para dolares fica no total de U$D{real / 5.27:.2f}.')