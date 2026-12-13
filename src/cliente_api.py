import requests


class ClienteApi:
    """Faz requisições HTTP a uma API, reaproveitando a mesma sessão entre as chamadas."""

    def __init__(self, url_base, cabecalhos_padrao=None, tempo_limite=10):
        self.url_base = url_base.rstrip("/")
        self.tempo_limite = tempo_limite

        self.sessao = requests.Session()

        if cabecalhos_padrao is not None:
            self.sessao.headers.update(cabecalhos_padrao)

    def montar_url(self, caminho):
        return self.url_base + "/" + caminho.lstrip("/")

    def buscar(self, caminho, parametros=None):
        url = self.montar_url(caminho)

        resposta = self.sessao.get(url, params=parametros, timeout=self.tempo_limite)
        resposta.raise_for_status()

        return resposta.json()

    def buscar_texto(self, caminho, parametros=None):
        url = self.montar_url(caminho)

        resposta = self.sessao.get(url, params=parametros, timeout=self.tempo_limite)
        resposta.raise_for_status()

        return resposta.text

    def criar(self, caminho, dados):
        url = self.montar_url(caminho)

        resposta = self.sessao.post(url, json=dados, timeout=self.tempo_limite)
        resposta.raise_for_status()

        return resposta.json()

    def atualizar(self, caminho, dados):
        url = self.montar_url(caminho)

        resposta = self.sessao.put(url, json=dados, timeout=self.tempo_limite)
        resposta.raise_for_status()

        return resposta.json()

    def remover(self, caminho):
        url = self.montar_url(caminho)

        resposta = self.sessao.delete(url, timeout=self.tempo_limite)
        resposta.raise_for_status()

        return resposta.json()

    def __enter__(self):
        return self

    def __exit__(self, tipo_excecao, valor_excecao, traceback):
        self.sessao.close()
