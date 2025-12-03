for n in range(10):
    nota_1 = float(input('Forneça a 1a nota: '))
    nota_2 = float(input('Forneça a 2a nota: '))
    nota_3 = float(input('Forneça a 3a nota: '))
    nota_4 = float(input('Forneça a 4a nota: '))
    media = (nota_1 + nota_2 + nota_3 + nota_4) / 4
    if media >= 7:
        print('Aprovado')
    elif media >= 5 and media < 7:
        print('Recuperação')
    else:
        print('Reprovado')
