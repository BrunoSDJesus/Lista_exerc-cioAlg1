"""
Crie um programa que exiba um menu interativo para o usuário com
opções de conversão de medidas.
O programa deve rodar continuamente até que o usuário escolha a
opção de sair

O menu deve ter 3 opções: Converter Celsius para Fahrenheit,
Converter Metros para Centímetros e Sair.
Crie uma função específica para cada cálculo de conversão.
Se o usuário digitar uma opção que não existe, o programa deve
avisar que a opção é inválida e mostrar o menu novamente
""" 
def celsius_fahrenheit():
    celsius = float(input("Insira o valor em celsius: "))
    result = (celsius * 1.8) + 32
    
    return result
    
    
def metros_cm():
        metros = float(input("Insira o valor em metros: "))
        result = metros * 10
        
        return result
        

opcao = -1

while opcao != 0:
    opcao = int(input(" Opção 0-Sair, Opção 1-Converter Celsius Para Fahrenheit, Opção 2-Converter Metros para centímetros: "))
    
    if opcao == 0:
        break
    elif opcao == 1:
        print(celsius_fahrenheit())
    elif opcao == 2: 
        print()
        
    
   