# Faça uma função que recebe um valor inteiro e verifica se o valor é
# par ou ímpar. A função deve retornar um valor inteiro. 

def verificar(num):
    if num % 2 == 0:
        print('par')
        return 1
    else:
        print('impar')
        return 0

num = int(input("Insira um valor numérico: "))
print(verificar(num))