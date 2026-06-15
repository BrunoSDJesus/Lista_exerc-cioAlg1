# 9. Agora repita o exercício anterior para um número indefinido de
# pessoa

# 9. Agora repita o exercício anterior para um número indefinido de pessoas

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
total_pessoas = 0

continuar = 's'

while continuar == "s":
    nome = str(input("Insira o seu nome: "))
    salario = int(input("Insira o valor do seu salário: "))
    n_filhos = int(input("Insira o número de filhos que você tem: "))

    soma += salario
    total_pessoas += 1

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

    continuar = input("deseja continuar? s/n: ")

if media_salario3 > media_salario:
    print("A média salarial maior, entre os que possuem um filho e dois filhos é das pessoas que possuem 1 filho.")
else:
    print("A média salarial maior, entre os que possuem um filho e dois filhos é das pessoas que possuem 2 filhos.")

media_salarial = soma / total_pessoas

print(f"Média salarial das pessoas que possuem 2 filhos é de: R$ {media_salario}")
print(f"Média salarial das pessoas que não possuem filhos é de: R$ {media_salario2}")
print(f"O salário médio geral é de: R$ {media_salarial}")