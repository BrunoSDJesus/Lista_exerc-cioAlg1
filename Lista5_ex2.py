# 2. Desenvolva um programa que simule as operações básicas de um
# caixa eletrônico. O cliente começa com um saldo de R$ 0,00. O
# programa deve exibir um menu contínuo com as seguintes regras:
# • O menu deve ter 4 opções: Ver Saldo, Depositar, Sacar e Sair.
# • Crie uma função para o depósito e outra para o saque. Ambas
# devem receber o saldo atual e o valor da operação. Obs:
# devem retornar o saldo atualizado.
# • A função de saque não pode permitir que o usuário saque um
# valor maior do que ele tem na conta (deve exibir uma
# mensagem de erro).
# • Valores de depósito e saque não podem ser negativos


saldo_atual = 0.00

def depositar():
    global saldo_atual

    valor = float(input("Insira o valor a ser depositado! "))

    if valor == 0:
        print("Transação invalida, o valor para depósito não pode ser nulo! ")
        return 
    elif valor < 0:
        print("Transação invalida, valores negativos não podem ser depositados! ")
        return 
    elif valor > 0:
        saldo_atual = valor

        
        print("\nSaque realizada com sucesso!")
        
        print(f"\nSeu saldo atual é de: {saldo_atual:.2f}R$")


    
    
def saque():
    global saldo_atual

    valor = float(input("Insira o valor a ser sacado! "))
    if saldo_atual < valor:
        print("Transação invalida, saldo insuficiente para sacar! ")
        return
    elif valor == 0:
        print("Transação invalida, insira um valor para ser sacado! ")
        return 
    elif valor < 0:
        print("Transação invalida, valores negativos não podem ser sacados! ")
        return
    elif valor <= saldo_atual:
        saldo_atual -= valor
        
        print("\nTransação realizada com sucesso!")
        
        print(f"\nSeu saldo atual é de: {saldo_atual}R$")

   

while True:
    print("\n\n<<<<<<<<<<=== caixa elletronico ===>>>>>>>>")
    print("1 - Ver Saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Sair")
    
    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Opção invalida. digite um nummero de 1 a 4!.")
        continue
    
    if opcao == 1:
        print(f"\nseu saldo atual é de {saldo_atual:.2f}R$")
    elif opcao == 2:
        depositar()
    elif opcao == 3:
        saque()
    elif opcao == 4:
        print("Finalizandoo...!!")
        break
    else:
        print("0pçao invalida. tente novamente!!!.")

