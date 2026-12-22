#Exibindo os indices de uma lista

lista = ['Maria', 'Helena', 'Luiz']


for i in range(len(lista)):
    print(f'{i} - {lista[i]}')

for index, valor in enumerate(lista):
    print(index, valor)