
from fila import Fila
from lista import Lista
from enum import IntEnum
import random


class Transacao(IntEnum):
    SAQUE = 60
    DEPOSITO = 90
    PAGAMENTO = 120


def cliente_chegou():
    return random.randrange(30) == 0


def transacao():
    return random.choice([
        Transacao.SAQUE,
        Transacao.DEPOSITO,
        Transacao.PAGAMENTO
    ])


def banco():
    tempo_final = 14400
    fila_clientes = Fila()
    caixas = Lista(3)
    for _ in range(caixas.capacidade):
        caixas.adicionar(0)

    tempo_atual = 0
    total_clientes = 0
    tempo_espera = 0.0

    while tempo_atual < tempo_final or not fila_clientes.vazia():

        if cliente_chegou() and tempo_atual < tempo_final:
            fila_clientes.enfileirar(tempo_atual)

        for caixa in range(caixas.capacidade):
            if caixas.obter(caixa) == 0 and not fila_clientes.vazia():

                horario_chegada = fila_clientes.desenfileirar()

                tempo_espera += (tempo_atual - horario_chegada) / 60

                caixas.remover(caixa)
                caixas.inserir(caixa, transacao())

                total_clientes += 1

        for caixa in range(caixas.capacidade):
            tempo_restante = caixas.obter(caixa)
            
            if tempo_restante > 0:
                tempo_restante -= 1

                caixas.remover(caixa)
                caixas.inserir(caixa, tempo_restante)

        tempo_atual += 1

    espera_media = tempo_espera / total_clientes if total_clientes > 0 else 0
    tempo_adicional = (tempo_atual - tempo_final) / 60
    return total_clientes, espera_media, tempo_adicional


if __name__ == "__main__":

    total_clientes, espera_media, tempo_adicional = banco()

    print(f"Total de clientes atendidos..: {total_clientes}")
    print(f"Tempo médio de espera na fila: {espera_media:.1f} min")
    print(f"Tempo extra de expediente....: {tempo_adicional:.1f} min")
