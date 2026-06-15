# 2 - Um pequeno comércio quer analisar as movimentações do dia. Crie um programa
# que receba várias entradas financeiras e armazene-as em uma única lista chamada
# movimentações.
# Valores positivos representam vendas (receitas) e valores negativos representam
# pagamentos (despesas). Pare de registrar quando o usuário digitar 0.
# Cálculos exigidos: Percorra a lista para calcular o total arrecadado (soma dos
# positivos), o total gasto (soma dos negativos) e o saldo final do dia (receitas +
# despesas).
# Saída: Imprima um relatório financeiro simples mostrando esses três valores. Mostre
# também uma mensagem de "Lucro" se o saldo for positivo, ou "Prejuízo" se for
# negativo.

movimentacoes = []
pagamentos = 0
despesas = 0
while True:
    entradas = int(input("Valores: "))
    movimentacoes.append(entradas)
    if entradas == 0:
        break
    if entradas > 0:
        pagamentos += entradas
    if entradas < 0:
        despesas += entradas


saldo_final = pagamentos + despesas
if saldo_final > 0:
    print("Lucro no dia")
else:
    print("prejúizo no dia")


print("Relatório financeiro ----------")
print(f"A soma dos pagamentos é de: {pagamentos}R$ ")
print(f"A soma das despesas é de: {despesas}R$ ")
print(f"O saldo final do dia é {saldo_final}R$")

    

