tracks = ['breath', 'on the run', 'time', 'the great gig in the sky', 'money',
'us and then', 'any colour you like', 'brain damage', 'eclipse']
lista = tracks[0:len(tracks)] #em lista temos como dizer qual faixa de dados queremos acessar
lista_direta = tracks         #[inicial:final]
print(lista)
tracks.remove('breath')
tracks.remove('on the run')
print("Lista copiada dinamicamente: ",lista)
print("Lista copiada diretamente(objeto muda, o outro muda também): ",lista_direta)
i=0
list = list(range(0,20,2)) #transforma range em lista. em lista usamos,
print(list)                #(inicial, final-1, saltos)
while i < len(list):
    print(list[i])
    i+=1