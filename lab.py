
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
        labirinto[0][linha] = Marca.PAREDE          #cima
        labirinto[tamanho-1][linha] = Marca.PAREDE  #baixo
        labirinto[linha][0] = Marca.PAREDE          #esquerda
        labirinto[linha][tamanho-1] = Marca.PAREDE  #direita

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
    linha = coluna = 1
    pilha = Pilha()

    while True:
        labirinto[linha][coluna] = Marca.VISITADO

        #para a direita
        if labirinto[linha][coluna + 1] == Marca.LIVRE:
            pilha.empilhar((linha, coluna))
            coluna += 1

        #para baixo
        elif labirinto[linha + 1][coluna] == Marca.LIVRE:
            pilha.empilhar((linha, coluna))
            linha += 1

        #esquerda
        elif labirinto[linha][coluna - 1] == Marca.LIVRE:
            pilha.empilhar((linha, coluna))
            coluna -= 1

        #cima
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
            print("Saída encontrada!")
        else:
            print("Sem saída!")

        continuar = input("Outra vez? [s/n]")
        if continuar == 'n':
            break
