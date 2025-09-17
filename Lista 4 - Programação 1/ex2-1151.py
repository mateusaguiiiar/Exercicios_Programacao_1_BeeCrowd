#Fibonacci Fácil
N = int(input())

if 0 < N < 46:
    a, b = 0, 1
    for i in range(N):
        if i == 0:
            print(a, end='')
        else:
            print(f' {a}', end='')
        a, b = b, a + b
print()