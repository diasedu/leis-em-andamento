import os

import psycopg2
from dotenv import load_dotenv


load_dotenv()


class ConexaoBancoDados:
    """Conexão com um banco PostgreSQL, com credenciais lidas do .env."""

    def __init__(self):
        self.host = os.getenv("BANCO_HOST")
        self.porta = os.getenv("BANCO_PORTA")
        self.nome_banco = os.getenv("BANCO_NOME")
        self.usuario = os.getenv("BANCO_USUARIO")
        self.senha = os.getenv("BANCO_SENHA")

        self.conexao = None

    def conectar(self):
        if self.conexao is not None:
            return self.conexao

        self.conexao = psycopg2.connect(
            host=self.host,
            port=self.porta,
            dbname=self.nome_banco,
            user=self.usuario,
            password=self.senha,
        )

        return self.conexao

    def desconectar(self):
        if self.conexao is None:
            return

        self.conexao.close()
        self.conexao = None

    def executar_consulta(self, consulta, parametros=None):
        self.conectar()

        cursor = self.conexao.cursor()
        cursor.execute(consulta, parametros)

        if cursor.description is None:
            self.conexao.commit()
            resultado = None
        else:
            resultado = cursor.fetchall()

        cursor.close()

        return resultado

    def __enter__(self):
        self.conectar()

        return self

    def __exit__(self, tipo_excecao, valor_excecao, traceback):
        self.desconectar()
