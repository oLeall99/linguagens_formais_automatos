estados = ['q1', 'q2', 'q3']
alfabeto = set(['0', '1'])
transicoes = {
    ('q1' , '0'): 'q1',
    ('q1' , '1'): 'q2',
    ('q2' , '1'): 'q2',
    ('q2' , '0'): 'q3',
    ('q3' , '0'): 'q2',
    ('q3' , '1'): 'q2'
}
estado_inicial = 'q1'
estado_final = 'q2'


entradas = str(input("")).split()

for entrada in entradas:
    estado_atual = estado_inicial

    for char in entrada:
        if(estado_atual, char) in transicoes:
            estado_atual = transicoes[(estado_atual, char)]

    if estado_atual in estado_final:
        print("aceita")
    else:
        print("rejeita")
        