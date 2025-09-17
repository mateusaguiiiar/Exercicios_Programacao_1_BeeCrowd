#Ímpar, par ou roubo
[p, j1, j2, r, a] = [int(x) for x in input().split()]
if r==1:
    print('Jogador 1 ganha!') if a==0 else print('Jogador 2 ganha!')
elif r==0 and a==1:
    print('Jogador 1 ganha!')
else:
    sum_ = j1 + j2 
    even = sum_%2==0 

    if even and p==1:
        print('Jogador 1 ganha!')
    elif not even and p==0:
            print('Jogador 1 ganha!')
    else:
        print('Jogador 2 ganha!')