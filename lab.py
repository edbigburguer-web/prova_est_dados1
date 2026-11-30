
from pilhas.pilha import Pilha
from time import sleep
from enum import Enum
import random
import os


class Marca(Enum):
    LIVRE = " "
    PAREDE = "█"
    VISITADO = "."
    BECO = "░"


def cria():
    tamanho = 15
    labirinto = [[Marca.LIVRE for _ in range(tamanho)] for _ in range(tamanho)]

    for linha in range(tamanho):
        labirinto[0][linha] = Marca.PAREDE
        labirinto[tamanho-1][linha] = Marca.PAREDE
        labirinto[linha][0] = Marca.PAREDE
        labirinto[linha][tamanho-1] = Marca.PAREDE

    for linha in range(1, tamanho - 1):
        for coluna in range(1, tamanho - 1):
            if random.randrange(3) == 0:
                labirinto[linha][coluna] = Marca.PAREDE
            else:
                labirinto[linha][coluna] = Marca.LIVRE

    labirinto[1][1] = Marca.LIVRE
    labirinto[tamanho - 2][tamanho - 1] = Marca.LIVRE

    return labirinto


def exibe(linha_rato, coluna_rato, labirinto):
    os.system('cls' if os.name == 'nt' else 'clear')

    for linha in range(len(labirinto)):
        texto = ""

        for coluna in range(len(labirinto)):
            if linha == linha_rato and coluna == coluna_rato:
                texto += "☺"
            else:
                texto += labirinto[linha][coluna].value

        print(texto)

    sleep(0.3)


def sai(labirinto):
    tamanho = len(labirinto)
    linha = 1
    coluna = 1
    pilha = Pilha()

    while True:
        labirinto[linha][coluna] = Marca.VISITADO

        # Verifica se pode andar para a direita
        if labirinto[linha][coluna + 1] == Marca.LIVRE:
            pilha.empilhar((linha, coluna))
            coluna += 1

        # Verifica se pode andar para baixo
        elif labirinto[linha + 1][coluna] == Marca.LIVRE:
            pilha.empilhar((linha, coluna))
            linha += 1

        # Verifica se pode andar para a esquerda
        elif labirinto[linha][coluna - 1] == Marca.LIVRE:
            pilha.empilhar((linha, coluna))
            coluna -= 1

        # Verifica se pode andar para cima
        elif labirinto[linha - 1][coluna] == Marca.LIVRE:
            pilha.empilhar((linha, coluna))
            linha -= 1

        elif pilha.vazia():
            return False

        else:
            labirinto[linha][coluna] = Marca.BECO
            linha, coluna = pilha.desempilhar()

        exibe(linha, coluna, labirinto)

        if linha == tamanho - 2 and coluna == tamanho - 1:
            return True


if __name__ == "__main__":
    while True:
        labirinto = cria()

        if sai(labirinto):
            print("\nSaída encontrada!")
        else:
            print("\nSem saída!")

        continuar = input("[press] - Continue\n[0] - Sair\n")

        if continuar == '0':
            break
