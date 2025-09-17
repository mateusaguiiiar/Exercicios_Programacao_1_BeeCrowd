#Idade em Dias
idade = int(input('Informe a sua idade, em dias: '))
a = idade // 365
idade %= 365
m = idade // 30
idade %= 30
print(f'Você tem {a} ano(s)')
print(f'{m} mes(es)')
print(f'{idade} dia(s)')