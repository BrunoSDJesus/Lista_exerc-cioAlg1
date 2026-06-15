#  Faça um algoritmo que leia 5 números e imprima quantos números maiores que 100 foram digitado
 
n = 0

for i in range(5):
    num = int(input("Digite um número: "))
    if num > 100:
        n += 1
print(f"Dentre os 5 inputs, foram dados {n} números maiores que 100")