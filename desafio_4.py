numeros = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

soma = 0

for lista in numeros:

    for numero in lista:
        print(numero)

        soma += numero

print("Soma total:", soma)