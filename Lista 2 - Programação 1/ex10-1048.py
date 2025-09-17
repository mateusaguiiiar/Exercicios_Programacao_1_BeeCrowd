#Aumento de Salário
#Leia o salário do funcionário e calcule e mostre o novo salário, bem como o valor de reaj ganho e o índice reajustado, em perc:.
s = float(input())

if s <= 400:
    perc = 15
elif s <= 800:
    perc = 12
elif s <= 1200:
    perc = 10
elif s <= 2000:
    perc = 7
else:
    perc = 4

reaj = s * perc / 100
nsalario = s + reaj

print(f'Novo salario: {nsalario:.2f}')
print(f'Reajuste ganho: {reaj:.2f}')
print(f'Em percentual: {perc} %')