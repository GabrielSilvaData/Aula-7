list_produtos = ['Notebook', 'Mouse', 'Teclado', 'Monitor']

for p in list_produtos:
    print(p)


list_produtos[0] ='PC'
print(f'Alterar o primeiro elemento {list_produtos}')
list_produtos.append('WebCam')
print(f'Produto adicionado {list_produtos}')

list_produtos.remove('Monitor')
list_produtos.pop() # Remove o último
print(f'Remove o último {list_produtos}')

del list_produtos[0]
print(f'Remove pela posição {list_produtos}')
# print(list_produtos)

# For em lista

lst_meses = ['Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho']
for p in lst_meses:
    print(p)
