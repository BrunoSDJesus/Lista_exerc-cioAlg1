# 10. Encontre todos os números primos entre 2 e 20.000.

num = 20000

for i in range(2, num + 1):
    primo = True

    for j in range(2, i):
        if i % j == 0:
            primo = False

            break
    if primo:
        print(i)
