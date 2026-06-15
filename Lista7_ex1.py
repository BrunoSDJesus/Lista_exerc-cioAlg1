# 1 - Crie duas listas vazias: nomes e medias. Escreva um programa que peça ao usuário
# para digitar o nome de 5 alunos e a média final de cada um. Guarde os nomes na
# primeira lista e as médias na segunda lista.
# Cálculos exigidos: Após o cadastro, o programa deve percorrer as listas e calcular a
# média geral da turma.
# Saída: Imprima o nome de cada aluno ao lado de sua nota e, ao final, informe quantos
# alunos ficaram acima da média geral da turma.

nomes = []

medias = []

media = 0

result = 0

for i in range(5):
    nomes = str(input("Escreva o nome de 5 alunos. "))
    medias = int(input("Escreva a média final de cada um deles. "))
    media += medias
    
    result = media/5
    
print(result)

for i in range(5):
    print(nomes[i], medias[i])

