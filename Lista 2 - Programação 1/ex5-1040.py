#Média 3
N1, N2, N3, N4 = map(float, input().split())
MP = (N1 * 2 + N2 * 3 + N3 * 4 + N4 * 1) / 10
if MP >= 7:
    print(f'Media: {MP:.1f}')
    print('Aluno aprovado.')
elif MP < 5:
    print(f'Media: {MP:.1f}')
    print('Aluno reprovado.')
elif 5 <= MP < 6.9:
    print(f'Media: {MP:.1f}')
    print('Aluno em exame.')
    NE = float(input())
    NM = (NE + MP) / 2
    if NM > 5: 
        print(f'Nota do exame: {NE:.1f}')
        print('Aluno aprovado.')
        print(f'Media final: {NM:.1f}')
    elif NM < 4.9:
        print(f'Nota do exame: {NE:.1f}')
        print('Aluno reprovado.')
        print(f'Media final: {NM:.1f}')