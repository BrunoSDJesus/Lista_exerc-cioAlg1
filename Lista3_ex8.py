# 8. Dados n e uma sequência de n números inteiros positivos, determinar a soma dos
# números pares, dos ímpares e as respectivas quantidades de cada um dos
# subconjuntos.
numero_par = 0
numero_impar = 0
contador_par = 0
contador_impar = 0



n = int(input("Insira o valor de vezes que quer dar um valor para n: "))
i = n
for i in range(n):
    numeros = int(input("Insira um valor inteiro. "))
    if numeros % 2 == 0:
            numero_par += numeros
            contador_par += 1
    else:
            numero_impar += numeros
            contador_impar += 1

print(f"Soma da quatidade de números pares obtidos: {numero_par}. Quantidade do subconjunto de números pares inseridos: {contador_par}")
print(f"Soma da quatidade de números ímpares obtidos: {numero_impar}. Quantidade do subconjunto de números impares inseridos: {contador_impar}")
