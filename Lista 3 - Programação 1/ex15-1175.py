#Trocar em vetor I
vetor = [int(input()) for _ in range(20)]

for i in range (10):
    vetor[i],vetor[19-i] = vetor[19-i],vetor[i]

for i in range(20):
    print(f'N[{i}] = {vetor[i]}')