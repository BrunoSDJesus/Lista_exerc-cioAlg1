#  Faça um algoritmo que receba três notas de um aluno, calcule e mostre a média
# aritmética e a mensagem que segue a tabela abaixo. Para alunos de exame,
# calcule e mostre a nota mínima a ser tirada no exame para que o aluno obtenha
# aprovação, considerando que a média no exame é 6,0

n1 = int(input("Insira nota da avaliação 01: "))
n2 = int(input("Insira nota da avaliação 02: "))
n3 = int(input("Insira nota da avaliação 03: "))

media = (n1 + n2 + n3)/3
minima = (media - 5)

if ( media >= 7 and media <= 10):
    print("Aluno Aprovado!")
elif ( media > 3 and media < 7):
    print(f"Aluno de Exame. Você deve tirar no mínimo a nota {minima} na recuperação para chegar em nota 6.0 ")
elif (media < 3):
    print("Aluno reprovado: :>")
else:
    print("Algo deu errado")
