#Soma de Ímpares Consecutivos II
N = int(input())
cont = 0

while cont < N:
    X, Y = map(int, input().strip().split())
    cont += 1
    soma = 0
    
    if Y > X:
        X, Y = Y, X
    
    for c in range(Y+1, X):
            if c % 2 != 0:
                soma += c
    print(f'{soma}')