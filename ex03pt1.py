vet: int = [0] * 5
soma = 0
acima = 0

for i in range (5):
    vet[i] = float(input(f"Digite o valor {i}: "))
    soma += vet[i]

media = soma / len(vet)
print("Posições abaixo da média:")

for i in range (5):
    if vet[i] > media:
        acima +=1
    elif vet[i] < media:
        print(i)

print("Média do grupo:", media)
print("Quantidade de notas acima do grupo:", acima)
