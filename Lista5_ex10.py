# 10.Suponha que serão digitados 100 números inteiros via teclado, faça
# um algoritmo para:
# a. Somar os números positivos
# b. Contar os números negativos.
# c. A média dos números negativos e a média dos números
# positivos.
# d. A diferença entre o total de números positivos e negativos
qtd_posi = 0
qtd_negativo = 0
soma = 0
soma_neg = 0

for i in range(4):
    num = int(input("Insira um número: "))
    if num > 0:
        soma += num
        qtd_posi += 1
    if num < 0:
        qtd_negativo += 1
        soma_neg += num
diferenca = qtd_posi - qtd_negativo
media_posi = soma/qtd_posi
media_negativo = soma_neg/qtd_negativo

print(f'A soma dos números positivos é de {soma}, a quantidade de números negativos inseridos é de : {qtd_negativo} a média de números positivos é de: {media_posi} e a média de ´números negativos é de: {media_negativo} e, por fim a diferença entre eles é de: {diferenca}')

