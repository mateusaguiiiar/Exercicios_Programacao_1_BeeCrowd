#Tempo de um Evento
dc = int(input().split()[1])
hc, mc, sc = map(int, input().split(' : ')) 
dt = int(input().split()[1])
ht, mt, st = map(int, input().split(' : '))

sc = dc * 24 * 60 * 60 + hc * 60 * 60 + mc * 60 + sc
st = dt * 24 * 60 * 60 + ht * 60 * 60 + mt * 60 + st

duracao = st - sc

dias = duracao // (24 * 60 * 60) 
duracao %= (24 * 60 * 60)

horas = duracao // (60 * 60)
duracao %= (60 * 60)

minutos = duracao // 60
segundos = duracao % 60

print(f"{dias} dia(s)")
print(f"{horas} hora(s)")
print(f"{minutos} minuto(s)")
print(f"{segundos} segundo(s)")