import os
import time

def limpar():
    os.system("cls" if os.name == "nt" else "clear")

def titulo(txt):
    print("\033[1;33m" + "="*55)
    print(txt.center(55))
    print("="*55 + "\033[0m")

limpar()
titulo("CLASSIFICADOR PAR / ÍMPAR")

pares = 0
impares = 0

print("Digite números e eu vou dizer se são PAR ou ÍMPAR.")
print("Digite \033[31m0\033[0m para encerrar.\n")

while True:
    try:
        num = int(input("Número: "))

        if num == 0:
            break

        if num % 2 == 0:
            print("\033[34m➜ PAR ✔\033[0m")
            pares += 1
        else:
            print("\033[35m➜ ÍMPAR ✔\033[0m")
            impares += 1

    except:
        print("\033[31mPor favor, digite apenas números inteiros!\033[0m")

time.sleep(0.4)
print("\n\033[33mRESUMO FINAL:\033[0m")
print(f"Quantidade de números pares: \033[34m{pares}\033[0m")
print(f"Quantidade de números ímpares: \033[35m{impares}\033[0m")

print("\n\033[32mPrograma finalizado!\033[0m")
