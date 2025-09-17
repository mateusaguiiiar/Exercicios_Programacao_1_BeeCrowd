#Soma de impares consecutivos 1
#Leia 2 valores inteiros X e Y. A seguir, calcule e mostre a soma dos números impares entre eles.
x = int(input())
y = int(input())
if x > y:
    x, y = y, x
soma = 0
for i in range(x+1, y):
    if i % 2 != 0:
        soma += i
print(f'{soma}')