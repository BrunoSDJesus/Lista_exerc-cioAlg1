# 1. Faça um programa que carregue uma lista de seis elementos numéricos inteiros e
# mostre:
# a. A quantidade de números pares;
# b. Quais são os números pares;
# c. A quantidade de números ímpares;
# d. Quais são os números ímpares.

numeros = [14, 2, 31, 4, 56, 61]
acumulador_par = []
acumulador_impar = []

for i in numeros:
    if i % 2 == 0: 
        acumulador_par.append(i)

        
    else:
        acumulador_impar.append(i)
        par = len(acumulador_par)
        impar = len(acumulador_impar)
        
        
print("Quantidade de numeros pares =", par, "Números pares da lista: ",  acumulador_par)
print("Quantidade de numeros impares =", impar, "Números impares da lista :", acumulador_impar)
