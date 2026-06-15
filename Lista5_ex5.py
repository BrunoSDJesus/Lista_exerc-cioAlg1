#  Faça uma função que receba 3 valores inteiros por parâmetro e
# imprima-os ordenados em ordem crescente. 

def ordenar(n1, n2, n3):
    if n1 <= n2 and n1 <= n3:
        menor = n1
        if n2 <= n3:
            meio = n2
            maior = n3
        else: 
            meio = n3
            maior = n2
    elif n2 <= n1 and n2 <= n3:
        menor = n2
        if n1 <= n3:
            meio = n1
            maior = n3
        else: 
            meio = n3
            maior = n1
    else:
        menor = n3
        if n2 <= n1:
            meio = n2
            maior = n1
        else: 
            meio = n1
            maior = n2
    print(f'ordem: {menor} {meio} {maior}')

n1 = int(input("Insira um número: "))
n2 = int(input("Insira um número: "))
n3 = int(input("Insira um número: "))
ordenar(n1,n2,n3)