# 8. Faça um algoritmo que leia o nome, salário e número de filhos de
# 100 pessoas, e calcule:
# a. O salário médio das pessoas que possuam 2 filhos
# b. O salário médio das que não possuem filhos
# c. Qual a média salarial maior, entre os que têm um e dois filhos
# d. O salário médio geral
cont = 0
media_salario = 0
qtd_salario = 0
qtd_salario2 = 0
cont2 = 0
cont3 = 0
qtd_salario3 = 0
media_salario2 = 0
media_salario3 = 0
soma = 0

for i in range(100):
    nome = str(input("insira o seu nome: "))
    salario = int(input("Insira o valor do seu salário: "))
    n_filhos = int(input("Insira o número de filhos que você têm: "))
    soma += salario

    # a
    if n_filhos == 2:
        cont += 1
        qtd_salario += salario
        media_salario = qtd_salario / cont

    elif n_filhos == 0:
        cont2 += 1
        qtd_salario2 += salario
        media_salario2 = qtd_salario2 / cont2
    elif n_filhos == 1:
        cont3 += 1
        qtd_salario3 += salario
        media_salario3 = qtd_salario3 / cont3

if media_salario3 > media_salario:
    print(
        "A média salarial maior, entre os que possuem um filho e dois filhos é das pessoas que possuem 1 filho."
    )
else:
    print(
        "A média salarial maior, entre os que possuem um filho e dois filhos é das pessoas que possuem 2 filho."
    )


media_salarial = soma / 100

print(f"media salarial das pessoas que possuem 2 filhos é de: {media_salario}R$")
print(f"A media salarial das pessoas que não possuem filhos é de: {media_salario2}R$")
print(f"o salário médio geral é de : {media_salarial}R$. ")
