# 4. Faça um procedimento que recebe por parâmetro os valores necessários para o
# cálculo da fórmula de báskara e imprima as suas raízes, caso seja possível calcular.

def baskara(a, b, c):
    delta = ((b**2) - (4 * a * c))
    if delta < 0:
        return "Não existe raizes reais."
    
    x1 = ((-b) + (delta ** (1/2)))/ (2 * a)
    x2 = ((-b) - (delta ** (1/2)))/ (2 * a)

    return(f" as raízes x1 e x2 são, respectivamente: {x1, x2}")

a = int(input("Insira um valor para a"))
b = int(input("Inisra um valor para b"))
c = int(input("Insira um valor para c"))

print(baskara(a, b, c))