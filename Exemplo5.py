# título,autor,ano de publicação,gênero e número de páginas
livros =[]
for i in range(2):
    print(f'---- Livro {i+1}')

    livro = {}
    livro['titulo']=input('Nome do Livro:')
    livro['autor']=input('Nome do Autor:')
    livro['ano']= int(input('Ano de publicação:'))
    livro['genero']=input('Gênero do Livro:')
    livro['páginas']=input('Número de Páginas:')

    livros.append(livro)
    print('Livro Cadastrado !')

# mostrando
print('n\ LIVROS A PARTIR DE 2020')
for l in livros:
    if l['ano'] >= 2020:
        print(l)



livros =[]
for i in range(2):
    print(f'---- Livro {i+1}')

    livro = {}
    livro['titulo']=input('Nome do Livro:')
    livro['ano']=input('Ano de publicação:')

    livros.append(livro)
    print('Livro Cadastrado !')


