pessoa_vazio = {}

pessoa = {}
pessoa['Nome'] = 'João'
pessoa['Idade'] = 25
pessoa['Cidade'] = 'Niterói'
print(pessoa)

#Acessando uma chave
print(pessoa['Cidade'])

#Alterando o valor
pessoa['Idade'] = 26

pessoa['Profissão'] = 'Progamador'
print(pessoa)

#Deletando uma chave
del pessoa['Cidade']
print(pessoa)
