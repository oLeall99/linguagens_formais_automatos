# Leitura dos estados, estado inicial, estado final e alfabeto
estados = input().split()         # ex: q0 q1 q2
estado_inicial = input()          # ex: q0
estado_final = input().split()    # ex: q2
alfabeto = input().split()        # ex: 0 1

# Leitura das transições
transicoes = {}
for _ in range(len(estados)):
    linha = input().split()       # ex: q0 q1 q0
    estado_origem = linha[0]
    for i in range(len(alfabeto)):
        simbolo = alfabeto[i]
        estado_destino = linha[i+1]
        transicoes[(estado_origem, simbolo)] = estado_destino

# Leitura das palavras
entradas = input().split()

# Validação de cada palavra
for palavra in entradas:
    estado_atual = estado_inicial
    rejeita = False
    for char in palavra:
        if (estado_atual, char) in transicoes:
            estado_atual = transicoes[(estado_atual, char)]
        else:
            rejeita = True
            break

    if not rejeita and estado_atual in estado_final:
        print("aceita")
    else:
        print("rejeita")

# Made by leall