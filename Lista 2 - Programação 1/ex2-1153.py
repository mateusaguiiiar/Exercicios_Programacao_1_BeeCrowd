#FatorialSimples
N = int(input())
fatorial = 1
if 0 < N < 13:
    for i in range(1, N + 1):
        fatorial *= i
print(fatorial)