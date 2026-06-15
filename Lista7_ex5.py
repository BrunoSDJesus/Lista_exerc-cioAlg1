# 5 - Uma empresa fez uma pesquisa de satisfação onde as notas possíveis eram apenas 1
# (Ruim), 2 (Bom) e 3 (Excelente). Crie uma lista longa simulando as respostas de 20
# clientes (ex: votos = [1, 2, 3, 2, 2, 1, 3, ...]).
# Cálculos exigidos: Crie uma lógica para contar quantas vezes cada nota aparece na
# lista. Em seguida, calcule o percentual que cada categoria representa em relação ao total
# de 20 votos.
# Saída: Imprima um relatório gerencial informando a quantidade absoluta de votos e a
# porcentagem para "Ruim", "Bom" e "Excelente". Indique também qual foi a avaliação
# vencedora (a que teve mais votos).

votos = [1, 2, 3, 2, 2, 1, 1, 1, 1, 1, 2, 3, 2, 2, 1, 1, 1, 2, 3, 2]
excelente = 0
ruim = 0
bom = 0


for i in votos:
    if i == 1:
        ruim += 1
    elif i == 2:
        bom += 1
    elif i == 3:
        excelente += 1

porc_ruim = (ruim / 20) * 100
porc_bom = (bom / 20) * 100
porc_excelente = (excelente / 20) * 100

if ruim > bom and ruim > excelente:
    vencedor = "ruim"
elif bom > ruim and bom > excelente:
    vencedor = "bom"
else:
    vencedor = "excelente"

print(f"a quantidade de votos ruim foi de {ruim} e representa {porc_ruim}% dos votos.")
print(f"a quantidade de votos bom foi de {bom} e representa {porc_bom}% dos votos.")
print(f"a quantidade de votos excelente foi de {excelente} e representa {porc_excelente}% dos votos.")
print(f"a avaliacao vencedora foi {vencedor}.")