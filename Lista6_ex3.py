# 3. Uma escola deseja saber se existem alunos cursando, simultaneamente, as disciplinas
# Lógica e Linguagem de Programação. Coloque os números das matrículas dos alunos
# que cursam Lógica em uma lista, no máximo 10 alunos. Coloque os números das
# matrículas dos alunos que cursam Linguagem de Programação em outra lista, no
# máximo 8 alunos. Mostre o número de matrícula que aparece nas duas listas.

dis_logica = [123, 124, 126, 128, 110, 112, 114, 116, 118, 120]

dis_linguagem = [132, 134, 136, 138, 120, 140, 123, 114]

acumulador = []

for i in dis_logica:
    for l in dis_linguagem:
        if i == l:
            acumulador.append(i) 
print(acumulador)

