# 8. Faça um algoritmo que leia o ano de nascimento de uma pessoa e imprima a
# idade dela. Assuma que a pessoa já tenha feito aniversário esse ano. 

from datetime import date

ano_nasc = int(input("Insira o ano em que você nasceu : "))
ano_atual = date.today().year
result = ano_atual - ano_nasc

print(f" Você tem {result} anos.")