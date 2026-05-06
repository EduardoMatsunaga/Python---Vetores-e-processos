vet: int = [0] * 50
cont = 0
soma = 0
impar = 0

for i in range(50):
    vet[i] = int(input(f"Digite o valor {i}: "))
    if vet[i] >= 10 and vet[i] <= 200:
        soma = soma + vet[i]
        cont +=1
    
    if vet[i] % 2 !=0:
        impar = impar + vet[i]

if cont > 0:
    media = soma / cont
else:
    media = 0
print("Média:", media)
print("Soma dos ímpares:", impar)
