meta = 10000

vendas = [
    ['Jão', 15000],
    ['Julia', 27000],
    ['Marcus', 90000],
    ['Maria',3750],
    ['Ana', 10300],
    ['Alon', 7870],
]

for vendedor in vendas:
    nome = vendedor[0]
    valor = vendedor[1]

    if valor >= meta:
        print(nome, "bateu a meta com vendas de", valor)