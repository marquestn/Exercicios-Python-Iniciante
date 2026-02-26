### programa  que perunte a quantos de Km percorridos por um carro alugado e a quantidade 
#de dias pelos quais ele foi alugado. 
#Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0.15 por Km Rodado

dia = int(input('Quantos dias alugados? '))
km = float(input('Quantos kms rodados? '))
total = (dia * 60) + (km * 0.15)

print(f'O valor total do aluguel ficou é de R${total:.2f}')
