import os
import time
import sys
from functions import color, cor, animated_text, clear
from adicionar_exer import adicionar_exercicio
from imp_json import see_exercises
from functions import terminar
from execute_exer import execute_exercicio

def menu():
    while True:
        clear()
        print(
            "===== MENU =====\n"
            "1 - Adicionar exercícios\n"
            "2 - Iniciar treino\n"
            "3 - Ver exercícios\n"
            "4 - Sair\n"
        )

        escolha = input("Escolha: ")

        if escolha == '1':
            adicionar_exercicio()
        elif escolha == '2':
            execute_exercicio()
        elif escolha == '3':
            see_exercises()
            input("\nPressione ENTER para voltar ao menu")
        elif escolha == '4':
            print("Até o próximo treino!!")
            break
        else:
            print("Opção inválida.")
            time.sleep(1)

