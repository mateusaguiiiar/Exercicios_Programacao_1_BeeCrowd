#Número Primo
def eh_primo(n):
    if n <= 1:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


x = int(input())

for c in range(x):
    p = int(input())
    if eh_primo(p):
        print(f'{p} eh primo')
    else:
        print(f'{p} nao eh primo')