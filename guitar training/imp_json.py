import json
import os
import time
from exercicios import Exercicios_tipo
from exercicios import Exercicios_Forca, Exercicios_Sincronismo, Exercicios_Indenpendencia, Exercicios_Velocidade, Exercicios_Resistencia
from functions import color, cor, animated_text, clear

ARQUIVO_JSON = 'exercicios.json'

def carregar_exercicios():
    if not os.path.exists(ARQUIVO_JSON):
        return {
            'Força': [],
            'Sincronismo': [],
            'Independencia': [],
            'Velocidade': [],
            'Resistencia': []
        }
    with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
        return json.load(f)

def salvar_exercicios(exercicios):
    with open(ARQUIVO_JSON, 'w', encoding='utf-8') as f:
        json.dump(exercicios, f, ensure_ascii=False, indent=4)

def limpar_exercicios():
    dados = carregar_exercicios()

    for categoria in dados:
        dados[categoria].clear()

        salvar_exercicios(dados)

        Exercicios_Forca.clear()
        Exercicios_Sincronismo.clear()
        Exercicios_Indenpendencia.clear()
        Exercicios_Velocidade.clear()
        Exercicios_Resistencia.clear()

def see_exercises():
    dados = carregar_exercicios()

    print('\nSeus exercícios cadastrados:\n')
    for categoria, exercicios in dados.items():
        print(f'--- {categoria} ---')
        if exercicios:
            for exer in exercicios:
                print(color(f"Nome: {exer['nome']}, BPM: {exer['bpm']}, Tempo: {exer['tempo']}", cor.blue))
        else:
            print('Nenhum exercício cadastrado nesta categoria.')
        print()

def cronometro(tempo):
    while tempo > 0:
        mins, secs = divmod(tempo, 60)
        timer = f'{mins:02d}:{secs:02d}'
        print(timer, end='\r')
        time.sleep(1)
        tempo -= 1

    print('\nTempo esgotado!\n')


        