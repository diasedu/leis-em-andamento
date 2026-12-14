import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.pipeline_votacao_senado import PipelineVotacaoSenado


def test_remover_votacoes_duplicadas_mantem_apenas_a_primeira_ocorrencia():
    pipeline = PipelineVotacaoSenado()

    votacoes = [
        {"identificacao": "PLP 128/2025", "ementa": "Primeira sessão"},
        {"identificacao": "PL 10/2025", "ementa": "Única sessão"},
        {"identificacao": "PLP 128/2025", "ementa": "Segunda sessão"},
    ]

    votacoes_sem_duplicatas = pipeline.remover_votacoes_duplicadas(votacoes)

    assert len(votacoes_sem_duplicatas) == 2
    assert votacoes_sem_duplicatas[0]["ementa"] == "Primeira sessão"
    assert votacoes_sem_duplicatas[1]["identificacao"] == "PL 10/2025"


def test_remover_votacoes_duplicadas_com_lista_sem_repeticao_nao_remove_nada():
    pipeline = PipelineVotacaoSenado()

    votacoes = [
        {"identificacao": "PL 1/2025", "ementa": "Ementa 1"},
        {"identificacao": "PL 2/2025", "ementa": "Ementa 2"},
    ]

    votacoes_sem_duplicatas = pipeline.remover_votacoes_duplicadas(votacoes)

    assert votacoes_sem_duplicatas == votacoes
