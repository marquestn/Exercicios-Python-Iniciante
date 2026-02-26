###PROGRAMA QUE LE UM VALOR EM METROS E O EXIBA CONVERTIDO EM CENTIMETROS E MILIMETROS 

medida = float(input('Qual a distância em metros: '))
cm = medida * 100
mm = medida * 1000
km = medida / 1000
hm = medida * 0.100
dm = medida * 10.0

print(f'''As medidas são equivalentes a esses valores em {medida}:
    {cm:.0f}cm, {mm:.0f}mm, {km:.1f}km, {hm}hm, e {dm}dm. ''')