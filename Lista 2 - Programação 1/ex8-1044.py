#Multíplos
#Leia 2 valores inteiros (A e B). Após, o programa deve mostrar uma mensagem "Sao Multiplos" ou "Nao sao Multiplos", indicando se os valores lidos são múltiplos entre si.
x, y = map(int, input().split())
if x % y == 0 or y % x == 0:
    print('Sao Multiplos')
else: 
    print('Nao sao Multiplos')