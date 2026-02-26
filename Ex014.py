###PROGRAMA QUE LEIA A LARGURA E ALTURA DA PAREDE EM METROS E CALCULE SUA AREA
## E A QUANTIDADE DE TINTA NECESSÁRIA PARA PINTAR A PAREDE, TENDO EM MENTE QUE
# CADA 1 LITRO DE TINTA PINTA EM MEDIA 2 METROS

altura = float(input('Qual é a altura da parede: '))
largura = float(input('Qual é a largura da parede: '))
area = altura * largura

print(f'''A parede possui a dimensão de {altura}m altura por {largura}m de largura e 
sua area tem o total de {area}m².''')

tinta = area / 2 

print(f'Será necessário em média de {tinta}L de tinta para realizar a pintura!')