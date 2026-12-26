import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from src.conexao_banco_dados import ConexaoBancoDados
from src.registrador_de_log import RegistradorDeLog


app = FastAPI()


class ConsultaLeisEmAndamento:
    """Busca as leis em andamento cadastradas na tabela votacao_senado.votacao_senado."""

    NOME_SCHEMA = "votacao_senado"
    NOME_TABELA = "votacao_senado"

    def __init__(self):
        self.banco = ConexaoBancoDados()

    def executar(self):
        try:
            linhas = self.buscar_linhas()

            return self.montar_leis(linhas)
        finally:
            self.banco.desconectar()

    def buscar_linhas(self):
        consulta = f"""
            SELECT identificacao, ano, ementa, TO_CHAR(data_apresentacao, 'DD/MM/YYYY') AS data_apresentacao, resumo
            FROM {self.NOME_SCHEMA}.{self.NOME_TABELA}
            ORDER BY ano DESC
        """

        return self.banco.executar_consulta(consulta)

    def montar_leis(self, linhas):
        leis = []

        for linha in linhas:
            leis.append(self.montar_lei(linha))

        return leis

    def montar_lei(self, linha):
        return {
            "identificacao": linha[0],
            "ano": linha[1],
            "ementa": linha[2],
            "data_apresentacao": linha[3],
            "resumo": linha[4]
        }


@app.get("/leis-em-andamento")
def listar_leis_em_andamento():
    registrador_de_log = RegistradorDeLog()

    try:
        leis = ConsultaLeisEmAndamento().executar()
    except Exception as erro:
        registrador_de_log.registrar_erro("Falha ao consultar as leis em andamento", erro)

        return JSONResponse(status_code=500, content={"mensagem": "Falha ao consultar as leis em andamento."})

    if not leis:
        return JSONResponse(status_code=404, content={"mensagem": "Nenhuma lei em andamento encontrada."})

    return JSONResponse(status_code=200, content=leis)

@app.get("/health")
def verificar_health():
    return JSONResponse(status_code=200, content={"status": "Ok"})

def executar_servidor():
    import uvicorn
    import os
    
    port = int(os.environ.get("PORT", 5000))
    uvicorn.run(app, host="0.0.0.0", port=port)


if __name__ == "__main__":
    executar_servidor()
