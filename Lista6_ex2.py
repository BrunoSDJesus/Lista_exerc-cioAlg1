# 2. Faça um programa que carregue uma lista com oito números inteiros e mostre:
# a. Os números múltiplos de dois;
# # b. Os números múltiplos de três;

numeros = [14, 2, 31, 4, 56, 61, 7, 9]
acumulador_par = []
acumulador_impar = []

for i in numeros:
    if i % 2 == 0: 
        acumulador_par.append(i)

        
    elif i % 3 == 0:
        acumulador_impar.append(i)
        
        
print("Números múltiplos de 2 : ",  acumulador_par)
print("Números múltiplos de 3 :", acumulador_impar)

