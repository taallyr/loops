quarto = []

quatidade = int(input("quantas pessoas ficarão no quarto?"))

for i in range(quatidade):
    nome = input("Digite o nome da pessoa: ")
    cpf = input("Digite o cpf da pessoa: ")

    hospede = [nome, "cpf:" + cpf]

    quarto.append(hospede)
    print("\n lista de hospedes:")

    for pessoa in quarto:
        print(pessoa)