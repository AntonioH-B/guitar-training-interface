import os
import time
import sys
import winsound
import json
from functions import clear, animated_text
from exercicios import *
from imp_json import carregar_exercicios, salvar_exercicios, limpar_exercicios, see_exercises
from execute_exer import *


def adicionar_exercicio():

    dados = carregar_exercicios()  

    while True:
        Add_exer = int(input('Deseja adicionar um exercício? 1-Sim / 2-Não: '))
        time.sleep(1)

        if Add_exer == 1:
            clear()
            Add_tipo = int(input(color(
                'Qual o tipo do exercício?\n'
                ' 1-Força \n'
                ' 2-Sincronismo \n'
                ' 3-Independência \n'
                ' 4-Velocidade \n'
                ' 5-Resistência\n'
                'Resposta: ', cor.blue
            )))
            if Add_tipo == 1:
                exer_name = input('Nome do exercicio de Força: ')
                bpm = input(f'BPM do {exer_name}: ')
                tempo_min = int(input(f'Tempo de duração do {exer_name} (em minutos): '))
                tempo = tempo_min * 60
                exercicio = {
                    "nome": exer_name,
                    "bpm": bpm,
                    "tempo": tempo
                }
                animated_text(color(f'\nVocê adicionou {exer_name} aos exercicios de Força, com um bpm de {bpm} com duração de {tempo_min} minutos.',cor.green))
                Exercicios_Forca.append(exercicio)
                dados['Força'].append(exercicio)

            elif Add_tipo == 2:
                exer_name = input('Nome do exercicio de Sincronismo: ')
                bpm = input(f'BPM do {exer_name}: ')
                tempo_min = int(input(f'Tempo de duração do {exer_name} (em minutos): '))
                tempo = tempo_min * 60
                exercicio = {
                    "nome": exer_name,
                    "bpm": bpm,
                    "tempo": tempo
                }
                animated_text(color(f'\n\nVocê adicionou {exer_name} aos exercicios de Sincronismo, com um bpm de {bpm} com duração de {tempo_min} minutos.',cor.green))
                Exercicios_Sincronismo.append(exercicio)
                dados['Sincronismo'].append(exercicio)

            elif Add_tipo == 3:
                exer_name = input('Nome do exercicio de Independência: ')
                bpm = input(f'BPM do {exer_name}: ')
                tempo_min = int(input(f'Tempo de duração do {exer_name} (em minutos): '))
                tempo = tempo_min * 60
                exercicio = {
                    "nome": exer_name,
                    "bpm": bpm,
                    "tempo": tempo
                }
                animated_text(color(f'\n\nVocê adicionou {exer_name} aos exercicios de Independência, com um bpm de {bpm} com duração de {tempo_min} minutos.',cor.green))
                Exercicios_Indenpendencia.append(exercicio)
                dados['Independencia'].append(exercicio) 

            elif Add_tipo == 4:
                exer_name = input('Nome do exercicio de Velocidade: ')
                bpm = input(f'BPM do {exer_name}: ')
                tempo_min = int(input(f'Tempo de duração do {exer_name} (em minutos): '))
                tempo = tempo_min * 60
                exercicio = {
                    "nome": exer_name,
                    "bpm": bpm,
                    "tempo": tempo
                }
                animated_text(color(f'\n\nVocê adicionou {exer_name} aos exercicios de Velocidade, com um bpm de {bpm} com duração de {tempo_min} minutos.',cor.green))
                Exercicios_Velocidade.append(exercicio)
                dados['Velocidade'].append(exercicio)

            elif Add_tipo == 5:
                exer_name = input('Nome do exercicio de Resistência: ')
                bpm = input(f'BPM do {exer_name}: ')
                tempo_min = int(input(f'Tempo de duração do {exer_name} (em minutos): '))
                tempo = tempo_min * 60
                exercicio = {
                    "nome": exer_name,
                    "bpm": bpm,
                    "tempo": tempo
                }
                animated_text(color(f'\n\nVocê adicionou {exer_name} aos exercicios de Resistência, com um bpm de {bpm} com duração de {tempo_min} minutos.\n',cor.green))
                Exercicios_Resistencia.append(exercicio)
                dados['Resistencia'].append(exercicio) 

            else:
                print('==== Opção inválida! Tente novamente. ====')
                continue

            salvar_exercicios(dados) 
            time.sleep(2)
        elif Add_exer == 2:
            clear()
            print('==== Finalizando adição de exercícios... ====')
            break


