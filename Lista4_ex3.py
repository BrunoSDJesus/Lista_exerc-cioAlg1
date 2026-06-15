# 3. Faça uma função que receba um texto por parâmetro e escreva-o na tela (print), em
# seguida retorne “Ok”.

def receberText(text):
    print(text)
    return "Ok"

text = str(input("Insira um texto: "))

print(receberText(text))