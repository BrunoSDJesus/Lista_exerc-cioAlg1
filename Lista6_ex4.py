# Dado uma lista A de tamanho 8 e do tipo inteiro faça um programa em Python que,
# utilizando um laço de repetição, receba os valores de entrada e, utilizando outro laço
# de repetição, verifique qual o maior valor da lista e apresente esse valor

A = []
num = 0
for i in range (0, 8, 1):
    num = int(input("Insira números inteiros. "))
    A.append(num)
    
print ("O maior numero da lista é: ",max(A))



        

