import os
import time

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def titulo(texto):
    print("\033[1;34m" + "="*55)
    print(texto.center(55))
    print("="*55 + "\033[0m")

limpar()
titulo("VERIFICADOR DE SENHA")

senha = input("Digite sua senha: ")

tem_tamanho = len(senha) >= 8
tem_numero = any(c.isdigit() for c in senha)

print("\n\033[36mChecando critérios...\033[0m")
time.sleep(0.5)

print("\n\033[35mRESULTADOS:\033[0m")

print("✔ Pelo menos 8 caracteres:", "\033[32mOK\033[0m" if tem_tamanho else "\033[31mFALHOU\033[0m")
print("✔ Contém pelo menos 1 número:", "\033[32mOK\033[0m" if tem_numero else "\033[31mFALHOU\033[0m")

if tem_tamanho and tem_numero:
    print("\n\033[32mSenha válida! ✔\033[0m")
else:
    print("\n\033[31mSenha inválida! ✘\033[0m")
    print("\033[33mA senha deve ter pelo menos 8 caracteres e conter um número.\033[0m")

print("\n\033[33mPrograma finalizado.\033[0m")
