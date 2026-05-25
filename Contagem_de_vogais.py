palavra = input("Digite uma palavra: ")

vogais = 0
i = 0

while i < len(palavra):
    if palavra[i] in "aeiouAEIOU":
        vogais += 1
       
    i += 1

print("Quantidade de vogais:", vogais)