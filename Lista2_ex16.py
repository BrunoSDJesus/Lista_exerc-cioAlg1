"""
Fazer um algoritmo para ajudar a bilheteria do metrô. O operador deve informar
o tipo do bilhete (unitário, duplo ou 10 viagens) e o valor pago pelo passageiro.
O sistema deve mostrar, então, a quantidade de bilhetes possíveis e o troco que o
passageiro deve receber.
Considere a seguinte tabela de preço:
Bilhete unitário ..................................... 1,30
Bilhete duplo ........................................ 2,60
Bilhete de 10 viagens ......................... 12,00

"""
print("Bilheteria do Metrô\n Opções:  Bilhete unitário, Duplo e 10 viagens\n Valores respectivamente : 1.30, 2.60 e 12.00 R$" "///")
bilhete = int(input("Insira 1, 2 ou 3 para os bilhetes unitário, duplo ou 10 viagens respectivamente: "))
if bilhete == 1 or bilhete == 2 or bilhete == 3:
    valor = float(input("Por favor faça o pagamento por aqui: "))
if bilhete == 1:
    qtd = (valor//1.30)
    troco = (valor - (qtd*1.30))
    print(f"Você consegue comprar {qtd} bilhetes com esse valor!")
    print(f"Seu valor de troco a receber é {troco:.2f}")
elif bilhete == 2:
    qtd = (valor//2.60)
    troco = (valor - (qtd*2.60))
    print(f"Você consegue comprar {qtd} bilhetes com esse valor!")
    print(f"Seu valor de troco a receber é {troco:2f}")
elif bilhete == 3:
    qtd = (valor/12)
    troco = (valor - (qtd*12))
    print(f"Você consegue comprar {qtd} bilhetes com esse valor!")
    print(f"Seu valor de troco a receber é {troco:.2f}")

