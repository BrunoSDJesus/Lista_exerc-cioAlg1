# 4 - Crie um programa onde o usuário vai digitando os preços dos produtos que está
# colocando no carrinho de supermercado. Armazene todos os preços em uma lista. O
# cadastro termina quando o usuário digitar um valor negativo.
# Cálculos exigidos: Calcule o valor total da compra. Se o cliente comprou mais de 10
# itens no total, ele ganha um desconto fixo de 5% sobre o valor bruto.
# Saída: Exiba a quantidade total de produtos comprados, o valor bruto, o valor do
# desconto calculado e o valor final a ser pago

produtos = []
soma = 0
cont = 0

while True:
    preco = int(input("Insira o preço: "))
    if preco < 0:
        break
    produtos.append(preco)
    soma += preco
    cont += 1
if cont > 10:
    desconto = soma * 0.05
else:
    desconto = 0
result = soma - desconto

print(f"A quantidade total de itens comprados é de {cont}. O valor bruto é de R${soma}. O valor do desconto calculado é de R${desconto}. O valor final a ser pago é de R${result}.")
