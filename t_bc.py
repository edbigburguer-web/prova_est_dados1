import pytest
from prova_est_dados1.bc import Transacao, cliente_chegou, transacao, banco


def test_transacao():
    """Verifica se o sorteio devolve um dos 3 valores permitidos"""

    sorteio = transacao()
    assert sorteio in [Transacao.SAQUE, Transacao.DEPOSITO, Transacao.PAGAMENTO]


def test_cliente_chegou():
    """Verifica se a função devolve True ou False"""

    resposta = cliente_chegou()
    assert resposta == True or resposta == False


def test_simulacao_completa():
    """Roda a simulação e verifica se os resultados são números válidos"""

    quantidade_clientes, media_espera, tempo_adicional = banco()

    assert quantidade_clientes >= 0
    assert media_espera >= 0
    assert tempo_adicional >= 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
