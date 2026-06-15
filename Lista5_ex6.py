# 6. Faça uma função que recebe por parâmetro o tempo de duração de
# uma fábrica expressa em segundos e imprima esse tempo em horas,
# minutos e segundos. 

def tempo_fabrica(segundos):
    hora = segundos// 3600
    resto = segundos % 3600
    minutos = resto // 60
    segundos_qfaltam = resto % 60
 
    print(f"A duração é de: {hora}hrs {minutos}min e {segundos_qfaltam}segundos")

segundos = int(input("Insira uma quantidade de segundos: "))
tempo_fabrica(segundos)