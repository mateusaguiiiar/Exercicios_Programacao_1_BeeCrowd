#Linha na Matriz
matriz = []

linha = int(input())
oper = input().strip()

for i in range(144):
    a = float(input())
    matriz.append(a)

inicio = 12 * linha
linha_operacao = matriz[inicio:inicio + 12]

soma = sum(linha_operacao)
media = soma / 12

if oper == 'S':
    print(f'{soma:.1f}')
elif oper == 'M':
    print(f'{media:.1f}')