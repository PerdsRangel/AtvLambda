#EXERCICIO 1

idade_ana = 20

idade_avo = lambda x: x * 3
print("Idade do avô: ", idade_avo(idade_ana))

#EXERCICIO 2

lista = [1, 2, 3, 4, 5, 6, 7, 8]

pares = list(
    map(
        lambda x: x * 1,
        filter(lambda x: x % 2 == 0, lista)
    )
)

print(pares)

#EXERCICIO 3

listap = ["leon", "amogus", "mambo", "ambatukan", "atumalaka", "bus"]

resposta = list(filter(lambda x: x.startswith('a'), listap))

print(resposta)