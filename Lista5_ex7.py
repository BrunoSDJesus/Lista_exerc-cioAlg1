# 7. Faça um algoritmo para ler um número até que o usuário opte por
# terminar a entrada dos dados e, mostre na tela as seguintes
# informações: a média dos números, o maior e o menor número.

conta = 0
soma = 0

print("Para parar insira o número '0'. ")
num = int(input("Insira um número: "))

maior = num 
menor = num

while num != 0:
    conta += 1
    soma += num
    if num > maior:
        maior = num
    if num < menor:
        menor = num

    num = int(input("Insira um número: "))

media = soma/conta
print(f"A média dos números inseridos é de: {media}, o maior número é {maior} e o menor é {menor}. ")

