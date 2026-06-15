# 3. Faça uma função que recebe um valor inteiro e verifica se o valor é
# positivo ou negativo. A função deve retornar um valor inteiro. 

def verificar(num):
    if num >= 0:
        print('positivo')
        return 1
    else:
        print("negativo")
        return 0

num = int(input("Insira um valor numérico: "))
print(verificar(num))