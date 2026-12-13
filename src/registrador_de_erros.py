import os
import traceback
from datetime import datetime


PASTA_LOGS_PADRAO = os.path.join("writable", "logs")


class RegistradorDeErros:
    """Agrupa todos os erros registrados em um único arquivo por dia, dentro de writable/logs."""

    def __init__(self, pasta_logs=PASTA_LOGS_PADRAO):
        self.pasta_logs = pasta_logs

        os.makedirs(self.pasta_logs, exist_ok=True)

    def obter_caminho_arquivo_do_dia(self):
        nome_arquivo = datetime.now().strftime("%Y-%m-%d") + ".log"

        return os.path.join(self.pasta_logs, nome_arquivo)

    def registrar_erro(self, mensagem, excecao=None):
        caminho_arquivo = self.obter_caminho_arquivo_do_dia()
        horario = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        with open(caminho_arquivo, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"[{horario}] {mensagem}\n")

            if excecao is not None:
                linhas_traceback = traceback.format_exception(type(excecao), excecao, excecao.__traceback__)
                arquivo.write("".join(linhas_traceback))

            arquivo.write("\n")
