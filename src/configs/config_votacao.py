import xml.etree.ElementTree as ET

from src.cliente_api import ClienteApi


class ConfigVotacao:
    """Busca as votações do Senado e extrai os campos usados pelo sistema."""

    URL_BASE = "https://legis.senado.leg.br/dadosabertos"
    CAMINHO_ENDPOINT = "votacao"
    CAMINHO_VOTACOES_NO_XML = "sessaoVotacao"
    CABECALHOS_PADRAO = {"Accept": "application/xml"}

    def __init__(self):
        self.cliente = ClienteApi(self.URL_BASE, cabecalhos_padrao=self.CABECALHOS_PADRAO)

    def executar_busca(self):
        return self.buscar_votacoes()

    def buscar_votacoes(self):
        texto_xml = self.cliente.buscar_texto(self.CAMINHO_ENDPOINT)
        raiz = ET.fromstring(texto_xml)

        elementos_votacao = raiz.findall(self.CAMINHO_VOTACOES_NO_XML)

        votacoes = []
        for elemento in elementos_votacao:
            votacoes.append(self.extrair_votacao(elemento))

        return votacoes

    def extrair_votacao(self, elemento):
        return {
            "identificacao": self.obter_texto_da_tag(elemento, "identificacao"),
            "ementa": self.obter_texto_da_tag(elemento, "ementa"),
            "ano": self.obter_texto_da_tag(elemento, "ano"),
            "data_apresentacao": self.obter_texto_da_tag(elemento, "dataApresentacao"),
        }

    def obter_texto_da_tag(self, elemento, nome_tag):
        tag_encontrada = elemento.find(nome_tag)

        return None if tag_encontrada is None else tag_encontrada.text
