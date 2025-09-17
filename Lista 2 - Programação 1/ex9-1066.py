#Pares, Ímpares, Positivos e Negativos
#Leia 5 valores Inteiros. A seguir mostre quantos valores digitados foram pares, quantos valores digitados foram ímpares, quantos valores digitados foram positivos e quantos valores digitados foram negativos.
contpares = 0
contimpares = 0
contp = 0
contneg = 0

for c in range(5):
    n = int(input())
    if n % 2 == 0:
        contpares += 1
    else: 
        contimpares += 1

    if n > 0:
        contp += 1
    elif n < 0:
        contneg += 1

print(f'{contpares} valor(es) par(es)')
print(f'{contimpares} valor(es) impar(es)')
print(f'{contp} valor(es) positivo(s)')
print(f'{contneg} valor(es) negativo(s)')