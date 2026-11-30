
import pytest
from prova_est_dados1.lab import cria, exibe, sai, Marca, Pilha


def test_cria_labirinto():
    labirinto = cria()

    assert len(labirinto) == 15
    assert len(labirinto[0]) == 15
    assert labirinto[1][1] == Marca.LIVRE
    assert labirinto[13][14] == Marca.LIVRE
    assert labirinto[0][0] == Marca.PAREDE


def test_labirinto_com_saida():
    P = Marca.PAREDE
    L = Marca.LIVRE

    labirinto = [
        [P, P, P, P],
        [P, L, L, P],
        [P, P, L, L],
        [P, P, P, P]
    ]

    assert sai(labirinto) == True


def test_labirinto_sem_saida():
    parede = Marca.PAREDE
    livre = Marca.LIVRE

    labirinto = [
        [parede, parede, parede, parede],
        [parede, livre, parede, parede],
        [parede, parede, parede, livre],
        [parede, parede, parede, parede]
    ]

    assert sai(labirinto) == False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
