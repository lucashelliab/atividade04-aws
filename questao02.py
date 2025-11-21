import os
import time

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def titulo(txt):
    print("\033[1;35m" + "="*55)
    print(txt.center(55))
    print("="*55 + "\033[0m")

limpar()
titulo("CALCULANDO A MÉDIA DA TURMA")

try:
    qtd = int(input("Quantos alunos têm na turma? "))

    if qtd <= 0:
        raise ValueError

    soma = 0

    print("\n\033[36mDigite as notas dos alunos:\033[0m\n")
    
    for i in range(1, qtd + 1):
        while True:
            try:
                nota = float(input(f"Nota do aluno {i}: "))
                if 0 <= nota <= 10:
                    soma += nota
                    break
                else:
                    print("\033[31mA nota deve ser entre 0 e 10.\033[0m")
            except:
                print("\033[31mDigite uma nota válida!\033[0m")

    media = soma / qtd

    print("\n\033[32mMédia final da turma ➜", f"{media:.2f}", "\033[0m")

except:
    print("\033[31mErro: digite apenas números válidos!\033[0m")

print("\n\033[33mPrograma finalizado.\033[0m")
