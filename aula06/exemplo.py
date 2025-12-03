#### Estrutura For

# for n in range(5):
#     print('Olá undo!')




#### Exemplo de Contagem 

# for num in range(10):
#     print(num)




#### Exemplo - Contagem de 10 a 20 - 10 a 100 c intervalo

# for i in range(10, 21):
#     print(i)

# for i in range(10, 101, 5):
#     print(i)




#### Usuário escolhe

# inicio = int(input('Informe o início: '))
# fim = int(input('Informe o final: '))

# for n in range(inicio, fim):
#     print(n)


# inicio = int(input('Informe o início: '))
# fim = int(input('Informe o final: '))
# intervalo = int(input('Informe o intervalo: '))

# for n in range(inicio, fim, intervalo):
#     print(n)



#### Numerando com a variavel do intervalo

# for num in range(3):
#     print(f'Pessoa {num + 1}:')
#     nome = input('Informe o nome: ')
#     print(f'O nome é {nome}.')




#### Variável acumuladora

# total = 0

# for n in range(5):
#     numero = float(input('Informe o valor das vendas: '))
#     total = total + numero

# print(f'O total é {total:.2f}')