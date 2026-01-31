import os
import sys
import time
from functions import color, cor, animated_text, clear
from exercicios import *
from imp_json import *

def execute_exercicio():
    animated_text('==== Vamo começar o treino! ====\n')

    dados = carregar_exercicios()

    for tipo in Exercicios_tipo:
        animated_text(f'Iniciando exercícios de {tipo}...\n', delay=0.03)
        time.sleep(1)

        lista = dados.get(tipo, [])

        if not lista:
            animated_text(f'Nenhum exercício cadastrado em {tipo}.\n', delay=0.03)
            continue

        for exercicio in lista:
            if not isinstance(exercicio, dict):
                continue

            nome = exercicio.get('nome')
            bpm = exercicio.get('bpm')
            tempo = exercicio.get('tempo')

            if tempo is None:
                animated_text(f'{nome} não tem tempo definido.\n')
                continue

            animated_text(
                f'Exercício: {nome} | BPM: {bpm}\n',
                delay=0.03
            )

            cronometro(tempo)
            time.sleep(1)




    
