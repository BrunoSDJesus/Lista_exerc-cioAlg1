# 9. Dado um inteiro positivo n, determinar o fatorial de n, que denotamos por n!. 

n = int(input("Insira um valor para n: "))
calcular = 1
for i in range(n, 0, -1):
    calcular *= (i)

print(f"{n}! Fatorial tem como resultado : {calcular}")