from src.configs.config_votacao import ConfigVotacao


CONFIGS_DISPONIVEIS = {
    "votacao": ConfigVotacao,
}


class ConfigNaoImplementada(Exception):
    pass


def obter_config(nome_config):
    classe_config = CONFIGS_DISPONIVEIS.get(nome_config)

    if classe_config is None:
        raise ConfigNaoImplementada(f"Não existe config implementada para '{nome_config}'.")
    else:
        return classe_config()
