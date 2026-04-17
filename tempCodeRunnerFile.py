livros =[]
for i in range(2):
    print(f'---- Livro {i+1}')

    livro = {}
    livro['titulo']=input('Nome do Livro:')
    livro['ano']=input('Ano de publicação:')

    livros.append(livro)
    print('Livro Cadastrado !')