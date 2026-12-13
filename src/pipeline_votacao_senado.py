from src.configs.config_votacao import ConfigVotacao
from src.conexao_banco_dados import ConexaoBancoDados
from src.registrador_de_erros import RegistradorDeErros


class PipelineVotacaoSenado:
    """Busca as votações do Senado e grava os dados na tabela votacao_senado.votacao_senado."""

    NOME_SCHEMA = "votacao_senado"
    NOME_TABELA = "votacao_senado"

    def __init__(self):
        self.config_votacao = ConfigVotacao()
        self.banco = ConexaoBancoDados()
        self.registrador_de_erros = RegistradorDeErros()

    def executar(self):
        try:
            votacoes = self.config_votacao.executar_busca()

            self.gravar_votacoes(votacoes)
        except Exception as erro:
            self.registrador_de_erros.registrar_erro("Falha ao executar o pipeline de votação do Senado", erro)
            raise
        finally:
            self.banco.desconectar()

    def gravar_votacoes(self, votacoes):
        proximo_id = self.obter_proximo_id()

        for votacao in votacoes:
            self.gravar_votacao(votacao, proximo_id)
            proximo_id += 1

    def obter_proximo_id(self):
        resultado = self.banco.executar_consulta(f"SELECT COALESCE(MAX(id), 0) FROM {self.NOME_SCHEMA}.{self.NOME_TABELA}")
        maior_id_atual = resultado[0][0]

        return maior_id_atual + 1

    def gravar_votacao(self, votacao, id_votacao):
        consulta = f"""
            INSERT INTO {self.NOME_SCHEMA}.{self.NOME_TABELA} (id, identificacao, ementa, ano, data_apresentacao)
            VALUES (%s, %s, %s, %s, %s)
        """

        parametros = (
            id_votacao,
            votacao["identificacao"],
            votacao["ementa"],
            int(votacao["ano"]),
            votacao["data_apresentacao"],
        )

        self.banco.executar_consulta(consulta, parametros)


def executar_pipeline_votacao_senado():
    pipeline = PipelineVotacaoSenado()
    pipeline.executar()


if __name__ == "__main__":
    executar_pipeline_votacao_senado()
