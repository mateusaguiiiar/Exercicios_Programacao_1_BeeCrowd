#Conversão de Tempo 
N = int(input('Digite um valor, em segundos: '))
H = N // 3600
N %= 3600
M = N // 60
S = N % 60
print(f'{H}:{M}:{S}')