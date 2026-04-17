meta= 1000 #Constante
meta_minima = 700 #Constante

vendas = []
for i in range(10): #range repete a pergunta
    valor = float(input('Informe a venda:'))
    vendas.append(valor) #append guarda o valor

print(f'vendas registradas: {vendas}')

for v in vendas:
    if v >= meta:
        print(f'Venda de R$ {v} - Meta Atingida')
    elif v >= meta_minima:
        print(f'Venda de R$ {v} - Próximo da Meta')
    else:
        print(f'Venda de R$ {v} - Bem abaixo da Meta')

print('Encerrado...')




