#Escreva um algoritmo para ler um valor e escrever a mensagem “É PAR!” se o
#valor lido for par, ou escrever “É ÍMPAR!” caso contrário.

num = int(input("Insira um número: "))
if num % 2 == 0:
    print(f"{num} É PAR!")
else: 
    print(f"{num} É ÍMPAR")