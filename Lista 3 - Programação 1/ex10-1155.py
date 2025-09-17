#Sequencia S
s = []
n = 1
for i in range(100):
    v = 1/n
    s.append(v)
    n+=1
print(f'{sum(s):.2f}')