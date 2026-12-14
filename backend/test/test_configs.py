import sys
import pytest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    
from src.configs.registro_configs import CONFIGS_DISPONIVEIS
from src.configs.registro_configs import ConfigNaoImplementada
from src.configs.registro_configs import obter_config


@pytest.mark.parametrize("nome_config", list(CONFIGS_DISPONIVEIS.keys()))
def test_executar_busca_de_config_implementada_retorna_uma_lista_nao_vazia(nome_config):
    config = obter_config(nome_config)

    resultado = config.executar_busca()

    assert isinstance(resultado, list)
    assert len(resultado) > 0


def test_obter_config_de_nome_nao_implementado_levanta_erro():
    with pytest.raises(ConfigNaoImplementada):
        obter_config("nome_que_nao_existe")
