#Imposto de Renda
r = float(input())
imp = 0
if r <= 2000:
    print('Isento')
else: 
    if r <= 3000:
        imp += (r - 2000) * 0.08
    elif r <= 4500:
        imp += 1000 * 0.08
        imp += (r - 3000) * 0.18
    else:
        imp += 1000 * 0.08
        imp += 1500 * 0.18
        imp += (r - 4500) * 0.28
    
    print(f'R$ {imp:.2f}') 