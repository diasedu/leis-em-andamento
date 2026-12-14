import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.verificador_de_identificadores_existentes import VerificadorDeIdentificadoresExistentes


class BancoFalso:
    """Simula a ConexaoBancoDados devolvendo os identificadores já cadastrados, sem acessar o Postgres."""

    def __init__(self, identificadores_ja_cadastrados):
        self.identificadores_ja_cadastrados = identificadores_ja_cadastrados

    def executar_consulta(self, consulta, parametros=None):
        linhas = []

        for identificador in self.identificadores_ja_cadastrados:
            linhas.append((identificador,))

        return linhas


def test_buscar_todos_identificadores_existentes_retorna_um_conjunto():
    banco = BancoFalso(identificadores_ja_cadastrados={"PL-001", "PL-002"})
    verificador = VerificadorDeIdentificadoresExistentes(banco, "schema_teste", "tabela_teste", "identificacao")

    identificadores_existentes = verificador.buscar_todos_identificadores_existentes()

    assert identificadores_existentes == {"PL-001", "PL-002"}


def test_verificar_identifica_existentes_e_novos_corretamente():
    banco = BancoFalso(identificadores_ja_cadastrados=set())
    verificador = VerificadorDeIdentificadoresExistentes(banco, "schema_teste", "tabela_teste", "identificacao")

    resumo = verificador.verificar(
        identificadores_informados=["PL-001", "PL-002", "PL-003", "PL-004"],
        identificadores_existentes={"PL-001", "PL-002"},
    )

    assert resumo.total_existente == 2
    assert resumo.total_novo == 2
    assert resumo.identificadores_novos == ["PL-003", "PL-004"]


def test_verificar_sem_identificadores_informados_nao_encontra_nada():
    banco = BancoFalso(identificadores_ja_cadastrados=set())
    verificador = VerificadorDeIdentificadoresExistentes(banco, "schema_teste", "tabela_teste", "identificacao")

    resumo = verificador.verificar(identificadores_informados=[], identificadores_existentes={"PL-001"})

    assert resumo.total_existente == 0
    assert resumo.total_novo == 0


def test_verificar_quando_nenhum_identificador_existe_todos_sao_novos():
    banco = BancoFalso(identificadores_ja_cadastrados=set())
    verificador = VerificadorDeIdentificadoresExistentes(banco, "schema_teste", "tabela_teste", "identificacao")

    resumo = verificador.verificar(identificadores_informados=["PL-010", "PL-011"], identificadores_existentes=set())

    assert resumo.identificadores_novos == ["PL-010", "PL-011"]
    assert resumo.total_existente == 0


def test_texto_resumo_segue_o_formato_esperado():
    banco = BancoFalso(identificadores_ja_cadastrados=set())
    verificador = VerificadorDeIdentificadoresExistentes(banco, "schema_teste", "tabela_teste", "identificacao")

    resumo = verificador.verificar(
        identificadores_informados=["PL-001", "PL-002"],
        identificadores_existentes={"PL-001"},
    )

    assert resumo.texto_resumo() == "Já existentes: 1, novos: 1"
