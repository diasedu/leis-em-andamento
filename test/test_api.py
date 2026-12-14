import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient

import api


class BancoFalso:
    """Simula a ConexaoBancoDados para os testes do endpoint, sem acessar o Postgres."""

    def __init__(self, linhas=None, erro=None):
        self.linhas = linhas
        self.erro = erro

    def executar_consulta(self, consulta, parametros=None):
        if self.erro is not None:
            raise self.erro

        return self.linhas

    def desconectar(self):
        pass


def test_listar_leis_em_andamento_retorna_200_com_dados(monkeypatch):
    linhas = [
        ("PL 10/2025", 2025, "Ementa do PL 10", "10/01/2025"),
        ("PLP 128/2025", 2025, "Ementa do PLP 128", "20/02/2025"),
    ]
    monkeypatch.setattr(api, "ConexaoBancoDados", lambda: BancoFalso(linhas=linhas))

    cliente = TestClient(api.app)
    resposta = cliente.get("/leis-em-andamento")

    assert resposta.status_code == 200
    assert resposta.json() == [
        {"identificacao": "PL 10/2025", "ano": 2025, "ementa": "Ementa do PL 10", "data_apresentacao": "10/01/2025"},
        {"identificacao": "PLP 128/2025", "ano": 2025, "ementa": "Ementa do PLP 128", "data_apresentacao": "20/02/2025"},
    ]


def test_listar_leis_em_andamento_retorna_404_quando_nao_ha_dados(monkeypatch):
    monkeypatch.setattr(api, "ConexaoBancoDados", lambda: BancoFalso(linhas=[]))

    cliente = TestClient(api.app)
    resposta = cliente.get("/leis-em-andamento")

    assert resposta.status_code == 404


def test_listar_leis_em_andamento_retorna_500_quando_a_consulta_falha(monkeypatch):
    monkeypatch.setattr(api, "ConexaoBancoDados", lambda: BancoFalso(erro=Exception("falha de conexão")))
    monkeypatch.setattr(api.RegistradorDeLog, "__init__", lambda self: None)
    monkeypatch.setattr(api.RegistradorDeLog, "registrar_erro", lambda self, mensagem, excecao=None: None)

    cliente = TestClient(api.app)
    resposta = cliente.get("/leis-em-andamento")

    assert resposta.status_code == 500
