#Dividindo x por y
n = int(input())
for c in range(n):
    x,y = [int(x) for x in input().split()]
    print(f'{x/y:.1f}') if y!=0 else print('divisao impossivel')