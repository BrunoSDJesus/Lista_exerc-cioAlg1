# 11. Elabore um algoritmo para fazer a conversão de graus fahrenheit (º F) para
# graus celsius (º C). A fórmula para conversão é: c= 5/9 * (f-32)

print("\nConversor Fahrenheit para Celsius----------------> ")
Fahrenheit = int(input("Insira uma determinada quantidade de graus Fahrenheit: "))
result = ((5/9) * (Fahrenheit - 32))
print(f"Dado {Fahrenheit} graus Fahrenheit, convertendo-os temos: {result:.2f} graus Celsius. ")