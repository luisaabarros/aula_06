#Exercício 1
for i in range(1, 11):
    print(i)


#Exercício 2
texto = 'Estudar python!'

for t in range(5):
    print(f'{texto}')


# Exercício 3
    
for n in range(3):
    nome = input('Informe o nome: ')
    print(f'Pessoa {n + 1}: {nome}')


# Exercício 4

total = 0

for n in range(5):
    numero = int(input('Informe o número: '))
    total = total + numero

print(f'O total é {total}.')
