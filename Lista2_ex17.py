"""
17. Fazer um algoritmo, que considerando três valores informados pelo usuário,
mostrar se eles correspondem ou não aos comprimentos dos lados de um
triângulo. Em caso positivo, mostrar se é um triângulo eqüilátero, isósceles ou
escaleno. 

Obs:
- O comprimento de cada lado de um triângulo é menor do que a soma dos
comprimentos dos outros dois lados.
- Triângulo Eqüilátero: tem os comprimentos dos três lados iguais.
- Triângulo Isósceles  tem os comprimentos de dois lados iguais.
- Triângulo Escaleno  tem os comprimentos de seus três lados diferentes.

"""

l1 = int(input("Insira o valor do lado 1: "))
l2 = int(input("Insira o valor do lado 2: "))
l3 = int(input("Insira o valor do lado 3: "))

if (l1 == l2 and l1 == l3):
    tipotriangulo = "Equilátero"
elif (l1 == l2 or l1 == l3 or l2 == l3):
    tipotriangulo = "Isósceles"
elif (l1 != l2 and l1 != l3 and l2 != l3):
    tipotriangulo = "Escaleno"
    
if (l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2):
     print(f"As medidas dos lados correspondem a um triângulo!")
     print(f"O tipo do triângulo respectivo às medidas apresentadas é o triângulo {tipotriangulo}")
else: 
    print("as medidas apresentadas não representam um triângulo!")


