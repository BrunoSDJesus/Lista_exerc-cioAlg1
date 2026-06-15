# Faça um algoritmo que receba três notas, calcule e mostre a média e o conceito
# que segue a tabela abaixo:
conceito = ""
n1 = int(input("Insira nota: "))
n2 = int(input("Insira nota: "))
n3 = int(input("Insira nota: "))

media = (n1 + n2 + n3)/3

if (media <= 10 and media > 8):
    conceito = ("A")
elif (media > 7 and media <= 8):
    conceito = ("B")
elif (media > 6 and media <= 7):
    conceito = ("C")
elif (media > 5 and media <= 6):
    conceito = ("D")
elif (media < 5):
    conceito = ("E")
    
print(f"A média do aluno é {media} e ele obteve o conceito: {conceito}. ")