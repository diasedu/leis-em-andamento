import json
import sys
from pathlib import Path
import os

from openai import OpenAI

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.configs.config_votacao import ConfigVotacao
from src.conexao_banco_dados import ConexaoBancoDados
from src.registrador_de_log import RegistradorDeLog
from src.verificador_de_identificadores_existentes import VerificadorDeIdentificadoresExistentes


class PipelineVotacaoSenado:
    """Busca as votações do Senado e grava os dados na tabela votacao_senado.votacao_senado."""

    NOME_SCHEMA = "votacao_senado"
    NOME_TABELA = "votacao_senado"
    NOME_COLUNA_IDENTIFICADOR = "identificacao"

    def __init__(self):
        self.config_votacao = ConfigVotacao()
        self.banco = ConexaoBancoDados()
        self.registrador_de_log = RegistradorDeLog()
        self.verificador = VerificadorDeIdentificadoresExistentes(
            self.banco, self.NOME_SCHEMA, self.NOME_TABELA, self.NOME_COLUNA_IDENTIFICADOR
        )

    def executar(self):
        try:
            identificadores_existentes = self.verificador.buscar_todos_identificadores_existentes()

            votacoes = self.config_votacao.executar_busca()
            votacoes_sem_duplicatas = self.remover_votacoes_duplicadas(votacoes)

            votacoes_novas = self.filtrar_votacoes_novas(votacoes_sem_duplicatas, identificadores_existentes)

            votacoes_resumidas = self.resumir_votacoes(votacoes_novas)

            self.gravar_votacoes(votacoes_resumidas)
        except Exception as erro:
            self.registrador_de_log.registrar_erro("Falha ao executar o pipeline de votação do Senado", erro)
            raise
        finally:
            self.banco.desconectar()

    def remover_votacoes_duplicadas(self, votacoes):
        identificacoes_ja_vistas = set()
        votacoes_sem_duplicatas = []

        for votacao in votacoes:
            identificacao = votacao["identificacao"]

            if identificacao not in identificacoes_ja_vistas:
                identificacoes_ja_vistas.add(identificacao)
                votacoes_sem_duplicatas.append(votacao)

        return votacoes_sem_duplicatas

    def filtrar_votacoes_novas(self, votacoes, identificadores_existentes):
        identificacoes_buscadas = [votacao["identificacao"] for votacao in votacoes]

        resumo = self.verificador.verificar(identificacoes_buscadas, identificadores_existentes)

        self.registrador_de_log.registrar_informacao(resumo.texto_resumo())

        votacoes_novas = []
        for votacao in votacoes:
            if votacao["identificacao"] in resumo.identificadores_novos:
                votacoes_novas.append(votacao)

        return votacoes_novas

    def gravar_votacoes(self, votacoes_novas):
        proximo_id = self.obter_proximo_id()

        for votacao in votacoes_novas:
            self.gravar_votacao(votacao, proximo_id)
            proximo_id += 1

    def obter_proximo_id(self):
        resultado = self.banco.executar_consulta(f"SELECT COALESCE(MAX(id), 0) FROM {self.NOME_SCHEMA}.{self.NOME_TABELA}")
        maior_id_atual = resultado[0][0]

        return maior_id_atual + 1

    def gravar_votacao(self, votacao, id_votacao):
        consulta = f"""
            INSERT INTO {self.NOME_SCHEMA}.{self.NOME_TABELA} 
                (id, identificacao, ementa, ano, data_apresentacao, resumo)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        parametros = (
            id_votacao,
            votacao["identificacao"],
            votacao["ementa"],
            int(votacao["ano"]),
            votacao["data_apresentacao"],
            votacao["resumo"]
        )

        self.banco.executar_consulta(consulta, parametros)

    def resumir_votacoes(self, votacoes):
        for votacao in votacoes:
            resumo = self.gerar_resumo(votacao["ementa"])
            votacao["resumo"] = json.dumps(resumo, ensure_ascii=False)

        return votacoes

    def gerar_resumo(self, ementa):
        resposta = OpenAI(api_key=os.environ["OPENAI_API_KEY"]).chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Resuma a ementa em português, em linguagem simples e amigável, "
                        "para uma pessoa leiga que não entende de termos jurídicos. "
                        "Evite juridiquês: explique a ideia com palavras do dia a dia. "
                        "Também forneça até 3 exemplos práticos, concretos e do cotidiano, "
                        "mostrando como isso afetaria a vida de alguém — escritos na mesma "
                        "linguagem simples do resumo, sem termos jurídicos. "
                        'Responda somente com JSON válido contendo "resumo" (texto) '
                        'e "exemplos" (lista de textos com no máximo 3 itens).'
                    ),
                },
                {"role": "user", "content": ementa},
            ],
        )

        resultado = json.loads(resposta.choices[0].message.content)
        return {
            "resumo": resultado["resumo"],
            "exemplos": resultado["exemplos"][:3],
        }


def executar_pipeline_votacao_senado():
    pipeline = PipelineVotacaoSenado()
    pipeline.executar()


if __name__ == "__main__":
    executar_pipeline_votacao_senado()
