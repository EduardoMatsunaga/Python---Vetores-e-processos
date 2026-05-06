vet:int = [0] * 5
maior = 0
menor = 0
soma = 0

for i in range(5):
    vet[i] = int(input(f"Digite o valor {i}: "))
    soma = soma + vet[i]
    if (i == 0):
        maior = vet[i]
        menor = vet[i]
    elif vet[i] > maior:
        maior = vet[i]
    elif vet[i] < menor:
        menor = vet[i]
    media = soma / len(vet)
print("Maior valor:", maior)
print("Menor valor:", menor)
print("Média dos valores:", media)
